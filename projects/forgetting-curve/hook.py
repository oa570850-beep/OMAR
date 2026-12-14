"""المقطع الافتتاحي الجاذب (نحو ثانيتين ونصف) قبل التعليق الصوتي.
- صورة images/scene_00.png بدخول سريع (تكبير مفاجئ) واهتزاز يخفت، ثم ومضة بيضاء.
- نص كبير: «٦٦٪» ثم «مما تذاكره تنساه خلال يوم!» في الثلث العلوي.
- صوت حماسي من hook_sfx.py: ضربات أوركسترالية وطبول متسارعة تبلغ الذروة مع الومضة.
الإخراج: hook.mp4 (فيديو 1080x1920 مع صوت ستيريو 48 كيلوهرتز).
"""
import os
import subprocess

DIR = os.path.dirname(os.path.abspath(__file__))
DUR = 2.6
FPS = 30
W, H = 1080, 1920
UP = 2
RLM = "‏"

ASS = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Big,Noto Kufi Arabic,380,&H003A3AE6,&H003A3AE6,&H00FFFFFF,&H96000000,1,0,0,0,100,100,0,0,1,14,8,8,40,40,70,178
Style: Line,Noto Kufi Arabic,86,&H00FFFFFF,&H00FFFFFF,&H30140E0A,&H00000000,1,0,0,0,100,100,0,0,3,18,0,8,50,50,540,178

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 1,0:00:00.10,0:00:02.60,Big,,0,0,0,,{\\fscx190\\fscy190\\frz-8\\t(0,180,\\fscx100\\fscy100\\frz0)}%s
Dialogue: 1,0:00:00.55,0:00:02.60,Line,,0,0,0,,{\\fad(120,0)\\fscx120\\fscy120\\t(0,150,\\fscx100\\fscy100)}%s
""" % (RLM + "٦٦٪" + RLM, RLM + "مما تذاكره تنساه خلال يوم!" + RLM)


def main():
    img = os.path.join(DIR, "images", "scene_00.png")
    ass = os.path.join(DIR, "hook.ass")
    open(ass, "w", encoding="utf-8").write(ASS)
    N = int(DUR * FPS)
    # تكبير مفاجئ في أول 8 إطارات ثم اقتراب بطيء، واهتزاز يتلاشى
    z = f"if(lt(on,8),1.45-0.4*on/8,1.05+0.05*(on-8)/{N - 8})"
    shake = f"30*sin(on*2.3)*exp(-on/9)"
    x = f"max(0,min(iw-iw/zoom,iw/2-iw/zoom/2+{shake}))"
    y = f"max(0,min(ih-ih/zoom,ih*0.47-ih/zoom/2+{shake}*0.7))"
    vf = (f"scale={W * UP}:{H * UP}:flags=lanczos,"
          f"zoompan=z='{z}':x='{x}':y='{y}':d={N}:s={W}x{H}:fps={FPS},"
          f"ass={ass},fade=in:st=0:d=0.12,fade=out:st={DUR - 0.18}:d=0.18:color=white,format=yuv420p")
    # الصوت الحماسي من hook_sfx.py (يُولَّد إن لم يوجد)
    sfx = os.path.join(DIR, "audio", "hook_sfx.wav")
    if not os.path.exists(sfx):
        subprocess.run(["python3", os.path.join(DIR, "hook_sfx.py")], check=True)
    fa = f"[1:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={DUR},atrim=0:{DUR}[a]"
    out = os.path.join(DIR, "hook.mp4")
    cmd = ["ffmpeg", "-loglevel", "error", "-y",
           "-loop", "1", "-framerate", str(FPS), "-i", img,
           "-i", sfx,
           "-filter_complex", f"[0:v]{vf}[v];{fa}", "-map", "[v]", "-map", "[a]",
           "-t", str(DUR), "-r", str(FPS), "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out]
    subprocess.run(cmd, check=True)
    print(out)


if __name__ == "__main__":
    main()
