"""Frame-by-frame animation of "They Stole The Scream" (vertical 1080x1920).
Each scene = a static background drawn once + actors drawn on every frame at time t. The speaking character's mouth
follows its own voice (audio/lines.json via ../en-long-common/dialog.py).
python3 anim.py N DUR OUT [--fade-in] [--fade-out]   (N = position in make_script.S, used by build.py)
python3 anim.py hook OUT                             (still picture for the hook)
python3 anim.py still N T OUT                        (one frame, for checks)"""
import math
import os
import random
import subprocess
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)

from PIL import Image, ImageDraw  # noqa: E402

import make_script as M  # noqa: E402
from lib import *  # noqa: E402,F401,F403
import lib as LIBM  # noqa: E402

sys.path.insert(0, os.path.join(DIR, "..", "en-common"))
import en  # noqa: E402

en.use(LIBM)
sys.path.insert(0, os.path.join(DIR, "..", "en-long-common"))
import dialog as Dg  # noqa: E402

FPS = 30
RED_ = (200, 40, 46)
STONE0, STONE1 = (120, 116, 110), (84, 80, 78)
VELVET = (150, 22, 44)


# ---------- motion helpers ----------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def walk(t, rate=1.6, amp=26, arm=22):
    ph = t * 2 * math.pi * rate
    s = math.sin(ph)
    l1, l2 = 90 - amp * s, 90 + amp * s
    legs = ((l1, l1 + max(0, 30 * math.sin(ph + 1.2))), (l2, l2 + max(0, 30 * math.sin(ph + math.pi + 1.2))))
    arms = ((90 + arm * s, 80 + arm * s), (90 - arm * s, 80 - arm * s))
    return legs, arms, -10 * abs(math.cos(ph))


def blink(t, period=2.3, off=0.0):
    return ((t + off) % period) < 0.12


def breathe(t, k=0.0):
    return 4 * math.sin(t * 2.2 + k)


def pop(t, t0, d=0.25):
    u = (t - t0) / d
    if u <= 0:
        return 0.0
    return 1.0 if u >= 1.6 else (1.15 * ease(u) if u < 1 else 1.15 - 0.15 * ease((u - 1) / 0.6))


def wave_arm(t, rise_t=0.0):
    r = ease((t - rise_t) / 0.35)
    w = -100 + 28 * math.sin((t - rise_t) * 2 * math.pi * 2.0)
    return (90 + (-150 - 90) * r, 85 + (w - 85) * r)


_text = text


def text(cv, x, y, s, size, **kw):
    if size >= 2:   # pop-ins start at size 0
        _text(cv, x, y, s, size, **kw)


def person(cv, who, x, gy, h, face, t, arms=((80, 95), (100, 85)), rest="smile", **kw):
    """character() whose mouth follows this speaker's voice and who nods a little on loud syllables."""
    kw.setdefault("wink", blink(t, 2.3, (hash(str(who)) % 7) * 0.3))
    m = kw.pop("mouth", rest)
    if who and Dg.speaking(who, t):
        m = Dg.mouth(who, t, m)
        gy += Dg.nod(who, t)
    return character(cv, x, gy, h=h, face=face, arms=arms, mouth=m, **kw)


def talk_arm(who, t, up=(-150, -170), down=(100, 95)):
    return up if Dg.speaking(who, t) else down


def follow_char(cv, t, draw):
    """Subscribe button and bell, with a story character asking (draw(cv, t) draws him)."""
    s = 1 + 0.05 * math.sin(t * 2 * math.pi * 1.2)
    en.subscribe_btn(cv, 470, 520, s)
    en.bell(cv, 900, 520, s=1.1, swing=18 * math.sin(t * 9) * (0.5 + 0.5 * math.sin(t * 1.3)))
    draw(cv, t)


def comments(cv, t, y=760):
    for (x, yy, f), k in zip(((230, y, (250, 248, 240)), (850, y + 60, (220, 240, 255))), (0, 1)):
        comment_bubble(cv, x, yy, w=300, h=120, fill=f)
        for j in range(3):
            up = 10 * max(0, math.sin(t * 6 - j * 0.9 - k))
            cv.circle(x - 60 + j * 60, yy - up, 14, fill=(120, 120, 130), out=None)


