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
    "URZUA": dict(glasses=False, scarf=False, hair=False, coat=(230, 120, 40), mustache=True),
    "MARIO": dict(glasses=False, scarf=False, hair=False, coat=(240, 150, 40)),
    "MINER": dict(glasses=False, scarf=False, hair=False, coat=(220, 110, 50)),
    "DRILLER": dict(glasses=False, scarf=False, hair=False, coat=(60, 90, 150)),
    "RESCUER": dict(glasses=True, scarf=False, hair=False, coat=(200, 60, 50)),
}
HAT = {"URZUA": (245, 245, 240), "MARIO": (250, 200, 40), "MINER": (250, 200, 40), "DRILLER": (250, 250, 250), "RESCUER": (250, 250, 250)}


def miner(cv, who, x, gy, h, face, t, lamp=False, dirt=False, **kw):
    o, head, r = person(cv, who, x, gy, h, face, t, **dict(LOOK[who], **kw))
    hx, hy = head
    if lamp:
        f = face if face else 1
        cv.poly([(hx + f * 0.2 * r, hy - 0.8 * r), (hx + f * 6 * r, hy - 2.2 * r), (hx + f * 6 * r, hy + 1.2 * r)], fill=(255, 240, 180, 40), out=None)
    cv.chord([hx - 1.05 * r, hy - 1.45 * r, hx + 1.05 * r, hy - 0.05 * r], 180, 360, fill=HAT[who], w=4)   # hard hat
    cv.rrect(hx - 1.25 * r, hy - 0.82 * r, hx + 1.25 * r, hy - 0.65 * r, 0.08 * r, fill=HAT[who], w=3)
    if who in ("URZUA", "MARIO", "MINER"):
        cv.circle(hx + 0.15 * r * (face or 0), hy - 1.05 * r, 0.22 * r, fill=(255, 250, 200), w=3)   # head lamp
        if dirt:
            for dx, dy in ((-0.5, 0.45), (0.55, 0.6), (0.1, 0.75)):
                cv.circle(hx + dx * r, hy + dy * r, 0.09 * r, fill=(90, 80, 70, 120), out=None)
    return o, head, r


def small_miner(cv, x, gy, h, face, t, k=0, sit=True):
    o, head, r = character(cv, x, gy + 3 * math.sin(t * 1.5 + k), h=h, face=face, sit=sit, mouth="flat", brows="worried",
                           wink=blink(t, 2.5, k * 0.4), glasses=False, scarf=False, hair=False, coat=(200, 110, 60), arms=((100, 95), (80, 85)))
    hx, hy = head
    cv.chord([hx - 1.05 * r, hy - 1.45 * r, hx + 1.05 * r, hy - 0.05 * r], 180, 360, fill=(250, 200, 40), w=3)
    cv.rrect(hx - 1.25 * r, hy - 0.82 * r, hx + 1.25 * r, hy - 0.65 * r, 0.08 * r, fill=(250, 200, 40), w=2)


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


def rock_tunnel(cv, seed=1, light=1.0):
    cv.vgrad((0, 0, W, H), (int(70 * light), int(54 * light), int(42 * light)), (int(34 * light), int(26 * light), int(22 * light)))
    rnd = random.Random(seed)
    for _ in range(40):
        x, y, s = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(30, 90)
        cv.poly([(x, y - s), (x + s, y - s * 0.3), (x + s * 0.6, y + s * 0.8), (x - s * 0.7, y + s * 0.6)],
                fill=(int(90 * light), int(72 * light), int(58 * light), 120), out=None)
    cv.vgrad((0, 1500, W, H), (int(80 * light), int(66 * light), int(52 * light)), (int(46 * light), int(36 * light), int(30 * light)))


def timber(cv, x, top=500, bot=1500):
    wd = (120, 84, 50)
    cv.rect(x - 30, top, x + 30, bot, fill=wd, w=5)


def bulb(cv, x, y, t, on=True):
    cv.line([(x, y - 80), (x, y)], w=3)
    if on:
        cv.glow(x, y + 20, 200, (255, 220, 140), 110 + int(15 * math.sin(t * 7)))
    cv.circle(x, y + 20, 22, fill=(255, 236, 170) if on else (90, 90, 80), w=3)


