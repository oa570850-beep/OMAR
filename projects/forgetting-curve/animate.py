"""تحريك صور المشاهد بـ ffmpeg (مجانًا) وإخراج scenes/scene_XX.mp4 عمودية 1080x1920.
لكل مشهد حركة كاميرا تناسب مضمونه، ومدته من السيناريو.
"""
import os
import subprocess

DIR = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(DIR, "images")
OUT = os.path.join(DIR, "scenes")
FPS = 30
W, H = 1080, 1920
UP = 3  # تكبير الدقة قبل zoompan لتفادي الارتجاف

# (المدة بالثواني، نوع الحركة، المعاملات)
# zoom: (من، إلى، بؤرة x، بؤرة y) نسبًا من الصورة | pan: (dx, dy) بالبكسل | shake: (السعة)
PLAN = {
    1: (5, "zoom", (1.0, 1.14, 0.32, 0.45)),    # اقتراب من الفتى وفقاعة أفكاره
    2: (6, "pan", (-90, 0)),                     # انزلاق أفقي في مكتب العالِم
    3: (7, "shake", (6,)),                        # اهتزاز مع خطوات المشي وسقوط الكتب
    4: (5, "zoom", (1.15, 1.0, 0.5, 0.3)),       # ابتعاد ليظهر المنحنى كاملًا
    5: (7, "zoom", (1.0, 1.12, 0.55, 0.3)),      # اقتراب من قفزات المراجعة
    6: (6, "zoom", (1.0, 1.15, 0.45, 0.5)),      # اقتراب من التقويم والقلم
    7: (6, "pan", (0, -100)),                     # صعود هادئ نحو التقويم
    8: (5, "shake", (4,)),                        # صفحات تتطاير
    9: (7, "zoom", (1.0, 1.12, 0.5, 0.3)),       # اقتراب من الأفكار المرتبة
    10: (5, "zoom", (1.12, 1.0, 0.5, 0.45)),     # ابتعاد ليظهر الميزان
    11: (4, "zoom", (1.0, 1.08, 0.5, 0.55)),     # اقتراب من التلويح
}


# إن وُجد تعليق صوتي، تُمدّ المشاهد لتطابق مدته (يكتبه voice.py)
_dj = os.path.join(DIR, "durations.json")
if os.path.exists(_dj):
    import json
    _data = json.load(open(_dj))
    for _n, _d in _data.get("durations", _data).items():
        _, _k, _p = PLAN[int(_n)]
        PLAN[int(_n)] = (float(_d), _k, _p)


def vf_for(n, dur, kind, p):
    N = int(round(dur * FPS))
    if kind == "zoom":
        z0, z1, fx, fy = p
        z = f"{z0}+({z1}-{z0})*on/{N - 1}"
        x = f"max(0,min(iw-iw/zoom,{fx}*iw-iw/zoom/2))"
        y = f"max(0,min(ih-ih/zoom,{fy}*ih-ih/zoom/2))"
        vf = (f"scale={W * UP}:{H * UP}:flags=lanczos,"
              f"zoompan=z='{z}':x='{x}':y='{y}':d={N}:s={W}x{H}:fps={FPS}")
    elif kind == "pan":
        dx, dy = p
        sw, sh = W + abs(dx) + 20, H + abs(dy) + 36
        x0 = abs(dx) if dx < 0 else 0
        y0 = abs(dy) if dy < 0 else 0
        vf = (f"scale={sw}:{sh}:flags=lanczos,"
              f"crop={W}:{H}:x='{x0}+({dx})*t/{dur}':y='{y0}+({dy})*t/{dur}'")
    else:  # shake
        (a,) = p
        sw, sh = W + 4 * a, int((W + 4 * a) * H / W)
        vf = (f"scale={sw}:{sh}:flags=lanczos,"
              f"crop={W}:{H}:x='{2 * a}+{a}*sin(t*5.5)':y='{(sh - H) // 2}+{a * 0.7}*cos(t*4.3)'")
    fades = []
    if n == 1:
        # بعد المقطع الافتتاحي (ومضة بيضاء) يبدأ المشهد الأول من الأبيض؛ وإلا من السواد
        hook = os.path.exists(os.path.join(DIR, "images", "scene_00.png"))
        fades.append("fade=in:st=0:d=0.3:color=white" if hook else "fade=in:st=0:d=0.6")
    if n == max(PLAN):
        fades.append(f"fade=out:st={dur - 0.8}:d=0.8")
    return ",".join([vf] + fades + ["format=yuv420p"])


def main():
    os.makedirs(OUT, exist_ok=True)
    for n, (dur, kind, p) in PLAN.items():
        src = os.path.join(IMG, f"scene_{n:02d}.png")
        dst = os.path.join(OUT, f"scene_{n:02d}.mp4")
        cmd = ["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-i", src,
               "-vf", vf_for(n, dur, kind, p), "-t", str(dur), "-r", str(FPS),
               "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", dst]
        subprocess.run(cmd, check=True)
        print(f"scene_{n:02d}: {kind} {dur}s")


if __name__ == "__main__":
    main()