def beanie(cv, head, r, color=(30, 30, 36)):
    hx, hy = head
    cv.chord([hx - 1.02 * r, hy - 1.15 * r, hx + 1.02 * r, hy + 0.55 * r], 180, 360, fill=color, w=4)
    cv.rect(hx - 1.04 * r, hy - 0.42 * r, hx + 1.04 * r, hy - 0.18 * r, fill=tuple(min(255, c + 30) for c in color), w=4)


def beard(cv, head, r, color=(110, 80, 60)):
    hx, hy = head
    cv.chord([hx - 0.85 * r, hy - 0.55 * r, hx + 0.85 * r, hy + 1.15 * r], 0, 180, fill=color, w=4)
    cv.ell(hx, hy + 0.5 * r, 0.25 * r, 0.12 * r, fill=(60, 30, 30), out=None)   # mouth gap


# ---------- people ----------
LOOK = {
    "SHACKLETON": dict(glasses=False, scarf=True, coat=(70, 60, 50), long_coat=True),
    "WORSLEY": dict(glasses=False, scarf=False, coat=(40, 50, 80), long_coat=True),
    "WILD": dict(glasses=False, scarf=True, coat=(110, 80, 50)),
    "SAILOR": dict(glasses=False, scarf=False, coat=(90, 96, 104)),
    "MANAGER": dict(glasses=True, scarf=False, mustache=True, coat=(50, 50, 56), long_coat=True),
}
HATS = {"SHACKLETON": (40, 40, 44), "WORSLEY": (30, 34, 60), "WILD": (140, 40, 40), "SAILOR": (60, 90, 140)}


def man(cv, who, x, gy, h, face, t, beard_on=True, **kw):
    o, head, r = person(cv, who, x, gy, h, face, t, **dict(LOOK[who], **kw))
    if who in HATS:
        if beard_on and who != "SHACKLETON":
            beard(cv, head, r, color=(120, 90, 60) if who != "WILD" else (90, 70, 50))
        beanie(cv, head, r, color=HATS[who])
    return o, head, r


def crew(cv, x, gy, h, face, t, k=0, **kw):
    """An unnamed sailor (bearded, in a woolly hat)."""
    o, head, r = person(cv, None, x, gy, h, face, t, **dict(glasses=False, scarf=False,
                        coat=[(90, 96, 104), (110, 80, 60), (60, 70, 90)][k % 3]), **kw)
    beard(cv, head, r, color=[(120, 90, 60), (80, 60, 40), (150, 120, 80)][k % 3])
    beanie(cv, head, r, color=[(60, 90, 140), (140, 40, 40), (50, 100, 60)][k % 3])
    return o, head, r


# ---------- props ----------
def stone_wall(cv, y0, y1, c0=STONE0, c1=STONE1, seed=1):
    cv.vgrad((0, y0, W, y1), c0, c1)
    rnd = random.Random(seed)
    row = 0
    y = y0
    while y < y1:
        hh = 90
        off = 0 if row % 2 else 80
        for x in range(-off, W + 160, 160):
            sh_ = rnd.randint(-10, 10)
            cv.rect(x + 4, y + 4, x + 156, y + hh - 4, fill=tuple(clamp(c + sh_, 0, 255) for c in c1) + (60,),
                    out=(50, 46, 44, 120), w=3)
        y += hh
        row += 1


def floor(cv, y=FLOOR, c0=(110, 84, 64), c1=(62, 46, 38)):
    cv.vgrad((0, y, W, H), c0, c1)
    cv.line([(0, y), (W, y)], w=8, c=(30, 24, 22))


