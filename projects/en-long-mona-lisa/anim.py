"""Animated scenes of "The Mona Lisa theft" (dialogue only, 1920x1080). Every character's mouth follows its own voice
(../en-long-common/dialog.py reads audio/lines.json). Each scene = background drawn once + actors on every frame.
python3 anim.py N DUR OUT [--fade-in] [--fade-out] | still N T OUT | hook"""
import math
import os
import random
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
sys.path.insert(0, os.path.join(DIR, "..", "en-long-common"))

from wide import *  # noqa: E402,F401,F403
import wide  # noqa: E402
from anim_core import *  # noqa: E402,F401,F403
import dialog as Dg  # noqa: E402
import make_script as M  # noqa: E402

wide.setup(os.path.join(DIR, "images"))
Dg.auto(DIR)

FL = 880
GOLDF = (196, 150, 70)
RED_WALL = ((128, 44, 44), (96, 32, 34))
PAPERC = (246, 240, 222)


# ---------- talking ----------
def say(who, t, rest="smile"):
    return Dg.mouth(who, t, rest)


def tarms(who, t, face, rest=((80, 95), (100, 85)), amp=22):
    """Arms: one hand gestures while this character talks, rests otherwise."""
    if not Dg.speaking(who, t):
        return rest
    g = Dg.gesture(who, t, amp)
    if face >= 0:
        return ((-20 + g, -55 + 1.5 * g), rest[1])
    return (rest[0], (200 + g, 235 + 1.5 * g))


def bob(who, t):
    return Dg.nod(who, t) + breathe(t)


# ---------- characters ----------
def person(cv, who, x, gy, h, face, t, rest="smile", arms=None, **kw):
    look = dict(LOOKS[who])
    hat = look.pop("_hat", None)
    hair = look.pop("_hair", None)
    mth = kw.pop("mouth", None) or say(who, t, rest)
    wk = kw.pop("wink", None)
    if wk is None:
        wk = blink(t, 2.3 + 0.2 * (len(who) % 4))
    look.update(kw)
    o, head, r = character(cv, x, gy + bob(who, t), h=h, face=face, arms=arms or tarms(who, t, face), mouth=mth, wink=wk,
                           **look)
    if hair:
        long_hair(cv, head, r, color=hair)
    if hat == "cap":
        cap(cv, head, r, face=face, color=(70, 60, 50))
    elif hat == "kepi":
        cap(cv, head, r, face=face, color=(30, 36, 70))
    elif hat == "beret":
        cv.ell(head[0] + face * 0.1 * r, head[1] - 0.8 * r, 1.0 * r, 0.32 * r, fill=(40, 40, 46), w=4)
        cv.line([(head[0], head[1] - 1.1 * r), (head[0] + 0.1 * r, head[1] - 1.3 * r)], w=5)
    elif hat == "fedora":
        fedora(cv, head, r, color=(70, 66, 62))
    elif hat == "judge":
        cv.rect(head[0] - 0.8 * r, head[1] - 1.55 * r, head[0] + 0.8 * r, head[1] - 0.7 * r, fill=(20, 20, 24), w=4)
        cv.rect(head[0] - 0.8 * r, head[1] - 0.95 * r, head[0] + 0.8 * r, head[1] - 0.78 * r, fill=GOLDF, out=None)
    return o, head, r


SMOCK = (236, 234, 226)
LOOKS = {
    "VINCENZO": dict(glasses=False, scarf=False, coat=(96, 84, 72), mustache=True, _hat="cap"),
    "GUARD": dict(glasses=False, scarf=False, coat=(36, 44, 80), mustache=True, _hat="kepi"),
    "BEROUD": dict(glasses=True, scarf=True, coat=(150, 96, 64), _hat="beret"),
    "WORKER": dict(glasses=False, scarf=False, coat=SMOCK, long_coat=True, _hat="cap"),
    "PLUMBER": dict(glasses=False, scarf=False, coat=(64, 96, 146), mustache=True, _hat="cap"),
    "LEPINE": dict(glasses=False, scarf=False, coat=(30, 30, 36), long_coat=True, mustache=True, tophat=True),
    "COP": dict(glasses=False, scarf=False, coat=(40, 50, 96), _hat="kepi"),
    "BERTILLON": dict(glasses=True, scarf=False, coat=(110, 84, 64), long_coat=True, mustache=True),
    "NEWSBOY": dict(glasses=False, scarf=True, coat=(150, 116, 80), _hat="cap"),
    "WOMAN": dict(glasses=False, scarf=False, coat=(150, 70, 96), hair=False, _hair=(80, 50, 34)),
    "MAN": dict(glasses=False, scarf=False, coat=(90, 96, 106), _hat="fedora"),
    "APOLLINAIRE": dict(glasses=False, scarf=False, coat=(84, 104, 74)),
    "PICASSO": dict(glasses=False, scarf=False, coat=(40, 56, 110)),
    "GERI": dict(glasses=True, scarf=False, coat=(120, 90, 66), mustache=True),
    "POGGI": dict(glasses=True, scarf=False, coat=(52, 52, 60), long_coat=True, mustache=True),
    "JUDGE": dict(glasses=True, scarf=False, coat=(24, 24, 30), long_coat=True, _hat="judge"),
}


def vincenzo(cv, x, gy, h, face, t, smock=False, **kw):
    if smock:
        kw.setdefault("coat", SMOCK)
        kw.setdefault("long_coat", True)
    return person(cv, "VINCENZO", x, gy, h, face, t, **kw)


# ---------- props ----------
def mona(cv, x, y, s=1.0, frame=True, glow=0):
    """A simple drawing of the Mona Lisa (portrait panel, ~77 x 53)."""
    w, h = 110 * s, 160 * s
    if glow:
        cv.glow(x, y, 260 * s, (255, 220, 140), int(glow))
    if frame:
        cv.rect(x - w - 18 * s, y - h - 18 * s, x + w + 18 * s, y + h + 18 * s, fill=GOLDF, w=5 * s)
    cv.vgrad((x - w, y - h, x + w, y + h), (128, 140, 104), (64, 66, 44))
    cv.poly([(x - w, y - 0.2 * h), (x - 0.4 * w, y - 0.45 * h), (x + 0.3 * w, y - 0.3 * h), (x + w, y - 0.5 * h),
             (x + w, y + h), (x - w, y + h)], fill=(84, 92, 62), out=None)
    cv.poly([(x - 0.85 * w, y + h), (x - 0.55 * w, y + 0.1 * h), (x + 0.55 * w, y + 0.1 * h), (x + 0.85 * w, y + h)],
            fill=(46, 36, 26), out=None)
    cv.ell(x, y - 0.35 * h, 0.5 * w, 0.42 * h, fill=(40, 28, 20), out=None)
    cv.ell(x, y - 0.38 * h, 0.32 * w, 0.3 * h, fill=(214, 182, 132), out=None)
    cv.ell(x - 0.1 * w, y - 0.43 * h, 0.04 * w, 0.025 * h, fill=(60, 40, 30), out=None)
    cv.ell(x + 0.1 * w, y - 0.43 * h, 0.04 * w, 0.025 * h, fill=(60, 40, 30), out=None)
    cv.arc(x, y - 0.36 * h, 0.1 * w, 30, 150, w=2.5 * s, c=(120, 70, 50))
    cv.poly([(x - 0.2 * w, y + 0.0 * h), (x + 0.2 * w, y + 0.0 * h), (x + 0.1 * w, y + 0.12 * h), (x - 0.1 * w, y + 0.12 * h)],
            fill=(206, 172, 124), out=None)
    cv.ell(x - 0.05 * w, y + 0.55 * h, 0.35 * w, 0.09 * h, fill=(214, 182, 132), out=None)
    cv.rect(x - w, y - h, x + w, y + h, fill=None, w=3 * s)


def mona_back(cv, x, y, s=1.0):
    w, h = 110 * s, 160 * s
    cv.rect(x - w, y - h, x + w, y + h, fill=(150, 112, 70), w=5 * s)
    for k in range(6):
        cv.line([(x - w + 10 * s, y - h + (k + 1) * 2 * h / 7), (x + w - 10 * s, y - h + (k + 1) * 2 * h / 7 + 6 * s)], w=2 * s,
                c=(120, 86, 52))
    cv.line([(x - 0.2 * w, y - h), (x - 0.15 * w, y - 0.3 * h), (x - 0.25 * w, y + 0.2 * h)], w=4 * s, c=(70, 46, 28))


