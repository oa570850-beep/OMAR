"""مقاطع قصيرة عمودية 1080×1920 (شورتس / تيك توك / ريلز) من فيديوهات يوتيوب الطويلة.
كل مقطع فصلٌ كامل تقريبًا (دقيقة أو أكثر قليلًا)، يُقصّ عند حدود الفصول من timeline.json:
- الفيديو الأفقي مكبَّرًا في المنتصف (1440×810 مقصوصًا إلى 1080×810) فوق خلفية منه مموّهة،
- عنوان جاذب في الأعلى، ودعوة «القصة كاملة على يوتيوب» في الأسفل.
الاستعمال: python3 make_shorts.py [اسم المقطع ...]
"""
import json
import os
import subprocess
import sys

D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, "..", "projects")
OUT = os.path.join(D, "shorts")
RLM = "‏"
HOOK = 5.64  # مدة الخطّاف في فيديو غيج


def starts(project, offset=0.0):
    t = json.load(open(os.path.join(P, project, "timeline.json")))
    s = {int(k): v + (offset if int(k) else 0) for k, v in t["chapter_starts"].items()}
    s[max(s) + 1] = sum(t["durations"]) + offset
    return s


SL, GG = starts("sleep-story"), starts("phineas-gage", HOOK)

SHORTS = {
    "sleep_1_day4": dict(src="sleep-story", segs=[(SL[2], SL[3] - 0.3)],
                         top=("ماذا يحدث لدماغك", "بعد ٤ أيام بلا نوم؟")),
    "sleep_2_day11": dict(src="sleep-story", segs=[(SL[3], SL[4] - 0.3)],
                          top=("اليوم الحادي عشر", "بلا نوم… ماذا حدث؟")),
    "gage_1_accident": dict(src="phineas-gage", segs=[(0, HOOK), (GG[1], GG[2] - 0.3)],
                            top=("فولاذٌ اخترق رأسه", "فعاش!")),
    "gage_2_brakes": dict(src="phineas-gage", segs=[(GG[5], GG[6] - 0.3)],
                          top=("لماذا تغضب", "ثم تندم بعد دقيقة؟")),
}

ASS = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Top1,Noto Kufi Arabic,84,&H0045C8F5,&H0045C8F5,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,7,0,8,40,40,250,1
Style: Top2,Noto Kufi Arabic,76,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,7,0,8,40,40,375,1
Style: Cta,Noto Kufi Arabic,56,&H00FFFFFF,&H00FFFFFF,&H002828C8,&H002828C8,1,0,0,0,100,100,0,0,3,20,0,8,40,40,1430,1
Style: Name,Noto Kufi Arabic,44,&H0045C8F5,&H0045C8F5,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,4,0,8,40,40,1560,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,9:00:00.00,Top1,,0,0,0,,{a}
Dialogue: 0,0:00:00.00,9:00:00.00,Top2,,0,0,0,,{b}
Dialogue: 0,0:00:01.00,9:00:00.00,Cta,,0,0,0,,{c}
Dialogue: 0,0:00:01.00,9:00:00.00,Name,,0,0,0,,{n}
"""


def rtl(s):
    return RLM + s + RLM


def make(name, cfg):
    os.makedirs(OUT, exist_ok=True)
    src = os.path.join(P, cfg["src"], "final.mp4")
    ass = os.path.join(OUT, name + ".ass")
    open(ass, "w", encoding="utf-8").write(ASS.format(a=rtl(cfg["top"][0]), b=rtl(cfg["top"][1]),
                                                      c=rtl("القصة كاملة على يوتيوب"), n=rtl("حكايات العقل")))
    fc, cat = [], ""
    for i, (a, b) in enumerate(cfg["segs"]):
        fc.append(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{i}];"
                  f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{i}]")
        cat += f"[v{i}][a{i}]"
    n = len(cfg["segs"])
    dur = sum(b - a for a, b in cfg["segs"])
    fc.append(f"{cat}concat=n={n}:v=1:a=1[cv][ca]")
    fc.append("[cv]split[x][y]")
    fc.append("[x]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=28:2,eq=brightness=-0.22[bg]")
    fc.append("[y]scale=1440:810,crop=1080:810[fg]")
    fc.append(f"[bg][fg]overlay=0:555,ass={ass},fade=t=in:st=0:d=0.3,fade=t=out:st={dur - 0.6:.2f}:d=0.6,format=yuv420p[v]")
    fc.append(f"[ca]afade=t=in:st=0:d=0.2,afade=t=out:st={dur - 0.6:.2f}:d=0.6[aout]")
    out = os.path.join(OUT, name + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-filter_complex", ";".join(fc),
                    "-map", "[v]", "-map", "[aout]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                    "-r", "30", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], check=True)
    os.remove(ass)
    print(f"{name}: {dur:.1f}s")


if __name__ == "__main__":
    for k in (sys.argv[1:] or SHORTS):
        make(k, SHORTS[k])