def arch_window(cv, cx, cy, w=220, h=320, night=False):
    sky = ((40, 50, 90), (20, 26, 50)) if night else ((170, 210, 240), (230, 240, 250))
    cv.vgrad((cx - w / 2, cy - h / 2 + w / 2, cx + w / 2, cy + h / 2), *sky)
    cv.chord([cx - w / 2, cy - h / 2, cx + w / 2, cy - h / 2 + w], 180, 360, fill=sky[0], w=0)
    cv.rect(cx - w / 2, cy - h / 2 + w / 2, cx + w / 2, cy + h / 2, fill=None, w=10)
    cv.arc(cx, cy - h / 2 + w / 2, w / 2, 180, 360, w=10)
    bars(cv, cx - w / 2 + 20, cy - h / 2 + 60, cx + w / 2 - 20, cy + h / 2 - 10, n=3)


def tower_of_london(cv, cx, gy, s=1.0):
    """The White Tower: a square stone keep with four corner turrets and lead cupolas, flags on top."""
    w, h = 300 * s, 520 * s
    pale = (232, 224, 204)
    cv.rect(cx - w, gy - h, cx + w, gy, fill=pale, w=6)
    for k in range(-2, 3):   # tall arched windows
        for row in (0.35, 0.62):
            x, y = cx + k * w * 0.36, gy - h * row
            cv.rrect(x - 18 * s, y - 40 * s, x + 18 * s, y + 30 * s, 16 * s, fill=(60, 60, 76), w=3)
    for k in range(-6, 7):   # battlements
        cv.rect(cx + k * w / 6.5 - 16 * s, gy - h - 34 * s, cx + k * w / 6.5 + 16 * s, gy - h, fill=pale, w=4)
    for sx in (-1, 1):
        tx = cx + sx * w
        cv.rect(tx - 56 * s, gy - h - 120 * s, tx + 56 * s, gy, fill=(222, 214, 192), w=6)
        cv.chord([tx - 62 * s, gy - h - 230 * s, tx + 62 * s, gy - h - 40 * s], 180, 360, fill=(90, 96, 110), w=5)
        cv.line([(tx, gy - h - 230 * s), (tx, gy - h - 300 * s)], w=5)
    cv.rrect(cx - 70 * s, gy - 170 * s, cx + 70 * s, gy, 60 * s, fill=(70, 50, 40), w=5)   # gate


def flag(cv, x, y, t, s=1.0):
    cv.line([(x, y), (x, y - 160 * s)], w=6)
    pts = []
    for k in range(9):
        u = k / 8
        pts.append((x + 150 * s * u, y - 160 * s + 12 * s * math.sin(t * 6 - u * 5) * u))
    pts += [(px, py + 90 * s) for px, py in pts[::-1]]
    cv.poly(pts, fill=(200, 40, 50), w=4)
    cv.line([(x + 75 * s, y - 155 * s), (x + 75 * s, y - 80 * s)], w=10 * s, c=(255, 255, 255))


def tag(cv, x, y, s, label, size=58, fill=(255, 196, 40)):
    """Gold name ribbon that pops in."""
    if not s:
        return
    w = len(label) * size * 0.36 + 60
    cv.rrect(x - w * s, y - 50 * s, x + w * s, y + 50 * s, 18 * s, fill=fill, w=6 * s)
    text(cv, x, y + 3, label, size * s, color=(20, 20, 24))


def polar_bg(cv, ground=1300, seed=1, night=False):
    cv.vgrad((0, 0, W, ground), (120, 150, 190) if not night else (30, 40, 70), (220, 230, 240) if not night else (80, 90, 120))
    rnd = random.Random(seed)
    for _ in range(5):   # icebergs on the horizon
        x = rnd.uniform(0, W)
        w = rnd.uniform(120, 260)
        cv.poly([(x - w, ground), (x - w * 0.4, ground - rnd.uniform(80, 180)), (x + w * 0.3, ground - rnd.uniform(60, 140)),
                 (x + w, ground)], fill=(235, 242, 250), w=4)
    cv.vgrad((0, ground, W, H), (236, 242, 250), (190, 205, 225))
    for _ in range(8):   # cracks in the ice
        x, y = rnd.uniform(0, W), rnd.uniform(ground + 60, H)
        cv.line([(x, y), (x + rnd.uniform(-120, 120), y + rnd.uniform(20, 60)), (x + rnd.uniform(-200, 200), y + 90)],
                w=3, c=(150, 170, 200))


