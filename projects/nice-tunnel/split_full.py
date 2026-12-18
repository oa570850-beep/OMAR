"""تقسيم التعليق الصوتي الكامل (audio/narration_full.wav) إلى:
- audio/intro.wav: جملة المقدمة الحماسية (حتى أول وقفة واضحة بعد ثانية واحدة)،
- audio/ch0.wav … ch7.wav: فصول القصة، عند منتصف الوقفة التي تفصل كل فصل عن الذي يليه.
الاستعمال: python3 split_full.py [نهاية المقدمة] [بداية القصة]  (بالثواني، يدويًا)
"""
import os
import re
import subprocess
import sys

import build

DIR = build.DIR
SRC = os.path.join(DIR, "audio", "narration_full.wav")
STORY = os.path.join(DIR, "audio", "story_full.wav")


def cut(a, b, out, src=SRC):
    args = ["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-ss", f"{a:.3f}"]
    if b is not None:
        args += ["-to", f"{b:.3f}"]
    subprocess.run(args + [out], check=True)


def intro_end():
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", SRC, "-af", "silencedetect=n=-35dB:d=0.45", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", log)]
    en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", log)]
    for a, b in zip(st, en):
        if a > 1.0:
            return a, b
    raise SystemExit("لم أجد وقفة بعد جملة المقدمة")


def main():
    if len(sys.argv) > 2:
        a, b = float(sys.argv[1]), float(sys.argv[2])
    elif len(sys.argv) > 1:
        a = b = float(sys.argv[1])
    else:
        a, b = intro_end()
    cut(0, a + 0.12, os.path.join(DIR, "audio", "intro.wav"))
    cut(max(a, b - 0.15), None, STORY)
    print(f"intro: 0 → {a:.2f}s ، القصة تبدأ عند {b:.2f}s")
    ch, narr, _, _ = build.parse()
    words = [len(s.split()) for s in narr]
    durs, total = build.split_chapter(STORY, words)
    bounds, t = [0.0], 0.0
    for i, d in enumerate(durs[:-1]):
        t += d
        if ch[i] != ch[i + 1]:
            bounds.append(t)
    bounds.append(total)
    for c, (x, y) in zip(sorted(set(ch)), zip(bounds, bounds[1:])):
        cut(x, y, os.path.join(DIR, "audio", f"ch{c}.wav"), src=STORY)
        print(f"ch{c}: {x:7.2f} → {y:7.2f}  ({y - x:5.1f}s)")


if __name__ == "__main__":
    main()