def chile_flag(cv, x, y, w, t=0.0):
    h = w * 0.66
    wv = 8 * math.sin(t * 3)
    cv.line([(x, y - 20), (x, y + h * 2.4)], w=6, c=(80, 80, 80))
    cv.poly([(x, y), (x + w, y + wv), (x + w, y + h / 2 + wv), (x, y + h / 2)], fill=(250, 250, 250), w=3)
    cv.poly([(x, y + h / 2), (x + w, y + h / 2 + wv), (x + w, y + h + wv), (x, y + h)], fill=(214, 40, 50), w=3)
    cv.rect(x, y, x + h / 2, y + h / 2, fill=(20, 60, 160), w=3)
    sx, sy, sr = x + h / 4, y + h / 4, h / 8
    cv.poly([(sx + sr * math.cos(math.pi / 2 + k * math.pi * 4 / 5), sy - sr * math.sin(math.pi / 2 + k * math.pi * 4 / 5)) for k in range(5)],
            fill=(255, 255, 255), out=None)


def desert(cv):
    cv.vgrad((0, 0, W, 900), (110, 170, 230), (240, 220, 190))
    cv.poly([(0, 900), (200, 720), (420, 860), (700, 660), (1080, 880), (1080, 900)], fill=(170, 120, 90), w=4)
    cv.vgrad((0, 900, W, H), (200, 160, 120), (150, 110, 80))


def capsule(cv, x, y, s=1.0, door=0.0):
    """The Phoenix rescue capsule: a slim cylinder, white with red and blue bands."""
    cv.rrect(x - 70 * s, y - 380 * s, x + 70 * s, y, 30 * s, fill=(245, 245, 245), w=5)
    cv.rect(x - 70 * s, y - 300 * s, x + 70 * s, y - 270 * s, fill=(214, 40, 50), out=None)
    cv.rect(x - 70 * s, y - 110 * s, x + 70 * s, y - 80 * s, fill=(20, 60, 160), out=None)
    cv.rrect(x - 70 * s, y - 380 * s, x + 70 * s, y, 30 * s, fill=None, w=5)
    for wx in (x - 85 * s, x + 75 * s):
        cv.circle(wx + 5 * s, y - 330 * s, 10 * s, fill=(60, 60, 60), out=None)
        cv.circle(wx + 5 * s, y - 40 * s, 10 * s, fill=(60, 60, 60), out=None)
    if door:
        cv.rect(x - 50 * s, y - 250 * s, x + 50 * s, y - 130 * s, fill=(40, 40, 46), w=3)


def counter(cv, x, y, label, n, col=(255, 220, 80)):
    cv.rrect(x - 170, y - 70, x + 170, y + 70, 24, fill=(20, 20, 24, 220), w=4)
    text(cv, x, y - 30, label, 34, color=(220, 220, 220))
    text(cv, x, y + 22, str(n), 64, color=col)


# ---------- scenes ----------
def shift_bg(cv):
    rock_tunnel(cv, 1)
    for x in (120, 960):
        timber(cv, x)
    cv.rect(60, 470, 1020, 530, fill=(120, 84, 50), w=5)


def shift_act(cv, t, d):
    for x in (300, 780):
        bulb(cv, x, 600, t)
    if t > d * 0.5:   # dust falling: the mountain groans
        rnd = random.Random(int(t * 10))
        for _ in range(14):
            cv.circle(rnd.uniform(100, 980), 540 + ((t * 300 + rnd.uniform(0, 600)) % 700), rnd.uniform(3, 7), fill=(170, 150, 120), out=None)
    walking = t < 2
    lg, ar, bob = walk(t)
    miner(cv, "MARIO", 260 + 100 * ease(t / 2), 1870 + (bob if walking else 0), 780, 1, t, lamp=True, legs=lg if walking else None,
          arms=((-150, -170) if Dg.speaking("MARIO", t) else (100, 95), (80, 85)),
          rest="grin", brows="raised")
    miner(cv, "URZUA", 780, 1870 + breathe(t), 820, -1, t, lamp=True, arms=((-60, -100) if Dg.speaking("URZUA", t) else (100, 95), (80, 85)),
          rest="flat", brows="worried", look=(0, -1) if t > d * 0.5 else (0, 0))


def collapse_bg(cv):
    rock_tunnel(cv, 2, light=0.8)


