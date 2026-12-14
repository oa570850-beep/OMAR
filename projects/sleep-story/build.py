"""بناء فيديو يوتيوب «طالب لم ينم ١١ يومًا» (أفقي 1920x1080).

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
W, H, FPS, UP = 1920, 1080, 30, 2
RATE = 1.46          # كلمة/ثانية (من صوت الفيديو السابق) للتقدير قبل وصول الصوت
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
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", wav, "-af", "silencedetect=n=-35dB:d=0.45", "-f", "null", "-"],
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
    # التكلفة: البعد عن الهدف، مع تفضيل الوقفات الأطول (نهايات الجمل)
    cost = lambda j, i: (cands[j][0] - target[i]) ** 2 - 4.0 * cands[j][1]
    dp = [[INF] * m for _ in range(n - 1)]
    bk = [[-1] * m for _ in range(n - 1)]
    for j in range(m):
        dp[0][j] = cost(j, 0)
    for i in range(1, n - 1):
        best, bj = INF, -1
        for j in range(m):
            if j >= 1 and dp[i - 1][j - 1] < best:
                best, bj = dp[i - 1][j - 1], j - 1
            if best < INF:
                dp[i][j], bk[i][j] = best + cost(j, i), bj
    j = min(range(m), key=lambda k: dp[n - 2][k])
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
        if have_audio:
            d, _ = split_chapter(os.path.join(DIR, "audio", f"ch{c}.wav"), words)
        else:
            d = [w / RATE + 0.8 for w in words]
        d[-1] += GAP  # فاصل بعد الفصل
        if c == chapters[-1]:
            d[-1] += 1.5  # ذيل للنهاية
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


def animate(n, dur, fade_in=False, fade_out=False):
    src = os.path.join(DIR, "images", f"scene_{n:02d}.png")
    dst = os.path.join(DIR, "scenes", f"scene_{n:02d}.mp4")
    vf = motion(n, dur)
    if fade_in:
        vf += ",fade=in:st=0:d=0.4"
    if fade_out:
        vf += f",fade=out:st={dur - 0.5}:d=0.5"
    sh(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", str(FPS), "-i", src, "-vf", vf + ",format=yuv420p",
        "-t", f"{dur:.3f}", "-r", str(FPS), "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", dst])
    return n


# ---------- العناوين ----------
ASS_HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Title,Noto Kufi Arabic,58,&H0078D7FF,&H0078D7FF,&H00201814,&H64140E0A,1,0,0,0,100,100,0,0,3,16,0,8,80,80,50,178
Style: Chapter,Noto Kufi Arabic,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,7,6,5,80,80,0,178
Style: ChapterBox,Noto Kufi Arabic,96,&H00FFFFFF,&H00FFFFFF,&HB4000000,&H00000000,1,0,0,0,100,100,0,0,3,46,0,5,80,80,0,178

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def ts(t):
    h, r = divmod(max(0, t), 3600)
    m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def rtl(s):
    return RLM + s + RLM


def build_ass(ch, titles, names, durs):
    lines, t, prev = [ASS_HEAD], 0.0, None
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
    path = os.path.join(DIR, "subs.ass")
    open(path, "w", encoding="utf-8").write("".join(lines))
    return path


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
    total = sum(durs)
    ass = build_ass(ch, titles, names, durs)
    lst = os.path.join(DIR, "scenes", "list.txt")
    open(lst, "w").write("".join(f"file 'scene_{n:02d}.mp4'\n" for n in range(1, N + 1)))
    wh = os.path.join(DIR, "audio", "whoosh.wav")
    whoosh(wh)
    ins, fc, mix = [], [], []
    k = 1
    if have_audio:
        for c in sorted(starts):
            ms = int(starts[c] * 1000)
            ins += ["-i", os.path.join(DIR, "audio", f"ch{c}.wav")]
            fc.append(f"[{k}:a]asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[c{c}]")
            mix.append(f"[c{c}]")
            k += 1
    for c in sorted(starts):
        if c == 0:
            continue
        ms = int(max(0, starts[c] - 0.35) * 1000)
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
