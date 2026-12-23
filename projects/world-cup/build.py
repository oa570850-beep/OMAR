"""بناء ريلز «رجلٌ ينسى كلَّ شيء» (عمودي 1080x1920: تيك توك وإنستغرام وشورتس).

0) المقطع الافتتاحي (الخطّاف): images/scene_00.png بدخول سريع واهتزاز ونص كبير ومؤثر حماسي،
   وفوقه جملة المقدمة audio/intro.wav إن وُجدت.

الخطوات:
1) المدد: إن وُجدت ملفات audio/ch0.wav … ch7.wav، تُقسَّم كل منها على جمل فصلها عند الوقفات
   (برمجة ديناميكية تطابق نصيب كل جملة من الكلمات)؛ وإلا تُقدَّر من عدد الكلمات.
2) التحريك: حركة كاميرا لكل مشهد (تكبير أو ابتعاد أو انزلاق) → scenes/scene_XX.mp4
3) المونتاج: عنوان ذهبي أعلى الشاشة، وبطاقة لعنوان كل فصل، وصوت انتقال خفيف بين الفصول → final.mp4

الاستعمال: python3 build.py [--only 1-5] [--no-animate]
"""
import argparse
import json
import os
import re
import subprocess
import wave
from concurrent.futures import ThreadPoolExecutor

import numpy as np

DIR = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, UP = 1080, 1920, 30, 2
RATE = 1.95          # كلمة/ثانية (من صوت الفيديو السابق) للتقدير قبل وصول الصوت
GAP = 0.9            # فاصل بين الفصول (ث)
RLM = "‏"


def sh(cmd, **kw):
    return subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)


def duration(path):
    return float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).stdout)


# ---------- السيناريو ----------
def parse():
    t = open(os.path.join(DIR, "script.md"), encoding="utf-8").read()
    ch = [int(x) for x in re.findall(r"\*\*الفصل:\*\* (\d+)", t)]
    narr = re.findall(r"\*\*التعليق الصوتي:\*\* (.*)", t)
    title = [x.strip() for x in re.findall(r"\*\*النص على الشاشة:\*\* (.*)", t)]
    names = dict((i, n) for i, n in enumerate(re.findall(r"^# (المقدمة|الفصل .*|الخاتمة)$", t, re.M)))
    assert len(ch) == len(narr) == len(title)
    return ch, narr, [("" if x == "—" else x) for x in title], names


# ---------- المدد ----------
def split_chapter(wav, words):
    """يرجع مدد جمل الفصل من ملفه الصوتي بالقطع عند الوقفات."""
    total = duration(wav)
    n = len(words)
    if n == 1:
        return [total], total
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", wav, "-af", "silencedetect=n=-35dB:d=0.3", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", log)]
    en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", log)]
    cands = [((a + b) / 2, b - a) for a, b in zip(st, en) if 0.5 < a < total - 0.5]
    W_ = sum(words)
    target, acc = [], 0
    for w in words[:-1]:
        acc += w
        target.append(total * acc / W_)
    m = len(cands)
    if m < n - 1:  # وقفات غير كافية: قسمة بالكلمات
        b = [0] + target + [total]
        return [b[i + 1] - b[i] for i in range(n)], total
    INF = float("inf")
    rate = W_ / total
    # التكلفة: البعد عن الموضع المتوقَّع من نسبة الكلمات، مع منع مشهد أقصر من ثلثي مدته المتوقعة تقريبًا
    cost = lambda j, i: (cands[j][0] - target[i]) ** 2
    ok = lambda d, i: d >= 0.65 * words[i] / rate
    dp = [[INF] * m for _ in range(n - 1)]
    bk = [[-1] * m for _ in range(n - 1)]
    for j in range(m):
        if ok(cands[j][0], 0):
            dp[0][j] = cost(j, 0)
    for i in range(1, n - 1):
        for j in range(m):
            for k in range(j):
                if dp[i - 1][k] < INF and ok(cands[j][0] - cands[k][0], i):
                    v = dp[i - 1][k] + cost(j, i)
                    if v < dp[i][j]:
                        dp[i][j], bk[i][j] = v, k
    last = [j for j in range(m) if dp[n - 2][j] < INF and ok(total - cands[j][0], n - 1)]
    if not last:  # لا حلّ بالقيد: قسمة بالكلمات
        b = [0] + target + [total]
        return [b[i + 1] - b[i] for i in range(n)], total
    j = min(last, key=lambda k: dp[n - 2][k])
    cuts = []
    for i in range(n - 2, -1, -1):
        cuts.append(cands[j][0])
        j = bk[i][j]
    b = [0] + cuts[::-1] + [total]
    return [b[i + 1] - b[i] for i in range(n)], total


