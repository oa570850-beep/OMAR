"""إعلان عمودي 1080×1920 من مقدمة فيديو النوم (تيك توك / ريلز / شورتس)."""
import os, subprocess
D = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(D, "..", "projects", "sleep-story", "final.mp4")
OUT = os.path.join(D, "teaser_vertical.mp4")
END = 58.0
RLM = "‏"
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Top,Noto Kufi Arabic,92,&H0045C8F5,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,7,0,8,40,40,330,1
Style: Sub,Noto Kufi Arabic,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,6,0,8,40,40,470,1
Style: Cta,Noto Kufi Arabic,62,&H00FFFFFF,&H00FFFFFF,&H002828C8,&H002828C8,1,0,0,0,100,100,0,0,3,22,0,2,40,40,330,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:00:{END:05.2f},Top,,0,0,0,,{RLM}طالب لم ينم ١١ يومًا{RLM}
Dialogue: 0,0:00:00.00,0:00:{END:05.2f},Sub,,0,0,0,,{RLM}ماذا حدث لدماغه؟{RLM}
Dialogue: 0,0:00:01.50,0:00:{END:05.2f},Cta,,0,0,0,,{RLM}القصة كاملة على يوتيوب{RLM}
"""
open(os.path.join(D, "teaser.ass"), "w", encoding="utf-8").write(ass)
fc = ("[0:v]split[a][b];"
      "[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2,eq=brightness=-0.18[bg];"
      "[b]scale=1080:-2[fg];"
      "[bg][fg]overlay=0:(H-h)/2,ass=teaser.ass,fade=t=out:st=%.2f:d=0.6[v];"
      "[0:a]afade=t=out:st=%.2f:d=0.6[aud]" % (END - 0.6, END - 0.6))
subprocess.run(["ffmpeg", "-y", "-v", "error", "-t", str(END), "-i", SRC,
                "-filter_complex", fc, "-map", "[v]", "-map", "[aud]",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT],
               check=True, cwd=D)
print(OUT)
