"""تحريك الشخصيات إطارًا بإطار لمشاهد الريلز.

يعيد رسم المشهد لكل إطار، ويغلّف دالة character فيحرّك الشخصيات:
- الشخصية الأولى في المشهد (الرئيسية) تتكلّم: فمها ينفتح وينغلق مع الإيقاع.
  وإن مُرِّر ملف حوار (ANIM_TALK) تتكلّم الشخصية صاحبة الجملة فقط، وفمها يتبع شدة صوتها.
- كل الشخصيات تتنفّس (اهتزاز خفيف)، وترمش كل بضع ثوانٍ، وتتمايل أذرعها قليلًا.
- الذراع المرفوعة تلوّح.
- اختياريًّا (walk): تدخل الشخصية الرئيسية ماشيةً من يسار الشاشة ثم تقف.

الاستعمال (من build.py): python3 anim.py <مجلد المشروع> <رقم المشهد> <المدة> <مجلد الإطارات> [walk]
يكتب الإطارات f0000.png… في مجلد الإطارات، أو ملف static إن لم يكن في المشهد شخصيات.
"""
import math
import os
import sys

FPS_A = 12
WALK_T = 1.4


class Ctl:
    t = 0.0
    i = 0
    idx = 0
    walk = False
    talk = None  # {"segs": [[t0, t1, رقم الشخصية]], "env": [شدة الصوت لكل إطار]} من حوار المشروع


def wrap(orig, closed_eye):
    def character(cv, x, gy, h=700, face=1, arms=((70, 95), (110, 85)), legs=None, sit=False, **kw):
        k = Ctl.idx
        Ctl.idx += 1
        t = Ctl.t
        main = k == 0
        ph = k * 1.7
        gy2 = gy + math.sin(2 * math.pi * t / 2.4 + ph) * h * 0.005
        x2 = x
        arms = [list(a) for a in arms]
        legs2 = legs
        walking = main and Ctl.walk and not sit and t < WALK_T
        if walking:
            p = t / WALK_T
            e = 1 - (1 - p) ** 2
            x2 = x - (1 - e) * (x + 0.4 * h)
            sw = math.sin(t * 2 * math.pi * 2.0) * 24 * (1 - p * 0.6)
            legs2 = ((90 - sw, 90 - sw * 0.5), (90 + sw, 90 + sw * 0.5))
            arms = [[95 + sw, 95 + sw * 0.6], [85 - sw, 85 - sw * 0.6]]
            face = 1
        else:
            for j, a in enumerate(arms):
                if a[0] < -60:  # ذراع مرفوعة: تلويح
                    a[1] += 24 * math.sin(2 * math.pi * 1.8 * t + j)
                else:
                    a[0] += 3 * math.sin(2 * math.pi * t / 2.0 + ph + j)
                    a[1] += 5 * math.sin(2 * math.pi * t / 2.0 + ph + j + 0.6)
        if Ctl.talk is not None:  # الحوار: تتكلّم الشخصية صاحبة الجملة فقط، وفمها يتبع شدة صوتها
            if not walking and any(a <= t < b and c == k for a, b, c in Ctl.talk["segs"]):
                env = Ctl.talk["env"]
                if Ctl.i < len(env) and env[Ctl.i] > 0.28:
                    m = kw.get("mouth", "smile")
                    kw["mouth"] = "flat" if m == "o" else "o"
        elif main and not walking:  # الكلام: الفم ينفتح وينغلق
            m = kw.get("mouth", "smile")
            beat = math.sin(2 * math.pi * 4.2 * t) + 0.6 * math.sin(2 * math.pi * 2.3 * t + 1.1)
            if beat > 0.35:
                kw["mouth"] = "flat" if m == "o" else "o"
        out = orig(cv, x2, gy2, h, face, arms, legs2, sit, **kw)
        blink = ((t + k * 0.9) % 3.1) < 0.12
        if blink and face == 0 and not kw.get("wink"):
            _, head, r = out
            closed_eye(cv, head, r, -1)
            closed_eye(cv, head, r, 1)
        return out
    return character


def render(proj, n, dur, outdir, walk=False):
    sys.path.insert(0, proj)
    os.chdir(proj)
    import lib
    import scenes
    fn = ([getattr(scenes, "s00", None)] + scenes.ALL)[n]
    w = wrap(lib._C.character, lib.closed_eye)
    for mod in (scenes, lib, lib._C):
        mod.character = w
    os.makedirs(outdir, exist_ok=True)
    lib._C.setup(outdir)
    name = os.path.join(outdir, f"scene_{n:02d}.png")
    Ctl.walk = walk
    tp = os.environ.get("ANIM_TALK")
    if tp and os.path.exists(tp):
        import json
        Ctl.talk = json.load(open(tp))
    nfr = max(1, int(round(dur * FPS_A)))
    for i in range(nfr):
        Ctl.t, Ctl.i, Ctl.idx = i / FPS_A, i, 0
        fn()
        if i == 0 and Ctl.idx == 0:  # لا شخصيات: مشهد ثابت
            os.remove(name)
            open(os.path.join(outdir, "static"), "w").close()
            return
        os.replace(name, os.path.join(outdir, f"f{i:04d}.png"))


if __name__ == "__main__":
    render(os.path.abspath(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), os.path.abspath(sys.argv[4]),
           walk=len(sys.argv) > 5 and sys.argv[5] == "walk")