def timeline(ch, narr):
    """يرجع: مدة كل مشهد، وبداية كل فصل في الفيديو، ومصدر الصوت."""
    chapters = sorted(set(ch))
    have_audio = all(os.path.exists(os.path.join(DIR, "audio", f"ch{c}.wav")) for c in chapters)
    durs, starts, t = [], {}, 0.0
    for c in chapters:
        idx = [i for i, x in enumerate(ch) if x == c]
        words = [len(narr[i].split()) for i in idx]
        cuts_f = os.path.join(DIR, "audio", f"cuts{c}.json")
        if have_audio and os.path.exists(cuts_f):  # قطع يدوية
            import json as _j
            tot = duration(os.path.join(DIR, "audio", f"ch{c}.wav"))
            bb = [0.0] + _j.load(open(cuts_f)) + [tot]
            d = [bb[i + 1] - bb[i] for i in range(len(words))]
        elif have_audio:
            d, _ = split_chapter(os.path.join(DIR, "audio", f"ch{c}.wav"), words)
        else:
            d = [w / RATE + 0.8 for w in words]
        d[-1] += GAP  # فاصل بعد الفصل
        if c == chapters[-1]:
            d[-1] += 0.3  # ذيل للنهاية
        starts[c] = t
        durs += d
        t += sum(d)
    return durs, starts, have_audio


# ---------- التحريك ----------
def motion(n, dur):
    N = int(round(dur * FPS))
    kinds = ["in", "pan", "out", "in2", "panr"]
    k = kinds[n % len(kinds)]
    if k in ("in", "in2", "out"):
        z0, z1 = (1.0, 1.10) if k != "out" else (1.10, 1.0)
        fx, fy = (0.5, 0.45) if k != "in2" else (0.42, 0.5)
        z = f"{z0}+({z1}-{z0})*on/{N - 1}"
        return (f"scale={W * UP}:{H * UP}:flags=lanczos,"
                f"zoompan=z='{z}':x='max(0,min(iw-iw/zoom,{fx}*iw-iw/zoom/2))':"
                f"y='max(0,min(ih-ih/zoom,{fy}*ih-ih/zoom/2))':d={N}:s={W}x{H}:fps={FPS}")
    dx = 90 if k == "pan" else -90
    sw, sh_ = W + 110, H + 62
    x0 = 0 if dx > 0 else 110
    return f"scale={sw}:{sh_}:flags=lanczos,crop={W}:{H}:x='{x0}+({dx})*t/{dur}':y=31"


ANIM_CFG = os.path.join(DIR, "anim.json")
ANIM_PY = os.path.join(DIR, "..", "daily-common", "anim.py")
FPS_A = 12


LINES = os.path.join(DIR, "audio", "lines.json")


def load_lines():
    return json.load(open(LINES, encoding="utf-8")) if os.path.exists(LINES) else None


_ENV = {}


def envelope():
    """شدة صوت ch0.wav لكل إطار تحريك (12 إطارًا في الثانية)."""
    if "e" not in _ENV:
        with wave.open(os.path.join(DIR, "audio", "ch0.wav")) as w:
            sr, nch = w.getframerate(), w.getnchannels()
            x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
        x = x.reshape(-1, nch).mean(1) / 32768
        hop = sr // FPS_A
        n = len(x) // hop
        _ENV["e"] = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1))
    return _ENV["e"]