def collapse_act(cv, t, d):
    shake = 18 * math.sin(t * 55) * max(0, 1 - t / 1.6)
    u = ease(clamp(t / 1.2))
    rnd = random.Random(5)
    for k in range(18):   # the falling rock wall
        x = rnd.uniform(-40, 1120)
        y1 = rnd.uniform(300, 1100)
        s = rnd.uniform(90, 200)
        y = -200 + (y1 + 200) * u
        cv.poly([(x + shake, y - s), (x + s + shake, y - s * 0.3), (x + s * 0.6 + shake, y + s * 0.7), (x - s * 0.8 + shake, y + s * 0.5)],
                fill=(110, 90, 72), w=5)
    if t < 2:
        cv.glow(540, 800, 600, (200, 180, 150), int(200 * (1 - t / 2)))
        text(cv, 540 + shake, 450, "BOOM!", 150 * pop(t, 0.1), color=(255, 200, 80), stroke=8, stroke_color=(40, 20, 10))
    bulb(cv, 540 + shake, 220, t, on=(t % 0.5) < 0.35)
    miner(cv, "MINER", 280 - shake, 1870, 800, 1, t, lamp=True, arms=((-120, -150), (-60, -30)), rest="o", brows="worried", sweat=True)
    go = t > Dg.at("URZUA", 0) - 0.2
    miner(cv, "URZUA", 790 + shake, 1870, 820, -1, t, lamp=True, arms=((-160, -150), (100, 95)) if go else ((100, 95), (80, 85)),
          rest="flat", brows="angry")
    rnd = random.Random(int(t * 12))
    for _ in range(30):
        cv.circle(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(6, 30), fill=(160, 140, 115, 90), out=None)


def shelter_bg(cv):
    rock_tunnel(cv, 3, light=0.75)
    cv.rect(0, 1300, W, 1340, fill=(120, 84, 50), w=4)   # bench
    for x in (100, 980):
        cv.rect(x, 1340, x + 30, 1500, fill=(110, 76, 46), w=3)


def food_act(cv, t, d):
    bulb(cv, 540, 300, t)
    for k, x in enumerate((90, 230, 850, 990)):
        small_miner(cv, x, 1320, 420, 1 if x < 540 else -1, t, k)
    s = pop(t, 0.6)
    cv.rect(450, 900, 630, 990, fill=(190, 190, 200), w=5)   # a tiny can of tuna
    cv.ell(540, 900, 90, 30, fill=(210, 210, 220), w=5)
    text(cv, 540, 955, "TUNA", 36, color=(40, 60, 140))
    cv.line([(660, 960), (740, 870)], w=10, c=(210, 210, 220))   # a spoon
    cv.ell(752, 858, 28, 16, fill=(210, 210, 220), w=3)
    if s:
        text(cv, 540, 800, "× 2 SPOONS", 54 * s, color=(255, 220, 80), stroke=4, stroke_color=(30, 20, 10))
    miner(cv, "URZUA", 270, 1880 + breathe(t), 780, 1, t, arms=((-20, 10) if Dg.speaking("URZUA", t) else (100, 95), (80, 85)), rest="flat")
    miner(cv, "MARIO", 820, 1880 + breathe(t, 1), 760, -1, t,
          arms=((-150, -170), (-150, -170)) if Dg.speaking("MARIO", t) else ((100, 95), (80, 85)), rest="grin", brows="raised")
    text(cv, 540, 560, "33 MEN", 120, color=(255, 255, 255, 60))


def drills_bg(cv):
    desert(cv)
    cv.vgrad((0, 1100, W, H), (150, 110, 80), (90, 64, 48))   # cut-away of the ground
    for y in (1250, 1450, 1650, 1850):
        cv.line([(0, y), (W, y + 30)], w=3, c=(110, 80, 60))


def drills_act(cv, t, d):
    day = 1 + int(16 * clamp(t / (d - 0.6)))
    for k, x in enumerate((180, 540, 900)):   # three drill rigs
        cv.poly([(x - 80, 1100), (x, 640), (x + 80, 1100)], fill=None, w=7, out=(200, 60, 40))
        cv.line([(x - 40, 870), (x + 40, 870)], w=5, c=(200, 60, 40))
        depth = 1100 + (500 + 250 * k) * ((t / d + k * 0.3) % 1)
        cv.line([(x, 1100), (x + 40 * math.sin(k + 1), depth)], w=10, c=(70, 70, 76))
        cv.circle(x + 40 * math.sin(k + 1), depth, 14, fill=(160, 160, 170), w=3)
    counter(cv, 540, 470, "DAY", day)
    if t > Dg.at("DRILLER", 0) - 0.3:
        miner(cv, "DRILLER", 820, 1100 + 120, 600, -1, t, arms=((40, 60), (-60, -30)), rest="flat", brows="worried")
        text(cv, 300, 1180, "NOTHING…", 60, color=(255, 255, 255), stroke=4, stroke_color=(40, 20, 10))


