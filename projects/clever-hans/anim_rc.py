"""تحريك مشاهد «كهف اللصوص» إطارًا بإطار: مشي بمفاصل، التفات للمتكلّم، إيماءات، فم يتبع الصوت،
رمش وتنفّس، ونار ورايات وحافلة وطعام متحرّكة، وكاميرا تقترب من المتكلّم.
الاستعمال: python3 anim_rc.py <رقم المشهد>...  (بلا أرقام: الكل)
"""
import json
import math
import os
import subprocess
import sys
import wave
from multiprocessing import Pool

import numpy as np
from PIL import Image

import lib
import scenes_a as S

DIR = os.path.dirname(os.path.abspath(__file__))
FPS = 15
WALK = {3, 11, 13, 17, 18, 23, 40, 45, 53, 58}
WALK_T = 1.6
BASE_CHAR, BASE = lib.character, {k: getattr(lib, k) for k in ("fire", "flag", "bus", "truck", "food")}


class St:
    n = t = 0
    dur = 1.0
    idx = 0
    xs = {}      # رقم الشخصية ← x من الإطار السابق
    segs = []    # (t0, t1, char, text)
    env = None
    cam = None   # (zoom, cx, cy)
    out = None


def smooth(v):
    v = max(0.0, min(1.0, v))
    return v * v * (3 - 2 * v)


def speaking():
    for a, b, c, txt in St.segs:
        if c is not None and a - 0.15 <= St.t <= b + 0.15:
            return c, smooth((St.t - a + 0.15) / 0.3) * smooth((b + 0.15 - St.t) / 0.3), txt
    return None, 0.0, ""


def closed_eyes(cv, head, r, face):
    hx, hy = head
    exs = [hx - 0.34 * r, hx + 0.34 * r] if face == 0 else [hx + face * 0.2 * r - 0.3 * r, hx + face * 0.2 * r + 0.34 * r]
    for ex in exs:
        cv.ell(ex, hy, 0.13 * r, 0.18 * r, fill=lib.SKIN, out=None)
        cv.line([(ex - 0.12 * r, hy + 0.02 * r), (ex, hy + 0.06 * r), (ex + 0.12 * r, hy + 0.02 * r)], w=max(3, r * 0.05))


def mirror(a):
    return [180 - a[0], 180 - a[1]]


def character(cv, x, gy, h=700, face=1, arms=((70, 95), (110, 85)), legs=None, sit=False, **kw):
    k = St.idx
    St.idx += 1
    t, ph = St.t, k * 1.9 + St.n
    arms = [list(a) for a in arms]
    spk, g, txt = speaking()
    me = spk == k
    raised = all(math.sin(math.radians(a[0])) < -0.1 for a in arms)
    relaxed = all(math.sin(math.radians(a[0])) > 0.5 and math.sin(math.radians(a[1])) > 0.3 for a in arms)
    # الالتفات: المستمع نحو المتكلّم، والمتكلّم نحو أقرب رفيق
    if spk is not None and face != 0 and len(St.xs) > 1 and g > 0.4:
        if me:
            others = [v for j, v in St.xs.items() if j != k]
            target = min(others, key=lambda v: abs(v - x))
        else:
            target = St.xs.get(spk, x)
        nf = 1 if target > x + 30 else -1 if target < x - 30 else face
        if nf != face:
            face = nf
            arms = [mirror(arms[1]), mirror(arms[0])]
    if spk is not None and not me and spk in St.xs:
        kw["look"] = (max(-1, min(1, (St.xs[spk] - x) / 300)), 0)

    dy = math.sin(2 * math.pi * t / 2.6 + ph) * h * 0.006
    dx = math.sin(2 * math.pi * t / 4.3 + ph * 1.3) * h * 0.006
    walking = St.n in WALK and not sit and t < WALK_T
    if walking:
        p = t / WALK_T
        side = -1 if x < 960 else 1
        start = -0.4 * h if side < 0 else 1920 + 0.4 * h
        dist = abs(x - start)
        ease = p * p * (3 - 2 * p) * 0.35 + p * 0.65
        dx = (start - x) * (1 - ease)
        face = -side
        phase = dist * ease / (0.30 * h) * math.pi + ph
        amp = 24 * min(1.0, (1 - p) * 3)
        legs = []
        for off in (0, math.pi):
            u = 90 - face * amp * math.sin(phase + off)
            knee = max(0.0, math.cos(phase + off)) * amp * 1.6
            legs.append((u, u + face * knee))
        legs = tuple(legs)
        dy = -abs(math.cos(phase)) * h * 0.022 * min(1.0, (1 - p) * 3)
        arms = [[90 + face * 22 * math.sin(phase), 90 + face * 12 * math.sin(phase)],
                [90 - face * 22 * math.sin(phase), 90 - face * 12 * math.sin(phase)]]
    elif raised:  # هتاف: قفز وتلويح
        dy = -abs(math.sin(t * 5.5 + ph)) * h * 0.06
        arms = [[a[0] + 6 * math.sin(t * 11 + ph), a[1] + 26 * math.sin(t * 11 + ph + j * 2)] for j, a in enumerate(arms)]
    else:
        arms = [[a[0] + 4 * math.sin(2 * math.pi * t / 2.2 + ph + j), a[1] + 7 * math.sin(2 * math.pi * t / 2.2 + ph + j + .7)]
                for j, a in enumerate(arms)]
    if me and not walking:
        d = face if face != 0 else 1
        excited = "!" in txt
        if relaxed or face == 0:
            j = 1 if d > 0 else 0
            up = -20 if excited else 25
            goal = [50 - 10 * d * 0, up - 45] if d > 0 else [130, 180 - (up - 45)]
            goal[1] += 24 * math.sin(t * (9 if excited else 6) + ph) * d
            arms[j] = [arms[j][0] + (goal[0] - arms[j][0]) * g, arms[j][1] + (goal[1] - arms[j][1]) * g]
            if excited:
                o = 1 - j
                goal2 = [130, 190] if d > 0 else [50, -10]
                arms[o] = [arms[o][0] + (goal2[0] - arms[o][0]) * g * .7, arms[o][1] + (goal2[1] - arms[o][1]) * g * .7]
        dx += d * h * 0.02 * g
        dy -= abs(math.sin(t * (8 if excited else 4.5))) * h * (0.018 if excited else 0.007) * g
        i = int(t * FPS)
        level = St.env[i] if i < len(St.env) else 0
        kw["mouth"] = "grin" if level > 0.6 else "o" if level > 0.22 else "flat"
        kw["brows"] = "worried" if excited else "raised" if txt.endswith("؟") else kw.get("brows", "neutral")

    out = BASE_CHAR(cv, x + dx, gy + dy, h, face, arms, legs, sit, **kw)
    St.xs[k] = x + (dx if walking else 0)
    if (t + k * 0.83 + St.n * .37) % 3.4 < 0.13:
        closed_eyes(cv, out[1], out[2], face)
    return out