def ship(cv, x, gy, s=1.0, tilt=0.0, broken=0.0):
    """The Endurance: a black wooden ship with three masts."""
    a = math.radians(tilt)

    def P(px, py):
        return (x + (px * math.cos(a) - py * math.sin(a)) * s, gy + (px * math.sin(a) + py * math.cos(a)) * s)
    cv.poly([P(-320, -120), P(330, -120), P(260, 0), P(-260, 0)], fill=(40, 36, 36), w=6)
    cv.poly([P(-320, -120), P(330, -120), P(320, -150), P(-310, -150)], fill=(150, 110, 70), w=4)
    text(cv, *P(0, -60), "ENDURANCE", 34 * s, color=(240, 220, 160))
    for k, mx in enumerate((-180, 20, 210)):
        top = -520 if k == 1 else -440
        if broken and k == 1:
            top = -300
        cv.line([P(mx, -150), P(mx, top)], w=10 * s + 2, c=(110, 80, 50))
        for j, yy in enumerate((top + 60, top + 200)):
            if yy < -170:
                cv.line([P(mx - 90, yy), P(mx + 90, yy)], w=7 * s + 1, c=(110, 80, 50))
                cv.poly([P(mx - 80, yy + 6), P(mx + 80, yy + 6), P(mx + 70, yy + 110), P(mx - 70, yy + 110)],
                        fill=(236, 228, 206) if not broken else (200, 196, 186), w=3)
    if broken:
        cv.line([P(-80, -150), P(-40, -60), P(-90, 0)], w=8, c=(230, 230, 240))
        cv.line([P(140, -150), P(110, -70), P(160, 0)], w=8, c=(230, 230, 240))


def penguin(cv, x, gy, s=1.0, t=0.0, k=0):
    bob = 4 * math.sin(t * 6 + k)
    cv.ell(x, gy - 60 * s + bob, 34 * s, 60 * s, fill=(30, 30, 36), w=3)
    cv.ell(x + 6 * s, gy - 52 * s + bob, 22 * s, 46 * s, fill=(250, 250, 250), out=None)
    cv.circle(x, gy - 122 * s + bob, 22 * s, fill=(30, 30, 36), w=3)
    cv.circle(x + 8 * s, gy - 126 * s + bob, 4 * s, fill=(255, 255, 255), out=None)
    cv.poly([(x + 18 * s, gy - 122 * s + bob), (x + 38 * s, gy - 116 * s + bob), (x + 18 * s, gy - 112 * s + bob)], fill=(240, 160, 40), out=None)
    cv.ell(x - 8 * s, gy, 12 * s, 5 * s, fill=(240, 160, 40), out=None)
    cv.ell(x + 12 * s, gy, 12 * s, 5 * s, fill=(240, 160, 40), out=None)


def tent(cv, x, gy, w=300, c=(220, 210, 180)):
    cv.poly([(x - w / 2, gy), (x, gy - w * 0.65), (x + w / 2, gy)], fill=c, w=5)
    cv.poly([(x - 34, gy), (x, gy - w * 0.4), (x + 34, gy)], fill=(70, 60, 50), w=3)


def sea(cv, y, t, amp=60, c=(40, 70, 110)):
    pts = [(x, y + amp * math.sin(x / 140 + t * 2.4) + 0.4 * amp * math.sin(x / 60 - t * 3)) for x in range(0, W + 41, 40)]
    cv.poly(pts + [(W, H), (0, H)], fill=c, out=None)
    cv.line(pts, w=6, c=(220, 235, 250))
    return pts