def follow_bg(cv):
    en.follow_bg(cv)


def follow_act(cv, t, d):
    follow_char(cv, t, lambda cv, t: miner(cv, "MARIO", 540, 1820, 980, 0, t,
                                           arms=((-120 + 10 * math.sin(t * 3), -150), (40, 90)), brows="raised", rest="grin"))


def note_bg(cv):
    rock_tunnel(cv, 4, light=0.75)


def note_act(cv, t, d):
    t_up = Dg.at("DRILLER", 0) - 0.4
    if t < t_up:   # down in the shelter: the drill bit breaks through the ceiling
        u = ease(clamp(t / 0.8))
        bulb(cv, 860, 300, t)
        cv.line([(400, -20), (400, 200 + 420 * u)], w=26, c=(80, 80, 86))
        cv.circle(400, 200 + 420 * u, 30, fill=(170, 170, 176), w=4)
        if u < 1:
            for k in range(10):
                cv.circle(400 + 120 * math.cos(k + t * 9), 260 + 60 * math.sin(k * 2 + t * 9), 10, fill=(160, 140, 115), out=None)
        tied = t > Dg.at("URZUA", 0) + 0.6
        if tied:
            cv.rect(420, 560, 520, 640, fill=(250, 250, 240), w=3)
            cv.line([(400, 580), (420, 590)], w=4, c=(220, 40, 40))
        miner(cv, "MINER", 220, 1880, 780, 1, t, arms=((-150, -170), (-120, -150)), rest="grin", brows="raised")
        miner(cv, "URZUA", 760, 1880, 820, -1, t, arms=((-60, -100) if Dg.speaking("URZUA", t) else (100, 95), (80, 85)),
              rest="grin", brows="raised")
    else:   # up on the surface: the note
        desert(cv)
        u = ease(clamp((t - t_up) / 0.6))
        cv.rrect(170, 500 + 300 * (1 - u), 910, 1000 + 300 * (1 - u), 20, fill=(250, 250, 240), w=6)
        y0 = 500 + 300 * (1 - u)
        for k, line in enumerate(("Estamos bien", "en el refugio", "los 33")):
            text(cv, 540, y0 + 110 + 120 * k, line, 80, color=(200, 30, 30))
        miner(cv, "DRILLER", 300, 1880, 820, 1, t, arms=((-150, -170), (-150, -170)), rest="grin", brows="raised")
        miner(cv, "RESCUER", 800, 1880, 800, -1, t, arms=((-150, -170), (-150, -170)), rest="grin", brows="raised")


def wait_bg(cv):
    shelter_bg(cv)


def wait_act(cv, t, d):
    day = 17 + int(52 * clamp(t / (d - 0.6)))
    counter(cv, 820, 280, "DAY", day)
    bulb(cv, 220, 220, t)
    cv.rect(500, -10, 560, 520, fill=(90, 90, 96), w=4)   # the supply pipe
    u = (t * 0.5) % 1
    y = -200 + 900 * u
    cv.rrect(505, y, 555, y + 220, 20, fill=(230, 120, 40), w=4)   # a supply tube coming down
    items = [(lambda cv, x, y: (cv.rect(x - 40, y - 30, x + 40, y + 30, fill=(250, 250, 240), w=3),
                                cv.line([(x - 40, y - 30), (x, y), (x + 40, y - 30)], w=3))),
             (lambda cv, x, y: (cv.circle(x, y, 36, fill=(250, 250, 250), w=4), cv.circle(x, y, 12, fill=(30, 30, 30), out=None))),
             (lambda cv, x, y: (cv.rrect(x - 22, y - 50, x + 22, y + 40, 10, fill=(80, 160, 220), w=3)))]
    for k, f in enumerate(items):
        if t > 0.8 + k * 0.9:
            f(cv, 440 + 120 * k, 1250)
    cv.rect(700, 560, 980, 760, fill=(30, 30, 34), w=5)   # little TV with football
    cv.rect(720, 580, 960, 740, fill=(60, 140, 70), out=None)
    cv.circle(760 + 160 * ((t * 0.4) % 1), 660, 10, fill=(255, 255, 255), out=None)
    miner(cv, "MARIO", 300, 1880 + breathe(t), 760, 1, t,
          arms=((-150, -170), (-150, -170)) if Dg.speaking("MARIO", t) else ((100, 95), (80, 85)), rest="grin", brows="raised")
    miner(cv, "URZUA", 820, 1880 + breathe(t, 1), 780, -1, t, arms=((-60, -100) if Dg.speaking("URZUA", t) else (100, 95), (80, 85)),
          rest="smile")