def fire(cv, x, y, s=1.0):
    t = St.t
    cv.glow(x, y - 60 * s, 240 * s * (1 + .08 * math.sin(t * 13)), (255, 150, 60), 140)
    for i, (dx, h, c) in enumerate(((-60, 130, (240, 100, 40)), (40, 170, (240, 100, 40)), (-10, 210, (250, 160, 50)), (10, 110, (255, 224, 110)))):
        hh = h * (1 + .18 * math.sin(t * 11 + i * 2.1) + .08 * math.sin(t * 23 + i))
        cv.poly([(x + (dx - 45) * s, y), (x + (dx + 12 * math.sin(t * 7 + i)) * s, y - hh * s), (x + (dx + 45) * s, y)], fill=c, w=3)
    for i in range(6):  # شرر صاعد
        p = (t * 0.7 + i / 6) % 1
        cv.circle(x + math.sin(i * 7 + t * 3) * 60 * s, y - (150 + 260 * p) * s, max(1.5, 6 * s * (1 - p)), fill=(255, 210, 110), out=None)


def flag(cv, x, gy, team, s=1.0, burning=False, burnt=False):
    cv.line([(x, gy), (x, gy - 520 * s)], w=12 * s, c=(110, 80, 56))
    col = (60, 54, 52) if burnt else lib.RAT if team == "r" else lib.EAG
    wv = lambda u: math.sin(St.t * 6 - u * 5) * 18 * s * u
    top = [(x + 260 * s * u, gy - (520 - 20 * u) * s + wv(u)) for u in (0, .25, .5, .75, 1)]
    bot = [(x + 262 * s * u, gy - (350 - 10 * u) * s + wv(u)) for u in (1, .75, .5, .25, 0)]
    cv.poly(top + [(x + 230 * s, gy - 420 * s + wv(.9))] + bot, fill=col, w=5)
    if not burnt:
        (lib.snake if team == "r" else lib.eagle)(cv, x + 122 * s, gy - 428 * s + wv(.45), 0.9 * s)
    if burning:
        fire(cv, x + 150 * s, gy - 340 * s, 1.3 * s)


def drive(x):
    return x - 1500 * (1 - smooth(St.t / 3.6))


def bus(cv, x, gy, s=1.0, faces=()):
    if False:
        x = drive(x) if x < 1200 else x + 1500 * (1 - smooth(St.t / 3.6))
        gy += math.sin(St.t * 17) * 3 * (1 - smooth(St.t / 4))
    BASE["bus"](cv, x, gy, s, faces)


def truck(cv, x, gy, s=1.0, color=(110, 130, 80)):
    if False:
        x += 260 * smooth((St.t - 1.5) / max(2.0, St.dur - 2)) - 130
    BASE["truck"](cv, x, gy + math.sin(St.t * 19) * 1.5, s, color)


