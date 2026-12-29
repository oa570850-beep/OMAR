"""مشاهد متحركة لفيديو الإخوة الثلاثة (1920x1080). python3 anim.py N DUR OUT | still N T OUT | hook"""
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
WHITE = (255, 255, 255)
YEL = (255, 214, 40)
RED = (232, 52, 70)
TEAL = (20, 170, 170)
BLUE_ = (50, 110, 230)
PUR = (130, 70, 200)
ORG = (255, 130, 40)
GRN = (60, 190, 110)
INK_ = (22, 20, 30)
KHAKI = (168, 142, 84)
SMOCK = (236, 228, 204)


# ---------- الخلفيات ----------
def flat(c0, c1, f0, f1, floor=FL):
    def bg(cv):
        cv.vgrad((0, 0, W, floor), c0, c1)
        cv.vgrad((0, floor, W, H), f0, f1)
        cv.line([(0, floor), (W, floor)], w=8, c=INK_)
    return bg


def rays(c0, c1, ray, cx=960, cy=520):
    def bg(cv):
        cv.vgrad((0, 0, W, H), c0, c1)
        for k in range(18):
            a, b = math.radians(k * 20), math.radians(k * 20 + 9)
            cv.poly([(cx, cy), (cx + 1700 * math.cos(a), cy + 1700 * math.sin(a)),
                     (cx + 1700 * math.cos(b), cy + 1700 * math.sin(b))], fill=ray + (38,), out=None)
    return bg


def bars_(cv, x0, x1, y0, y1, c=(48, 52, 66), step=78, w=16):
    x = x0
    while x <= x1:
        cv.line([(x, y0), (x, y1)], w=w, c=c)
        x += step
    for y in (y0 + 8, y1 - 8):
        cv.line([(x0 - 10, y), (x1 + 10, y)], w=w + 6, c=c)


