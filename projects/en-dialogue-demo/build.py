"""Builds final.mp4: animation + multi-voice dialogue + light cabin ambience + speaker-colored subtitles."""
import json
import os
import subprocess
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import dialogue as D  # noqa: E402

TL = json.load(open(os.path.join(DIR, "timeline.json")))


def ts(x):
    return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"


ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1920", "PlayResY: 1080", "", "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, "
       "StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
       "Style: Cap,Noto Sans,52,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,4,1,2,160,160,48,1",
       "Style: Nar,Noto Serif,50,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,1,0,0,100,100,0,0,1,4,1,2,160,160,48,1",
       "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
for ln in TL["lines"]:
    w = ln["who"]
    if w == "NARRATOR":
        ass.append(f"Dialogue: 0,{ts(ln['start'])},{ts(ln['end'] + 0.25)},Nar,,0,0,0,,{ln['text']}")
    else:
        c = D.COLORS[w]
        ass.append(f"Dialogue: 0,{ts(ln['start'])},{ts(ln['end'] + 0.25)},Cap,,0,0,0,,"
                   f"{{\\c&H{c}&}}{D.NAMES[w]}:{{\\c&HFFFFFF&}} {ln['text']}")
open(os.path.join(DIR, "subs.ass"), "w").write("\n".join(ass) + "\n")

sh = TL["shots"]
cab_end = sh[3]["end"]
if "--no-animate" not in sys.argv:
    subprocess.run([sys.executable, os.path.join(DIR, "anim.py"), "video", os.path.join(DIR, "video.mp4")], check=True)
T = TL["total"]
# ambience: low engine hum in the plane, wind + rain outside; the voices sit on top
af = (f"[1:a]volume=1.0[v];"
      f"anoisesrc=d={T}:c=brown:a=0.5,lowpass=f=260,volume='if(lt(t,{cab_end}),0.16,0)':eval=frame[hum];"
      f"anoisesrc=d={T}:c=pink:a=0.5,highpass=f=300,lowpass=f=3000,volume='if(gte(t,{cab_end}),0.10,0)':eval=frame[wind];"
      f"[v][hum][wind]amix=inputs=3:normalize=0,loudnorm=I=-16:TP=-1.5,afade=t=out:st={T - 0.8}:d=0.8[a]")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(DIR, "video.mp4"), "-i",
                os.path.join(DIR, "audio", "voice.wav"), "-filter_complex", af, "-map", "0:v", "-map", "[a]",
                "-vf", f"ass={os.path.join(DIR, 'subs.ass')}", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
                "-c:a", "aac", "-b:a", "192k", "-t", str(T), os.path.join(DIR, "final.mp4")], check=True)
print("done", os.path.join(DIR, "final.mp4"))