def lifeboat(cv, x, y, ang, s=1.0):
    a = math.radians(ang)

    def P(px, py):
        return (x + (px * math.cos(a) - py * math.sin(a)) * s, y + (px * math.sin(a) + py * math.cos(a)) * s)
    cv.poly([P(-220, -40), P(220, -40), P(170, 50), P(-170, 50)], fill=(120, 80, 50), w=5)
    text(cv, *P(0, 6), "JAMES CAIRD", 26 * s, color=(240, 220, 160))
    cv.line([P(0, -40), P(0, -360)], w=8 * s, c=(90, 60, 40))
    cv.poly([P(6, -350), P(170, -90), P(6, -70)], fill=(230, 220, 196), w=3)


# ---------- scenes: (background, actors) ----------
def ship_bg(cv):
    polar_bg(cv, ground=1250, seed=2)


def ship_act(cv, t, d):
    close = ease(t / d)
    ship(cv, 540, 1180, s=1.0, tilt=1.5 * math.sin(t * 1.2))
    for side in (-1, 1):   # ice floes closing in
        x0 = 540 + side * (900 - 520 * close)
        cv.poly([(x0, 1180), (x0 + side * 600, 1150), (x0 + side * 600, 1320), (x0 - side * 20, 1330)], fill=(245, 248, 252), w=5)
    man(cv, "SHACKLETON", 170, 1880 + breathe(t), 720, 1, t, arms=((-150, -170) if Dg.speaking("SHACKLETON", t) else (100, 95), (80, 85)),
        rest="grin", brows="raised")
    man(cv, "WORSLEY", 910, 1880 + breathe(t, 1), 700, -1, t, arms=((100, 95), (-60, -120) if Dg.speaking("WORSLEY", t) else (80, 85)),
        rest="flat", brows="worried" if t > Dg.at("WORSLEY", 0) - 0.3 else "neutral")


def crushed_act(cv, t, d):
    tilt = 4 + 10 * ease(t / d) + 2 * math.sin(t * 20) * (t < 0.7 * d)
    ship(cv, 540, 1180, s=1.0, tilt=-tilt, broken=ease((t - 0.3 * d) / 0.2))
    for side in (-1, 1):
        x0 = 540 + side * (380 - 40 * ease(t / d))
        cv.poly([(x0, 1100), (x0 + side * 700, 1080), (x0 + side * 700, 1320), (x0 - side * 30, 1330)], fill=(245, 248, 252), w=5)
    if (t % 0.8) < 0.4:
        text(cv, 540, 640, "CRACK!", 100, color=(255, 90, 80), stroke=6, stroke_color=(255, 255, 255))
    run = t > Dg.at("SHACKLETON", 0) - 0.2
    legs, arms, bob = walk(t, rate=2.4, amp=34, arm=36) if run else (None, ((-120, -150), (-60, -30)), 0)
    man(cv, "WORSLEY", 910 + (60 * (t - Dg.at("SHACKLETON", 0)) if run else 0), 1880 + bob, 700, 1, t, arms=arms, legs=legs,
        rest="o", brows="worried", sweat=True)
    man(cv, "SHACKLETON", 170, 1880 + breathe(t), 720, 1, t, arms=((-160, -200), (80, 85)), rest="flat", brows="angry")


def sink_bg(cv):
    polar_bg(cv, ground=1250, seed=4)


def sink_act(cv, t, d):
    u = ease(t / (0.8 * d))
    ship(cv, 540, 1250 + 260 * u, s=0.8, tilt=-25 - 20 * u, broken=1.0)
    cv.rect(0, 1250, W, 1520, fill=(236, 242, 250), out=None)   # the ice in front hides the sinking hull
    cv.line([(0, 1250), (W, 1250)], w=4, c=(170, 190, 210))
    for k, x in enumerate((110, 980)):
        crew(cv, x, 1840 + breathe(t, k), 600, 1 if x < 540 else -1, t, k=k, rest="flat", brows="worried", look=(0, -1))
    man(cv, "SAILOR", 340, 1860 + breathe(t), 680, 1, t, rest="flat", brows="worried", look=(1, -1))
    man(cv, "SHACKLETON", 720, 1870 + breathe(t, 2), 760, -1, t,
        arms=((-150, -170), (80, 85)) if Dg.speaking("SHACKLETON", t) else ((100, 95), (80, 85)),
        rest="smile", brows="raised")