def talk_spec(n, dur):
    """ملف حوار المشهد n: من يتكلّم ومتى (بالنسبة لبداية المشهد)، وشدة الصوت لكل إطار."""
    L = load_lines()
    if not L:
        return None
    tl = json.load(open(os.path.join(DIR, "timeline.json")))
    s0 = sum(tl["durations"][:n - 1])
    segs = [[l["t0"] - s0, l["t1"] - s0, l["char"]] for l in L if l["scene"] == n and l["char"] is not None]
    e = envelope()
    i0 = int(round(s0 * FPS_A))
    seg = e[i0:i0 + int(round(dur * FPS_A)) + 1]
    pk = float(np.percentile(e[e > 0.005], 95)) if (e > 0.005).any() else 1.0
    path = os.path.join(DIR, "scenes", f"talk_{n:02d}.json")
    json.dump({"segs": segs, "env": [round(float(v / pk), 3) for v in seg]}, open(path, "w"))
    return path


def animate(n, dur, fade_in=False, fade_out=False):
    src = os.path.join(DIR, "images", f"scene_{n:02d}.png")
    dst = os.path.join(DIR, "scenes", f"scene_{n:02d}.mp4")
    if os.path.exists(ANIM_CFG):  # تحريك الشخصيات إطارًا بإطار
        cfg = json.load(open(ANIM_CFG))
        fr = os.path.join(DIR, "scenes", f"frames_{n:02d}")
        subprocess.run(["rm", "-rf", fr])
        env = dict(os.environ)
        tk = talk_spec(n, dur)
        if tk:
            env["ANIM_TALK"] = tk
        sh(["python3", ANIM_PY, DIR, str(n), f"{dur:.3f}", fr] + (["walk"] if n in cfg.get("walk", []) else []), env=env)
        if not os.path.exists(os.path.join(fr, "static")):
            vf = motion(n, dur).replace(f"d={int(round(dur * FPS))}:", "d=1:").replace(f":fps={FPS}", f":fps={FPS_A}")
            vf = vf.replace(f"on/{int(round(dur * FPS)) - 1}", f"on/{max(1, int(round(dur * FPS_A)) - 1)}")
            vf += f",fps={FPS}"
            if fade_in:
                vf += ",fade=in:st=0:d=0.4"
            if fade_out:
                vf += f",fade=out:st={dur - 0.5}:d=0.5"
            sh(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS_A), "-i", os.path.join(fr, "f%04d.png"),
                "-vf", vf + ",format=yuv420p", "-t", f"{dur:.3f}", "-r", str(FPS), "-c:v", "libx264", "-crf", "19",
                "-preset", "veryfast", "-pix_fmt", "yuv420p", dst])
            subprocess.run(["rm", "-rf", fr])
            return n
        subprocess.run(["rm", "-rf", fr])
    vf = motion(n, dur)
    if fade_in:
        vf += ",fade=in:st=0:d=0.4"
    if fade_out:
        vf += f",fade=out:st={dur - 0.5}:d=0.5"
    sh(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", str(FPS), "-i", src, "-vf", vf + ",format=yuv420p",
        "-t", f"{dur:.3f}", "-r", str(FPS), "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", dst])
    return n


