"""مونتاج فيديو «التسويف»: دمج المشاهد مع ترجمة التعليق والنص على الشاشة.
يقرأ النصوص من script.md والمدد من animate.PLAN، ويكتب subs.ass ثم final.mp4 (عمودي 1080x1920).
مسار الصوت الحالي صامت، ويُستبدل لاحقًا بالتعليق الصوتي.
"""
import os
import re
import subprocess

from animate import PLAN

DIR = os.path.dirname(os.path.abspath(__file__))
SHOW_SUBTITLES = False  # ترجمة التعليق معطّلة بطلب المستخدم؛ يبقى النص على الشاشة في الأعلى


def parse_script():
    text = open(os.path.join(DIR, "script.md"), encoding="utf-8").read()
    narr = re.findall(r"\*\*التعليق الصوتي:\*\* (.*)", text)
    onscreen = re.findall(r"\*\*النص على الشاشة:\*\* (.*)", text)
    assert len(narr) == len(onscreen) == len(PLAN), (len(narr), len(onscreen))
    return [n.strip() for n in narr], [o.strip() for o in onscreen]


def ts(t):
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Noto Sans Arabic,70,&H00FFFFFF,&H00FFFFFF,&H48140E0A,&H00000000,1,0,0,0,100,100,0,0,3,16,0,5,70,70,0,178
Style: Title,Noto Kufi Arabic,66,&H0078D7FF,&H0078D7FF,&H00201814,&H64140E0A,1,0,0,0,100,100,0,0,3,18,0,8,70,70,120,178

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def split_two(line):
    """قسمة الجملة الطويلة إلى سطرين متقاربين عند أقرب فاصلة أو مسافة من المنتصف."""
    if len(line) < 46:
        return line
    mid = len(line) // 2
    cands = [i for i, ch in enumerate(line) if ch in "،:" and 0.3 * len(line) < i < 0.75 * len(line)]
    if cands:
        i = min(cands, key=lambda k: abs(k - mid)) + 1
    else:
        spaces = [i for i, ch in enumerate(line) if ch == " "]
        i = min(spaces, key=lambda k: abs(k - mid))
    return line[:i].strip() + r"\N" + line[i:].strip()


RLM = "\u200f"


def rtl(text):
    """تثبيت اتجاه الفقرة من اليمين إلى اليسار حتى لا تنتقل علامات الترقيم إلى بداية السطر."""
    return RLM + text.replace(r"\N", RLM + r"\N" + RLM) + RLM


def build_ass(narr, onscreen, offset=0.0):
    lines = [HEADER]
    t = offset
    for n, (dur, _, _) in PLAN.items():
        start, end = t, t + dur
        sub = rtl(split_two(narr[n - 1]))
        if SHOW_SUBTITLES:
            lines.append(f"Dialogue: 0,{ts(start + 0.15)},{ts(end - 0.1)},Sub,,0,0,0,,{{\\fad(150,120)}}{sub}\n")
        title = rtl(onscreen[n - 1].replace(" | ", r"\N"))
        pop = r"{\fad(250,200)\fscx80\fscy80\t(0,250,\fscx100\fscy100)}"
        lines.append(f"Dialogue: 1,{ts(start + 0.3)},{ts(end - 0.15)},Title,,0,0,0,,{pop}{title}\n")
        t = end
    path = os.path.join(DIR, "subs.ass")
    open(path, "w", encoding="utf-8").write("".join(lines))
    return path, t