def camp_bg(cv):
    polar_bg(cv, ground=1250, seed=5)
    tent(cv, 200, 1350)
    tent(cv, 880, 1330, c=(200, 190, 160))


def camp_act(cv, t, d):
    for k, x in enumerate((420, 600, 760)):
        penguin(cv, x + 20 * math.sin(t + k), 1400, s=1.0, t=t, k=k)
    cv.glow(540, 1700, 200, (255, 160, 80), 150)
    for k in range(5):   # campfire
        a = k * 1.25
        cv.poly([(540 + 40 * math.cos(a), 1760), (540 + 10 * math.cos(a + t * 6), 1640 - 30 * math.sin(t * 9 + k)), (540 - 20 * math.cos(a), 1760)],
                fill=(255, 140 + 20 * k, 40), out=None)
    man(cv, "SAILOR", 280, 1800 + breathe(t), 720, 1, t, sit=True, arms=((40, -30), (100, 85)),
        rest="flat", brows="worried" if Dg.speaking("SAILOR", t) else "neutral")
    crew(cv, 820, 1800 + breathe(t, 1), 700, -1, t, k=1, sit=True, arms=((140, 200), (80, 85)), rest="grin")
    if Dg.speaking("SAILOR", t):
        text(cv, 300, 980, "AGAIN?!", 70, color=(255, 230, 120), stroke=5, stroke_color=(30, 30, 30))
    text(cv, 880, 600, "MONTH " + str(1 + int(4 * t / d)), 60, color=(40, 60, 100), stroke=4, stroke_color=(255, 255, 255))


def follow_bg(cv):
    en.follow_bg(cv)


def follow_act(cv, t, d):
    follow_char(cv, t, lambda cv, t: man(cv, "SAILOR", 540, 1820 + breathe(t), 980, 0, t,
                                         arms=((-120 + 10 * math.sin(t * 3), -150), (40, 90)), brows="raised", rest="grin"))


def boat_bg(cv):
    cv.vgrad((0, 0, W, H), (60, 70, 90), (120, 130, 150))
    cv.poly([(0, 1500), (0, 1180), (160, 1060), (300, 1140), (380, 1500)], fill=(200, 210, 220), w=5)   # Elephant Island


def boat_act(cv, t, d):
    sail = t > Dg.at("WILD", 0, 1.0)
    rain_k = random.Random(int(t * 10))
    for _ in range(20):
        x, y = rain_k.uniform(0, W), rain_k.uniform(0, H)
        cv.line([(x, y), (x - 30, y + 60)], w=3, c=(220, 230, 255, 130))
    if not sail:
        crew(cv, 150, 1480, 520, 1, t, k=2, rest="flat")
        man(cv, "WILD", 300, 1500 + breathe(t), 600, 1, t, arms=((-150, -170) if Dg.speaking("WILD", t) else (100, 95), (80, 85)),
            rest="smile", brows="raised")
        bx = 720
    else:
        bx = 640 + 220 * ease((t - Dg.at("WILD", 0, 1.0)) / 3)
    pts = sea(cv, 1550, t, amp=70 if sail else 30)
    by = 1550 + (70 if sail else 30) * math.sin(bx / 140 + t * 2.4)
    ang = (20 if sail else 6) * math.cos(bx / 140 + t * 2.4)
    man(cv, "SHACKLETON", bx - 40, by - 20, 520, -1 if not sail else 1, t,
        arms=((-150, -170) if Dg.speaking("SHACKLETON", t) else (60, 30), (100, 85)), rest="flat", brows="raised")
    lifeboat(cv, bx, by, ang, s=1.0)
    sea(cv, 1650, t + 0.6, amp=40 if not sail else 80, c=(40, 70, 110, 220))
    if sail:
        s = pop(t, Dg.at("NARRATOR", 0, 0.3))
        if s:
            text(cv, 540, 600, "800 MILES", 110 * s, color=(255, 210, 60), stroke=6, stroke_color=(20, 20, 30))