def food(cv, x, y, s=1.0, k=0):
    if False:  # طعام يطير في أقواس بين الفريقين
        p = (St.t * 0.55 + k * 0.137) % 1
        a, b = (480, 1440) if k % 2 == 0 else (1440, 480)
        x = a + (b - a) * p
        y = 640 - math.sin(math.pi * p) * (260 + (k % 5) * 50)
    BASE["food"](cv, x, y, s, k)


PATCH = dict(character=character, fire=fire, flag=flag, bus=bus, truck=truck, food=food)
for mod in (lib, S):
    for name, fn in PATCH.items():
        setattr(mod, name, fn)

_vig = {}


def save(cv, name, vig=0.55):
    im = cv.img
    if vig not in _vig:
        w, h = im.size
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        d = np.clip(np.sqrt(((xx - w / 2) / (w / 2)) ** 2 * .9 + ((yy - h * .45) / (h / 2)) ** 2 * .75), 0, 1.6)
        k = 1 - vig * np.clip(d - 0.35, 0, None) ** 1.6
        _vig[vig] = Image.fromarray((np.clip(k, 0, 1) * 255).astype(np.uint8)).convert("RGB")
    from PIL import ImageChops
    im = ImageChops.multiply(im, _vig[vig])
    z, cx, cy = St.cam
    w, h = im.size
    cw, ch = w / z, h / z
    x0 = max(0, min(w - cw, cx / 1920 * w - cw / 2))
    y0 = max(0, min(h - ch, cy / 1080 * h - ch / 2))
    St.out = im.resize((1920, 1080), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))


lib.Canvas.save = save


def scene_info():
    tl = json.load(open(os.path.join(DIR, "timeline.json")))
    talk = json.load(open(os.path.join(DIR, "audio", "talk.json"), encoding="utf-8"))
    import make_script as M
    info = {}
    for c in sorted(M.CHAPTERS):
        idx = [i + 1 for i, s in enumerate(M.S) if s[0] == c]
        starts = [0.0] + json.load(open(os.path.join(DIR, "audio", f"cuts{c}.json")))
        with wave.open(os.path.join(DIR, "audio", f"ch{c}.wav")) as w:
            sr = w.getframerate()
            x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        for n, st in zip(idx, starts):
            dur = tl["durations"][n - 1]
            hop = sr / FPS
            env = []
            for i in range(int(dur * FPS) + 1):
                a = int(st * sr + i * hop)
                seg = x[a:a + int(hop)]
                env.append(float(np.sqrt(np.mean(seg ** 2))) if len(seg) else 0.0)
            env = np.array(env) / 0.16
            segs = [(l["t0"] - st, l["t1"] - st, l["char"], l["text"]) for l in talk if l["scene"] == n]
            info[n] = (dur, segs, env)
    return info


def render(job):
    n, (dur, segs, env) = job
    St.n, St.dur, St.segs, St.env, St.xs = n, dur, segs, env, {}
    fn = S.SC[n]
    N = int(round(dur * FPS))
    # إطار تجريبي لمعرفة مواضع الشخصيات قبل البدء
    St.t, St.idx, St.cam = 99.0, 0, (1.0, 960, 540)
    fn(lib.Canvas())
    vf = "fps=30,format=yuv420p"
    if n == 1:
        vf += ",fade=in:st=0:d=0.4"
    if n == len(S.SC) - 1:
        vf += f",fade=out:st={dur - 0.5:.2f}:d=0.5"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080",
                          "-r", str(FPS), "-i", "-", "-vf", vf, "-t", f"{dur:.3f}", "-c:v", "libx264", "-crf", "22",
                          "-preset", "veryfast", os.path.join(DIR, "scenes", f"scene_{n:02d}.mp4")], stdin=subprocess.PIPE)
    cam = [1.0, 960.0, 540.0]
    for i in range(N + 1):
        St.t, St.idx = i / FPS, 0
        lib.CLOCK["t"] = St.t
        spk, g, _ = speaking()
        if spk is not None and spk in St.xs and len(St.xs) > 1:
            goal = (1.09, 960 + (St.xs[spk] - 960) * 0.6, 640)
        else:
            goal = (1.0 + 0.05 * St.t / dur, 960, 540)
        cam = [c + (v - c) * 0.09 for c, v in zip(cam, goal)]
        St.cam = tuple(cam)
        cv = lib.Canvas()
        fn(cv)
        cv.save("")
        p.stdin.write(St.out.tobytes())
    p.stdin.close()
    assert p.wait() == 0
    print("scene", n, f"{dur:.1f}s", flush=True)


def main(nums):
    info = scene_info()
    os.makedirs(os.path.join(DIR, "scenes"), exist_ok=True)
    with Pool(4) as pool:
        pool.map(render, [(n, info[n]) for n in (nums or sorted(info))], chunksize=1)


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]])