def hooks(cv, x, y, s=1.0):
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        cv.circle(x + dx * 125 * s, y + dy * 175 * s, 9 * s, fill=(60, 60, 66), w=3)
        cv.line([(x + dx * 125 * s, y + dy * 175 * s), (x + dx * 110 * s, y + dy * 175 * s)], w=6 * s, c=(60, 60, 66))


def painting(cv, x, y, w, h, seed=0):
    rnd = random.Random(seed)
    cv.rect(x - w / 2 - 14, y - h / 2 - 14, x + w / 2 + 14, y + h / 2 + 14, fill=GOLDF, w=4)
    c0 = rnd.choice([(120, 150, 190), (190, 150, 100), (90, 120, 90), (150, 110, 140)])
    cv.vgrad((x - w / 2, y - h / 2, x + w / 2, y + h / 2), c0, tuple(max(0, c - 70) for c in c0))
    for _ in range(3):
        px, py = rnd.uniform(x - w / 3, x + w / 3), rnd.uniform(y, y + h / 3)
        cv.ell(px, py, rnd.uniform(14, 40), rnd.uniform(14, 40), fill=tuple(rnd.randint(40, 200) for _ in range(3)), out=None)


def gallery_bg(cv, state="full", seed=1, wall=RED_WALL):
    cv.vgrad((0, 0, W, FL), *wall)
    cv.rect(0, 0, W, 70, fill=(230, 214, 170), w=4)
    cv.rect(0, FL - 120, W, FL, fill=(90, 50, 40), w=4)
    cv.vgrad((0, FL, W, H), (150, 104, 66), (96, 64, 40))
    for k in range(-8, 9):
        cv.line([(960 + k * 130, FL), (960 + k * 260, H)], w=3, c=(80, 50, 30, 120))
    cv.line([(0, FL), (W, FL)], w=8, c=(60, 34, 26))
    rnd = random.Random(seed)
    for x in (180, 470, 1450, 1740):
        painting(cv, x, rnd.uniform(380, 440), rnd.uniform(180, 240), rnd.uniform(220, 300), seed=rnd.randint(0, 99))
    if state == "full":
        mona(cv, 960, 420, 1.25)
    elif state == "hooks":
        cv.rect(960 - 160, 420 - 222, 960 + 160, 420 + 222, fill=(118, 40, 40), out=None)
        hooks(cv, 960, 420, 1.25)