def mountains_bg(cv):
    cv.vgrad((0, 0, W, H), (110, 140, 190), (230, 236, 246))
    cv.poly([(0, 900), (200, 500), (420, 820), (640, 420), (900, 760), (1080, 560), (1080, 1920), (0, 1920)], fill=(236, 240, 248), w=6)
    cv.poly([(0, 1920), (0, 1100), (1080, 1700), (1080, 1920)], fill=(250, 252, 255), w=5)   # the slope


def mountains_act(cv, t, d):
    slide = t > Dg.at("SHACKLETON", 0, 0.5)
    u = ease((t - Dg.at("SHACKLETON", 0, 0.5)) / 2.0) if slide else 0
    x = 200 + 600 * u
    y = 1240 + 520 * u * (600 / 880)
    for k, who in enumerate(("SHACKLETON", "WORSLEY")):
        xx, yy = x + k * 170, y + k * 170 * (600 / 1080)
        man(cv, who, xx, yy + (0 if slide else breathe(t, k)), 560, 1, t, sit=slide,
            arms=((-150, -170), (-30, -10)) if slide else ((-150, -170) if Dg.speaking(who, t) else (100, 95), (80, 85)),
            rest="grin" if slide else "flat", brows="raised" if slide else "worried")
    if slide:
        for k in range(6):
            cv.circle(x - 120 - 40 * k, y - 20 + 20 * math.sin(t * 9 + k), 18 - 2 * k, fill=(255, 255, 255, 200), out=(200, 210, 230), w=2)
        text(cv, 540, 600, "WHEEEE!", 90, color=(60, 120, 200), stroke=6, stroke_color=(255, 255, 255))


def station_bg(cv):
    polar_bg(cv, ground=1300, seed=8)
    for k, x in enumerate((180, 860)):
        cv.rect(x - 160, 900, x + 160, 1300, fill=(150, 60, 50), w=6)
        cv.poly([(x - 180, 900), (x, 780), (x + 180, 900)], fill=(80, 70, 70), w=6)
        cv.rect(x - 40, 1160, x + 40, 1300, fill=(60, 40, 30), w=4)
    text(cv, 540, 700, "STROMNESS WHALING STATION", 40, color=(60, 60, 70), stroke=3, stroke_color=(255, 255, 255))


def station_act(cv, t, d):
    for k in range(4):   # chimney smoke
        u = ((t * 0.3 + k / 4) % 1)
        cv.circle(900 + 60 * u, 760 - 300 * u, 30 + 40 * u, fill=(220, 220, 226, int(200 * (1 - u))), out=None)
    man(cv, "MANAGER", 820, 1880 + breathe(t), 860, -1, t, arms=((-100, -60), (-80, -120)) if t < Dg.at("SHACKLETON", 0, 1.0) else ((100, 95), (80, 85)),
        rest="o", brows="raised")
    man(cv, "SHACKLETON", 300, 1880 + breathe(t, 1), 840, 1, t, arms=((40, -20) if Dg.speaking("SHACKLETON", t) else (100, 95), (80, 85)),
        rest="smile", brows="neutral")
    beard(cv, (300, 1880 - 0.84 * 840), 0.16 * 840, color=(100, 80, 60)) if False else None
    s = pop(t, Dg.at("SHACKLETON", 0, 0.6))
    if s:
        tag(cv, 540, 560, s, "ERNEST SHACKLETON", 56)


def rescue_bg(cv):
    cv.vgrad((0, 0, W, H), (150, 180, 220), (230, 236, 246))
    cv.poly([(0, 1460), (0, 1000), (240, 860), (520, 1060), (700, 1460)], fill=(210, 220, 230), w=5)


