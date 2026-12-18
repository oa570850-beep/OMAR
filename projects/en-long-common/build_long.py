"""Build a long English video (horizontal 1920x1080) for "Tales & Adventures".
Same look as the reels: 2 s hook with big gold text, animated scenes (anim.py), gold title bar,
3-word uppercase captions, Kokoro narration; plus chapter cards with a whoosh between chapters.
A project's build.py calls main(DIR). Needs in DIR: make_script.py (S, CHAPTERS, HOOK_*), anim.py,
audio/intro.wav + audio/ch{c}.wav + audio/cuts{c}.json (tts_long.py).
Usage: python3 build.py [--only 3-7] [--no-animate] [--jobs 4]"""
import argparse
import json
import os
import subprocess
import sys
import wave
from concurrent.futures import ThreadPoolExecutor

import numpy as np

W, H, FPS, UP = 1920, 1080, 30, 2
RATE = 2.4      # words/s, estimate before audio exists
GAP = 0.9       # pause after each chapter (s)
HERE = os.path.dirname(os.path.abspath(__file__))


def sh(cmd, **kw):
    return subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)


def duration(path):
    return float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).stdout)


def words(narr):
    """Narration text of a scene: a string, or a list of (speaker, line) for dialogue-only videos."""
    return narr if isinstance(narr, str) else " ".join(x[1] for x in narr)


def timeline(D, M):
    ch = [x[0] for x in M.S]
    chapters = sorted(set(ch))
    have_audio = all(os.path.exists(os.path.join(D, "audio", f"ch{c}.wav")) for c in chapters)
    durs, starts, t = [], {}, 0.0
    for c in chapters:
        items = [x for x in M.S if x[0] == c]
        if have_audio:
            tot = duration(os.path.join(D, "audio", f"ch{c}.wav"))
            bb = [0.0] + json.load(open(os.path.join(D, "audio", f"cuts{c}.json"))) + [tot]
            d = [bb[i + 1] - bb[i] for i in range(len(items))]
        else:
            d = [len(words(x[1]).split()) / RATE + 0.6 for x in items]
        d[-1] += GAP
        if c == chapters[-1]:
            d[-1] += 1.5
        starts[c] = t
        durs += d
        t += sum(d)
    return durs, starts, have_audio


