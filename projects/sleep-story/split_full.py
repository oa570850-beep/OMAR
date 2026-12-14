"""تقسيم تعليق صوتي كامل في ملف واحد (audio/narration_full.wav) إلى ملفات الفصول ch0…ch7.
يحدّد نهايات الجمل الست والستين بالبرمجة الديناميكية على الوقفات (كما في build.split_chapter)،
ثم يقطع عند منتصف الوقفة التي تفصل كل فصل عن الذي يليه.
"""
import os
import subprocess

import build

DIR = build.DIR
SRC = os.path.join(DIR, "audio", "narration_full.wav")


def main():
    ch, narr, _, _ = build.parse()
    words = [len(s.split()) for s in narr]
    durs, total = build.split_chapter(SRC, words)
    bounds, t = [0.0], 0.0
    for i, d in enumerate(durs[:-1]):
        t += d
        if ch[i] != ch[i + 1]:
            bounds.append(t)
    bounds.append(total)
    chapters = sorted(set(ch))
    for c, (a, b) in zip(chapters, zip(bounds, bounds[1:])):
        out = os.path.join(DIR, "audio", f"ch{c}.wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", SRC, "-ss", f"{a:.3f}", "-to", f"{b:.3f}", out], check=True)
        print(f"ch{c}: {a:7.2f} → {b:7.2f}  ({b - a:5.1f}s)")


if __name__ == "__main__":
    main()