# ---------- الخطّاف ----------
HOOK_ASS = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Big,Noto Kufi Arabic,120,&H0045C8FF,&H0045C8FF,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,12,8,8,40,40,250,178
Style: Line,Noto Kufi Arabic,120,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,12,8,8,40,40,420,178

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 1,0:00:00.10,0:00:{d:05.2f},Big,,0,0,0,,{{\\fscx190\\fscy190\\frz-6\\t(0,180,\\fscx100\\fscy100\\frz0)}}{a}
Dialogue: 1,0:00:{t2:05.2f},0:00:{d:05.2f},Line,,0,0,0,,{{\\fad(120,0)\\fscx130\\fscy130\\t(0,150,\\fscx100\\fscy100)}}{b}
"""


def make_hook():
    """يرجع مدة الخطّاف (0 إن لم توجد صورته)."""
    img = os.path.join(DIR, "images", "scene_00.png")
    if not os.path.exists(img):
        return 0.0
    import make_script as M
    intro = os.path.join(DIR, "audio", "intro.wav")
    dur = round(min(2.0, max(1.5, duration(intro) + 0.35)), 2) if os.path.exists(intro) else 1.8
    sfx = os.path.join(DIR, "audio", "hook_sfx.wav")
    sh(["python3", os.path.join(DIR, "hook_sfx.py")], env=dict(os.environ, HOOK_DUR=str(dur)))
    ass = os.path.join(DIR, "hook.ass")
    open(ass, "w", encoding="utf-8").write(HOOK_ASS.format(d=dur, t2=min(1.0, dur * 0.35),
                                                          a=rtl(M.HOOK_BIG[0]), b=rtl(M.HOOK_BIG[1])))
    N = int(dur * FPS)
    z = f"if(lt(on,6),1.4-0.35*on/6,1.05+0.05*(on-6)/{N - 6})"
    shake = "34*sin(on*2.3)*exp(-on/9)"
    x = f"max(0,min(iw-iw/zoom,iw/2-iw/zoom/2+{shake}))"
    y = f"max(0,min(ih-ih/zoom,ih*0.45-ih/zoom/2+{shake}*0.7))"
    vf = (f"scale={W * UP}:{H * UP}:flags=lanczos,zoompan=z='{z}':x='{x}':y='{y}':d={N}:s={W}x{H}:fps={FPS},"
          f"ass={ass},fade=in:st=0:d=0.12,fade=out:st={dur - 0.18}:d=0.18:color=white,format=yuv420p")
    sh(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", str(FPS), "-i", img, "-vf", vf,
        "-t", f"{dur:.3f}", "-r", str(FPS), "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
        os.path.join(DIR, "scenes", "hook_v.mp4")])
    return dur


# ---------- العناوين ----------
ASS_HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Title,Noto Kufi Arabic,62,&H0078D7FF,&H0078D7FF,&H00201814,&H64140E0A,1,0,0,0,100,100,0,0,3,16,0,8,60,60,230,178
Style: Chapter,Noto Kufi Arabic,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,7,6,5,80,80,0,178
Style: ChapterBox,Noto Kufi Arabic,76,&H00FFFFFF,&H00FFFFFF,&HB4000000,&H00000000,1,0,0,0,100,100,0,0,3,26,0,8,80,80,46,178
Style: Cap,Noto Kufi Arabic,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,9,5,2,60,60,560,178
Style: CapC,Noto Kufi Arabic,92,&H0045C8FF,&H0045C8FF,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,9,5,2,60,60,560,178

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def ts(t):
    h, r = divmod(max(0, t), 3600)
    m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def rtl(s):
    return RLM + s + RLM


def build_ass(ch, titles, names, durs, offset=0.0):
    lines, t, prev = [ASS_HEAD], offset, None
    for i, (c, ttl, d) in enumerate(zip(ch, titles, durs)):
        start, end = t, t + d
        show_from = start + 0.3
        if c != prev and c != 0:
            card_end = start + min(3.2, d - 0.3)
            pop = r"{\fad(300,300)\fscx85\fscy85\t(0,300,\fscx100\fscy100)}"
            lines.append(f"Dialogue: 2,{ts(start + 0.2)},{ts(card_end)},ChapterBox,,0,0,0,,{pop}{rtl(names[c])}\n")
            show_from = card_end + 0.1
        if ttl and end - show_from > 1.0:
            pop = r"{\fad(250,200)\fscx80\fscy80\t(0,250,\fscx100\fscy100)}"
            lines.append(f"Dialogue: 1,{ts(show_from)},{ts(end - 0.2)},Title,,0,0,0,,{pop}{rtl(ttl)}\n")
        prev = c
        t = end
    lines += captions(ch, durs, offset)
    path = os.path.join(DIR, "subs.ass")
    open(path, "w", encoding="utf-8").write("".join(lines))
    return path


# ---------- الكتابة في منتصف الشاشة (كلمتان أو ثلاث مع الصوت) ----------
TASHKEEL = re.compile("[\u064B-\u0652\u0670]")


def speech_spans(wav, a, b):
    """مقاطع الكلام بين a وb (ثوانٍ) في ملف الفصل، مفصولة بالوقفات."""
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", wav, "-af", "silencedetect=n=-36dB:d=0.16", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", log)]
    en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", log)]
    spans, cur = [], a
    for x, y in zip(st, en):
        if y <= a or x >= b:
            continue
        if x > cur + 0.05:
            spans.append((cur, min(x, b)))
        cur = max(cur, y)
    if cur < b - 0.1:
        spans.append((cur, b))
    return spans or [(a, b)]


def chunks(words, n=3):
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= n or re.search(r"[.؟?!]$", w) or (len(cur) >= 2 and re.search(r"[،,…:]$", w)):
            out.append(cur)
            cur = []
    if cur:
        if out and len(cur) == 1:
            out[-1] += cur
        else:
            out.append(cur)
    return out


def captions(ch, durs, offset):
    L = load_lines()
    if L:  # توقيت دقيق لكل جملة من ملف الحوار؛ كلام الشخصيات بالذهبي
        out = []
        for l in L:
            groups = chunks(l["text"].split())
            texts = [TASHKEEL.sub("", " ".join(g)).replace("…", "").strip().rstrip(".،,") for g in groups]
            wts = [max(1, len(x)) for x in texts]
            acc, W_ = 0, sum(wts)
            span = l["t1"] - l["t0"]
            st = "Cap" if l["narrator"] else "CapC"
            for txt, w in zip(texts, wts):
                g0 = offset + l["t0"] + span * acc / W_
                acc += w
                g1 = offset + l["t0"] + span * acc / W_
                pop = r"{\fscx88\fscy88\t(0,90,\fscx100\fscy100)}"
                out.append(f"Dialogue: 3,{ts(g0)},{ts(max(g1, g0 + 0.25))},{st},,0,0,0,,{pop}{rtl(txt)}\n")
        return out
    _, narr, _, _ = parse()
    lines, t = [], offset
    starts = {}
    for i, c in enumerate(ch):
        starts.setdefault(c, t)
        wav = os.path.join(DIR, "audio", f"ch{c}.wav")
        a = t - starts[c]
        b = a + durs[i] - (GAP if i + 1 == len(ch) or ch[i + 1] != c else 0)
        if os.path.exists(wav):
            spans = speech_spans(wav, a, b)
        else:
            spans = [(a, b - 0.3)]
        groups = chunks(narr[i].split())
        texts = [TASHKEEL.sub("", " ".join(g)).replace("…", "").strip().rstrip(".،,") for g in groups]
        weights = [max(1, len(x)) for x in texts]
        total_speech = sum(y - x for x, y in spans)
        # توزيع المجموعات على زمن الكلام الفعلي (بلا الوقفات) بحسب طولها
        def at(frac):
            k = frac * total_speech
            for x, y in spans:
                if k <= y - x:
                    return x + k
                k -= y - x
            return spans[-1][1]
        acc, W_ = 0, sum(weights)
        for txt, w in zip(texts, weights):
            s0, s1 = at(acc / W_), at((acc + w) / W_)
            acc += w
            g0, g1 = starts[c] + s0, starts[c] + s1
            pop = r"{\fscx88\fscy88\t(0,90,\fscx100\fscy100)}"
            lines.append(f"Dialogue: 3,{ts(g0)},{ts(max(g1, g0 + 0.25))},Cap,,0,0,0,,{pop}{rtl(txt)}\n")
        t += durs[i]
    return lines


# ---------- الصوت ----------
def whoosh(path, sr=48000, dur=0.9):
    rng = np.random.default_rng(3)
    n = int(sr * dur)
    t = np.arange(n) / sr
    noise = rng.standard_normal(n)
    # ضجيج يمرّ عبر مرشّح يتحرك تردده صعودًا ثم هبوطًا
    env = np.sin(np.pi * t / dur) ** 2
    spec = np.fft.rfft(noise)
    f = np.fft.rfftfreq(n, 1 / sr)
    spec *= np.exp(-((f - 1800) / 1400) ** 2) + 0.2 * np.exp(-((f - 300) / 250) ** 2)
    x = np.fft.irfft(spec, n) * env
    x = x / np.abs(x).max() * 0.35
    st = np.stack([x * np.linspace(1, 0.3, n), x * np.linspace(0.3, 1, n)], 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((st * 32767).astype(np.int16).tobytes())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--no-animate", action="store_true")
    a = ap.parse_args()
    ch, narr, titles, names = parse()
    durs, starts, have_audio = timeline(ch, narr)
    json.dump({"durations": durs, "chapter_starts": starts, "audio": have_audio},
              open(os.path.join(DIR, "timeline.json"), "w"), indent=1)
    N = len(ch)
    sel = list(range(1, N + 1))
    if a.only:
        lo, hi = map(int, a.only.split("-"))
        sel = list(range(lo, hi + 1))
    os.makedirs(os.path.join(DIR, "scenes"), exist_ok=True)
    if not a.no_animate:
        first_of_ch = {min(i for i, x in enumerate(ch) if x == c) + 1 for c in set(ch)}
        with ThreadPoolExecutor(4) as ex:
            for n in ex.map(lambda n: animate(n, durs[n - 1], fade_in=(n == 1), fade_out=(n == N)), sel):
                print("scene", n, f"{durs[n - 1]:.1f}s", flush=True)
    if a.only:
        return
    hook = make_hook()
    total = sum(durs) + hook
    ass = build_ass(ch, titles, names, durs, offset=hook)
    lst = os.path.join(DIR, "scenes", "list.txt")
    open(lst, "w").write(("file 'hook_v.mp4'\n" if hook else "") +
                         "".join(f"file 'scene_{n:02d}.mp4'\n" for n in range(1, N + 1)))
    wh = os.path.join(DIR, "audio", "whoosh.wav")
    whoosh(wh)
    ins, fc, mix = [], [], []
    k = 1
    intro = os.path.join(DIR, "audio", "intro.wav")
    if hook:
        has_intro = os.path.exists(intro)
        ins += ["-i", os.path.join(DIR, "audio", "hook_sfx.wav")]
        fc.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={0.55 if has_intro else 1.0}[hs]")
        mix.append("[hs]")
        k += 1
        if has_intro:
            ins += ["-i", intro]
            fc.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.25,adelay=10|10[iv]")
            mix.append("[iv]")
            k += 1
    sfxj = os.path.join(DIR, "sfx.json")
    if os.path.exists(sfxj) and have_audio:
        sh(["python3", os.path.join(DIR, "..", "daily-common", "sfx.py"), DIR])
    use_sfx = os.path.exists(sfxj) and have_audio
    if have_audio:
        for c in sorted(starts):
            ms = int((starts[c] + hook) * 1000)
            ins += ["-i", os.path.join(DIR, "audio", f"ch{c}.wav")]
            fc.append(f"[{k}:a]asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[c{c}]")
            if use_sfx and c == 0:
                fc[-1] = fc[-1][:-len("[c0]")] + ",asplit=2[c0][sc0]"
            mix.append(f"[c{c}]")
            k += 1
    if use_sfx:
        ms = int(hook * 1000)
        ins += ["-i", os.path.join(DIR, "audio", "sfx.wav")]
        # تُخفَض المؤثرات تلقائيًا تحت صوت الشخصيات
        fc.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms},volume=0.9[sfxr]")
        fc.append("[sfxr][sc0]sidechaincompress=threshold=0.02:ratio=5:attack=15:release=350:makeup=1[sfxd]")
        mix.append("[sfxd]")
        k += 1
    for c in sorted(starts):
        if c == 0:
            continue
        ms = int(max(0, starts[c] + hook - 0.35) * 1000)
        ins += ["-i", wh]
        fc.append(f"[{k}:a]volume=0.8,adelay={ms}|{ms}[w{c}]")
        mix.append(f"[w{c}]")
        k += 1
    fc.insert(0, f"[0:v]ass={ass}[v]")
    fc.append("".join(mix) + f"amix=inputs={len(mix)}:duration=longest:normalize=0,"
              f"loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000:async=1:first_pts=0,"
              f"apad=whole_dur={total},atrim=0:{total},asetpts=N/SR/TB[aout]")
    out = os.path.join(DIR, "final.mp4")
    sh(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst] + ins +
       ["-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[aout]",
        "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], cwd=DIR)
    print(out, f"{total:.1f}s", "audio" if have_audio else "no-voice")


if __name__ == "__main__":
    main()