def main():
    narr, onscreen = parse_script()
    # المقطع الافتتاحي (hook.py) إن وُجد: يسبق المشاهد، وتتأخر العناوين والتعليق بمدته
    hook = os.path.join(DIR, "hook.mp4")
    hook_v = os.path.join(DIR, "scenes", "hook_v.mp4")
    hook_dur = 0.0
    if os.path.exists(hook):
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", hook, "-an", "-c", "copy", hook_v], check=True)
        hook_dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", hook_v],
                                        capture_output=True, text=True, check=True).stdout)
    ass, total = build_ass(narr, onscreen, offset=hook_dur)
    lst = os.path.join(DIR, "scenes", "list.txt")
    with open(lst, "w") as f:
        if hook_dur:
            f.write("file 'hook_v.mp4'\n")
        for n in PLAN:
            f.write(f"file 'scene_{n:02d}.mp4'\n")
    out = os.path.join(DIR, "final.mp4")
    voices = [os.path.join(DIR, "audio", f"voice_{n:02d}.mp3") for n in PLAN]
    narration = os.path.join(DIR, "audio", "narration.wav")
    if os.path.exists(narration):
        # تعليق صوتي متصل في ملف واحد؛ مدد المشاهد مضبوطة عليه في durations.json
        import json
        lead = int((json.load(open(os.path.join(DIR, "durations.json"))).get("lead", 0) + hook_dur) * 1000)
        fc = (f"[1:a]asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,"
              f"adelay={lead}|{lead}[nar]")
        audio_args = ["-i", narration]
        music = os.path.join(DIR, "audio", "music.wav")
        idx = 2
        mix_in = ["[nar]"]
        if os.path.exists(music):
            # موسيقى هادئة تبدأ بعد المقطع الافتتاحي، وتنخفض تلقائيًا تحت الكلام
            md = int(hook_dur * 1000)
            audio_args += ["-i", music]
            fc = fc.replace("[nar]", "[nar0]") + ";[nar0]asplit=2[nar][key0];[key0]apad[key]"
            fc += (f";[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.22,adelay={md}|{md}[mus0]"
                   ";[mus0][key]sidechaincompress=threshold=0.03:ratio=6:attack=30:release=600[mus]")
            mix_in.append("[mus]")
            idx += 1
        if hook_dur:
            audio_args += ["-i", hook]
            intro = os.path.join(DIR, "audio", "intro.wav")
            if os.path.exists(intro):
                # سؤال المقدمة يُقال فوق المؤثرات الحماسية، فتُخفَّض المؤثرات تحته
                audio_args += ["-i", intro]
                fc += (f";[{idx + 1}:a]asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
                       f"loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,volume=1.15,adelay=450|450[intro0]"
                       ";[intro0]asplit=2[intro][ikey0];[ikey0]apad[ikey]"
                       f";[{idx}:a]asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume=0.9[sfx0]"
                       ";[sfx0][ikey]sidechaincompress=threshold=0.02:ratio=8:attack=10:release=250[sfx]")
                mix_in += ["[sfx]", "[intro]"]
            else:
                fc += f";[{idx}:a]asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume=1.0[sfx]"
                mix_in.append("[sfx]")
        fc += ";" + "".join(mix_in) + f"amix=inputs={len(mix_in)}:duration=longest:normalize=0[mix]"
        fc += f";[mix]aresample=48000:async=1:first_pts=0,apad=whole_dur={total},atrim=0:{total},asetpts=N/SR/TB[aout]"
        audio_args += ["-filter_complex", fc]
        amap = "[aout]"
    elif all(os.path.exists(v) for v in voices):
        # التعليق الصوتي: كل جملة تبدأ مع مشهدها بعد 0.2 ث، وتُكمَّل بالصمت حتى نهايته
        ins, parts = [], []
        for i, (v, n) in enumerate(zip(voices, PLAN)):
            ins += ["-i", v]
            parts.append(f"[{i + 1}:a]aresample=48000,aformat=channel_layouts=stereo,adelay=200|200,"
                         f"apad=whole_dur={PLAN[n][0]},atrim=0:{PLAN[n][0]}[a{i}]")
        fc = ";".join(parts) + ";" + "".join(f"[a{i}]" for i in range(len(voices))) + \
            f"concat=n={len(voices)}:v=0:a=1,loudnorm=I=-16:TP=-1.5:LRA=11[aout]"
        audio_args = ins + ["-filter_complex", fc]
        amap = "[aout]"
    elif hook_dur:
        # بلا تعليق صوتي بعد: صوت المقدمة الحماسي ثم صمت حتى النهاية
        audio_args = ["-i", hook, "-filter_complex",
                      f"[1:a]asetpts=PTS-STARTPTS,aresample=48000:async=1:first_pts=0,aformat=channel_layouts=stereo,"
                      f"apad=whole_dur={total},atrim=0:{total},asetpts=N/SR/TB[aout]"]
        amap = "[aout]"
    else:
        audio_args = ["-f", "lavfi", "-t", str(total), "-i", "anullsrc=r=48000:cl=stereo"]
        amap = "1:a"
    cmd = ["ffmpeg", "-loglevel", "error", "-y",
           "-f", "concat", "-safe", "0", "-i", lst] + audio_args + [
           "-vf", f"ass={ass}", "-map", "0:v", "-map", amap,
           "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True, cwd=DIR)
    print(out, total)


if __name__ == "__main__":
    main()