def paris_bg(cv, sky=((150, 190, 230), (230, 225, 210)), night=False, seed=2):
    cv.vgrad((0, 0, W, FL), *sky)
    rnd = random.Random(seed)
    x = -40
    while x < W:
        w = rnd.uniform(300, 420)
        top = rnd.uniform(160, 300)
        col = (214, 196, 160) if not night else (60, 58, 70)
        cv.rect(x, top, x + w, FL, fill=col, w=5)
        cv.poly([(x - 10, top), (x + w + 10, top), (x + w - 30, top - 70), (x + 30, top - 70)], fill=(90, 100, 116), w=4)
        for wy in range(int(top) + 50, FL - 160, 130):
            for wx in range(int(x) + 40, int(x + w) - 60, 95):
                lit = (250, 220, 140) if night and rnd.random() < 0.5 else (120, 140, 160)
                cv.rect(wx, wy, wx + 52, wy + 80, fill=lit, w=3)
        cv.rect(x, FL - 150, x + w, FL, fill=tuple(c - 30 for c in col), w=4)
        x += w + 8
    cv.vgrad((0, FL, W, H), (130, 126, 120), (84, 80, 78))
    for y in range(FL + 30, H, 46):
        for xx in range(-40 + (y // 46 % 2) * 40, W, 80):
            cv.rrect(xx, y, xx + 72, y + 38, 10, fill=None, w=2)
    cv.line([(0, FL), (W, FL)], w=8, c=(60, 56, 54))


def room_bg(cv, night=False, wall=((170, 150, 120), (130, 110, 90))):
    w0, w1 = wall if not night else ((60, 56, 70), (36, 34, 46))
    room(cv, FL, 4, wall0=w0, wall1=w1, floor0=(120, 90, 70) if not night else (60, 46, 40), floor1=(70, 50, 40) if not night else (30, 24, 22))
    sky = ((120, 170, 220), (200, 220, 240)) if not night else ((10, 14, 34), (30, 36, 70))
    cv.rect(220, 200, 520, 520, fill=None, w=10)
    cv.vgrad((230, 210, 510, 510), *sky)
    if night:
        cv.circle(440, 290, 34, fill=(240, 236, 210), out=None)
    cv.line([(370, 200), (370, 520)], w=8)
    cv.line([(220, 360), (520, 360)], w=8)


def bed(cv, x0, x1, top=700):
    cv.rect(x0, top, x1, top + 70, fill=(220, 214, 200), w=5)
    cv.rect(x0 + 40, top - 40, x0 + 220, top + 10, fill=(240, 236, 226), w=4)
    cv.rect(x0 - 20, top - 160, x0 + 10, FL, fill=(110, 76, 54), w=4)
    cv.rect(x1 - 10, top - 60, x1 + 20, FL, fill=(110, 76, 54), w=4)
    cv.rect(x0, top + 70, x1, top + 90, fill=(110, 76, 54), w=4)


def trunk(cv, x, y, s=1.0, open_=0.0, glow=0):
    w, h = 210 * s, 120 * s
    if glow:
        cv.glow(x, y - h, 260 * s, (255, 220, 140), int(glow))
    cv.rrect(x - w, y - h, x + w, y, 12 * s, fill=(120, 80, 50), w=5 * s)
    for dx in (-0.6, 0.6):
        cv.rect(x + dx * w - 12 * s, y - h, x + dx * w + 12 * s, y, fill=(80, 54, 34), w=3 * s)
    if open_ > 0:
        lid = h * 0.9 * (1 - open_)
        cv.rect(x - w, y - h - 140 * s * open_ - lid * 0.1, x + w, y - h, fill=(100, 66, 40), w=5 * s)
        cv.rect(x - w + 14 * s, y - h, x + w - 14 * s, y - h + 16 * s, fill=(40, 26, 18), out=None)
    else:
        cv.rrect(x - w - 6 * s, y - h - 36 * s, x + w + 6 * s, y - h + 8 * s, 14 * s, fill=(100, 66, 40), w=5 * s)
    cv.rect(x - 16 * s, y - h - 6 * s, x + 16 * s, y - h + 26 * s, fill=GOLDF, w=3 * s)


def door(cv, x, gy, open_=0.0, handle=True, light=(255, 236, 190)):
    w, h = 220, 480
    cv.rect(x - w / 2 - 20, gy - h - 20, x + w / 2 + 20, gy, fill=(80, 60, 46), w=5)
    if open_ > 0:
        cv.rect(x - w / 2, gy - h, x + w / 2, gy, fill=light, out=None)
        cv.glow(x, gy - h / 2, 360, light, int(120 * open_))
    ww = w * (1 - 0.85 * open_)
    cv.rect(x - w / 2, gy - h, x - w / 2 + ww, gy, fill=(130, 96, 70), w=5)
    if open_ < 0.3:
        cv.rect(x - w / 2 + 24, gy - h + 30, x + w / 2 - 24, gy - h / 2 - 20, fill=None, w=3)
        cv.rect(x - w / 2 + 24, gy - h / 2 + 20, x + w / 2 - 24, gy - 30, fill=None, w=3)
        if handle:
            cv.circle(x + w / 2 - 34, gy - h / 2, 14, fill=GOLDF, w=3)
        else:
            cv.circle(x + w / 2 - 34, gy - h / 2, 9, fill=(20, 16, 14), out=None)


def office_bg(cv, seed=3):
    room(cv, FL, seed, wall0=(110, 104, 92), wall1=(150, 140, 120), floor0=(110, 84, 64), floor1=(60, 44, 36))
    cv.rect(1300, 150, 1700, 450, fill=(230, 224, 200), w=6)
    for k in range(5):
        cv.line([(1340, 200 + k * 50), (1640 - (k % 2) * 80, 200 + k * 50)], w=5, c=(90, 90, 100))
    table_desk(cv, 640, 1280, 720, FL, color=(110, 80, 60))


def shop_bg(cv):
    room(cv, FL, 6, wall0=(140, 110, 80), wall1=(180, 150, 110))
    cv.rect(140, 160, 640, 560, fill=None, w=10)
    cv.vgrad((150, 170, 630, 550), (150, 190, 230), (230, 220, 200))
    cv.ell(390, 470, 110, 90, fill=(200, 110, 70), w=4)  # the cathedral dome of Florence
    cv.rect(300, 470, 480, 550, fill=(220, 200, 170), w=4)
    cv.line([(390, 380), (390, 350)], w=6)
    for x, y in ((900, 300), (1180, 280), (1460, 320), (1700, 300)):
        painting(cv, x, y, 180, 200, seed=x)
    table_desk(cv, 760, 1300, 700, FL, color=(120, 86, 60))


def court_bg(cv):
    room(cv, FL, 7, wall0=(120, 96, 70), wall1=(160, 130, 96))
    cv.rect(560, 300, 1360, 560, fill=(110, 76, 50), w=6)
    cv.rect(560, 300, 1360, 330, fill=(140, 100, 66), w=4)
    for x in (300, 1620):
        cv.rect(x - 60, 120, x + 60, 700, fill=(150, 30, 40), w=5)
    cv.circle(960, 160, 70, fill=GOLDF, w=5)
    text(cv, 960, 164, "§", 70, color=OUT)


def cell_bars(cv, x0, x1, y0=200, y1=FL):
    for x in range(x0, x1 + 1, 70):
        cv.rect(x - 9, y0, x + 9, y1, fill=(70, 74, 84), w=3)
    cv.rect(x0 - 12, y0, x1 + 12, y0 + 24, fill=(70, 74, 84), w=3)


def tag(cv, x, y, s, label, size=44, fill=GOLD):
    if not s:
        return
    w = (len(label) * size * 0.34 + 40) * s
    cv.rrect(x - w, y - 44 * s, x + w, y + 44 * s, 16, fill=fill, w=4)
    text(cv, x, y + 2, label, size * s, color=OUT)


def thought(cv, x, y, s, label, size=40):
    if not s:
        return
    bubble(cv, x, y, (len(label) * size * 0.62 + 80) * s, 120 * s, label if s > 0.9 else "", size=size, tail=(1, 1))


def crowd(cv, t, y=FL + 40, n=14, seed=3, x0=60, x1=1860, s=1.0, phones=False):
    """Visitors seen from behind, a row in the foreground (big, bottom of the frame)."""
    y, s, n = H + 40, 3.0, max(7, n * 2 // 3)
    rnd = random.Random(seed)
    for k in range(n):
        x = x0 + (x1 - x0) * (k + 0.5) / n + rnd.uniform(-30, 30)
        col = tuple(rnd.randint(60, 160) for _ in range(3))
        mini_person(cv, x, y + rnd.uniform(-10, 20) + 3 * math.sin(t * 2 + k), s=s * rnd.uniform(0.9, 1.1), color=col)
        if phones:
            px, py = x + 34 * s, y - 128 * s
            cv.line([(x + 16 * s, y - 60 * s), (px, py + 10 * s)], w=4 * s)
            cv.rrect(px - 14 * s, py - 24 * s, px + 14 * s, py + 24 * s, 4 * s, fill=(30, 30, 36), w=3)
            if (t * 1.3 + k * 0.53) % 1.6 < 0.1:
                cv.glow(px, py, 120, (255, 255, 255), 230)


def walk_to(t, t0, t1, x0, x1):
    u = clamp((t - t0) / max(0.01, t1 - t0))
    return lerp(x0, x1, ease(u)), 0.01 < u < 0.99


def walker(cv, who, t, t0, t1, x0, x1, gy, h, face=None, **kw):
    x, moving = walk_to(t, t0, t1, x0, x1)
    f = face if face is not None else (1 if x1 > x0 else -1)
    if moving:
        legs, arms, b = walk(t)
        return person(cv, who, x, gy + b, h, f if not moving else (1 if x1 > x0 else -1), t, legs=legs,
                      arms=kw.pop("arms", None) or arms, **kw), x
    return person(cv, who, x, gy, h, f, t, **kw), x


# ============ COLD OPEN ============
def empty_wall_bg(cv):
    gallery_bg(cv, "hooks")
    cv.line([(1560, FL + 60), (1660, 520), (1760, FL + 60)], w=10, c=(110, 80, 50))  # Béroud's easel
    cv.rect(1580, 520, 1740, 720, fill=(250, 246, 236), w=5)


def empty_wall_act(cv, t, d):
    person(cv, "BEROUD", 1340, 1010, 620, -1, t, arms=((80, 95), (200, 215)) if not Dg.speaking("BEROUD", t) else
           ((80, 95), (195 + Dg.gesture("BEROUD", t), 205)), brows="worried")
    run = clamp((t - Dg.at("BEROUD", -1, 1.0)) / 1.2)
    if run <= 0:
        person(cv, "GUARD", 560, 1010, 620, 1, t, brows="raised")
    else:
        legs, arms, b = walk(t, rate=2.6, amp=34)
        person(cv, "GUARD", 560 - 900 * run, 1010 + b, 620, -1, t, legs=legs, arms=arms, mouth="o", brows="worried", sweat=True)
    if t > Dg.at("BEROUD", 0, 0.3):
        cv.glow(960, 420, 260, (255, 220, 140), int(40 + 30 * math.sin(t * 5)))
        qmark(cv, 960, 400, 130 + 8 * math.sin(t * 4))


def alarm_bg(cv):
    gallery_bg(cv, "full", seed=5)
    cv.rect(960 - 160, 420 - 222, 960 + 160, 420 + 222, fill=(118, 40, 40), out=None)
    hooks(cv, 960, 420, 1.25)


def alarm_act(cv, t, d):
    cv.rect(0, 0, W, H, fill=(255, 30, 20, int(40 + 40 * math.sin(t * 8))), out=None)
    walker(cv, "GUARD", t, 0, 1.4, -150, 720, 1010, 620, face=1, brows="worried", sweat=True, rest="o",
           arms=((-120, -150), (-60, -100)) if t > 1.4 else None)
    person(cv, "LEPINE", 1300, 1010, 660, -1, t, brows="angry",
           arms=((80, 95), (190, 200)) if Dg.speaking("LEPINE", t) else ((80, 95), (100, 85)))
    s = pop(t, Dg.at("LEPINE", 0, 0.5))
    tag(cv, 1300, 200, s, "LOCK THE DOORS!", fill=(230, 80, 70))


def reveal_bg(cv):
    room_bg(cv, night=True)
    bed(cv, 1080, 1800, 700)


def reveal_act(cv, t, d):
    g = 120 + 60 * math.sin(t * 2)
    cv.glow(1440, 820, 300, (255, 220, 140), int(g))
    trunk(cv, 1440, 880, 0.7, open_=clamp((t - Dg.at("VINCENZO", 0, 0.6)) / 0.8))
    if t > Dg.at("VINCENZO", 0, 0.75):
        mona(cv, 1440, 640, 0.6, glow=110)
    vincenzo(cv, 640, 1010, 700, 0, t, brows="raised", rest="smile")


# ============ CH 1 ============
def glass_work_bg(cv):
    gallery_bg(cv, "full", seed=7)


def glass_work_act(cv, t, d):
    u = ease(clamp((t - 0.5) / (Dg.at("VINCENZO", 0, 0.6) + 0.01)))
    gx = lerp(620, 960, u)
    o, head, r = vincenzo(cv, gx - 230, 1010, 620, 1, t, arms=((-10, -20), (-30, -40)))
    cv.rect(gx - 160, 420 - 222, gx + 160, 420 + 222, fill=(220, 240, 255, 70), w=4)
    cv.line([(gx - 120, 260), (gx - 40, 330)], w=6, c=(255, 255, 255, 160))
    person(cv, "GUARD", 1480, 1010, 620, -1, t, brows="angry" if Dg.speaking("GUARD", t) else "neutral",
           arms=((80, 95), (200, -100 + 360)) if not Dg.speaking("GUARD", t) else ((80, 95), (220, 250)))


def paris_street_bg(cv):
    paris_bg(cv)
    street_lamp(cv, 1600, FL + 20, 560)


def paris_street_act(cv, t, d):
    walker(cv, "VINCENZO", t, 0, 2.5, -150, 640, 1010, 620, face=1,
           brows="worried" if t > Dg.at("MAN", 0) else "neutral", rest="flat")
    laugh = Dg.speaking("MAN", t)
    person(cv, "MAN", 1340, 1010 + (6 * math.sin(t * 20) if laugh else 0), 620, -1, t,
           arms=((80, 95), (190, 190)) if laugh else ((80, 95), (100, 85)), rest="grin", brows="raised")
    if laugh:
        for k in range(3):
            text(cv, 1480 + k * 70, 380 - k * 50 - 20 * math.sin(t * 6 + k), "HA", 40, color=GOLD, stroke=4)
    if t > Dg.at("VINCENZO", 1, 0.6):
        cv.glow(640, 560, 200, (255, 120, 60), int(60 + 30 * math.sin(t * 5)))


def corridors_bg(cv):
    gallery_bg(cv, "none", seed=9, wall=((110, 92, 70), (84, 70, 54)))
    for x in (960,):
        door(cv, x, FL, handle=True)


def corridors_act(cv, t, d):
    x = lerp(-150, 1500, clamp(t / (d - 0.5)))
    legs, arms, b = walk(t)
    o, head, r = vincenzo(cv, x, 1010 + b, 600, 1, t, legs=legs, arms=(arms[0], (60, 70)))
    cv.rrect(o[1][0] - 50, o[1][1], o[1][0] + 50, o[1][1] + 60, 8, fill=(150, 40, 40), w=4)  # toolbox
    for k, (lab, f, xx) in enumerate((("EVERY DOOR", 0.55, 520), ("EVERY STAIRCASE", 0.68, 960), ("EVERY GUARD", 0.85, 1420))):
        tag(cv, xx, 160, pop(t, Dg.at("VINCENZO", 0, f)), lab, 40)


def cafe_bg(cv):
    room(cv, FL, 5, wall0=(150, 110, 70), wall1=(190, 150, 100))
    cv.rect(1500, 160, 1820, 520, fill=None, w=10)
    cv.vgrad((1510, 170, 1810, 510), (150, 190, 230), (230, 220, 200))
    text(cv, 400, 200, "CAFÉ", 90, color=(250, 230, 180), stroke=6)
    table_desk(cv, 760, 1160, 760, FL, color=(90, 60, 44))
    for x in (560, 1360):
        cv.rect(x - 70, 830, x + 70, 850, fill=(90, 60, 44), w=4)
        cv.line([(x - 50, 850), (x - 50, FL + 60)], w=8, c=(70, 46, 34))
        cv.line([(x + 50, 850), (x + 50, FL + 60)], w=8, c=(70, 46, 34))


def cafe_act(cv, t, d):
    mug(cv, 880, 740, 0.45, steam=True)
    mug(cv, 1040, 740, 0.45, steam=True)
    vincenzo(cv, 560, 840, 600, 1, t, sit=True, brows="angry" if t < Dg.at("WORKER", 0) else "raised",
             arms=tarms("VINCENZO", t, 1, rest=((20, 0), (80, 30))))
    person(cv, "WORKER", 1360, 840, 600, -1, t, sit=True, arms=tarms("WORKER", t, -1, rest=((160, 180), (100, 150))))
    s = pop(t, Dg.at("VINCENZO", 0, 0.75))
    if s and t < Dg.at("WORKER", 0):
        tag(cv, 960, 180, s, "NAPOLEON STOLE THEM!", 40, fill=(230, 80, 70))
    if t > Dg.at("VINCENZO", 1, 0.3):
        thought(cv, 420, 300, pop(t, Dg.at("VINCENZO", 1, 0.3)), "ITALY", 44)


def closed_monday_bg(cv):
    cv.vgrad((0, 0, W, FL), (150, 190, 230), (230, 225, 210))
    cv.rect(0, 220, W, FL, fill=(214, 200, 170), w=5)
    cv.poly([(-20, 230), (W + 20, 230), (W - 100, 120), (100, 120)], fill=(110, 120, 136), w=5)
    for x in range(120, W, 220):
        cv.rect(x - 26, 260, x + 26, FL - 40, fill=(232, 222, 196), w=4)
    text(cv, 960, 180, "MUSÉE DU LOUVRE", 64, color=OUT)
    cv.vgrad((0, FL, W, H), (170, 160, 140), (110, 104, 92))
    cv.line([(0, FL), (W, FL)], w=8)
    for x in range(700, 1240, 40):
        cv.line([(x, 520), (x, FL)], w=8, c=(40, 40, 46))
    cv.line([(680, 540), (1260, 540)], w=10, c=(40, 40, 46))
    cv.rect(840, 600, 1100, 720, fill=(250, 246, 236), w=5)
    text(cv, 970, 640, "FERMÉ", 46, color=(190, 40, 40))
    text(cv, 970, 690, "CLOSED MONDAY", 30, color=OUT)


def closed_monday_act(cv, t, d):
    wink_ = Dg.speaking("VINCENZO", t) and t > Dg.at("VINCENZO", 1)
    vincenzo(cv, 420, 1010, 620, 1, t, brows="raised", wink=wink_ or blink(t), rest="grin")
    walker(cv, "WORKER", t, 0.5, 5.0, 1700, 1250, 1010, 560, face=-1)


# ============ CH 2 ============
def smock_bg(cv):
    gallery_bg(cv, "none", seed=11, wall=((150, 140, 120), (110, 100, 86)))


def smock_act(cv, t, d):
    sm = t > Dg.at("VINCENZO", 0, 0.25)
    vincenzo(cv, 760, 1010, 640, 1, t, smock=sm, brows="raised",
             arms=((-150, -170), (-30, -10)) if not sm and t > 0.3 else None)
    if not sm and t > 0.3:
        cv.rot_rect(860, 520, 160, 220, 20, fill=SMOCK, lw=5)
    walker(cv, "WORKER", t, Dg.at("WORKER", 0, -0.8), Dg.at("WORKER", 0, 1.0) + 2.5, 2000, 1180, 1010, 600, face=-1,
           arms=((80, 95), (200, 220)) if Dg.speaking("WORKER", t) else None)


def salon_bg(cv):
    gallery_bg(cv, "full", seed=1)
    cv.rect(960 - 160, 420 - 222, 960 + 160, 420 + 222, fill=(118, 40, 40), out=None)
    hooks(cv, 960, 420, 1.25)


def salon_act(cv, t, d):
    lift = ease(clamp((t - Dg.at("VINCENZO", 1, 0.45)) / 1.2))
    my = lerp(420, 560, lift)
    mx = lerp(960, 1010, lift)
    heavy = t > Dg.at("VINCENZO", 1, 0.75)
    o, head, r = vincenzo(cv, lerp(700, 760, ease(clamp(t / 1.5))), 1010 + (4 * math.sin(t * 30) if heavy else 0), 640, 1, t,
                          smock=True, arms=((-20, -40), (-10, -30)) if lift > 0 else None,
                          brows="worried" if heavy else "raised", sweat=heavy)
    mona(cv, mx, my, 1.25, glow=60 if lift == 0 else 0)
    if lift == 0 and t > Dg.at("VINCENZO", 0, 0.7):
        cv.glow(960, 420, 300, (255, 230, 160), int(60 + 40 * math.sin(t * 4)))


def footsteps_bg(cv):
    cv.vgrad((0, 0, W, FL), (120, 116, 108), (84, 80, 74))
    stairs_down(cv, 1100, 560, n=5, dx=150, dy=70)
    cv.vgrad((0, FL, W, H), (90, 84, 76), (50, 46, 42))
    cv.line([(0, FL), (W, FL)], w=8)
    door(cv, 1700, FL)


def footsteps_act(cv, t, d):
    nervous = t > 0.3
    mona(cv, 560, 700, 0.9, frame=False)
    vincenzo(cv, 640, 1010, 640, 1, t, smock=True, arms=((100, 120), (130, 150)), brows="worried", sweat=nervous,
             rest="flat", look=(1, 0))
    t_in, t_out = Dg.at("WORKER", 0, -0.5), Dg.at("WORKER", 1, 1.0) + 0.3
    if t < t_out:
        walker(cv, "WORKER", t, max(0, t_in - 1.2), t_in, 2000, 1250, 1010, 600, face=-1)
    else:
        walker(cv, "WORKER", t, t_out, t_out + 1.8, 1250, 2100, 1010, 600)
    if t > Dg.at("VINCENZO", 1):
        k = 1 + 0.15 * abs(math.sin(t * 9))
        heart(cv, 700, 330, s=0.8 * k)


def stairs_bg(cv):
    cv.vgrad((0, 0, W, FL), (120, 116, 108), (84, 80, 74))
    stairs_down(cv, 700, 520, n=6, dx=180, dy=60)
    cv.vgrad((0, FL, W, H), (90, 84, 76), (50, 46, 42))
    cv.line([(0, FL), (W, FL)], w=8)


def stairs_act(cv, t, d):
    off = ease(clamp((t - 0.6) / 1.5))
    cv.rot_rect(1200, 560 - 40 * (1 - off), 340, 460, 8, fill=GOLDF, lw=5)  # the frame left on the stairs
    cv.rot_rect(1200, 560 - 40 * (1 - off), 270, 390, 8, fill=(120, 116, 108), lw=4)
    cv.rot_rect(1500, 640, 300, 420, -6, fill=(220, 240, 255, 90), lw=4)
    hide = ease(clamp((t - Dg.at("VINCENZO", 1, 0.6)) / 0.8))
    if hide < 1:
        mona(cv, lerp(860, 600, hide), lerp(560, 640, hide), lerp(0.9, 0.6, hide), frame=False)
    vincenzo(cv, 560, 1010, 640, 1, t, smock=True, arms=((40, 10), (60, 20)) if hide < 1 else ((100, 160), (80, 150)),
             brows="raised")
    tag(cv, 1200, 160, pop(t, Dg.at("VINCENZO", 1, 0.1)), "77 x 53 CM", 44)


def locked_door_bg(cv):
    cv.vgrad((0, 0, W, FL), (130, 124, 112), (96, 90, 80))
    cv.vgrad((0, FL, W, H), (90, 84, 76), (50, 46, 42))
    cv.line([(0, FL), (W, FL)], w=8)


def locked_door_act(cv, t, d):
    op = ease(clamp((t - Dg.at("PLUMBER", 1, 0.8)) / 0.8))
    door(cv, 1300, FL, open_=op, handle=False)
    shake = 6 * math.sin(t * 40) if t < Dg.at("VINCENZO", 0, 1.0) and t > 0.4 else 0
    vincenzo(cv, 1050 + shake, 1010, 640, 1, t, smock=True,
             arms=((100, 150), (-10, 0)) if t < Dg.at("PLUMBER", 0) else ((100, 150), (130, 160)),
             brows="worried", sweat=True, rest="flat")
    pf = 1 if t < Dg.at("PLUMBER", 1, 0.6) else 1
    (o, head, r), px = walker(cv, "PLUMBER", t, Dg.at("PLUMBER", 0, -0.6) - 1.4, Dg.at("PLUMBER", 0, -0.6), -150, 560, 1010, 620,
                              face=pf, arms=((80, 95), (-20, -10)) if t > Dg.at("PLUMBER", 1, 0.6) else None)
    cv.rrect(o[0][0] - 40, o[0][1], o[0][0] + 40, o[0][1] + 50, 8, fill=(150, 40, 40), w=4)
    if t > Dg.at("VINCENZO", -1):
        tag(cv, 960, 180, pop(t, Dg.at("VINCENZO", -1)), "THANK YOU!", 44)


def street_bg(cv):
    paris_bg(cv, seed=4)
    street_lamp(cv, 300, FL + 20, 560)


def street_act(cv, t, d):
    for k, (x0, sp, col) in enumerate(((2100, -120, (90, 110, 150)), (-200, 90, (140, 90, 90)))):
        mini_person(cv, x0 + sp * t, FL + 60, s=1.1, color=col)
    x = lerp(-100, 1400, clamp(t / (d - 0.3)))
    legs, arms, b = walk(t, rate=1.4)
    vincenzo(cv, x, 1010 + b, 640, 1, t, smock=True, legs=legs, arms=((100, 140), arms[1]), rest="grin", brows="raised")
    cv.rect(x - 70, 720 + b, x - 10, 860 + b, fill=(150, 112, 70, 150), out=None)


# ============ CH 3 ============
def beroud_bg(cv):
    gallery_bg(cv, "hooks", seed=1)


def beroud_act(cv, t, d):
    (o, head, r), x = walker(cv, "BEROUD", t, 0, 1.8, 2050, 1400, 1010, 620, face=-1,
                             brows="worried" if t > Dg.at("BEROUD", 1) else "raised",
                             arms=((80, 95), (200, 215)) if t > Dg.at("BEROUD", 1) else None)
    cv.line([(o[0][0] - 10, o[0][1]), (o[0][0] + 30, o[0][1] - 260)], w=10, c=(110, 80, 50))
    person(cv, "GUARD", 520, 1010, 620, 1, t, brows="raised",
           arms=((-60, -100), (-120, -80)) if Dg.speaking("GUARD", t) else None, rest="smile")
    if t > Dg.at("BEROUD", 1, 0.3):
        qmark(cv, 960, 400, 120)


def photo_studio_bg(cv):
    room(cv, FL, 8, wall0=(70, 70, 78), wall1=(110, 110, 118))
    cv.rect(1200, 140, 1800, FL, fill=(200, 196, 190), w=5)
    cv.line([(560, FL + 40), (640, 560), (720, FL + 40)], w=10, c=(60, 50, 44))
    cv.line([(640, 560), (640, FL + 50)], w=10, c=(60, 50, 44))
    cv.rect(540, 420, 760, 560, fill=(40, 36, 34), w=5)
    cv.poly([(760, 450), (860, 420), (860, 560), (760, 530)], fill=(50, 46, 44), w=5)
    cv.circle(860, 490, 50, fill=(30, 40, 60), w=5)


def photo_studio_act(cv, t, d):
    person(cv, "MAN", 1000, 1010, 620, 1, t, brows="raised", arms=tarms("MAN", t, 1))
    panic = t > Dg.at("GUARD", -1)
    walker(cv, "GUARD", t, 0, 1.6, 2050, 1450, 1010, 620, face=-1, brows="worried" if panic else "neutral",
           arms=((-120, -150), (-60, -100)) if panic else None, sweat=panic, rest="o" if panic else "smile")


def search_bg(cv):
    gallery_bg(cv, "hooks", seed=13)


def search_act(cv, t, d):
    for k in range(4):
        x = ((t * 700 + k * 600) % 2600) - 300
        legs, arms, b = walk(t + k, rate=2.4, amp=30)
        person(cv, "COP", x, 1060 + b, 480, 1, t + k * 0.7, legs=legs, arms=arms, mouth="o")
    person(cv, "LEPINE", 760, 1010, 680, 1, t, brows="angry",
           arms=((-30 + Dg.gesture("LEPINE", t), -60), (100, 85)) if Dg.speaking("LEPINE", t) else None)
    (o, head, r), _ = walker(cv, "COP", t, Dg.at("COP", 0, -0.2) - 1.4, Dg.at("COP", 0, -0.2), 2050, 1380, 1010, 620,
                             face=-1, arms=((-20, -30), (200, 160)), brows="raised", rest="o")
    if t > Dg.at("COP", 0, -0.2) - 1.4:
        cv.rect(o[0][0] - 90, o[0][1] - 200, o[0][0] + 90, o[0][1] + 40, fill=None, out=GOLDF, w=18)


def director_bg(cv):
    office_bg(cv)


def director_act(cv, t, d):
    person(cv, "LEPINE", 960, 1010, 680, 1, t, brows="angry", arms=tarms("LEPINE", t, 1))
    person(cv, "COP", 1500, 1010, 620, -1, t, arms=tarms("COP", t, -1), rest="flat")
    s = pop(t, Dg.at("COP", 0, 0.4))
    if s:
        cv.rrect(1280 - 170 * s, 280 - 110 * s, 1280 + 170 * s, 280 + 110 * s, 20, fill=(150, 200, 240), w=5)
        cv.rect(1280 - 170 * s, 280 + 40 * s, 1280 + 170 * s, 280 + 110 * s, fill=(236, 214, 160), out=None)
        cv.line([(1260, 360), (1260, 220)], w=6)
        cv.chord([1180, 190, 1340, 270], 180, 360, fill=(220, 70, 60), w=4)
    tag(cv, 760, 200, pop(t, Dg.at("LEPINE", -1, 0.6)), "SOMEONE WILL PAY!", 40, fill=(230, 80, 70))


def bertillon_bg(cv):
    cv.vgrad((0, 0, W, H), (40, 44, 56), (20, 22, 30))
    for x in range(1160, 1880, 180):
        for y in range(200, 860, 110):
            cv.rect(x, y, x + 160, y + 96, fill=(110, 90, 66), w=4)
            cv.rect(x + 60, y + 40, x + 100, y + 56, fill=GOLDF, w=2)
    table_desk(cv, 260, 1000, 760, FL + 100, color=(90, 70, 56))


def bertillon_act(cv, t, d):
    cv.glow(560, 600, 260, (200, 230, 255), 80)
    cv.rot_rect(560, 620, 300, 220, -4, fill=(220, 240, 255, 120), lw=4)
    for k in range(6):
        cv.ell(560, 620, 20 + k * 9, 28 + k * 11, fill=None, w=3)
    o, head, r = person(cv, "BERTILLON", 860, 1040, 660, -1, t, arms=((80, 95), (200, 190)), brows="raised")
    hand_magnifier(cv, o[1], s=0.8)
    person(cv, "LEPINE", 1260, 1040, 680, -1, t, brows="angry", arms=tarms("LEPINE", t, -1))
    tag(cv, 560, 300, pop(t, Dg.at("BERTILLON", 0, 0.5)), "A THUMBPRINT!", 40)
    if t > Dg.at("BERTILLON", 1, 0.4):
        tag(cv, 1500, 140, pop(t, Dg.at("BERTILLON", 1, 0.4)), "IT COULD TAKE YEARS", 36, fill=(230, 80, 70))


def newsboy_bg(cv):
    paris_bg(cv, seed=8)


def newsboy_act(cv, t, d):
    o, head, r = person(cv, "NEWSBOY", 560, 1010 + 6 * abs(math.sin(t * 5)), 460, 1, t,
                        arms=((-120 + 20 * math.sin(t * 6), -160), (80, 95)), brows="raised", rest="grin")
    newspaper(cv, o[0][0] - 90, o[0][1] - 160, o[0][0] + 90, o[0][1] + 30)
    tag(cv, 960, 200, pop(t, 0.3), "LA JOCONDE VOLÉE! — MONA LISA STOLEN!", 40)
    person(cv, "WOMAN", 1150, 1010, 600, -1, t, arms=((-60, -100), (-120, -80)) if Dg.speaking("WOMAN", t) else None,
           brows="worried")
    person(cv, "MAN", 1500, 1010, 620, -1, t, arms=tarms("MAN", t, -1), brows="raised")


def crowd_bg(cv):
    gallery_bg(cv, "hooks", seed=15)


def crowd_act(cv, t, d):
    crowd(cv, t, y=FL + 100, n=12, s=1.25)
    person(cv, "WOMAN", 520, 1040, 640, 1, t, arms=tarms("WOMAN", t, 1))
    laugh = Dg.speaking("MAN", t)
    person(cv, "MAN", 1420, 1040 + (5 * math.sin(t * 20) if laugh else 0), 660, -1, t, arms=tarms("MAN", t, -1), rest="grin")
    tag(cv, 960, 140, pop(t, Dg.at("MAN", 0, 0.5)), "MORE VISITORS THAN EVER", 38)


def cafe_news_bg(cv):
    cafe_bg(cv)


def cafe_news_act(cv, t, d):
    mug(cv, 1040, 740, 0.45, steam=True)
    o, head, r = person(cv, "MAN", 560, 840, 600, 1, t, sit=True, arms=((-10, 10), (0, 20)), brows="raised")
    newspaper(cv, o[0][0] - 20, o[0][1] - 150, o[0][0] + 170, o[0][1] + 40)
    vincenzo(cv, 1360, 840, 600, -1, t, sit=True, arms=tarms("VINCENZO", t, -1, rest=((160, 180), (100, 150))),
             rest="grin", brows="raised", wink=t > Dg.at("VINCENZO", 0, 0.8) or blink(t))
    tag(cv, 1360, 170, pop(t, Dg.at("VINCENZO", 0, 0.55)), "ONE MAN + A SCREWDRIVER", 36)


# ============ CH 4 ============
def apollinaire_bg(cv):
    office_bg(cv, seed=9)
    cv.rect(1250, 690, 1300, 720, fill=(180, 160, 130), out=None)


def apollinaire_act(cv, t, d):
    person(cv, "APOLLINAIRE", 560, 860, 620, 1, t, sit=True, arms=tarms("APOLLINAIRE", t, 1, rest=((60, 20), (80, 30))),
           brows="worried", sweat=t > Dg.at("LEPINE", 1))
    cv.rect(470, 860, 650, 880, fill=(90, 60, 44), w=4)
    person(cv, "LEPINE", 1400, 1010, 680, -1, t, brows="angry",
           arms=((80, 95), (190 + Dg.gesture("LEPINE", t), 190)) if Dg.speaking("LEPINE", t) else None)
    for k, x in enumerate((1180, 1250)):  # the little stolen statues
        cv.rrect(x - 22, 620, x + 22, 720, 10, fill=(196, 170, 130), w=4)
        cv.circle(x, 600, 22, fill=(196, 170, 130), w=4)
    tag(cv, 960, 140, pop(t, Dg.at("LEPINE", 0, 0.5)), "\"BURN THE LOUVRE\"", 40, fill=(230, 80, 70))


def picasso_bg(cv):
    office_bg(cv, seed=10)


def picasso_act(cv, t, d):
    shocked = t > Dg.at("APOLLINAIRE", 0)
    person(cv, "APOLLINAIRE", 380, 1010, 620, 1, t, brows="worried",
           arms=((-120, -150), (-60, -100)) if shocked else None, rest="o" if shocked else "flat")
    lie = t > Dg.at("PICASSO", 0)
    person(cv, "PICASSO", 900, 1010, 600, 1 if lie else -1, t, brows="worried", sweat=lie, look=(1, 0) if lie else (0, 0),
           arms=tarms("PICASSO", t, 1), rest="flat")
    person(cv, "LEPINE", 1480, 1010, 680, -1, t, brows="raised",
           arms=((80, 95), (200, 200)) if t < Dg.at("PICASSO", 0) else tarms("LEPINE", t, -1))
    tag(cv, 900, 160, pop(t, Dg.at("PICASSO", 0, 0.5)), "\"NEVER SEEN HIM\"", 40)


def police_visit_bg(cv):
    room_bg(cv)
    bed(cv, 260, 900, 700)


def police_visit_act(cv, t, d):
    trunk(cv, 580, 880, 0.55)
    cv.glow(580, 840, 160, (255, 220, 140), int(50 + 30 * math.sin(t * 3)))
    door(cv, 1640, FL, open_=1.0)
    vincenzo(cv, 1080, 1010, 640, 1, t, brows="worried", sweat=True, rest="grin", arms=tarms("VINCENZO", t, 1))
    leave = Dg.at("COP", -1, 1.0) + 0.2
    if t < leave:
        person(cv, "COP", 1460, 1010, 640, -1, t, arms=tarms("COP", t, -1), rest="flat", brows="raised")
    else:
        walker(cv, "COP", t, leave, leave + 1.6, 1460, 2100, 1010, 640, face=1)
    if t > Dg.at("COP", 0, 0.5):
        cv.arrow(700, 500, 600, 760, c=GOLD, w=10)
        text(cv, 760, 460, "SHE'S RIGHT THERE!", 36, color=GOLD, stroke=5)


def follow_bg(cv):
    wide.follow_bg(cv)


def follow_act(cv, t, d):
    vincenzo(cv, 1380, 1010, 760, 0, t, brows="raised", rest="grin",
             arms=((-160 + 10 * math.sin(t * 3), -175), (60, 40)) if t > Dg.at("VINCENZO", 1, 0.25) else ((80, 95), (100, 85)))
    if t > Dg.at("VINCENZO", 1, 0.25):
        s = 1 + 0.05 * math.sin(t * 2 * math.pi * 1.2)
        wide.en.subscribe_btn(cv, 600, 430, s)
        wide.en.bell(cv, 1000, 430, s=1.1, swing=18 * math.sin(t * 9))
        click = (t % 1.4) < 0.15
        cursor_hand(cv, 680 + (0 if click else 12), 540 + (0 if click else 14), s=0.7)
    else:
        mona(cv, 700, 480, 0.9, glow=90)
        qmark(cv, 1000, 300, 110)


# ============ CH 5 ============
def knock_bg(cv):
    room_bg(cv, night=True)
    bed(cv, 260, 900, 700)


def knock_act(cv, t, d):
    knocking = (t % 3.2) < 0.6
    dx = 5 * math.sin(t * 50) if knocking else 0
    door(cv, 1600 + dx, FL)
    if knocking:
        for k in range(3):
            cv.arc(1600, 600, 160 + k * 40, 150, 210, w=6, c=(255, 230, 180, 200))
        text(cv, 1400, 420, "KNOCK KNOCK", 40, color=GOLD, stroke=5)
    trunk(cv, 580, 880, 0.55)
    candle(cv, 1080, 700)
    vincenzo(cv, 1100, 1010 - (14 if knocking else 0), 640, 1 if knocking else 0, t, brows="worried", sweat=True,
             rest="o" if knocking else "flat", arms=((-120, -150), (-60, -100)) if knocking else tarms("VINCENZO", t, 1))


def trunk_bg(cv):
    room_bg(cv, night=True)
    bed(cv, 1100, 1820, 700)


def trunk_act(cv, t, d):
    op = ease(clamp((t - 0.6) / 1.2))
    trunk(cv, 900, 900, 0.8, open_=op)
    if op > 0.5:
        rise = ease(clamp((t - 1.6) / 1.2))
        mona(cv, 900, lerp(860, 560, rise), 0.8, glow=150 * rise)
    vincenzo(cv, 480, 860, 640, 1, t, sit=True, brows="raised", rest="smile", arms=((-10, 0), (20, 10)))
    if t > Dg.at("VINCENZO", 1):
        heart(cv, 680, 360 - 20 * math.sin(t * 2), s=0.7)


def letter_bg(cv):
    room_bg(cv, night=True)
    table_desk(cv, 300, 1000, 720, FL + 60, color=(100, 70, 50))


def letter_act(cv, t, d):
    candle(cv, 820, 700)
    vincenzo(cv, 560, 860, 620, 1, t, sit=True, arms=((20, 50), (40, 60 + 15 * math.sin(t * 12))), brows="raised")
    s = pop(t, 0.6)
    if s:
        cv.rot_rect(1400, 520, 560 * s, 640 * s, 3, fill=PAPERC, lw=5)
        n = int(clamp((t - 0.8) / (Dg.at("VINCENZO", 0, 1.0) - 0.8)) * 5)
        lines_ = ["Dear Mr. Geri,", "I have the", "Mona Lisa.", "She must go home", "to Italy."]
        for k in range(n):
            text(cv, 1400, 300 + k * 70, lines_[k], 40, color=(40, 40, 80))
        if t > Dg.at("VINCENZO", 1, 0.3):
            text(cv, 1440, 720, "— Leonardo", 50, color=(150, 40, 40))


def geri_shop_bg(cv):
    shop_bg(cv)


def geri_shop_act(cv, t, d):
    o, head, r = person(cv, "GERI", 760, 1010, 640, 1, t, arms=((-10, -30), (100, 85)) if not Dg.speaking("GERI", t) else
                        ((-10 + Dg.gesture("GERI", t), -30), (100, 85)), brows="raised")
    cv.rot_rect(o[0][0] + 50, o[0][1] - 40, 110, 140, 8, fill=PAPERC, lw=4)
    person(cv, "POGGI", 1340, 1010, 660, -1, t, arms=tarms("POGGI", t, -1), brows="neutral")
    tag(cv, 1050, 160, pop(t, Dg.at("POGGI", 0, 0.6)), "BRING IT TO FLORENCE", 40)


# ============ CH 6 ============
def train_bg(cv):
    cv.vgrad((0, 0, W, H), (110, 70, 50), (60, 40, 30))
    cv.rrect(420, 160, 1500, 600, 40, fill=(30, 24, 20), w=8)
    cv.rect(160, 760, 1760, 860, fill=(130, 50, 46), w=6)
    cv.rect(160, 560, 260, 860, fill=(130, 50, 46), w=6)
    cv.rect(1660, 560, 1760, 860, fill=(130, 50, 46), w=6)
    cv.line([(380, 120), (1540, 120)], w=10, c=(90, 70, 50))


def train_act(cv, t, d):
    cv.vgrad((440, 180, 1480, 580), (150, 190, 230), (220, 230, 220))
    pts = [(x, 470 + 45 * math.sin((x + t * 260) / 140) + 20 * math.sin((x + t * 260) / 53)) for x in range(440, 1481, 20)]
    cv.poly(pts + [(1480, 580), (440, 580)], fill=(90, 130, 80), out=None)
    for k in range(4):
        x = 440 + ((k * 360 - t * 900) % 1400) - 150
        if 450 < x < 1470:
            cv.line([(x, 340), (x, 580)], w=10, c=(60, 50, 40))
    cv.rect(380, 120, 420, 620, fill=(110, 70, 50), out=None)
    cv.rect(1480, 120, 1540, 620, fill=(110, 70, 50), out=None)
    cv.rrect(420, 160, 1500, 600, 40, fill=None, w=8)
    trunk(cv, 960, 110, 0.5)
    vincenzo(cv, 960, 860 + 3 * math.sin(t * 12), 640, 0, t, sit=True, brows="raised", rest="smile",
             arms=tarms("VINCENZO", t, 1, rest=((60, 20), (120, 160))))
    tag(cv, 960, 680, pop(t, Dg.at("VINCENZO", 1, 0.3)), "500,000 LIRE", 44)


def hotel_bg(cv):
    room_bg(cv, wall=((200, 170, 130), (160, 130, 100)))
    bed(cv, 1300, 1850, 700)


def hotel_act(cv, t, d):
    op = ease(clamp((t - Dg.at("VINCENZO", 0, 0.3)) / 1.0))
    trunk(cv, 860, 900, 0.75, open_=op)
    if op > 0.6:
        for k in range(3):
            v = clamp((t - Dg.at("VINCENZO", 0, 0.4) - k * 0.5) / 0.6)
            if 0 < v < 1:
                cv.rot_rect(860 + 300 * v * (1 if k % 2 else -1), 760 - 200 * math.sin(v * 3.14), 120, 80, 60 * v,
                            fill=[(240, 240, 240), (160, 60, 60), (90, 90, 140)][k], lw=3)
        rise = ease(clamp((t - Dg.at("VINCENZO", 0, 0.9)) / 1.0))
        if rise > 0:
            mona(cv, 860, lerp(840, 560, rise), 0.75, glow=150 * rise)
    vincenzo(cv, 480, 1010, 640, 1, t, arms=tarms("VINCENZO", t, 1), brows="raised", rest="grin")
    shocked = t > Dg.at("POGGI", 0)
    person(cv, "GERI", 1260, 1010, 640, -1, t, arms=tarms("GERI", t, -1), brows="raised", rest="o" if shocked else "flat")
    person(cv, "POGGI", 1560, 1010, 660, -1, t, brows="raised" if shocked else "neutral",
           arms=((80, 95), (230, 270)) if shocked else None, rest="o" if shocked else "flat")


def stamp_bg(cv):
    cv.vgrad((0, 0, W, H), (60, 50, 44), (30, 26, 24))


def stamp_act(cv, t, d):
    mona_back(cv, 700, 540, 2.3)
    s = pop(t, Dg.at("POGGI", 0, 0.2))
    if s:
        stamp(cv, 700, 380, "MUSÉE DU LOUVRE", 40 * s, color=(30, 50, 140), ang=-6)
    if t > Dg.at("POGGI", 0, 0.5):
        cv.glow(640, 560, 120, (255, 230, 120), 90)
    o, head, r = person(cv, "POGGI", 1260, 1010, 660, -1, t, arms=((80, 95), (200, 200)), brows="raised")
    hand_magnifier(cv, o[1], s=0.8)
    person(cv, "GERI", 1580, 1010, 640, -1, t, arms=tarms("GERI", t, -1))
    if Dg.speaking("VINCENZO", t) or t > Dg.at("VINCENZO", 0):
        vincenzo(cv, 1780, 1010, 600, -1, t, rest="grin", brows="raised")
    tag(cv, 700, 140, pop(t, Dg.at("POGGI", 0, 0.75)), "IT'S REAL!", 50)


def uffizi_bg(cv):
    gallery_bg(cv, "none", seed=17, wall=((200, 190, 170), (160, 150, 130)))
    cv.line([(780, FL - 10), (960, 640), (1140, FL - 10)], w=10, c=(110, 80, 50))
    mona(cv, 960, 470, 1.0)
    for x in (700, 1220):
        cv.line([(x, FL + 20), (x, 760)], w=8, c=GOLDF)
        cv.circle(x, 750, 12, fill=GOLDF, w=3)
    cv.arc(960, 600, 260, 20, 160, w=8, c=(170, 30, 40))
    text(cv, 960, 120, "GALLERIA DEGLI UFFIZI", 56, color=OUT)


def uffizi_act(cv, t, d):
    crowd(cv, t, y=FL + 110, n=16, seed=5, s=1.2)
    person(cv, "WOMAN", 420, 1040, 640, 1, t, arms=tarms("WOMAN", t, 1), brows="raised", rest="grin")
    person(cv, "MAN", 1500, 1040, 660, -1, t, arms=tarms("MAN", t, -1), brows="raised")


def arrest_bg(cv):
    hotel_bg(cv)


def arrest_act(cv, t, d):
    trunk(cv, 860, 900, 0.75, open_=1.0)
    door(cv, 1700, FL, open_=1.0)
    hands_up = t > Dg.at("COP", 0, 0.5)
    vincenzo(cv, 600, 1010, 640, 1, t, brows="angry" if Dg.speaking("VINCENZO", t) else "worried",
             arms=((-120, -150), (-60, -100)) if hands_up else None, rest="o")
    for k, x1 in enumerate((1200, 1460)):
        walker(cv, "COP", t + k * 0.3, 0, 1.4, 2100 + k * 200, x1, 1010, 640, face=-1,
               arms=((80, 95), (190, 190)) if k == 0 and Dg.speaking("COP", t) else None, brows="angry")
    s = pop(t, Dg.at("VINCENZO", 0, 0.4))
    tag(cv, 600, 180, s, "I'M A HERO!", 46)


# ============ CH 7 ============
def truth_bg(cv):
    cv.vgrad((0, 0, W, FL), (100, 100, 104), (70, 70, 74))
    cv.vgrad((0, FL, W, H), (70, 66, 62), (40, 38, 36))
    cv.line([(0, FL), (W, FL)], w=8)
    cell_bars(cv, 160, 860)


def truth_act(cv, t, d):
    vincenzo(cv, 520, 1010, 620, 1, t, brows="worried" if t > Dg.at("VINCENZO", 0) else "raised", rest="o",
             coat=(150, 150, 150), arms=((80, 95), (100, 85)))
    cell_bars(cv, 160, 860)
    person(cv, "POGGI", 1320, 1010, 660, -1, t, arms=tarms("POGGI", t, -1))
    s = pop(t, Dg.at("POGGI", 0, 0.35))
    if s:
        cv.rrect(1300 - 380 * s, 190 - 130 * s, 1300 + 380 * s, 190 + 130 * s, 24, fill=PAPERC, w=5)
        if s > 0.9:
            text(cv, 1300, 120, "1516", 50, color=(150, 40, 40))
            text(cv, 1300, 190, "LEONARDO DA VINCI", 40, color=OUT)
            text(cv, 1300, 250, "BRINGS HER TO FRANCE", 36, color=OUT)


def trial_bg(cv):
    court_bg(cv)


def trial_act(cv, t, d):
    o, head, r = person(cv, "JUDGE", 960, 560, 440, 0, t, arms=tarms("JUDGE", t, 1, rest=((60, 20), (120, 160))),
                        brows="angry")
    cv.rect(560, 470, 1360, 560, fill=(110, 76, 50), w=6)
    bang = t > Dg.at("JUDGE", -1, 0.85)
    gy = 470 if not bang or (t - Dg.at("JUDGE", -1, 0.85)) % 0.6 > 0.2 else 450
    cv.rrect(1200, gy - 40, 1260, gy, 8, fill=(90, 60, 40), w=4)
    crowd(cv, t, y=FL + 160, n=10, seed=9, s=1.1)
    cheer = t > Dg.at("VINCENZO", 0)
    vincenzo(cv, 480, 1010, 600, 1, t, arms=((-130, -160), (80, 95)) if Dg.speaking("VINCENZO", t) else None,
             brows="raised" if cheer else "worried")
    if cheer and t < Dg.at("JUDGE", -1):
        for k in range(5):
            text(cv, 1200 + k * 120, 780 - 30 * abs(math.sin(t * 5 + k)), "BRAVO!", 30, color=GOLD, stroke=4)
    s = pop(t, Dg.at("JUDGE", -1, 0.9))
    if s:
        stamp(cv, 1450, 220, "1 YEAR 15 DAYS", 46 * s, ang=-8)


def return_bg(cv):
    gallery_bg(cv, "full", seed=1)


def return_act(cv, t, d):
    crowd(cv, t, y=FL + 110, n=14, seed=11, s=1.2)
    s = pop(t, Dg.at("VINCENZO", 0, 0.3))
    if s:
        stamp(cv, 420, 200, "7 MONTHS", 50 * s, ang=-6)
    vincenzo(cv, 360, 1040, 620, 0, t, arms=tarms("VINCENZO", t, 1), brows="raised")
    cheer = t > Dg.at("WOMAN", 0)
    person(cv, "WOMAN", 1500, 1040 - (10 * abs(math.sin(t * 6)) if cheer else 0), 640, -1, t,
           arms=((-120, -150), (-60, -100)) if cheer else None, rest="grin")
    if cheer:
        for k in range(8):
            sparkle(cv, 760 + (k * 97) % 420, 200 + (k * 61) % 440, twinkle(t, k))


def end_bg(cv):
    gallery_bg(cv, "none", seed=19, wall=((90, 96, 110), (60, 64, 76)))
    cv.rect(960 - 220, 420 - 290, 960 + 220, 420 + 290, fill=(220, 240, 255, 60), w=6)
    mona(cv, 960, 420, 1.15)
    cv.line([(560, FL - 10), (1360, FL - 10)], w=10, c=(40, 40, 46))


def end_act(cv, t, d):
    crowd(cv, t, y=FL + 120, n=16, seed=13, s=1.2, phones=True)
    vincenzo(cv, 360, 1040, 660, 0, t, arms=tarms("VINCENZO", t, 1), brows="raised", rest="grin")
    a = Dg.at("VINCENZO", 1, 0.25)
    tag(cv, 1460, 200, pop(t, a), "THIEF?", 56, fill=(230, 80, 70))
    tag(cv, 1460, 330, pop(t, a + 0.6), "HERO?", 56)
    if t > Dg.at("VINCENZO", 1, 0.7):
        comment_bubble(cv, 1460, 520, 420, 120)


SCENES = {k[:-4]: (globals()[k[:-4] + "_bg"], globals()[k]) for k in list(globals()) if k.endswith("_act") and k[:-4] + "_bg" in globals()}
VIG = {"follow": 0.35, "end": 0.35, "reveal": 0.55, "knock": 0.55, "trunk": 0.55, "letter": 0.55, "bertillon": 0.5}

if __name__ == "__main__":
    run(SCENES, M.S, DIR, hook_scene=M.HOOK_SCENE, vig=VIG)
