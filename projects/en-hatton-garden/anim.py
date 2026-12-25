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


# ---------- people ----------
LOOKS = {
    "BRIAN": dict(glasses=True, scarf=True, hair=False, coat=(90, 80, 70), long_coat=True),
    "TERRY": dict(glasses=False, scarf=False, hair=False, coat=(60, 90, 70)),
    "DANNY": dict(glasses=False, scarf=False, hair=False, coat=(200, 130, 40)),   # hi-vis worker jacket
    "BASIL": dict(glasses=False, scarf=False, hair=False, coat=(40, 40, 50)),
    "DETECTIVE": dict(glasses=False, scarf=False, hair=False, coat=(50, 56, 80), long_coat=True),
}


def person(cv, who, x, gy, h, face, t, arms=((80, 95), (100, 85)), rest="smile", **kw):
    """character() whose mouth follows this speaker's voice and who nods a little on loud syllables."""
    kw.setdefault("wink", blink(t, 2.3, (hash(str(who)) % 7) * 0.3))
    m = kw.pop("mouth", rest)
    if who and Dg.speaking(who, t):
        m = Dg.mouth(who, t, m)
        gy += Dg.nod(who, t)
    return character(cv, x, gy, h=h, face=face, arms=arms, mouth=m, **kw)


def flat_cap(cv, head, r, color=(110, 100, 86)):
    hx, hy = head
    cv.chord([hx - 1.05 * r, hy - 1.15 * r, hx + 1.05 * r, hy - 0.2 * r], 180, 360, fill=color, w=4)
    cv.ell(hx + 0.55 * r, hy - 0.62 * r, 0.65 * r, 0.14 * r, fill=color, w=4)


def white_sides(cv, head, r, c=(236, 236, 240)):
    hx, hy = head
    for sx in (-1, 1):
        cv.ell(hx + sx * 0.9 * r, hy - 0.05 * r, 0.24 * r, 0.38 * r, fill=c, w=3)


def gang(cv, who, x, gy, h, face, t, cap=True, **kw):
    o, head, r = person(cv, who, x, gy, h, face, t, **dict(LOOKS[who], **kw))
    if who == "BASIL":   # the young one, in a red wig
        hx, hy = head
        for k in range(9):
            a = math.radians(190 + k * 20)
            cv.circle(hx + 0.95 * r * math.cos(a), hy + 0.95 * r * math.sin(a), 0.32 * r, fill=(200, 60, 40), w=3)
        cv.ell(hx, hy - 0.6 * r, 0.9 * r, 0.45 * r, fill=(200, 60, 40), out=None)
    elif who == "DETECTIVE":
        long_hair(cv, head, r, color=(70, 44, 30))
    else:
        white_sides(cv, head, r)
        if cap:
            flat_cap(cv, head, r, color={"BRIAN": (110, 100, 86), "TERRY": (70, 70, 90), "DANNY": (60, 60, 64)}[who])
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


def pint(cv, x, y, s=1.0, full=1.0):
    cv.poly([(x - 34 * s, y - 120 * s), (x + 34 * s, y - 120 * s), (x + 26 * s, y), (x - 26 * s, y)], fill=(250, 250, 250, 120), w=4)
    top = y - 120 * s * full
    cv.poly([(x - 33 * s * full - 26 * s * (1 - full), top), (x + 33 * s * full + 26 * s * (1 - full), top), (x + 26 * s, y), (x - 26 * s, y)],
            fill=(150, 80, 30), out=None)
    cv.rect(x - 32 * s, top - 14 * s, x + 32 * s, top, fill=(250, 240, 220), out=None)


def concrete(cv, x0, y0, x1, y1, hole=0.0, hx=None, hy=None, hr=110):
    cv.rect(x0, y0, x1, y1, fill=(170, 170, 166), w=6)
    rnd = random.Random(4)
    for _ in range(40):
        cv.circle(rnd.uniform(x0 + 10, x1 - 10), rnd.uniform(y0 + 10, y1 - 10), rnd.uniform(3, 8), fill=(140, 140, 136), out=None)
    if hole:
        cv.circle(hx, hy, hr * hole, fill=(30, 30, 34), w=5)