def rescue_act(cv, t, d):
    sea(cv, 1460, t, amp=20)
    bx = 1300 - 420 * ease(t / 2.0)
    cv.poly([(bx - 220, 1400), (bx + 220, 1400), (bx + 170, 1480), (bx - 170, 1480)], fill=(60, 60, 70), w=5)   # the rescue ship
    cv.rect(bx - 60, 1300, bx + 40, 1400, fill=(220, 220, 220), w=4)
    cv.line([(bx - 10, 1300), (bx - 10, 1200)], w=12, c=(50, 50, 56))
    man(cv, "SHACKLETON", bx - 120, 1400, 420, -1, t, arms=((-150, -170), (80, 85)), rest="grin")
    cheer = t > Dg.at("WILD", 0) - 0.2
    for k, x in enumerate((90, 230, 370)):
        hop = 20 * abs(math.sin(t * 5 + k)) if cheer else 0
        crew(cv, x, 1440 - 0.2 * x - hop, 420, 1, t, k=k, arms=((-140, -170), (-40, -10)) if cheer else ((100, 95), (80, 85)), rest="grin")
    man(cv, "WILD", 520, 1460 - hop if cheer else 1460, 480, 1, t, arms=((-150, -170), (-40, -10)), rest="grin")
    s = pop(t, Dg.at("WILD", 0, 0.3))
    if s:
        text(cv, 540, 600, "ALL 28 ALIVE!", 96 * s, color=(80, 200, 110), stroke=6, stroke_color=(255, 255, 255))


def end_bg(cv):
    en.follow_bg(cv)


def end_act(cv, t, d):
    follow_char(cv, t, lambda cv, t: man(cv, "SHACKLETON", 540, 1820 + breathe(t), 1000, 0, t,
                                         arms=((-120 + 10 * math.sin(t * 3), -150), (40, 90)), brows="raised", rest="grin"))
    comments(cv, t)


SCENES = {
    "ship": (ship_bg, ship_act), "crushed": (ship_bg, crushed_act), "sink": (sink_bg, sink_act), "camp": (camp_bg, camp_act),
    "follow": (follow_bg, follow_act), "boat": (boat_bg, boat_act), "mountains": (mountains_bg, mountains_act),
    "station": (station_bg, station_act), "rescue": (rescue_bg, rescue_act), "end": (end_bg, end_act),
}
VIG = {"follow": 0.4, "end": 0.4, "boat": 0.6}


def scene_canvas(key):
    bgf, act = SCENES[key]
    cv = Canvas()
    bgf(cv)
    cv.vignette(VIG.get(key, 0.5))
    return cv, act


def draw_frame(cv, base, act, t, dur):
    cv.img = base.copy()
    cv.d = ImageDraw.Draw(cv.img, "RGBA")
    act(cv, t, dur)
    return cv.img.convert("RGB").resize((W, H), Image.LANCZOS)


def render(n, dur, out, fade_in=False, fade_out=False):
    Dg.load(DIR, n)
    cv, act = scene_canvas(M.S[n - 1][3])
    base = cv.img.copy()
    vf = "format=yuv420p"
    if fade_in:
        vf = "fade=in:st=0:d=0.4," + vf
    if fade_out:
        vf = f"fade=out:st={dur - 0.5}:d=0.5," + vf
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-vf", vf, "-c:v", "libx264", "-crf", "19", "-preset", "veryfast",
                           "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(int(round(dur * FPS))):
        ff.stdin.write(draw_frame(cv, base, act, i / FPS, dur).tobytes())
    ff.stdin.close()
    ff.wait()


def still(n, t, out, dur=None):
    import json
    Dg.load(DIR, n)
    if dur is None:
        tl = os.path.join(DIR, "timeline.json")
        dur = json.load(open(tl))["durations"][n - 1] if os.path.exists(tl) else 8.0
    cv, act = scene_canvas(M.S[n - 1][3])
    draw_frame(cv, cv.img.copy(), act, t, dur).save(out)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "hook":
        key, frac = M.HOOK_SCENE
        n = next(i for i, s in enumerate(M.S, 1) if s[3] == key)
        import json
        dur = json.load(open(os.path.join(DIR, "timeline.json")))["durations"][n - 1]
        still(n, frac * dur, a[1], dur)
    elif a[0] == "still":
        still(int(a[1]), float(a[2]), a[3])
    else:
        render(int(a[0]), float(a[1]), a[2], "--fade-in" in a, "--fade-out" in a)
