"""مونتاج فيديو سجن ستانفورد: يعيد استعمال ../en-long-common/build_long.py بترجمة عربية، ثم يمزج المؤثرات.
python3 build.py [--only 3-7] [--no-animate]"""
import json
import os
import re
import subprocess
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(DIR, "..", "en-long-common"))
sys.path.insert(0, DIR)
import build_long as B  # noqa: E402
import make_script as M  # noqa: E402
import sfx  # noqa: E402

RLM = "\u200f"
B.HOOK_ASS = B.HOOK_ASS.replace("Noto Sans", "Noto Kufi Arabic").replace(",1\n", ",178\n")

COLORS = {"N": "&H00FFFFFF", "Z": "&H00FFD27A", "G": "&H007878FF", "P": "&H0078F0FF", "J": "&H0078FF9C"}
NAMES = {"Z": "زيمباردو", "G": "السجّان", "P": "السجين", "J": "التسجيل"}
STYLE = ("Style: {n},Noto Kufi Arabic,{s},&H00FFFFFF,&H00FFFFFF,{o},{b},1,0,0,0,100,100,0,0,{bs},{ow},{sh},{al},80,80,{mv},178\n")
HEAD = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1920\nPlayResY: 1080\nWrapStyle: 0\nScaledBorderAndShadow: yes\n\n"
        "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, "
        "Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, "
        "MarginR, MarginV, Encoding\n"
        + STYLE.format(n="Cap", s=74, o="&H00101010", b="&HA0000000", bs=1, ow=6, sh=3, al=2, mv=38)
        + STYLE.format(n="Chapter", s=76, o="&H00281CE1", b="&H64000000", bs=3, ow=24, sh=0, al=5, mv=0)
        + "\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")


def chunks(text, n=8):
    w = re.sub(r"[\u064B-\u0652]", "", text).split()
    out, cur = [], []
    for x in w:
        cur.append(x)
        if len(cur) >= n or (len(cur) >= 4 and x[-1] in ".؟!…،:"):
            out.append(" ".join(cur))
            cur = []
    if cur:
        if out and len(cur) < 3:
            out[-1] += " " + " ".join(cur)
        else:
            out.append(" ".join(cur))
    return out


def build_ass(D, _M, durs, offset):
    lines, t, prev = [HEAD], offset, None
    DL = json.load(open(os.path.join(D, "audio", "lines.json")))
    for i, (c, narr, ttl, key) in enumerate(M.S):
        if c != prev and c != 0:
            pop = r"{\fad(200,250)\fscx80\fscy80\t(0,250,\fscx100\fscy100)}"
            lines.append(f"Dialogue: 4,{B.ts(t)},{B.ts(t + 2.4)},Chapter,,0,0,0,,{pop}{RLM}{M.CHAPTERS[c]}{RLM}\n")
        for ln in DL[str(i + 1)]:
            cs = chunks(ln["text"])
            tot = sum(len(x) + 3 for x in cs)
            u, d = t + ln["start"], ln["end"] - ln["start"]
            for j, x in enumerate(cs):
                dd = d * (len(x) + 3) / tot
                name = NAMES.get(ln["who"], "")
                x = (name + ": " if name else "") + x
                end = u + dd + (0.2 if j == len(cs) - 1 else -0.02)
                lines.append(f"Dialogue: 3,{B.ts(u)},{B.ts(end)},Cap,,0,0,0,,{{\\c{COLORS[ln['who']]}&}}{RLM}{x}{RLM}\n")
                u += dd
        prev = c
        t += durs[i]
    path = os.path.join(D, "subs.ass")
    open(path, "w", encoding="utf-8").write("".join(lines))
    return path


def chapters_txt(D, _M, starts, hook):
    out = []
    for c in sorted(starts):
        t = 0 if c == 0 else int(starts[c] + hook)
        out.append(f"{t // 60}:{t % 60:02d} {M.CHAPTERS[c]}")
    open(os.path.join(D, "chapters.txt"), "w").write("\n".join(out) + "\n")


B.build_ass, B.chapters_txt = build_ass, chapters_txt
B.main(DIR)
if "--only" not in sys.argv:
    sfx.render(DIR)
    hook = B.duration(os.path.join(DIR, "scenes", "hook_v.mp4"))
    final, tmp = os.path.join(DIR, "final.mp4"), os.path.join(DIR, "scenes", "mix.mp4")
    ms = int(hook * 1000)
    fc = (f"[1:a]adelay={ms}|{ms},volume=0.75[s];[0:a]asplit=2[v][k];"
          "[s][k]sidechaincompress=threshold=0.03:ratio=4:attack=15:release=300[d];"
          "[v][d]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", final, "-i", os.path.join(DIR, "audio", "sfx.wav"),
                    "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, final)