def brick(cv, c, m, floor=FL):
    cv.vgrad((0, 0, W, floor), c, m)
    for r in range(floor // 80 + 1):
        y = r * 80
        cv.line([(0, y), (W, y)], w=3, c=(0, 0, 0, 50))
        for x in range((r % 2) * 90, W, 180):
            cv.line([(x, y), (x, y + 80)], w=3, c=(0, 0, 0, 50))


def cell_bg(c, m, door=True):
    def bg(cv):
        brick(cv, c, m)
        cv.vgrad((0, FL, W, H), (70, 62, 66), (34, 30, 36))
        cv.line([(0, FL), (W, FL)], w=8, c=INK_)
        if door:
            for x in (110, 1490):
                cv.rect(x, 260, x + 320, FL, fill=(24, 22, 34), w=8)
                bars_(cv, x + 30, x + 290, 270, FL - 6)
    return bg


def corridor_bg(cv):
    cv.vgrad((0, 0, W, H), (36, 92, 120), (18, 40, 62))
    cv.poly([(0, 0), (700, 340), (700, 720), (0, H)], fill=(46, 120, 140), w=6)
    cv.poly([(W, 0), (1220, 340), (1220, 720), (W, H)], fill=(40, 104, 130), w=6)
    cv.rect(700, 340, 1220, 720, fill=(255, 196, 80), w=6)
    cv.poly([(0, H), (700, 720), (1220, 720), (W, H)], fill=(110, 90, 100), w=6)
    for x0, y0, x1, y1 in ((160, 190, 320, 900), (420, 280, 540, 800)):
        for a, b in ((x0, x1), (W - x1, W - x0)):
            cv.rect(a, y0, b, y1, fill=(24, 36, 56), w=6)
            cv.rect(a + 30, y0 + 60, b - 30, y0 + 130, fill=(255, 224, 140), w=4)
    cv.glow(960, 300, 500, (255, 220, 150), 90)


def street_bg(cv):
    day_sky(cv, ground=FL, sun=(1700, 180))
    for x, c in ((60, (236, 112, 90)), (640, (92, 168, 220)), (1300, (246, 190, 80))):
        cv.rect(x, 420, x + 460, FL, fill=c, w=7)
        cv.poly([(x - 30, 420), (x + 230, 250), (x + 490, 420)], fill=(150, 70, 60), w=7)
        cv.rect(x + 180, 650, x + 290, FL, fill=(110, 70, 50), w=5)
        for dx in (50, 330):
            cv.rect(x + dx, 520, x + dx + 90, 620, fill=(255, 240, 180), w=5)


def office_bg(cv):
    cv.vgrad((0, 0, W, FL), (255, 168, 76), (240, 112, 70))
    cv.vgrad((0, FL, W, H), (110, 68, 50), (66, 40, 34))
    cv.line([(0, FL), (W, FL)], w=8, c=INK_)
    for k in range(4):
        y = 240 + k * 140
        cv.rect(1400, y, 1840, y + 14, fill=(110, 68, 50), w=4)
        x = 1420
        rnd = random.Random(k)
        while x < 1800:
            bw, bh = rnd.randint(30, 56), rnd.randint(80, 118)
            cv.rect(x, y - bh, x + bw, y, fill=rnd.choice([TEAL, BLUE_, PUR, RED, YEL]), w=3)
            x += bw + 6
    cv.rect(90, 210, 520, 560, fill=(120, 205, 240), w=10)
    cv.line([(305, 210), (305, 560)], w=8)
    cv.line([(90, 385), (520, 385)], w=8)


# ---------- الشخصيات ----------
def say(who, t, rest="smile"):
    return Dg.mouth(who, t, rest)


def gest(who, t, face, rest=((80, 95), (100, 85))):
    if not Dg.speaking(who, t):
        return rest
    g = Dg.gesture(who, t, 24)
    if face >= 0:
        return ((-20 + g, -55 + 1.5 * g), rest[1])
    return (rest[0], (200 + g, 235 + 1.5 * g))


def person(cv, x, t, coat, h=560, face=1, gy=FL + 40, who=None, mouth="smile", arms=None, k=0.0, **kw):
    kw.setdefault("glasses", False)
    kw.setdefault("scarf", False)
    if who:
        mouth = say(who, t, mouth)
        if arms is None:
            arms = gest(who, t, face)
        gy += Dg.nod(who, t)
    if arms is None:
        arms = ((80, 95), (100, 85))
    return character(cv, x, gy + breathe(t, k), h=h, face=face, coat=coat, mouth=mouth, arms=arms, **kw)


def shades(cv, head, r, face):
    hx, hy = head
    off = face * 0.2 * r
    a, b = (hx + off - 0.34 * r, hx + off + 0.34 * r)
    cv.line([(a - 0.3 * r, hy - 0.05 * r), (b + 0.3 * r, hy - 0.05 * r)], w=max(4, r * 0.07), c=INK_)
    for ex in (a, b):
        cv.rrect(ex - 0.28 * r, hy - 0.2 * r, ex + 0.28 * r, hy + 0.2 * r, 0.14 * r, fill=(40, 70, 100), w=4)
        cv.line([(ex - 0.14 * r, hy - 0.1 * r), (ex, hy - 0.1 * r)], w=max(3, r * 0.05), c=(190, 230, 255))


def guard(cv, x, t, h=560, face=1, who=None, k=0.0, baton=False, mouth="flat", **kw):
    kw.setdefault("brows", "worried" if Dg.speaking("G", t) and who else "neutral")
    o, head, r = person(cv, x, t, KHAKI, h=h, face=face, who=who, k=k, mouth=mouth, **kw)
    shades(cv, head, r, face)
    hx, hy = head
    cv.chord([hx - 1.0 * r, hy - 1.45 * r, hx + 1.0 * r, hy - 0.15 * r], 180, 360, fill=(96, 82, 52), w=4)
    cv.ell(hx + face * 0.4 * r, hy - 0.8 * r, 1.0 * r, 0.14 * r, fill=(70, 60, 40), w=3)
    if baton:
        hd = o[0] if face >= 0 else o[1]
        a = math.radians(-60 + 16 * math.sin(t * 5 + k))
        cv.oline([(hd[0], hd[1]), (hd[0] + face * 120 * math.cos(a), hd[1] + 120 * math.sin(a))], w=20, c=(60, 40, 30))
    return o, head, r


def prisoner(cv, x, t, num, h=540, face=1, who=None, k=0.0, mouth="flat", **kw):
    kw.setdefault("brows", "worried")
    o, head, r = person(cv, x, t, SMOCK, h=h, face=face, who=who, k=k, mouth=mouth, long_coat=True, hair=False, **kw)
    hx, hy = head
    cv.chord([hx - 1.02 * r, hy - 1.22 * r, hx + 1.02 * r, hy + 0.1 * r], 185, 355, fill=(190, 150, 120), w=4)
    ny = hy + 0.92 * r + 0.15 * h
    cv.rrect(x - 0.075 * h, ny - 0.036 * h, x + 0.075 * h, ny + 0.036 * h, 8, fill=WHITE, w=3)
    text(cv, x, ny + 2, num, 0.042 * h, color=INK_)
    fy = FL + 30
    cv.line([(x - 0.06 * h, fy), (x, fy + 14), (x + 0.06 * h, fy)], w=7, c=(90, 92, 104))
    return o, head, r


def beard(cv, head, r, face):
    hx, hy = head
    cx = hx + face * 0.2 * r
    cv.poly([(cx - 0.62 * r, hy + 0.42 * r), (cx - 0.3 * r, hy + 0.85 * r), (cx, hy + 1.22 * r),
             (cx + 0.3 * r, hy + 0.85 * r), (cx + 0.62 * r, hy + 0.42 * r), (cx, hy + 0.7 * r)], fill=(52, 36, 30), w=3)


def zim(cv, x, t, h=600, face=1, who="Z", **kw):
    o, head, r = person(cv, x, t, (60, 70, 120), h=h, face=face, who=who, long_coat=True, **kw)
    beard(cv, head, r, face)
    return o, head, r


def civ(cv, x, t, coat, **kw):
    return person(cv, x, t, coat, **kw)


def woman(cv, x, t, h=560, face=-1, who=None, mouth="flat", **kw):
    r = 0.16 * h
    hy = FL + 40 - 2 * 0.194 * h - 0.30 * h - 0.92 * r
    cv.ell(x, hy + 0.45 * r + breathe(t), 1.25 * r, 1.55 * r, fill=(120, 62, 40), w=4)
    return person(cv, x, t, (214, 70, 130), h=h, face=face, who=who, mouth=mouth, long_coat=True, **kw)


def big(cv, x, y, s, size, t, t0=0.3, color=YEL, stroke=10):
    if sys.argv[1:2] == ["hook"]:  # اللقطة الافتتاحية لها نصّها الخاص
        return
    p = pop(t, t0)
    if p > 0.05:
        text(cv, x, y, s, size * p, color=color, stroke=stroke, stroke_color=INK_)


def q(cv, x, y, s, t, t0=0.4):
    p = pop(t, t0)
    if p > 0.1:
        qmark(cv, x, y + 14 * math.sin(t * 3 + x), s * p, c=YEL)


SC = {}


def scene(bg):
    def deco(f):
        SC[f.__name__] = (bg, f)
        return f
    return deco


CURL = (60, 38, 30)
RC, EC, DC = (50, 120, 230), (245, 140, 40), (50, 175, 100)


def curls(cv, head, r):
    hx, hy = head
    for i in range(9):
        a = math.radians(190 + i * 20)
        cv.circle(hx + 0.95 * r * math.cos(a), hy + 0.95 * r * math.sin(a), 0.27 * r, fill=CURL, w=3)


def bro(cv, x, t, col, h=580, face=0, who=None, mouth="smile", **kw):
    o, head, r = person(cv, x, t, col, h=h, face=face, who=who, mouth=mouth, hair=False, **kw)
    curls(cv, head, r)
    return o, head, r


def kid(cv, x, t, col, h=330, **kw):
    kw.setdefault("mouth", "smile")
    return bro(cv, x, t, col, h=h, **kw)


def campus_bg(cv):
    day_sky(cv, ground=FL, sun=(1720, 170))
    cv.rect(380, 330, 1540, FL, fill=(206, 110, 80), w=8)
    cv.poly([(340, 330), (960, 140), (1580, 330)], fill=(130, 70, 60), w=8)
    for r_ in range(2):
        for k in range(7):
            x = 450 + k * 160
            cv.rect(x, 390 + r_ * 180, x + 80, 500 + r_ * 180, fill=(255, 236, 170), w=5)
    text(cv, 960, 270, "الكلّية", 62, color=WHITE)


HOME = flat((255, 196, 130), (240, 150, 110), (130, 90, 66), (88, 58, 46))
NIGHT = flat((26, 34, 82), (60, 50, 110), (50, 50, 66), (28, 28, 40))


def heart_(cv, x, y, s, c=(240, 60, 90)):
    cv.circle(x - 22 * s, y, 26 * s, fill=c, out=None)
    cv.circle(x + 22 * s, y, 26 * s, fill=c, out=None)
    cv.poly([(x - 46 * s, y + 10 * s), (x + 46 * s, y + 10 * s), (x, y + 62 * s)], fill=c, out=None)


def chip(cv, x, y, s, t, t0, c=YEL, size=60, w=220, col=INK_):
    p = pop(t, t0)
    if p > 0.1:
        cv.rrect(x - w * p, y - 62 * p, x + w * p, y + 62 * p, 34, fill=c, w=7)
        text(cv, x, y, s, size * p, color=col)


def car(cv, x, y, t, c=(220, 60, 60)):
    cv.rrect(x - 240, y - 130, x + 240, y - 20, 40, fill=c, w=8)
    cv.poly([(x - 140, y - 130), (x - 80, y - 220), (x + 90, y - 220), (x + 160, y - 130)], fill=(150, 210, 250), w=8)
    for dx in (-150, 150):
        cv.circle(x + dx, y - 20, 56, fill=(30, 30, 36), w=6)
        a = t * 12
        cv.line([(x + dx - 30 * math.cos(a), y - 20 - 30 * math.sin(a)), (x + dx + 30 * math.cos(a), y - 20 + 30 * math.sin(a))], w=8, c=(190, 190, 200))


def receiver(cv, x, y, t):
    cv.arc(x, y, 90, 200, 340, w=44, c=INK_)
    for dx in (-84, 84):
        cv.circle(x + dx, y - 26, 36, fill=INK_, out=None)
    for k in range(3):
        u = (t * 1.2 + k / 3) % 1
        cv.arc(x, y - 30, 130 + 120 * u, 230, 310, w=10, c=WHITE)


def newspaper_(cv, x, y, s, t, faces=2):
    cv.rot_rect(x, y, 820 * s, 560 * s, -3, (250, 246, 232), INK_, 8)
    text(cv, x, y - 210 * s, "توأمان يلتقيان", 62 * s, color=INK_)
    cv.rect(x - 340 * s, y - 130 * s, x + 340 * s, y + 210 * s, fill=(190, 196, 205), w=6)
    for i in range(faces):
        cx = x + (i - (faces - 1) / 2) * 220 * s
        cv.circle(cx, y + 30 * s, 80 * s, fill=(225, 225, 230), w=5)
        curls(cv, (cx, y + 30 * s), 80 * s)
        for dx in (-28, 28):
            cv.circle(cx + dx * s, y + 25 * s, 9 * s, fill=INK_, out=None)
        cv.arc(cx, y + 45 * s, 34 * s, 20, 160, w=7, c=INK_)


@scene(campus_bg)
def welcome(cv, t, d):
    bro(cv, 960, t, RC, h=600, face=0, mouth="o", brows="raised", gy=FL + 90)
    civ(cv, 560, t, PUR, h=500, face=1, mouth=say("F", t, "grin"), arms=((-40, -70), (100, 85)))
    woman(cv, 1360, t, h=500, face=-1, mouth="grin")
    civ(cv, 260, t, TEAL, h=440, face=1, mouth="grin", arms=((-60 + 20 * math.sin(t * 8), -100), (80, 85)), k=2)
    civ(cv, 1660, t, RED, h=440, face=-1, mouth="grin", arms=((100, 85), (240 + 20 * math.sin(t * 8), 280)), k=3)
    for i, x in enumerate((560, 1360, 260)):
        chip(cv, x, 300 + 40 * (i % 2), "إيدي", t, 0.6 + i * 0.7, w=140)


@scene(rays((60, 40, 120), (20, 16, 60), YEL))
def thread(cv, t, d):
    pts = [(120 + i * 70, 640 + 150 * math.sin(i * 0.55 + t * 1.5)) for i in range(int(25 * ease(t / (d * 0.7))) + 2)]
    cv.line(pts, w=18, c=(240, 60, 80))
    cv.circle(pts[-1][0], pts[-1][1], 36, fill=YEL, w=6)
    big(cv, 960, 250, "١٩٨٠", 220, t, 0.3)


def box_(cv, x, y, t, lbl="سرّي", glow=0.0):
    if glow > 0:
        cv.glow(x, y - 60, 320 * glow + 1, (255, 230, 150), 190)
    cv.rect(x - 200, y - 150, x + 200, y + 130, fill=(196, 150, 96), w=9)
    cv.rect(x - 220, y - 210, x + 220, y - 140, fill=(168, 124, 76), w=9)
    cv.rect(x - 130, y - 40, x + 130, y + 50, fill=WHITE, w=5)
    text(cv, x, y + 6, lbl, 58, color=RED)


@scene(rays((48, 30, 96), (12, 10, 36), PUR))
def boxes_tease(cv, t, d):
    for i, x in enumerate((480, 960, 1440)):
        box_(cv, x, 760, t, glow=0.5 + 0.3 * math.sin(t * 2 + i))
    big(cv, 960, 260, "من يعرف السرّ؟", 120, t, 0.8)


@scene(campus_bg)
def arrive(cv, t, d):
    x = -300 + 960 * ease(t / 2.4)
    car(cv, x, FL + 120, t * (1 - ease(t / 2.4)) * 3)
    if t > 2.4:
        bro(cv, 1050, t, RC, h=520, face=1, gy=FL + 80, mouth="grin")
    chip(cv, 1500, 560, "روبرت", t, 2.6, size=80)


@scene(campus_bg)
def confused(cv, t, d):
    bro(cv, 1220, t, RC, h=640, face=-1, who="R", mouth="o", brows="worried", gy=FL + 90,
        arms=((100, 95), (200, 240)) if not Dg.speaking("R", t) else None)
    civ(cv, 620, t, PUR, h=600, face=1, mouth="o", brows="raised", gy=FL + 90)
    q(cv, 920, 330, 190, t, 0.5)


@scene(campus_bg)
def stare(cv, t, d):
    civ(cv, 560, t, TEAL, h=640, face=1, mouth="o", brows="raised", gy=FL + 90, arms=((110, 100), (70, 80)))
    bro(cv, 1400, t, RC, h=600, face=-1, mouth="flat", gy=FL + 90)
    for k in range(3):
        u = pop(t, 0.5 + 0.4 * k)
        if u > 0.1:
            text(cv, 560 + 90 * (k - 1), 250 - 20 * k, "!", 90 * u, color=YEL, stroke=8, stroke_color=INK_)
    chip(cv, 560, 990, "مايكل", t, 0.6, w=150)


@scene(rays((30, 170, 160), (16, 80, 110), WHITE))
def question(cv, t, d):
    civ(cv, 560, t, TEAL, h=660, face=1, who="F", mouth="o", brows="raised")
    bro(cv, 1360, t, RC, h=660, face=-1, who="R", mouth="o", brows="worried")
    cv.rrect(760, 190, 1160, 520, 30, fill=WHITE, w=9)
    cv.rect(760, 190, 1160, 280, fill=RED, w=7)
    text(cv, 960, 236, "يوليو", 58, color=WHITE)
    text(cv, 960, 400, "١٢", 160 * (1 + 0.05 * math.sin(t * 6)), color=INK_)


@scene(flat((250, 190, 60), (240, 140, 60), (80, 60, 90), (50, 40, 60)))
def phone(cv, t, d):
    cv.line([(960, 0), (960, H)], w=16, c=WHITE)
    bro(cv, 480, t, RC, h=600, face=1, mouth="o", brows="raised", arms=((-30, -100), (100, 85)))
    u = ease((t - d * 0.45) / 0.6)
    if u < 0.5:
        cv.circle(1440, 560, 220, fill=(40, 40, 60), w=8)
        q(cv, 1440, 560, 260, t, 0.2)
    else:
        bro(cv, 1440, t, EC, h=600, face=-1, mouth="o", brows="raised", arms=((100, 95), (210, 280)))
    receiver(cv, 480, 260, t)
    receiver(cv, 1440, 260, t + 0.5)


@scene(NIGHT)
def drive(cv, t, d):
    cv.circle(1650, 180, 80, fill=(255, 244, 200), out=None)
    for i in range(9):
        x = (i * 260 - t * 900) % 2300 - 200
        cv.rect(x, 990, x + 140, 1012, fill=YEL, out=None)
        px = (i * 330 - t * 350) % 2400 - 200
        cv.line([(px, FL), (px, 430)], w=12, c=(20, 20, 34))
        cv.glow(px, 430, 110, (255, 220, 130), 150)
    car(cv, 900 + 30 * math.sin(t * 2), FL + 80 + 4 * math.sin(t * 18), t)
    cv.poly([(1140, FL + 10), (1800, FL - 80), (1800, FL + 100)], fill=(255, 240, 180, 70), out=None)


@scene(NIGHT)
def door(cv, t, d):
    u = ease((t - 1.2) / 1.0)
    cv.rect(1120, 250, 1600, FL, fill=(255, 214, 130), w=12)
    cv.glow(1360, 560, 520 * u + 1, (255, 220, 150), 130)
    if u > 0.05:
        bro(cv, 1360, t, EC, h=560, face=-1, mouth="o", brows="raised")
    cv.rect(1120, 250, 1120 + 480 * (1 - u) + 30, FL, fill=(140, 90, 60), w=10)
    bro(cv, 560, t, RC, h=560, face=1, mouth="o", brows="raised", arms=((-10, -20), (100, 85)) if t < 1.2 else None)


@scene(rays((40, 160, 220), (20, 90, 170), WHITE))
def twins(cv, t, d):
    lift = -60 - 60 * max(0.0, math.sin(t * 1.8))
    bro(cv, 660, t, RC, h=700, face=1, mouth="grin", arms=((lift / 2, lift), (100, 85)))
    bro(cv, 1260, t, EC, h=700, face=-1, mouth="grin", arms=((100, 95), (180 - lift / 2, 180 - lift)))
    cv.line([(960, 250), (960, 960)], w=10, c=(255, 255, 255, 200))
    for i in range(5):
        sparkle(cv, 960, 300 + i * 150, 0.7 + 0.5 * twinkle(t, i))


@scene(flat((40, 190, 190), (20, 120, 150), (120, 82, 60), (70, 48, 40)))
def paper(cv, t, d):
    s = 0.3 + 0.9 * ease(t / 1.0)
    newspaper_(cv, 960, 560, s, t)


@scene(HOME)
def david_reads(cv, t, d):
    bro(cv, 500, t, DC, h=660, face=1, who="D", mouth="o", brows="raised",
        arms=((10, -20), (30, 0)) if not Dg.speaking("D", t) else None)
    newspaper_(cv, 1280, 560, 0.85, t)
    chip(cv, 500, 990, "ديفيد", t, 0.5, w=150)
    if t > d * 0.55:
        big(cv, 500, 220, "هذا أنا؟", 110, t, d * 0.55)


@scene(rays((200, 60, 130), (80, 24, 90), WHITE))
def phone_d(cv, t, d):
    bro(cv, 960, t, DC, h=720, face=0, who="D", arms=((-60, -120), (100, 85)))
    receiver(cv, 960, 220, t)
    chip(cv, 420, 520, "نفس اليوم", t, d * 0.45, w=230)
    chip(cv, 1500, 520, "نفس المستشفى", t, d * 0.7, w=300)


@scene(rays((255, 196, 20), (240, 90, 20), WHITE))
def three(cv, t, d):
    for i, (x, c) in enumerate(((440, RC), (960, EC), (1480, DC))):
        u = pop(t, 0.3 + i * 0.6)
        if u > 0.3:
            bro(cv, x, t, c, h=640 * min(1.0, u), face=0, mouth="grin", k=i)
    big(cv, 960, 220, "ثلاثة توائم", 140, t, 2.0, color=WHITE)


@scene(HOME)
def wrestle(cv, t, d):
    cv.rrect(260, FL + 20, 1660, FL + 140, 30, fill=(70, 130, 200), w=8)
    for i, c in enumerate((RC, EC, DC)):
        a = t * 4 + i * 2.1
        x, y = 960 + 330 * math.cos(a), FL + 40 - 60 * abs(math.sin(a * 1.7))
        bro(cv, x, t, c, h=440, face=1 if math.sin(a) > 0 else -1, gy=y, mouth="grin",
            arms=((-40 + 40 * math.sin(a), -60), (220 + 40 * math.cos(a), 240)), k=i)
    big(cv, 960, 230, "ههههه", 110, t, 0.5, color=WHITE)


def tv_frame(cv, x0, y0, x1, y1):
    cv.rrect(x0 - 40, y0 - 40, x1 + 40, y1 + 40, 60, fill=(70, 50, 60), w=12)
    cv.vgrad((x0, y0, x1, y1), (90, 130, 240), (60, 40, 120))
    cv.line([(x0 + (x1 - x0) * 0.5, y0 - 40), (x0 + (x1 - x0) * 0.35, y0 - 170)], w=10, c=INK_)
    cv.line([(x0 + (x1 - x0) * 0.5, y0 - 40), (x0 + (x1 - x0) * 0.65, y0 - 170)], w=10, c=INK_)


def sofa(cv, y=880):
    cv.rrect(420, y - 190, 1500, y - 40, 40, fill=(200, 60, 80), w=8)
    cv.rrect(380, y - 80, 1540, y + 40, 40, fill=(225, 80, 100), w=8)


@scene(flat((40, 30, 70), (80, 40, 100), (60, 40, 50), (36, 26, 34)))
def tv(cv, t, d):
    tv_frame(cv, 300, 220, 1620, 900)
    sofa(cv, 860)
    for i, (x, c) in enumerate(((660, RC), (960, EC), (1260, DC))):
        bro(cv, x, t, c, h=440, sit=True, gy=900, mouth="o" if int(t * 3) % 2 else "grin", k=0)
    chip(cv, 960, 310, "على الهواء", t, 0.4, c=RED, col=WHITE)


@scene(rays((100, 30, 150), (30, 10, 70), PUR))
def sit_same(cv, t, d):
    sofa(cv, 960)
    g = 20 * math.sin(t * 3)
    for x, c in ((630, RC), (960, EC), (1290, DC)):
        bro(cv, x, t, c, h=560, sit=True, gy=990, mouth="grin", arms=((-20 + g, -60 + g), (100, 85)), k=0)
    big(cv, 960, 240, "الحركة نفسها", 110, t, 0.5)


@scene(flat((250, 200, 60), (240, 140, 50), (90, 60, 60), (60, 40, 44)))
def habits(cv, t, d):
    for i, (x, c) in enumerate(((440, RC), (960, EC), (1480, DC))):
        bro(cv, x, t, c, h=520, face=0, mouth="grin", k=i)
    for i, (lbl, col) in enumerate((("المصارعة", BLUE_), ("السجائر نفسها", PUR), ("الذوق نفسه", RED))):
        chip(cv, 440 + 520 * i, 260, lbl, t, 0.4 + i * d * 0.25, c=col, col=WHITE, w=230, size=52)
    for i in range(3):
        if t > d * 0.6:
            heart_(cv, 1480 + 70 * (i - 1), 400 - 30 * math.sin(t * 4 + i), 0.8)


@scene(rays((230, 40, 110), (90, 10, 60), YEL))
def cameo(cv, t, d):
    woman(cv, 960, t, h=640, face=0, mouth="grin", arms=((-150, -100), (100, 85)))
    for i, (x, c) in enumerate(((420, RC), (1350, EC), (1630, DC))):
        bro(cv, x, t, c, h=500, face=1 if x < 960 else -1, mouth="o", brows="raised", k=i)
    for i in range(12):
        sparkle(cv, 140 + i * 150, 200 + 90 * (i % 3), 1.2 * twinkle(t, i))
    cv.rrect(740, 920, 1180, 1030, 20, fill=INK_, w=6)
    text(cv, 960, 975, "فيلمٌ سينمائي", 52, color=YEL)


def shopfront(cv):
    day_sky(cv, ground=FL, sun=(1720, 160))
    cv.rect(300, 300, 1620, FL, fill=(236, 112, 90), w=8)
    cv.rect(300, 300, 1620, 440, fill=(60, 40, 60), w=8)
    text(cv, 960, 372, "التوائم الثلاثة", 80, color=YEL)
    for k in range(9):
        cv.chord([320 + k * 145, 420, 465 + k * 145, 520], 0, 180, fill=RED if k % 2 else WHITE, w=5)
    for x in (380, 1220):
        cv.rect(x, 560, x + 320, 800, fill=(255, 236, 170), w=7)
    cv.rect(840, 560, 1080, FL, fill=(130, 80, 56), w=7)


@scene(shopfront)
def restaurant(cv, t, d):
    for i, (x, c) in enumerate(((560, RC), (960, EC), (1360, DC))):
        bro(cv, x, t, c, h=440, gy=FL + 110, mouth="grin", arms=((-150 + 16 * math.sin(t * 6 + i), -110), (80, 85)), k=i)


@scene(shopfront)
def queue_rest(cv, t, d):
    cols = (BLUE_, TEAL, PUR, RED, GRN, ORG, (90, 90, 120))
    for i in range(7):
        x = 220 + i * 250 - 60 * ease(t / d)
        civ(cv, x, t, cols[i], h=400, face=1 if x < 960 else -1, k=i, gy=FL + 140, mouth="grin")
    for i in range(6):
        heart_(cv, 400 + i * 230, 300 - 200 * ((t * 0.3 + i / 6) % 1), 0.7)


def couple(cv, x, t, c1, c2, mouth="flat", **kw):
    civ(cv, x - 95, t, c1, h=470, face=1, mouth=mouth, brows="worried", mustache=True, **kw)
    woman(cv, x + 95, t, h=450, face=-1, mouth=mouth, brows="worried")


@scene(HOME)
def parents(cv, t, d):
    couple(cv, 360, t, (80, 90, 130), 0)
    couple(cv, 960, t, (110, 80, 60), 0)
    couple(cv, 1560, t, (60, 100, 90), 0)
    for k, x in enumerate((360, 960, 1560)):
        q(cv, x, 300, 140, t, 0.4 + k * 0.5)


@scene(office_bg)
def agency(cv, t, d):
    civ(cv, 1360, t, (70, 70, 90), h=600, face=-1, glasses=True, mouth="o" if int(t * 4) % 2 else "smile", gy=900)
    cv.rect(1000, 780, 1760, 1000, fill=(120, 74, 52), w=8)
    cv.rrect(1180, 850, 1580, 940, 12, fill=YEL, w=6)
    text(cv, 1380, 896, "وكالة التبنّي", 46, color=INK_)
    couple(cv, 520, t, (80, 90, 130), 0)


@scene(office_bg)
def umbrella(cv, t, d):
    cv.rect(80, 260, 420, FL, fill=(120, 80, 56), w=10)
    seen = t > d * 0.5
    u = ease((t - d * 0.3) / 0.8)
    civ(cv, 150 + 260 * u, t, (80, 90, 130), h=520, face=1, mouth="o" if seen else "flat", brows="raised", mustache=True)
    for i, x in enumerate((1150, 1520)):
        civ(cv, x, t, ((70, 70, 90), PUR)[i], h=520, face=1 - 2 * i, mouth="grin", glasses=i == 0,
            arms=((-20, -70), (100, 85)) if i == 0 else ((80, 95), (200, 250)), k=i)
    for gx in (1270, 1400):
        cv.poly([(gx - 34, 560), (gx + 34, 560), (gx, 620)], fill=(240, 200, 80), w=5)
        cv.line([(gx, 620), (gx, 680)], w=8)
    for i in range(14):
        a = (t * 0.7 + i / 14) % 1
        cv.circle(1335 + 260 * math.sin(i * 5) * a, 540 - 300 * a, 12, fill=(255, 240, 150), out=None)
    if seen:
        big(cv, 620, 220, "يحتفلون", 110, t, d * 0.5)


def home_(cv, x, w_, c, roof, lbl, t, t0):
    u = pop(t, t0)
    if u < 0.3:
        return
    u = min(1.0, u)
    top = FL - w_ * u
    cv.rect(x - 220, top, x + 220, FL, fill=c, w=8)
    cv.poly([(x - 260, top), (x, top - 180 * u), (x + 260, top)], fill=roof, w=8)
    for dx in (-130, 50):
        cv.rect(x + dx, top + 60 * u, x + dx + 80, top + 140 * u, fill=(255, 236, 170), w=5)
    chip(cv, x, FL + 100, lbl, t, t0 + 0.3, w=190)


@scene(rays((60, 70, 200), (30, 30, 100), WHITE))
def three_homes(cv, t, d):
    home_(cv, 380, 250, (170, 170, 180), (100, 90, 90), "عمّال", t, 0.3)
    home_(cv, 960, 360, (236, 150, 80), (150, 70, 60), "متوسّطة", t, 1.2)
    home_(cv, 1540, 470, (110, 190, 140), (60, 90, 130), "ميسورة", t, 2.1)
    bro(cv, 380, t, DC, h=250, gy=FL + 20)
    bro(cv, 960, t, EC, h=250, gy=FL + 20)
    bro(cv, 1540, t, RC, h=250, gy=FL + 20)


@scene(flat((245, 110, 150), (190, 60, 130), (100, 64, 80), (60, 40, 50)))
def sisters(cv, t, d):
    for i, (x, c) in enumerate(((380, DC), (960, EC), (1540, RC))):
        kid(cv, x - 90, t, c, h=360, k=i)
        woman(cv, x + 110, t, h=460, face=-1, mouth="smile")
        chip(cv, x, 260, "أختٌ متبنّاة", t, 0.4 + i * 0.6, w=210, size=50)


@scene(HOME)
def visitors(cv, t, d):
    civ(cv, 1450, t, (70, 80, 100), h=580, face=-1, glasses=True, long_coat=True, mouth="smile", arms=((100, 85), (190, 200)))
    cv.rect(1210, 650, 1330, 790, fill=(200, 160, 110), w=6)
    for k in range(4):
        cv.line([(1225, 680 + k * 26), (1315, 680 + k * 26)], w=5, c=(90, 70, 50))
    kid(cv, 900, t, EC, h=400, face=1, mouth="grin")
    cv.rect(680, 900, 780, 960, fill=RED, w=5)
    cv.circle(1020, 940, 34, fill=YEL, w=5)
    woman(cv, 340, t, h=560, face=1, mouth="smile", arms=((0, -10), (100, 85)))
    cv.rect(450, 640, 520, 700, fill=WHITE, w=5)


@scene(flat((90, 120, 230), (60, 70, 170), (80, 70, 90), (50, 44, 62)))
def camera(cv, t, d):
    kid(cv, 1350, t, DC, h=480, face=-1, mouth="grin", arms=((-30 + 20 * math.sin(t * 3), -60), (100, 85)))
    for i, c in enumerate((RED, YEL, GRN)):
        cv.rect(1500 + i * 30, FL + 30 - i * 90, 1610 + i * 30, FL + 110 - i * 90, fill=c, w=6)
    cv.line([(520, FL + 60), (600, 620), (680, FL + 60)], w=14, c=INK_)
    cv.rrect(470, 460, 760, 650, 30, fill=(60, 60, 70), w=9)
    cv.poly([(760, 520), (860, 470), (860, 640), (760, 590)], fill=(90, 90, 105), w=8)
    for x in (540, 690):
        cv.circle(x, 420, 62, fill=(80, 80, 92), w=8)
        cv.line([(x, 420), (x + 50 * math.cos(t * 7), 420 + 50 * math.sin(t * 7))], w=8, c=WHITE)
    if int(t * 2) % 2 == 0:
        cv.circle(520, 500, 22, fill=RED, out=None)
    civ(cv, 260, t, (70, 80, 100), h=500, face=1, glasses=True, mouth="flat")


@scene(flat((160, 220, 140), (110, 180, 110), (110, 100, 90), (70, 64, 58)))
def route(cv, t, d):
    for x, c in ((330, DC), (1590, EC)):
        cv.rect(x - 180, 520, x + 180, 800, fill=c, w=8)
        cv.poly([(x - 220, 520), (x, 360), (x + 220, 520)], fill=(150, 70, 60), w=8)
        kid(cv, x, t, c, h=240, gy=800)
    for i in range(14):
        cv.circle(520 + i * 68, 760 - 180 * math.sin(math.pi * i / 13), 9, fill=WHITE, out=None)
    u = (t / max(1.0, d * 0.8)) % 1
    x = 520 + 884 * u
    civ(cv, x, t, (70, 80, 100), h=330, face=1, gy=820 - 180 * math.sin(math.pi * u), glasses=True, mouth="flat")


@scene(cell_bg((60, 60, 90), (30, 30, 52), door=False))
def silent_res(cv, t, d):
    o, head, r = civ(cv, 960, t, (70, 80, 100), h=720, face=0, glasses=True, mouth="flat", arms=((100, 95), (-30, -80)), gy=1000)
    u = ease((t - 1.0) / 0.6)
    if u > 0.05:
        cv.rrect(head[0] - 90 * u, head[1] + 0.3 * r, head[0] + 90 * u, head[1] + 0.62 * r, 16, fill=(200, 200, 205), w=5)
    for x, c in ((360, DC), (1560, EC)):
        cv.circle(x, 450, 150, fill=(245, 240, 230), w=8)
        kid(cv, x, t, c, h=270, gy=600, mouth="smile")
    big(cv, 960, 200, "صمت", 140, t, 1.4, color=WHITE)


@scene(rays((60, 70, 220), (110, 30, 160), WHITE))
def you(cv, t, d):
    civ(cv, 960, t, ORG, h=640, face=0, mouth="o", brows="raised")
    chip(cv, 420, 540, "أتكلّم", t, 0.6, c=GRN, size=90, w=250, col=WHITE)
    chip(cv, 1500, 540, "أسكت", t, 1.2, c=RED, size=90, w=250, col=WHITE)
    big(cv, 960, 220, "لو كنتَ الباحث؟", 110, t)
    cv.rrect(560, 930, 1360, 1010, 40, fill=WHITE, w=6)
    text(cv, 960, 970, "اكتب جوابك في التعليقات", 40, color=INK_)


@scene(office_bg)
def doctor(cv, t, d):
    o, head, r = person(cv, 960, t, (110, 70, 50), h=700, face=0, glasses=True, long_coat=True, mouth="smile", gy=1000, hair=False)
    for dx in (-0.95, 0.95):
        cv.circle(head[0] + dx * r, head[1] - 0.25 * r, 0.25 * r, fill=(190, 190, 195), w=4)
    cv.rect(620, 850, 1300, 1000, fill=(130, 84, 56), w=8)
    cv.rrect(780, 880, 1140, 950, 10, fill=YEL, w=5)
    text(cv, 960, 914, "نويباور", 46, color=INK_)


def dna(cv, x, y, t, s=1.0):
    for i in range(14):
        a = i * 0.55 + t * 2
        yy = y + i * 44 * s - 300 * s
        x0, x1 = x + 110 * s * math.sin(a), x - 110 * s * math.sin(a)
        cv.line([(x0, yy), (x1, yy)], w=10 * s, c=(255, 255, 255, 140))
        cv.circle(x0, yy, 18 * s, fill=(90, 210, 255), w=4)
        cv.circle(x1, yy, 18 * s, fill=(255, 120, 170), w=4)


@scene(flat((245, 70, 90), (170, 30, 80), (60, 40, 70), (40, 26, 50)))
def nature(cv, t, d):
    cv.vgrad((960, 0, W, FL), (40, 110, 220), (30, 50, 140))
    cv.line([(960, 0), (960, H)], w=14, c=WHITE)
    dna(cv, 480, 620, t)
    cv.rect(1250, 560, 1630, FL, fill=(255, 210, 120), w=9)
    cv.poly([(1210, 560), (1440, 370), (1670, 560)], fill=(150, 70, 60), w=9)
    heart_(cv, 1440, 640, 1.6)
    big(cv, 480, 190, "الجينات", 110, t, 0.3, color=WHITE)
    big(cv, 1440, 190, "التربية", 110, t, 1.1)


@scene(rays((20, 24, 60), (60, 16, 60), RED))
def puppet(cv, t, d):
    cv.ell(960 + 40 * math.sin(t), 190, 200, 90, fill=(222, 190, 170), w=8)
    for i, (x, c) in enumerate(((520, RC), (960, EC), (1400, DC))):
        sw = 40 * math.sin(t * 1.6 + i)
        o, head, r = bro(cv, x + sw, t, c, h=470, gy=FL + 40, mouth="flat", brows="worried",
                         arms=((-20, -60), (200, 240)), k=i)
        for p_ in (head, o[0], o[1]):
            cv.line([(960 + 40 * math.sin(t) + (i - 1) * 120, 240), (p_[0], p_[1] - 30)], w=4, c=(255, 255, 255, 170))


@scene(flat((60, 180, 160), (30, 110, 120), (70, 60, 70), (44, 38, 48)))
def split_cards(cv, t, d):
    u = ease((t - d * 0.35) / 1.0)
    for i, (dx, c) in enumerate(((-1, RC), (0, EC), (1, DC))):
        x = 960 + dx * (130 + 440 * u)
        cv.rrect(x - 180, 330, x + 180, 900, 30, fill=(250, 246, 232), w=9)
        kid(cv, x, t, c, h=360, gy=830)
        chip(cv, x, 970, ("بيت ١", "بيت ٢", "بيت ٣")[i], t, d * 0.55, w=140, size=48)
    if t > d * 0.3:
        big(cv, 960, 210, "تفريق", 120, t, d * 0.3)


@scene(flat((90, 60, 150), (50, 30, 100), (60, 50, 80), (36, 30, 50)))
def many(cv, t, d):
    cols = (RC, EC, DC, PUR, RED, TEAL, ORG, GRN)
    for j in range(2):
        for i in range(6):
            x, y = 230 + i * 292, 540 + j * 380
            u = pop(t, 0.2 + 0.15 * (i + j * 6))
            if u > 0.4:
                c = cols[(i // 2 + j * 3) % 8]
                kid(cv, x, t, c, h=300, gy=y, mouth="flat", k=i)
    for i in range(3):
        for j in range(2):
            x, y = 376 + i * 584, 400 + j * 380
            if t > d * 0.5:
                text(cv, x, y, "؟", 80, color=YEL, stroke=8, stroke_color=INK_)


@scene(rays((70, 50, 40), (26, 18, 16), YEL))
def locked_file(cv, t, d):
    cv.rrect(560, 320, 1360, 900, 30, fill=(214, 170, 100), w=10)
    cv.rrect(600, 270, 900, 340, 16, fill=(214, 170, 100), w=8)
    text(cv, 960, 450, "الدراسة", 100, color=INK_)
    u = ease((t - 1.2) / 0.5)
    y = 300 + 420 * u
    cv.arc(960, y - 70, 80, 180, 360, w=34, c=(190, 195, 205))
    cv.rrect(830, y - 70, 1090, y + 130, 30, fill=(255, 200, 40), w=9)
    cv.circle(960, y + 10, 30, fill=INK_, out=None)
    big(cv, 960, 160, "لم تُنشر", 120, t, 1.6, color=WHITE)


@scene(cell_bg((50, 60, 100), (20, 26, 56), door=False))
def shadow(cv, t, d):
    for i, (x, c) in enumerate(((520, RC), (960, EC), (1400, DC))):
        cv.ell(x + 120, FL + 60, 200, 46, fill=(10, 8, 20, 170), out=None)
        bro(cv, x, t, c, h=560, mouth="flat", brows="worried", look=(0, 1), k=i)
    cv.rect(0, 0, W, H, fill=(10, 10, 40, int(90 * ease(t / 2))), out=None)


@scene(flat((250, 170, 110), (210, 110, 110), (100, 70, 66), (64, 46, 46)))
def lost_years(cv, t, d):
    n = int(min(19, 19 * t / (d * 0.7)))
    big(cv, 960, 230, str(n).translate(str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")) + " عامًا", 140, t, 0.1, color=WHITE)
    cv.rrect(760, 700, 1160, 830, 20, fill=(255, 150, 180), w=7)
    for i in range(5):
        x = 800 + i * 80
        cv.rect(x, 630, x + 18, 700, fill=YEL, w=4)
        cv.ell(x + 9, 605 + 5 * math.sin(t * 12 + i), 12, 24, fill=ORG, out=None)
    kid(cv, 480, t, RC, h=420, face=1, mouth="flat")
    for x in (1340, 1640):
        cv.circle(x, 620, 70, fill=(255, 255, 255, 60), out=WHITE, w=6)
        text(cv, x, 624, "؟", 80, color=WHITE)


@scene(shopfront)
def quarrel(cv, t, d):
    u = ease((t - d * 0.6) / 1.4)
    bro(cv, 600, t, EC, h=500, face=1, mouth="o" if int(t * 4) % 2 else "flat", brows="worried", gy=FL + 110,
        arms=((-20, -60), (100, 85)))
    bro(cv, 960, t, DC, h=500, face=-1, mouth="o" if int(t * 4 + 1) % 2 else "flat", brows="worried", gy=FL + 110)
    bro(cv, 1300 + 420 * u, t, RC, h=500, face=1 if u > 0.05 else -1, mouth="flat", brows="worried", gy=FL + 110)
    for k in range(3):
        cv.line([(760 + 40 * k, 300), (790 + 40 * k, 360 + 20 * math.sin(t * 12 + k))], w=12, c=YEL)


@scene(NIGHT)
def eddy(cv, t, d):
    cv.glow(960, 620, 520, (255, 190, 110), 90)
    bro(cv, 960, t, EC, h=640, mouth="flat", brows="worried", look=(0, 1))
    for i in range(30):
        sparkle(cv, (i * 311) % W, (i * 137) % 500, 0.5 * twinkle(t, i))


@scene(flat((14, 14, 30), (30, 24, 44), (30, 24, 30), (14, 12, 18)))
def candle(cv, t, d):
    f = 8 * math.sin(t * 9) + 4 * math.sin(t * 23)
    cv.glow(960, 500, 420 + f * 4, (255, 180, 80), 150)
    cv.rrect(915, 560, 1005, FL, 16, fill=(245, 235, 215), w=6)
    cv.poly([(960 + f, 430), (990, 510), (960, 545), (930, 510)], fill=(255, 190, 50), out=None)
    cv.ell(960, 515, 14, 28, fill=(255, 250, 200), out=None)
    text(cv, 960, 990, "١٩٩٥   ١٩٦١", 70, color=(230, 220, 200))


@scene(rays((60, 50, 110), (24, 20, 50), WHITE))
def two(cv, t, d):
    bro(cv, 520, t, RC, h=620, face=1, mouth="flat", brows="worried")
    bro(cv, 1400, t, DC, h=620, face=-1, mouth="flat", brows="worried")
    for i in range(24):
        a = i * math.pi / 12
        if i % 2 == 0:
            cv.arc(960, 620, 170, i * 15, i * 15 + 10, w=10, c=(245, 140, 40))
    q(cv, 960, 270, 170, t, 0.6)


@scene(office_bg)
def journalist(cv, t, d):
    civ(cv, 620, t, (90, 110, 70), h=620, face=1, glasses=True, mouth="flat", brows="raised", arms=((10, -30), (100, 85)))
    x = 1150 + 180 * math.sin(t * 1.6)
    box_(cv, 1250, 800, t, lbl="ملفّات")
    cv.circle(x, 560, 130, fill=(220, 240, 255, 100), w=20)
    cv.line([(x - 92, 652), (x - 220, 790)], w=36, c=(80, 50, 40))
    chip(cv, 620, 240, "صحفيّ", t, 0.4, w=170)


def shelves(cv):
    cv.vgrad((0, 0, W, FL), (90, 66, 50), (60, 42, 34))
    cv.vgrad((0, FL, W, H), (50, 36, 30), (30, 22, 18))
    for x in (80, 1440):
        for r_ in range(4):
            y = 200 + r_ * 170
            cv.rect(x, y, x + 400, y + 150, fill=(150, 106, 68), w=7)
            for k in range(5):
                cv.rect(x + 18 + k * 76, y + 18, x + 84 + k * 76, y + 144, fill=(TEAL, ORG, PUR, GRN, RED)[(k + r_) % 5], w=4)


@scene(shelves)
def archive(cv, t, d):
    u = ease(t / (d * 0.6))
    civ(cv, 640, t, (110, 70, 50), h=520, face=1, mouth="flat", glasses=True, arms=((0, -20), (20, 0)))
    box_(cv, 900 + 260 * u, 700, t, lbl="ييل")


@scene(shelves)
def seal(cv, t, d):
    box_(cv, 960, 720, t, lbl="مختوم", glow=0.5)
    u = pop(t, 0.8)
    if u > 0.1:
        cv.circle(960, 330, 200 * u, fill=(200, 30, 40), w=12)
        text(cv, 960, 300, "لا يُفتح قبل", 46 * u, color=WHITE)
        text(cv, 960, 385, "٢٠٦٥", 100 * u, color=YEL)


@scene(flat((40, 20, 40), (90, 30, 60), (60, 30, 40), (30, 16, 22)))
def cinema(cv, t, d):
    cv.rect(360, 180, 1560, 760, fill=(240, 244, 255), w=14)
    for i, (x, c) in enumerate(((660, RC), (960, EC), (1260, DC))):
        bro(cv, x, t, c, h=420, gy=720, mouth="grin", k=i)
    cv.poly([(960, 1080), (360, 180), (1560, 180)], fill=(255, 255, 220, 28), out=None)
    for i in range(10):
        x = 100 + i * 192
        cv.circle(x, 960 - 8 * abs(math.sin(t * 3 + i)), 66, fill=INK_, out=None)
        cv.rrect(x - 90, 1010, x + 90, 1120, 50, fill=INK_, out=None)


@scene(flat((60, 120, 220), (40, 60, 150), (70, 60, 80), (44, 38, 54)))
def pages(cv, t, d):
    for i in range(16):
        u = pop(t, 0.15 * i)
        if u > 0.2:
            x = 720 + (i % 3) * 40 + 20 * math.sin(i * 3)
            y = 930 - i * 28
            cv.rot_rect(x, y, 440, 90, math.sin(i * 7) * 7, (250, 248, 240), INK_, 5)
    bro(cv, 320, t, RC, h=520, face=1, mouth="o", brows="raised")
    bro(cv, 1600, t, DC, h=520, face=-1, mouth="o", brows="raised")
    big(cv, 960, 220, "آلاف الصفحات", 110, t, 1.0, color=WHITE)


@scene(rays((40, 40, 60), (8, 8, 16), YEL, cx=960, cy=100))
def redacted(cv, t, d):
    cv.rect(520, 140, 1400, 960, fill=(248, 244, 232), w=10)
    n = int(14 * ease(t / (d * 0.8)))
    rnd = random.Random(4)
    for k in range(14):
        y = 220 + k * 52
        cv.line([(580, y), (1340, y)], w=12, c=(170, 164, 150))
        w0, x0 = rnd.randint(240, 620), rnd.randint(580, 720)
        if k < n:
            cv.rect(x0, y - 22, x0 + w0, y + 20, fill=(12, 10, 14), out=None)


@scene(HOME)
def empty_chair(cv, t, d):
    cv.rect(840, 500, 1080, 760, fill=(130, 80, 50), w=9)
    cv.rect(820, 740, 1100, 800, fill=(150, 96, 60), w=9)
    for x in (840, 1070):
        cv.line([(x, 800), (x, FL + 60)], w=20, c=(110, 70, 44))
    bro(cv, 380, t, RC, h=520, face=1, mouth="flat", brows="worried")
    bro(cv, 1540, t, DC, h=520, face=-1, mouth="flat", brows="worried")
    big(cv, 960, 280, "لا اعتذار", 110, t, 1.2, color=WHITE)


@scene(flat((50, 180, 120), (26, 120, 90), (90, 70, 60), (60, 46, 40)))
def consent(cv, t, d):
    cv.rect(720, 220, 1200, 860, fill=(250, 248, 240), w=10)
    text(cv, 960, 310, "موافقة", 80, color=INK_)
    for k in range(5):
        cv.line([(780, 420 + k * 70), (1140, 420 + k * 70)], w=12, c=(170, 164, 150))
    u = pop(t, 1.0)
    if u > 0.1:
        cv.circle(960, 760, 80 * u, fill=GRN, w=8)
        cv.line([(920, 762), (950, 795), (1010, 725)], w=20, c=WHITE)
    civ(cv, 420, t, BLUE_, h=560, face=1, mouth="smile", arms=((-10, -20), (100, 85)))
    civ(cv, 1500, t, ORG, h=560, face=-1, mouth="smile")


@scene(rays((30, 190, 230), (40, 90, 200), WHITE))
def subscribe(cv, t, d):
    civ(cv, 1500, t, ORG, h=640, face=-1, mouth=say("N", t), arms=((100, 85), (-150 + 14 * math.sin(t * 5), -110)))
    s = 1 + 0.05 * math.sin(t * 7)
    cv.rrect(560 - 300 * s, 430 - 90 * s, 560 + 300 * s, 430 + 90 * s, 50, fill=(225, 30, 40), w=10)
    text(cv, 560, 430, "اشترك", 100 * s, color=WHITE)
    bell(cv, 1040, 430, s=1.3)
    click = (t % 1.4) < 0.15
    cursor_hand(cv, 640 + (0 if click else 14), 540 + (0 if click else 16), s=1.1)
    cv.rrect(230, 700, 1100, 820, 40, fill=YEL, w=7)
    text(cv, 665, 760, "ما أوّل سؤالٍ لتوأمك؟", 58, color=INK_)


if __name__ == "__main__":
    missing = {x[3] for x in M.S} - set(SC)
    assert not missing, missing
    run(SC, M.S, DIR, hook_scene=("three", 4.0, 6.0))