def capsule_bg(cv):
    cv.vgrad((0, 0, W, 1200), (14, 18, 40), (50, 46, 70))
    rnd = random.Random(8)
    for _ in range(60):
        cv.circle(rnd.uniform(0, W), rnd.uniform(0, 700), rnd.uniform(1.5, 3.5), fill=(255, 255, 255, rnd.randint(120, 240)), out=None)
    cv.vgrad((0, 1200, W, H), (120, 100, 80), (70, 56, 44))
    for x in (150, 930):   # flood lights
        cv.glow(x, 500, 300, (255, 240, 200), 90)
        cv.line([(x, 500), (x, 1200)], w=8, c=(60, 60, 66))
        cv.rect(x - 40, 470, x + 40, 520, fill=(255, 250, 220), w=4)
    cv.poly([(380, 1200), (540, 420), (700, 1200)], fill=None, w=10, out=(200, 60, 40))   # winch tower
    cv.circle(540, 440, 40, fill=(80, 80, 86), w=5)


def capsule_act(cv, t, d):
    cv.line([(540, 440), (540, 820)], w=5, c=(60, 60, 66))
    capsule(cv, 540, 1200, s=1.0, door=1)
    chile_flag(cv, 40, 700, 200, t)
    miner(cv, "RESCUER", 860, 1880 + breathe(t), 760, -1, t, arms=((-60, -100) if Dg.speaking("RESCUER", t) else (100, 95), (80, 85)),
          rest="smile", brows="raised")
    me = t > Dg.at("MARIO", 0) - 0.2
    miner(cv, "MARIO", 260 + (60 * ease(clamp((t - Dg.at("MARIO", 0)) / 1.0)) if me else 0), 1880, 760, 1, t,
          arms=((-150, -170), (100, 95)) if me else ((100, 95), (80, 85)), rest="grin", brows="raised")


def out_bg(cv):
    capsule_bg(cv)


def out_act(cv, t, d):
    n = min(33, 1 + int(32 * clamp(t / (Dg.at("URZUA", 0) - 0.3))))
    u = ((t * 1.2) % 1) if n < 33 else 1.0
    cy = 1400 - 200 * ease(u)
    cv.line([(540, 440), (540, cy - 380)], w=5, c=(60, 60, 66))
    capsule(cv, 540, cy, door=1 if n == 33 else 0)
    cv.rect(0, 1200, W, H, fill=(110, 90, 72), out=None)
    counter(cv, 540, 200, "RESCUED", f"{n} / 33", col=(120, 230, 120) if n == 33 else (255, 220, 80))
    chile_flag(cv, 40, 700, 200, t)
    chile_flag(cv, 840, 700, 200, t + 1)
    if n == 33:
        cheer = 16 * abs(math.sin(t * 6))
        miner(cv, "URZUA", 540, 1880 - cheer, 820, 0, t, arms=((-150, -170), (-150, -170)), rest="grin", brows="raised")
        rnd = random.Random(int(t * 6))
        for _ in range(20):
            cv.circle(rnd.uniform(0, W), rnd.uniform(300, 1200), 8, fill=random.choice([(255, 220, 80), (214, 40, 50), (255, 255, 255)]), out=None)


def end_bg(cv):
    en.follow_bg(cv)


def end_act(cv, t, d):
    follow_char(cv, t, lambda cv, t: miner(cv, "URZUA", 540, 1820, 1000, 0, t,
                                           arms=((-120 + 10 * math.sin(t * 3), -150), (40, 90)), brows="raised", rest="grin"))
    comments(cv, t)


SCENES = {
    "shift": (shift_bg, shift_act), "collapse": (collapse_bg, collapse_act), "food": (shelter_bg, food_act),
    "drills": (drills_bg, drills_act), "follow": (follow_bg, follow_act), "note": (note_bg, note_act),
    "wait": (wait_bg, wait_act), "capsule": (capsule_bg, capsule_act), "out": (out_bg, out_act), "end": (end_bg, end_act),
}
VIG = {"follow": 0.4, "end": 0.4, "shift": 0.6, "collapse": 0.7, "food": 0.7, "note": 0.6, "wait": 0.6, "capsule": 0.45, "out": 0.4}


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