HOOK_ASS = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Big,Noto Sans,130,&H0028C4FF,&H0045C8FF,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,12,8,8,60,60,90,1
Style: Line,Noto Sans,112,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,11,8,8,60,60,250,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 1,0:00:00.10,0:00:{d:05.2f},Big,,0,0,0,,{{\\fscx190\\fscy190\\frz-5\\t(0,180,\\fscx100\\fscy100\\frz0)}}{a}
Dialogue: 1,0:00:{t2:05.2f},0:00:{d:05.2f},Line,,0,0,0,,{{\\fad(120,0)\\fscx130\\fscy130\\t(0,150,\\fscx100\\fscy100)}}{b}
"""

ASS_HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Title,Noto Sans,44,&H00181414,&H00181414,&H0028C4FF,&H64000000,1,0,0,0,100,100,0,0,3,12,0,8,60,60,34,1
Style: Chapter,Noto Sans,92,&H00181414,&H00181414,&H0028C4FF,&H64000000,1,0,0,0,100,100,0,0,3,26,0,5,80,80,0,1
Style: Cap,Noto Sans,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&HA0000000,1,0,0,0,100,100,0,0,1,7,4,2,80,80,64,1
Style: Dlg,Noto Sans,54,&H00FFFFFF,&H00FFFFFF,&H00000000,&HA0000000,1,0,0,0,100,100,0,0,1,6,3,2,140,140,48,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def ts(t):
    h, r = divmod(max(0, t), 3600)
    m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def captions(text, start, dur, n=3):
    words = text.replace("…", "… ").replace("—", "— ").split()
    chunks = [" ".join(words[k:k + n]) for k in range(0, len(words), n)]
    tot = sum(len(c) + 4 for c in chunks)
    out, t = [], start + 0.05
    for c in chunks:
        d = dur * (len(c) + 4) / tot
        pop = r"{\fscx88\fscy88\t(0,90,\fscx100\fscy100)}"
        out.append(f"Dialogue: 3,{ts(t)},{ts(t + d - 0.02)},Cap,,0,0,0,,{pop}{c.upper()}\n")
        t += d
    return out


def dialogue_caps(M, sl, start, n=9):
    """Dialogue captions: the speaker's name in their color, then the line (long lines split in chunks of ~n words)."""
    out = []
    for ln in sl:
        words_ = ln["text"].split()
        k = max(1, -(-len(words_) // n))
        per = -(-len(words_) // k)
        chunks = [" ".join(words_[j:j + per]) for j in range(0, len(words_), per)]
        tot = sum(len(c) + 3 for c in chunks)
        t, d = start + ln["start"], ln["end"] - ln["start"]
        name = M.NAMES.get(ln["who"], ln["who"])
        for j, c in enumerate(chunks):
            dd = d * (len(c) + 3) / tot
            end = t + dd + (0.25 if j == len(chunks) - 1 else -0.02)
            out.append(f"Dialogue: 3,{ts(t)},{ts(end)},Dlg,,0,0,0,,{{\\c&H{M.COLORS[ln['who']]}&}}{name}:"
                       f"{{\\c&HFFFFFF&}} {c}\n")
            t += dd
    return out


def build_ass(D, M, durs, offset):
    lines, t, prev = [ASS_HEAD], offset, None
    lp = os.path.join(D, "audio", "lines.json")
    DL = json.load(open(lp)) if os.path.exists(lp) else {}
    S = M.S
    num = {c: i for i, c in enumerate(sorted(k for k in M.CHAPTERS if k != 0), 1)}
    for i, (c, narr, ttl, _) in enumerate(S):
        d = durs[i]
        start, end = t, t + d
        show_from = start + 0.3
        if c != prev and c != 0:
            card_end = start + min(3.0, d - 0.3)
            pop = r"{\fad(250,300)\fscx80\fscy80\t(0,250,\fscx100\fscy100)}"
            lines.append(f"Dialogue: 2,{ts(start + 0.15)},{ts(card_end)},Chapter,,0,0,0,,{pop}"
                         f"{{\\fs46}}CHAPTER {num[c]}\\N{{\\fs92}}{M.CHAPTERS[c]}\n")
            show_from = card_end + 0.1
        if ttl and end - show_from > 1.0:
            pop = r"{\fad(250,200)\fscx80\fscy80\t(0,250,\fscx100\fscy100)}"
            lines.append(f"Dialogue: 1,{ts(show_from)},{ts(end - 0.2)},Title,,0,0,0,,{pop}{ttl}\n")
        last_of_ch = i == len(S) - 1 or S[i + 1][0] != c
        if isinstance(narr, str):
            lines += captions(narr, start, d - (GAP if last_of_ch else 0) - (1.5 if i == len(S) - 1 else 0))
        else:
            lines += dialogue_caps(M, DL[str(i + 1)], start)
        prev = c
        t = end
    path = os.path.join(D, "subs.ass")
    open(path, "w", encoding="utf-8").write("".join(lines))
    return path


def make_hook(D, M):
    img = os.path.join(D, "images", "scene_00.png")
    sh(["python3", os.path.join(D, "anim.py"), "hook"], cwd=D)
    intro = os.path.join(D, "audio", "intro.wav")
    dur = round(min(2.0, max(1.5, duration(intro) + 0.35)), 2) if os.path.exists(intro) else 1.8
    sh(["python3", os.path.join(D, "hook_sfx.py")], env=dict(os.environ, HOOK_DUR=str(dur)), cwd=D)
    ass = os.path.join(D, "hook.ass")
    open(ass, "w", encoding="utf-8").write(HOOK_ASS.format(d=dur, t2=min(1.0, dur * 0.35), a=M.HOOK_BIG[0], b=M.HOOK_BIG[1]))
    N = int(dur * FPS)
    z = f"if(lt(on,8),1.45-0.4*on/8,1.05+0.06*(on-8)/{N - 8})"
    shake = "34*sin(on*2.3)*exp(-on/9)"
    x = f"max(0,min(iw-iw/zoom,iw/2-iw/zoom/2+{shake}))"
    y = f"max(0,min(ih-ih/zoom,ih*0.5-ih/zoom/2+{shake}*0.7))"
    vf = (f"scale={W * UP}:{H * UP}:flags=lanczos,zoompan=z='{z}':x='{x}':y='{y}':d={N}:s={W}x{H}:fps={FPS},"
          f"ass={ass},fade=in:st=0:d=0.12,fade=out:st={dur - 0.18}:d=0.18:color=white,format=yuv420p")
    sh(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", str(FPS), "-i", img, "-vf", vf,
        "-t", f"{dur:.3f}", "-r", str(FPS), "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
        os.path.join(D, "scenes", "hook_v.mp4")])
    return dur


def whoosh(path, sr=48000, dur=0.9):
    rng = np.random.default_rng(3)
    n = int(sr * dur)
    t = np.arange(n) / sr
    noise = rng.standard_normal(n)
    env = np.sin(np.pi * t / dur) ** 2
    spec = np.fft.rfft(noise)
    f = np.fft.rfftfreq(n, 1 / sr)
    spec *= np.exp(-((f - 1800) / 1400) ** 2) + 0.2 * np.exp(-((f - 300) / 250) ** 2)
    x = np.fft.irfft(spec, n) * env
    x = x / np.abs(x).max() * 0.35
    st = np.stack([x * np.linspace(1, 0.3, n), x * np.linspace(0.3, 1, n)], 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((st * 32767).astype(np.int16).tobytes())


def main(D):
    sys.path.insert(0, D)
    import make_script as M
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--no-animate", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    durs, starts, have_audio = timeline(D, M)
    json.dump({"durations": durs, "chapter_starts": starts, "audio": have_audio},
              open(os.path.join(D, "timeline.json"), "w"), indent=1)
    N = len(M.S)
    sel = list(range(1, N + 1))
    if a.only:
        lo, hi = map(int, a.only.split("-"))
        sel = list(range(lo, hi + 1))
    os.makedirs(os.path.join(D, "scenes"), exist_ok=True)

    def animate(n):
        dst = os.path.join(D, "scenes", f"scene_{n:02d}.mp4")
        cmd = ["python3", os.path.join(D, "anim.py"), str(n), f"{durs[n - 1]:.3f}", dst]
        sh(cmd + (["--fade-in"] if n == 1 else []) + (["--fade-out"] if n == N else []), cwd=D)
        return n

    if not a.no_animate:
        with ThreadPoolExecutor(a.jobs) as ex:
            for n in ex.map(animate, sel):
                print("scene", n, f"{durs[n - 1]:.1f}s", flush=True)
    if a.only:
        return
    hook = make_hook(D, M)
    total = sum(durs) + hook
    ass = build_ass(D, M, durs, hook)
    lst = os.path.join(D, "scenes", "list.txt")
    open(lst, "w").write("file 'hook_v.mp4'\n" + "".join(f"file 'scene_{n:02d}.mp4'\n" for n in range(1, N + 1)))
    wh = os.path.join(D, "audio", "whoosh.wav")
    whoosh(wh)
    ins, fc, mix, k = [], [], [], 1
    intro = os.path.join(D, "audio", "intro.wav")
    ins += ["-i", os.path.join(D, "audio", "hook_sfx.wav")]
    fc.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.55[hs]")
    mix.append("[hs]")
    k += 1
    ins += ["-i", intro]
    fc.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.25,adelay=10|10[iv]")
    mix.append("[iv]")
    k += 1
    if have_audio:
        for c in sorted(starts):
            ms = int((starts[c] + hook) * 1000)
            ins += ["-i", os.path.join(D, "audio", f"ch{c}.wav")]
            fc.append(f"[{k}:a]asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[c{c}]")
            mix.append(f"[c{c}]")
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
    out = os.path.join(D, "final.mp4")
    sh(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst] + ins +
       ["-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[aout]",
        "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], cwd=D)
    chapters_txt(D, M, starts, hook)
    print(out, f"{total:.1f}s ({total / 60:.1f} min)")


def chapters_txt(D, M, starts, hook):
    """YouTube chapter timestamps (paste into the description)."""
    lines = []
    for c in sorted(starts):
        t = 0 if c == 0 else int(starts[c] + hook)
        small = {"in", "the", "of", "and", "a", "to", "with", "on", "at"}
        words = (M.CHAPTERS[c] if c else "INTRO").split()
        name = " ".join(w if any(ch.isdigit() for ch in w) or "." in w else
                        (w.lower() if i and w.lower() in small else w.capitalize()) for i, w in enumerate(words))
        lines.append(f"{t // 60}:{t % 60:02d} {name}")
    open(os.path.join(D, "chapters.txt"), "w").write("\n".join(lines) + "\n")