def drill(cv, x, y, t, on=True, s=1.0):
    """A big diamond core drill on a stand, pointing left at the wall."""
    cv.rect(x - 10 * s, y + 40 * s, x + 260 * s, y + 70 * s, fill=(80, 80, 90), w=4)   # stand
    cv.line([(x + 230 * s, y + 70 * s), (x + 230 * s, y + 340 * s)], w=14 * s, c=(80, 80, 90))
    cv.rrect(x + 60 * s, y - 60 * s, x + 260 * s, y + 40 * s, 20 * s, fill=(220, 60, 50), w=5)   # motor
    sh = 4 * math.sin(t * 60) if on else 0
    cv.rect(x - 120 * s + sh, y - 30 * s, x + 60 * s, y + 10 * s, fill=(190, 190, 200), w=4)   # core barrel
    if on:
        rnd = random.Random(int(t * 20))
        for _ in range(14):   # dust
            cv.circle(x - 140 * s + rnd.uniform(-30, 30), y - 10 * s + rnd.uniform(-90, 90), rnd.uniform(6, 16),
                      fill=(220, 220, 214, 180), out=None)


def cabinet(cv, x0, y0, x1, y1, ang=0.0):
    cv.rot_rect((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0, ang, fill=(110, 120, 130), lw=6)
    for k in range(3):
        cv.rect(x0 + 20, y0 + 30 + k * (y1 - y0 - 40) / 3, x1 - 20, y0 + 20 + (k + 1) * (y1 - y0 - 40) / 3,
                fill=None, out=(80, 90, 100), w=4) if not ang else None


def deposit_wall(cv, x0, y0, x1, y1, opened=()):
    cv.rect(x0, y0, x1, y1, fill=(150, 156, 166), w=6)
    nx, ny = 6, 8
    for i in range(nx):
        for j in range(ny):
            bx0, by0 = x0 + i * (x1 - x0) / nx, y0 + j * (y1 - y0) / ny
            bx1, by1 = bx0 + (x1 - x0) / nx, by0 + (y1 - y0) / ny
            if (i, j) in opened:
                cv.rect(bx0 + 6, by0 + 6, bx1 - 6, by1 - 6, fill=(30, 30, 34), w=3)
                cv.circle((bx0 + bx1) / 2, (by0 + by1) / 2 + 10, 14, fill=GOLD, out=None)
            else:
                cv.rect(bx0 + 6, by0 + 6, bx1 - 6, by1 - 6, fill=(186, 190, 198), w=3)
                cv.circle(bx1 - 22, (by0 + by1) / 2, 6, fill=(90, 90, 100), out=None)


def gem(cv, x, y, s, c):
    cv.poly([(x - 30 * s, y), (x - 16 * s, y - 20 * s), (x + 16 * s, y - 20 * s), (x + 30 * s, y), (x, y + 36 * s)], fill=c, w=3)


def follow_char(cv, t, draw):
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


# ---------- scenes: (background, actors) ----------
def pub_bg(cv):
    room(cv, floor_y=FLOOR, seed=2, wall0=(90, 56, 40), wall1=(130, 86, 60))
    cv.rect(0, 300, W, 340, fill=(70, 40, 30), w=4)
    for k in range(7):   # bottles on the shelf
        x = 90 + k * 150
        cv.rrect(x - 22, 200, x + 22, 300, 10, fill=[(60, 120, 70), (150, 90, 40), (180, 180, 190)][k % 3], w=3)
    cv.glow(540, 500, 500, (255, 200, 120), 120)
    text(cv, 540, 470, "EASTER WEEKEND", 54, color=(255, 220, 140), stroke=4, stroke_color=(40, 20, 10))


def pub_act(cv, t, d):
    gang(cv, "TERRY", 190, 1720 + breathe(t), 720, 1, t, sit=True, arms=((60, -20) if Dg.speaking("TERRY", t) else (40, 10), (100, 85)),
         brows="raised", rest="smile")
    gang(cv, "DANNY", 890, 1720 + breathe(t, 1), 720, -1, t, sit=True, arms=((140, 170), (80, 85)), rest="grin")
    gang(cv, "BRIAN", 540, 1850 + breathe(t, 2), 860, 0, t, arms=((-150, -110) if Dg.speaking("BRIAN", t) else (60, 100), (110, 85)),
         brows="raised", rest="grin")
    table_desk(cv, 120, 960, 1520, 1760, color=(110, 70, 40))
    for x, f in ((260, 0.8), (540, 0.5), (820, 0.9)):
        pint(cv, x, 1520, s=1.0, full=f)


def lift_bg(cv):
    cv.vgrad((0, 0, W, H), (60, 62, 70), (30, 30, 36))
    cv.rect(300, 0, 780, H, fill=(40, 40, 46), w=8)       # the shaft
    for y in range(80, H, 160):
        cv.line([(300, y), (780, y)], w=4, c=(70, 70, 80))
    cv.line([(540, 0), (540, H)], w=8, c=(120, 120, 130))   # cable
    cv.rect(0, 640, 300, 680, fill=(80, 80, 90), w=4)


def lift_act(cv, t, d):
    gang(cv, "BASIL", 150, 640 + breathe(t), 560, 1, t, arms=((-60, -80) if Dg.speaking("BASIL", t) else (60, 30), (100, 85)),
         rest="grin", look=(1, 1))
    cv.glow(150, 300, 220, (255, 220, 150), 90)
    for k, who in enumerate(("TERRY", "DANNY", "BRIAN")):
        y = 1000 + k * 380 + 60 * math.sin(t * 1.5 + k) + 120 * (t / d)
        ph = math.sin(t * 6 + k)
        gang(cv, who, 540, y, 560, 0, t, arms=((-100 + 15 * ph, -90), (-80 - 15 * ph, -90)),
             legs=((80 + 20 * ph, 100), (100 - 20 * ph, 80)), brows="worried" if who == "TERRY" else "neutral",
             rest="o" if who == "TERRY" and t > Dg.at("TERRY", 0) - 0.1 else "flat")
    if Dg.speaking("TERRY", t):
        text(cv, 820, 900, "OUCH!", 60, color=(255, 230, 120), stroke=4, stroke_color=(30, 30, 30))


def vault_room_bg(cv):
    room(cv, floor_y=FLOOR, seed=7, wall0=(70, 72, 80), wall1=(100, 102, 110), floor0=(90, 90, 96), floor1=(50, 50, 56))
    cv.line([(540, 0), (540, 220)], w=4)
    cv.glow(540, 250, 320, (255, 236, 170), 130)
    cv.circle(540, 240, 28, fill=(255, 240, 180), w=3)


def drill_act(cv, t, d):
    hole = ease(t / d)
    concrete(cv, 0, 600, 260, FLOOR, hole=hole, hx=130, hy=1000, hr=120)
    drill(cv, 360, 1000, t, on=True)
    gang(cv, "DANNY", 720, 1860 + 3 * math.sin(t * 40), 840, -1, t, arms=((170, 190), (160, 180)), brows="angry", rest="flat")
    gang(cv, "TERRY", 960, 1860 + breathe(t), 760, -1, t, arms=((-150, -170) if Dg.speaking("TERRY", t) else (100, 95), (80, 85)),
         rest="grin", brows="raised")
    text(cv, 400, 720, "BRRRR", 70, color=(255, 220, 120), stroke=5, stroke_color=(30, 30, 30)) if (t % 0.4) < 0.25 else None


def cabinet_act(cv, t, d):
    concrete(cv, 0, 600, 260, FLOOR, hole=1.0, hx=130, hy=1000, hr=120)
    cabinet(cv, 40, 900, 220, 1100)   # seen through the hole
    cv.circle(130, 1000, 120, fill=None, out=(30, 30, 34), w=20)
    drill(cv, 360, 1000, t, on=False)
    gang(cv, "DANNY", 560, 1860 + breathe(t), 800, -1, t, arms=((-160, -200), (100, 85)), brows="worried", rest="o")
    leave = ease((t - Dg.at("BRIAN", 0, 0.8)) / 1.2)
    if leave:
        legs, arms, bob = walk(t)
        gang(cv, "BRIAN", 860 + 400 * leave, 1860 + bob, 820, 1, t, arms=arms, legs=legs, rest="flat", brows="worried")
    else:
        gang(cv, "BRIAN", 860, 1860 + breathe(t, 1), 820, -1, t, arms=((100, 95), (60, 100)), brows="worried", rest="flat")
        if Dg.speaking("BRIAN", t):
            cv.circle(960, 1200, 8, fill=(255, 255, 255), out=None)
    if leave and leave < 1:
        text(cv, 860, 900, "BYE!", 60, color=(255, 230, 120), stroke=4, stroke_color=(30, 30, 30))


def follow_bg(cv):
    en.follow_bg(cv)


def follow_act(cv, t, d):
    follow_char(cv, t, lambda cv, t: gang(cv, "TERRY", 540, 1820 + breathe(t), 1000, 0, t,
                                          arms=((-120 + 10 * math.sin(t * 3), -150), (40, 90)), brows="raised", rest="grin"))


def again_act(cv, t, d):
    concrete(cv, 0, 600, 260, FLOOR, hole=1.0, hx=130, hy=1000, hr=120)
    push = ease((t - Dg.at("DANNY", 0, 0.3)) / 1.0)
    cabinet(cv, 40 - 60 * push, 900 + 80 * push, 220 - 60 * push, 1100 + 80 * push, ang=-70 * push)
    cv.circle(130, 1000, 120, fill=None, out=(30, 30, 34), w=20)
    cv.rect(260, 980, 520, 1020, fill=(230, 200, 40), w=4)     # hydraulic ram
    cv.rect(160 + 0 * push, 975, 270, 1025, fill=(180, 180, 190), w=4)
    gang(cv, "DANNY", 640, 1860 + 3 * math.sin(t * 20), 820, -1, t, arms=((180, 180), (170, 170)), brows="angry", rest="grin")
    gang(cv, "TERRY", 900, 1860 + breathe(t), 760, -1, t, arms=((-150, -170), (-30, -170)) if push > 0.5 else ((100, 95), (80, 85)),
         rest="grin", brows="raised")
    if push > 0.6:
        text(cv, 300, 760, "CLANG!", 80, color=(255, 220, 120), stroke=5, stroke_color=(30, 30, 30))


def loot_bg(cv):
    cv.vgrad((0, 0, W, FLOOR), (70, 74, 84), (40, 42, 50))
    floor(cv, c0=(90, 90, 96), c1=(50, 50, 56))
    deposit_wall(cv, 80, 240, 1000, 1300, opened=((0, 1), (1, 3), (2, 2), (3, 5), (4, 1), (5, 4), (1, 6), (4, 6)))
    cv.glow(540, 900, 600, (255, 220, 120), 110)


def loot_act(cv, t, d):
    rnd = random.Random(3)
    for k in range(10):   # gold and gems fly out of the boxes
        u = ((t * 0.7 + rnd.random()) % 1)
        x = rnd.uniform(150, 930)
        y = 600 + rnd.uniform(-200, 200) - 300 * math.sin(math.pi * u)
        if k % 2:
            gem(cv, x, y, 1.0, [(80, 200, 240), (230, 60, 90), (120, 230, 140)][k % 3])
        else:
            cv.circle(x, y, 24, fill=GOLD, w=3)
    hop = 30 * abs(math.sin(t * 5)) if Dg.speaking("TERRY", t) else 0
    gang(cv, "TERRY", 330, 1860 - hop, 860, 1, t, arms=((-150, -170), (-30, -10)), rest="grin", brows="raised")
    o, _, _ = gang(cv, "DANNY", 780, 1860 + breathe(t), 840, -1, t, arms=((150, 120), (40, 90)), rest="grin")
    money_bag(cv, o[0][0] - 40, o[0][1] + 60, s=1.0)


def car_bg(cv):
    night_sky(cv, ground=1500, moon=(860, 240), seed=12)
    cv.vgrad((0, 1500, W, H), (60, 60, 70), (30, 30, 36))
    cv.rrect(60, 760, 1020, 1640, 120, fill=(230, 230, 236), w=8)       # big white car, from the side
    cv.rrect(140, 820, 940, 1260, 60, fill=(120, 150, 180), w=6)        # windows
    cv.line([(540, 820), (540, 1260)], w=10)
    for x in (260, 820):
        cv.circle(x, 1640, 110, fill=(30, 30, 34), w=6)
        cv.circle(x, 1640, 50, fill=(160, 160, 170), w=4)


def car_act(cv, t, d):
    gang(cv, "TERRY", 340, 1340 + breathe(t), 640, 1, t, sit=True, arms=((-30, -60) if Dg.speaking("TERRY", t) else (40, 10), (90, 85)),
         rest="grin", brows="raised")
    gang(cv, "DANNY", 740, 1340 + breathe(t, 1) + 6 * abs(math.sin(t * 9)) * Dg.speaking("TERRY", t), 640, -1, t, sit=True,
         arms=((140, 160), (90, 85)), rest="grin")
    bug = t > Dg.at("NARRATOR", 0, 0.2)
    if bug:
        s = pop(t, Dg.at("NARRATOR", 0, 0.2))
        cv.glow(540, 1400, 160 * s, (255, 60, 60), 150)
        cv.rrect(500, 1370, 580, 1430, 12, fill=(30, 30, 34), w=4)
        cv.circle(540, 1400, 12, fill=(255, 50, 50) if (t % 0.6) < 0.3 else (120, 30, 30), out=None)
        for k in range(3):
            cv.arc(540, 1400, 60 + 30 * k + 10 * math.sin(t * 8), 200, 340, w=5, c=(255, 120, 120))
        tag(cv, 540, 560, s, "POLICE MICROPHONE", 50)


def kitchen_bg(cv):
    room(cv, floor_y=FLOOR, seed=14, wall0=(200, 190, 150), wall1=(230, 220, 180), floor0=(170, 150, 120), floor1=(110, 96, 80))
    window(cv, 120, 300, 480, 680, night=False)
    cv.rect(640, 300, 960, 1400, fill=(150, 100, 60), w=6)             # door
    table_desk(cv, 80, 560, 1420, 1700, color=(150, 110, 70))


def arrest_act(cv, t, d):
    burst = ease(t / 0.5)
    cv.poly([(640, 300), (640 + 200 * burst, 260), (640 + 200 * burst, 1440), (640, 1400)], fill=(150, 100, 60), w=6)
    cv.rect(640, 300, 960, 1400, fill=(250, 240, 210) if burst else (150, 100, 60), w=6)
    gang(cv, "DETECTIVE", 820, 1860 + breathe(t), 860, -1, t, arms=((-160, -170) if Dg.speaking("DETECTIVE", t) else (170, 190), (80, 85)),
         brows="angry", rest="flat")
    police(cv, 1020, 1860, h=820, face=-1, mouth="flat", brows="angry", wink=blink(t))
    o, head, r = gang(cv, "TERRY", 300, 1860 + (3 * math.sin(t * 30) if t < Dg.at("TERRY", 0) else breathe(t)), 820, 1, t, cap=False,
                      arms=((-120, -150), (-60, -30)), brows="worried", rest="o", sweat=True,
                      **dict(coat=(200, 140, 170), long_coat=True))      # pink dressing gown
    cv.rect(160, 1400, 300, 1420, fill=(240, 240, 236), w=3)           # plate
    cv.rrect(190, 1360, 260, 1404, 10, fill=(210, 160, 90), w=3)       # toast
    if Dg.speaking("TERRY", t):
        cv.circle(225, 1340, 6, fill=(250, 240, 200), out=None)


def end_bg(cv):
    en.follow_bg(cv)


def end_act(cv, t, d):
    follow_char(cv, t, lambda cv, t: gang(cv, "BRIAN", 540, 1820 + breathe(t), 1000, 0, t,
                                          arms=((-120 + 10 * math.sin(t * 3), -150), (40, 90)), brows="raised", rest="grin"))
    bars(cv, 120, 1000, 960, 1700, n=6, c=(70, 74, 84))
    comments(cv, t)


SCENES = {
    "pub": (pub_bg, pub_act), "lift": (lift_bg, lift_act), "drill": (vault_room_bg, drill_act),
    "cabinet": (vault_room_bg, cabinet_act), "follow": (follow_bg, follow_act), "again": (vault_room_bg, again_act),
    "loot": (loot_bg, loot_act), "car": (car_bg, car_act), "arrest": (kitchen_bg, arrest_act), "end": (end_bg, end_act),
}
VIG = {"follow": 0.4, "end": 0.4, "lift": 0.6, "car": 0.55}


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
