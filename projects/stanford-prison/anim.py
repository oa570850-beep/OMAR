"""مشاهد متحركة لفيديو سجن ستانفورد (1920x1080). python3 anim.py N DUR OUT | still N T OUT | hook"""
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


# ---------- المقدمة ----------
@scene(rays((40, 160, 220), (20, 90, 170), WHITE))
def student(cv, t, d):
    o, head, r = civ(cv, 960, t, (70, 180, 100), h=600, face=0, glasses=True, mouth="grin")
    for i in range(6):
        a = t * 0.7 + i * math.pi / 3
        sparkle(cv, head[0] + 420 * math.cos(a), 560 + 260 * math.sin(a), 0.9 + 0.3 * twinkle(t, i))
    big(cv, 960, 210, "طالبٌ مسالم", 100, t, color=WHITE)


@scene(cell_bg((96, 40, 110), (54, 24, 76)))
def night_guard(cv, t, d):
    cv.glow(1600, 200, 260, (150, 170, 255), 120)
    guard(cv, 640, t, h=640, face=1, baton=True, arms=((-10, -50), (100, 85)), mouth="o" if int(t * 3) % 2 else "grin")
    for i, x in enumerate((1180, 1430)):
        u = 18 * math.sin(t * 3 + i * 2)
        prisoner(cv, x + u, t, ("8612", "819")[i], h=430, face=-1, k=i, sit=True, gy=FL + 20)
    big(cv, 960, 200, "منتصف الليل", 100, t)


@scene(rays((250, 130, 40), (200, 60, 60), YEL))
def world(cv, t, d):
    cv.circle(960, 620, 300, fill=(60, 150, 230), w=10)
    rnd = random.Random(5)
    for i in range(9):
        a = rnd.uniform(0, 6.28) + t * 0.25
        rr = rnd.uniform(40, 220)
        cv.ell(960 + rr * math.cos(a), 620 + rr * 0.7 * math.sin(a), 90, 55, fill=GRN, out=None)
    for i, x in enumerate((230, 450, 1470, 1690)):
        civ(cv, x, t, (PUR, TEAL, BLUE_, RED)[i], h=430, face=1 if x < 960 else -1, k=i, mouth="o")
    big(cv, 960, 200, "٥٠ سنة", 150, t)


@scene(rays((48, 30, 96), (12, 10, 36), PUR))
def tape_tease(cv, t, d):
    cv.glow(960, 620, 560, (255, 80, 90), 110)
    cv.rrect(520, 420, 1400, 860, 40, fill=(44, 46, 62), w=10)
    for x in (760, 1160):
        tape_reel(cv, x, 610, r=140)
        for k in range(3):
            a = t * 3 + k * 2.1
            cv.line([(x, 610), (x + 110 * math.cos(a), 610 + 110 * math.sin(a))], w=12, c=(210, 214, 230))
    cv.rect(800, 780, 1120, 830, fill=RED, w=5)
    text(cv, 960, 805, "سرّي", 44, color=WHITE)
    for i in range(24):
        hh = 20 + 70 * abs(math.sin(t * 7 + i * 0.7))
        cv.line([(400 + i * 48, 300 - hh), (400 + i * 48, 300 + hh)], w=20, c=YEL)


# ---------- الإعلان ----------
@scene(flat((40, 190, 190), (20, 120, 150), (120, 82, 60), (70, 48, 40)))
def paper(cv, t, d):
    cv.rot_rect(960, 570, 1100, 660, -2, (252, 246, 228), INK_, 8)
    text(cv, 960, 310, "الصحيفة اليومية", 74, color=INK_)
    cv.line([(470, 370), (1450, 370)], w=8, c=INK_)
    for k in range(6):
        cv.line([(480, 440 + k * 55), (740, 440 + k * 55)], w=12, c=(170, 164, 150))
        cv.line([(1180, 440 + k * 55), (1440, 440 + k * 55)], w=12, c=(170, 164, 150))
    s = 1 + 0.04 * math.sin(t * 5)
    cv.rrect(960 - 190 * s, 600 - 180 * s, 960 + 190 * s, 600 + 180 * s, 18, fill=YEL, w=8)
    text(cv, 960, 490, "مطلوب طلّاب", 52, color=INK_)
    text(cv, 960, 610, "١٥ دولارًا", 72, color=RED)
    text(cv, 960, 720, "في اليوم", 52, color=INK_)
    cursor_hand(cv, 1130 + 20 * math.sin(t * 2), 760 + 12 * math.cos(t * 2), s=1.1)


@scene(flat((255, 190, 60), (240, 120, 60), (90, 60, 70), (60, 40, 50)))
def queue(cv, t, d):
    cols = (BLUE_, TEAL, PUR, RED, GRN, (90, 90, 120), ORG)
    for i in range(7):
        x = 260 + i * 210 + 12 * math.sin(t * 2 + i)
        civ(cv, x, t, cols[i], h=460 - (i % 3) * 25, face=1, k=i, gy=FL + 40 + (i % 2) * 20)
    cv.rrect(1720, 420, 1890, 920, 16, fill=(120, 70, 50), w=8)
    cv.circle(1750, 680, 14, fill=YEL, w=4)
    n = int(min(75, 75 * t / max(1.0, d * 0.7)))
    big(cv, 720, 210, "متقدّمون " + str(n).translate(str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")), 100, t, color=WHITE)


@scene(office_bg)
def zimbardo(cv, t, d):
    zim(cv, 960, t, h=680, face=0, arms=((100, 80), (80, 100)) if not Dg.speaking("Z", t) else None)
    cv.rect(620, 850, 1300, 1000, fill=(130, 84, 56), w=8)
    cv.rrect(800, 880, 1120, 950, 10, fill=YEL, w=5)
    text(cv, 960, 914, "زيمباردو", 44, color=INK_)


@scene(rays((255, 120, 60), (190, 50, 90), YEL, cx=1300))
def zimbardo_q(cv, t, d):
    zim(cv, 420, t, h=700, face=1)
    p = pop(t, 0.2)
    if p > 0.1:
        bubble(cv, 1270, 430, 920 * p, 430 * p, "", tail=(-1, 1))
    big(cv, 1270, 340, "الإنسان", 110, t, 0.5, color=BLUE_, stroke=4)
    big(cv, 1270, 500, "أم المكان؟", 110, t, 1.6, color=RED, stroke=4)


@scene(flat((90, 120, 230), (60, 70, 170), (80, 70, 90), (50, 44, 62)))
def lineup(cv, t, d):
    for k in range(7):
        cv.line([(0, 250 + k * 90), (W, 250 + k * 90)], w=4, c=(255, 255, 255, 60))
    cols = (BLUE_, TEAL, PUR, RED, GRN, ORG, (90, 90, 120), (200, 80, 140))
    for i in range(8):
        x = 190 + i * 220
        civ(cv, x, t, cols[i], h=470, face=0, k=i)
        if t > 0.6 + i * 0.3:
            cv.circle(x, 250, 46, fill=GRN, w=5)
            cv.line([(x - 22, 250), (x - 5, 268), (x + 26, 232)], w=12, c=WHITE)


@scene(rays((30, 170, 160), (16, 80, 110), WHITE))
def coin(cv, t, d):
    u = (t % 2.2) / 2.2
    y = 640 - 380 * math.sin(math.pi * u)
    sq = abs(math.cos(t * 9)) if u < 0.9 else 1.0
    cv.ell(960, y, 170 * max(0.08, sq), 170, fill=(255, 204, 50), w=10)
    if sq > 0.5:
        text(cv, 960, y + 6, "؟", 150, color=(150, 100, 20))
    guard(cv, 360, t, h=540, face=1, baton=True)
    prisoner(cv, 1560, t, "416", h=520, face=-1)
    big(cv, 360, 220, "وجه", 90, t, 0.8)
    big(cv, 1560, 220, "ظهر", 90, t, 1.4, color=WHITE)


@scene(flat((245, 70, 90), (170, 30, 80), (60, 40, 70), (40, 26, 50)))
def split(cv, t, d):
    cv.vgrad((960, 0, W, FL), (40, 110, 220), (30, 50, 140))
    cv.line([(960, 0), (960, H)], w=16, c=WHITE)
    guard(cv, 520, t, h=620, face=1, arms=((60, 40), (120, 140)))
    prisoner(cv, 1400, t, "819", h=600, face=-1)
    big(cv, 520, 220, "سجّان", 110, t, 0.4, color=WHITE)
    big(cv, 1400, 220, "سجين", 110, t, 0.9)


# ---------- الاعتقال ----------
def police_car(cv, x, y, t):
    cv.rrect(x - 260, y - 150, x + 260, y - 20, 40, fill=WHITE, w=8)
    cv.poly([(x - 150, y - 150), (x - 90, y - 240), (x + 90, y - 240), (x + 150, y - 150)], fill=(30, 36, 60), w=8)
    red = int(t * 5) % 2 == 0
    cv.rect(x - 60, y - 275, x, y - 240, fill=RED if red else (90, 30, 40), w=4)
    cv.rect(x, y - 275, x + 60, y - 240, fill=BLUE_ if not red else (30, 40, 90), w=4)
    cv.glow(x + (-30 if red else 30), y - 258, 220, (255, 60, 70) if red else (70, 120, 255), 150)
    for dx in (-160, 160):
        cv.circle(x + dx, y - 20, 55, fill=(34, 34, 40), w=6)
        cv.circle(x + dx, y - 20, 22, fill=(180, 184, 192), w=4)


@scene(street_bg)
def arrest(cv, t, d):
    police_car(cv, 1540 - 500 * (1 - ease(t / 1.4)), FL + 110, t)
    person(cv, 500, t, (40, 60, 130), h=540, face=1, arms=((20, 0), (100, 85)), mouth="flat")
    cv.ell(500, 500, 70, 16, fill=(30, 40, 90), w=4)
    civ(cv, 790, t, (240, 150, 50), h=510, face=-1, who="P", mouth="o", brows="worried",
        arms=((110, 40), (70, 140)))
    civ(cv, 180, t, PUR, h=420, face=1, mouth="o", brows="raised", k=3)


@scene(corridor_bg)
def corridor(cv, t, d):
    s = ease(t / d)
    for i, x in enumerate((760, 1140)):
        o, head, r = civ(cv, x + (i * 2 - 1) * 90 * s, t, (BLUE_, ORG)[i], h=420 + 140 * s, face=0, k=i, mouth="flat",
                         gy=900 + 80 * s + 6 * abs(math.sin(t * 5 + i)))
        cv.rrect(head[0] - 1.05 * r, head[1] - 0.25 * r, head[0] + 1.05 * r, head[1] + 0.2 * r, 8, fill=INK_, w=3)
    big(cv, 960, 210, "تحت قسم علم النفس", 80, t)


@scene(cell_bg((60, 170, 150), (30, 100, 100), door=False))
def smock(cv, t, d):
    prisoner(cv, 960, t, "8612", h=700, face=0)
    for i, (lbl, x, y, tx) in enumerate((("غطاء للرأس", 380, 380, 870), ("قميص طويل", 1550, 620, 1040),
                                          ("سلسلة في الكاحل", 420, 820, 890))):
        t0 = 0.6 + i * 1.3
        if t > t0:
            cv.line([(x + (170 if x < 960 else -170), y), (tx, y + (0 if i < 2 else 80))], w=8, c=YEL)
            cv.rrect(x - 200, y - 55, x + 200, y + 55, 24, fill=YEL, w=6)
            text(cv, x, y, lbl, 46, color=INK_)


@scene(flat((250, 200, 60), (240, 140, 50), (90, 60, 60), (60, 40, 44)))
def numbers(cv, t, d):
    for i, n in enumerate(("2093", "819", "8612", "416", "5704")):
        x = 260 + i * 350
        prisoner(cv, x, t, n, h=520, face=0, k=i)
        if t > 0.4 + i * 0.35:
            cv.rot_rect(x, 270, 250, 100, -6, RED, INK_, 6)
            text(cv, x, 270, n, 62, color=WHITE)


@scene(rays((70, 90, 60), (28, 36, 30), YEL))
def guards(cv, t, d):
    for i, x in enumerate((480, 960, 1440)):
        guard(cv, x, t, h=580 if i == 1 else 520, face=0 if i == 1 else (1 if i == 0 else -1), k=i, baton=i != 1,
              arms=((60, 130), (120, 50)) if i == 1 else None)
    big(cv, 960, 200, "الزيّ الجديد", 96, t)


@scene(cell_bg((200, 70, 60), (110, 34, 40)))
def guard_shout(cv, t, d):
    guard(cv, 560, t, h=660, face=1, who="G", baton=True)
    prisoner(cv, 1330, t, "2093", h=560, face=-1, who="P", mouth="grin" if t > d * 0.55 else "flat")
    if Dg.speaking("G", t):
        for k in range(3):
            r_ = 60 + 50 * k + 30 * math.sin(t * 10)
            cv.arc(770, 500, r_, -45, 45, w=10, c=YEL)
    big(cv, 960, 210, "قف مستقيمًا" if t < d * 0.55 else "يظنّها لعبة", 90, t)


# ---------- التمرّد ----------
def clock_(cv, x, y, r, t):
    cv.circle(x, y, r, fill=WHITE, w=10)
    for k in range(12):
        a = math.radians(k * 30)
        cv.line([(x + 0.82 * r * math.cos(a), y + 0.82 * r * math.sin(a)),
                 (x + 0.93 * r * math.cos(a), y + 0.93 * r * math.sin(a))], w=6)
    for ang, ln, w in ((math.radians(-90 + 75 + t * 6), 0.5, 14), (math.radians(90 + t * 40), 0.75, 9)):
        cv.line([(x, y), (x + ln * r * math.cos(ang), y + ln * r * math.sin(ang))], w=w, c=INK_)


@scene(cell_bg((34, 50, 110), (16, 24, 64), door=False))
def count(cv, t, d):
    clock_(cv, 960, 330, 160, t)
    for i, x in enumerate((230, 500, 1420, 1690)):
        prisoner(cv, x, t, ("819", "2093", "416", "5704")[i], h=470, face=0, k=i, mouth="o" if i % 2 else "flat")
    guard(cv, 960, t, h=420, face=0, baton=True, gy=FL + 90,
          mouth="o" if int(t * 2.5) % 2 else "grin")
    if int(t * 2.5) % 2:
        big(cv, 1220, 620, "صفّارة", 70, t, 0.0)


@scene(cell_bg((210, 96, 40), (130, 50, 36), door=False))
def pushups(cv, t, d):
    guard(cv, 1450, t, h=640, face=-1, who="G", baton=True)
    n = int(t * 1.6) % 20 + 1
    u = abs(math.sin(t * 1.6 * math.pi))
    y = 850 - 110 * u
    cv.line([(360, FL), (560, y + 20), (800, y - 20)], w=12)
    cv.poly([(470, y - 45), (760, y - 75), (780, y + 10), (500, y + 45)], fill=SMOCK, w=6)
    cv.line([(730, y - 20), (760, FL)], w=10)
    cv.circle(850, y - 60, 70, fill=SKIN, w=6)
    cv.circle(875, y - 65, 8, fill=INK_, out=None)
    cv.line([(850, y - 30), (885, y - 35)], w=6)
    if u < 0.4:
        cv.ell(930, y - 100, 10, 18, fill=(120, 200, 255), w=3)
    cv.rrect(520, 220, 820, 420, 40, fill=WHITE, w=8)
    text(cv, 670, 320, str(n), 140, color=RED)


def bed_(cv, x, y, ang, c=(70, 120, 220)):
    cv.rot_rect(x, y, 420, 130, ang, c, INK_, 7)
    cv.rot_rect(x, y - 4, 400, 40, ang, WHITE, INK_, 4)


@scene(cell_bg((140, 60, 170), (80, 30, 110)))
def barricade(cv, t, d):
    shake = 8 * math.sin(t * 22) if int(t) % 2 else 0
    bed_(cv, 960 + shake, 800, 6)
    bed_(cv, 900 - shake, 660, -12, (240, 120, 50))
    bed_(cv, 1000 + shake, 540, 18, (60, 180, 120))
    for i, x in enumerate((520, 1400)):
        prisoner(cv, x, t, ("8612", "819")[i], h=520, face=1 - 2 * i, k=i, who="P" if i == 0 else None, mouth="o",
                 arms=((-120, -100), (-60, -80)))
    big(cv, 960, 230, "لن نخرج", 130, t)


@scene(cell_bg((40, 90, 130), (20, 46, 80)))
def extinguisher(cv, t, d):
    o, head, r = guard(cv, 420, t, h=600, face=1, arms=((10, 0), (30, -10)))
    hx, hy = o[0]
    cv.rrect(hx - 60, hy - 40, hx + 40, hy + 120, 30, fill=RED, w=7)
    cv.line([(hx + 30, hy - 30), (hx + 110, hy - 40)], w=16, c=INK_)
    rnd = random.Random(int(t * 12))
    for i in range(70):
        u = rnd.random()
        cv.circle(hx + 120 + 850 * u, hy - 40 + rnd.uniform(-160, 160) * u, 14 + 60 * u, fill=(245, 250, 255, 120), out=None)
    for i, x in enumerate((1380, 1650)):
        prisoner(cv, x + 14 * math.sin(t * 17 + i), t, ("416", "2093")[i], h=480, face=-1, k=i, mouth="o",
                 arms=((200, 250), (160, 280)))


@scene(flat((255, 190, 90), (230, 130, 70), (100, 70, 60), (60, 44, 40)))
def privilege(cv, t, d):
    cv.rect(960, 0, W, FL, fill=(60, 60, 90), out=None)
    cv.rect(330, 720, 800, 760, fill=(130, 80, 50), w=6)
    for i, c in enumerate((RED, YEL, GRN)):
        cv.ell(400 + i * 165, 700, 70, 28, fill=WHITE, w=5)
        cv.circle(400 + i * 165, 672, 34, fill=c, w=4)
    prisoner(cv, 250, t, "819", h=470, face=1, mouth="grin", brows="neutral")
    for i, x in enumerate((1280, 1640)):
        prisoner(cv, x, t, ("8612", "416")[i], h=500, face=-1, k=i)
    bars_(cv, 1010, 1900, 250, FL)
    big(cv, 560, 230, "زنزانة مميّزة", 90, t)


@scene(cell_bg((110, 40, 60), (60, 20, 40)))
def suspicion(cv, t, d):
    prisoner(cv, 520, t, "2093", h=600, face=1, look=(1, 0))
    prisoner(cv, 960, t, "819", h=600, face=0, look=(math.sin(t * 2), 0))
    prisoner(cv, 1400, t, "416", h=600, face=-1, look=(-1, 0))
    q(cv, 520, 260, 130, t, 0.3)
    q(cv, 960, 210, 170, t, 0.9)
    q(cv, 1400, 260, 130, t, 1.5)


@scene(rays((60, 70, 220), (110, 30, 160), WHITE))
def you(cv, t, d):
    civ(cv, 960, t, ORG, h=640, face=0, mouth="o", brows="raised")
    for x, c, lbl, t0 in ((420, RED, "أتمرّد", 0.6), (1500, TEAL, "أسكت", 1.2)):
        p = pop(t, t0)
        if p > 0.1:
            s = p * (1 + 0.04 * math.sin(t * 5 + x))
            cv.rrect(x - 250 * s, 540 - 120 * s, x + 250 * s, 540 + 120 * s, 60 * s, fill=c, w=10)
            text(cv, x, 540, lbl, 100 * s, color=WHITE, stroke=4, stroke_color=INK_)
    big(cv, 960, 220, "لو كنتَ مكانهم؟", 110, t)
    cv.rrect(560, 930, 1360, 1010, 40, fill=WHITE, w=6)
    text(cv, 960, 970, "اكتب جوابك في التعليقات", 40, color=INK_)


# ---------- الانهيار ----------
@scene(cell_bg((180, 40, 60), (80, 16, 40)))
def breakdown(cv, t, d):
    sx = 14 * math.sin(t * 24)
    prisoner(cv, 960 + sx, t, "8612", h=700, face=0, who="P", mouth="o", arms=((200, 290), (-20, -110)))
    for i in range(6):
        a = i * 1.1 + t * 4
        cv.line([(960 + 300 * math.cos(a), 470 + 220 * math.sin(a)), (960 + 390 * math.cos(a), 470 + 290 * math.sin(a))],
                w=12, c=YEL)
    for dx in (-60, 60):
        yy = 520 + (t * 260 + dx) % 200
        cv.ell(960 + dx + sx, yy, 11, 20, fill=(120, 200, 255), w=3)


@scene(corridor_bg)
def leaving(cv, t, d):
    u = ease(t / d)
    civ(cv, 960, t, (240, 150, 50), h=600 - 320 * u, face=0, gy=1000 - 280 * u, mouth="flat")
    cv.rrect(1360, 860, 1860, 1000, 30, fill=YEL, w=8)
    text(cv, 1610, 930, "تذكّره", 70, color=INK_)
    cv.circle(1760, 300, 90, fill=WHITE, w=8)
    text(cv, 1760, 302, "١", 90, color=RED)


@scene(flat((60, 180, 120), (30, 110, 90), (70, 60, 70), (44, 38, 48)))
def rumor(cv, t, d):
    cols = (BLUE_, PUR, RED, ORG)
    for i, x in enumerate((300, 700, 1200, 1600)):
        guard(cv, x, t, h=500, face=1 if i % 2 == 0 else -1, k=i, mouth="o" if int(t * 3 + i) % 2 else "flat")
        p = pop(t, 0.3 + i * 0.7)
        if p > 0.1:
            bubble(cv, x, 250, 250 * p, 150 * p, "سيقتحمون" if i % 2 else "سيعود", size=44 * p, tail=(0, 1))


@scene(office_bg)
def warden(cv, t, d):
    zim(cv, 960, t, h=680, face=0, brows="worried")
    o = None
    cv.rect(560, 840, 1360, 1000, fill=(130, 84, 56), w=8)
    u = ease((t - 1.0) / 0.5)
    y = 120 + 802 * u
    cv.rrect(700, y - 50, 1220, y + 50, 12, fill=YEL, w=7)
    text(cv, 960, y, "مدير السجن", 56, color=INK_)
    bars_(cv, 80, 500, 240, 800, c=(70, 40, 40))


# ---------- جون واين ----------
@scene(rays((230, 150, 40), (120, 50, 30), YEL))
def wayne(cv, t, d):
    o, head, r = guard(cv, 600, t, h=680, face=1, who="G", baton=True)
    hx, hy = head
    cv.ell(hx, hy - 1.05 * r, 2.0 * r, 0.3 * r, fill=(140, 90, 50), w=5)
    cv.chord([hx - 0.9 * r, hy - 2.1 * r, hx + 0.9 * r, hy - 0.6 * r], 180, 360, fill=(140, 90, 50), w=5)
    for i, x in enumerate((1300, 1620)):
        u = abs(math.sin(t * 3 + i))
        prisoner(cv, x, t, ("819", "416")[i], h=470, face=-1, k=i, gy=FL + 40 - 60 * u)
    big(cv, 1350, 230, "جون واين", 110, t)


@scene(cell_bg((70, 80, 110), (40, 46, 70), door=False))
def silent(cv, t, d):
    guard(cv, 500, t, h=620, face=1, baton=True, arms=((-30, -60), (100, 85)), mouth="grin")
    for i, x in enumerate((1180, 1520)):
        o, head, r = guard(cv, x, t, h=580, face=-1, k=i + 1, look=(0, 1), arms=((110, 100), (70, 80)))
        cv.rrect(head[0] - 0.5 * r, head[1] + 0.34 * r, head[0] + 0.3 * r, head[1] + 0.6 * r, 8, fill=(200, 200, 205), w=3)
    big(cv, 1350, 220, "صمت", 120, t, 0.8, color=WHITE)


@scene(flat((250, 120, 90), (190, 60, 90), (100, 64, 60), (60, 40, 44)))
def hunger(cv, t, d):
    prisoner(cv, 960, t, "416", h=660, face=0, arms=((140, 40), (40, 140)), brows="neutral")
    cv.rect(520, 800, 1400, 840, fill=(130, 80, 50), w=7)
    cv.rect(580, 840, 610, 1000, fill=(130, 80, 50), w=5)
    cv.rect(1310, 840, 1340, 1000, fill=(130, 80, 50), w=5)
    cv.ell(960, 785, 170, 34, fill=WHITE, w=6)
    for dx in (-60, 30):
        cv.rrect(960 + dx - 45, 735, 960 + dx + 45, 780, 20, fill=(200, 90, 60), w=5)
    p = pop(t, 1.0)
    if p > 0.1:
        cv.line([(960 - 180 * p, 770 - 100 * p), (960 + 180 * p, 770 + 60 * p)], w=28, c=RED)
        cv.line([(960 + 180 * p, 770 - 100 * p), (960 - 180 * p, 770 + 60 * p)], w=28, c=RED)


@scene(cell_bg((50, 40, 70), (20, 16, 36), door=False))
def closet(cv, t, d):
    sx = 10 * math.sin(t * 30) if (t * 2) % 1 < 0.3 else 0
    cv.rrect(760 + sx, 230, 1160 + sx, 940, 16, fill=(110, 74, 52), w=10)
    cv.line([(960 + sx, 250), (960 + sx, 920)], w=6, c=(60, 40, 30))
    cv.rect(820 + sx, 400, 1100 + sx, 450, fill=(10, 8, 14), w=5)
    for dx in (-60, 60):
        cv.ell(960 + dx + sx, 425, 18, 10 if (t % 2.4) > 0.15 else 2, fill=WHITE, out=None)
    prisoner(cv, 420, t, "819", h=520, face=1, arms=((0, -10), (100, 85)))
    prisoner(cv, 1500, t, "2093", h=520, face=-1, k=2, arms=((80, 95), (180, 190)))
    if (t * 2) % 1 < 0.3:
        big(cv, 620, 300, "دقّ", 100, t, 0.0)
        big(cv, 1300, 300, "دقّ", 100, t, 0.0)


@scene(flat((60, 120, 220), (40, 60, 150), (70, 60, 80), (44, 38, 54)))
def blankets(cv, t, d):
    for i, x in enumerate((350, 760, 1170, 1580)):
        prisoner(cv, x, t, ("819", "2093", "5704", "7258")[i], h=500, face=0, k=i, look=(0, 1),
                 arms=((60, 20), (120, 160)))
        cv.rrect(x - 130, 660, x + 130, 800, 40, fill=(ORG, RED, GRN, PUR)[i], w=7)
        for k in range(3):
            cv.line([(x - 120, 690 + k * 40), (x + 120, 690 + k * 40)], w=8, c=(255, 255, 255, 120))
    big(cv, 960, 220, "اختاروا البطّانيات", 100, t)


# ---------- من يوقف هذا ----------
@scene(flat((255, 214, 120), (250, 170, 100), (130, 90, 70), (90, 60, 50)))
def visit(cv, t, d):
    cv.rect(700, 690, 1220, 730, fill=(130, 80, 50), w=7)
    cv.rect(930, 560, 990, 690, fill=(90, 170, 220), w=5)
    for i, (dx, dy) in enumerate(((0, -80), (-45, -40), (45, -40))):
        cv.circle(960 + dx, 560 + dy, 36, fill=(RED, YEL, PUR)[i], w=5)
    woman(cv, 420, t, face=1, mouth="flat", brows="worried")
    civ(cv, 650, t, (80, 90, 120), face=1, h=580, mustache=True, mouth="smile")
    prisoner(cv, 1450, t, "819", h=520, face=-1, mouth="grin", brows="neutral")
    guard(cv, 1740, t, h=520, face=-1, k=2)


@scene(office_bg)
def parole(cv, t, d):
    for i, x in enumerate((1100, 1400, 1700)):
        civ(cv, x, t, (PUR, TEAL, (90, 90, 120))[i], h=470, face=-1, k=i, gy=900, glasses=i == 1, mouth="flat")
    cv.rect(950, 760, 1880, 1000, fill=(120, 74, 52), w=8)
    u = ease((t - d * 0.6) / 1.0)
    prisoner(cv, 450 - 250 * u, t, "416", h=580, face=1 if u < 0.1 else -1, arms=((-10, -40), (20, -30)) if u < 0.1 else None)
    if t > d * 0.55:
        cv.rot_rect(1420, 700, 340, 120, -10, WHITE, RED, 10)
        text(cv, 1420, 700, "مرفوض", 72, color=RED)


@scene(cell_bg((40, 130, 150), (20, 70, 100), door=False))
def cell_think(cv, t, d):
    cv.rect(1350, 250, 1700, FL, fill=(255, 214, 120), w=10)
    cv.glow(1525, 560, 420, (255, 230, 150), 110)
    civ(cv, 1525, t, (240, 240, 240), h=1, gy=FL)
    prisoner(cv, 640, t, "2093", h=620, face=0, look=(1, 0))
    bars_(cv, 280, 1000, 220, FL)
    q(cv, 1120, 330, 190, t, 0.6)
    text(cv, 1525, 200, "الباب مفتوح؟", 70, color=YEL, stroke=8, stroke_color=INK_)


@scene(corridor_bg)
def maslach(cv, t, d):
    for i in range(3):
        x = 640 + i * 190 + 40 * math.sin(t + i)
        o, head, r = prisoner(cv, x, t, ("819", "416", "2093")[i], h=390, face=1, k=i)
        cv.rrect(head[0] - 1.0 * r, head[1] - 1.1 * r, head[0] + 1.0 * r, head[1] + 0.9 * r, 24, fill=(150, 120, 90), w=5)
    woman(cv, 1560, t, h=700, face=-1, mouth="o", brows="worried")


@scene(rays((230, 60, 120), (100, 30, 110), YEL, cx=960))
def maslach_z(cv, t, d):
    woman(cv, 520, t, h=700, face=1, who="N", brows="worried")
    zim(cv, 1420, t, h=660, face=-1, who=None, mouth="o", brows="raised")
    big(cv, 960, 140, "هذا فظيع", 130, t, 1.2)


@scene(rays((255, 200, 70), (240, 120, 70), WHITE, cx=960, cy=620))
def open_door(cv, t, d):
    u = ease(t / 1.6)
    cv.rect(720, 260, 1200, FL, fill=(255, 250, 220), w=12)
    cv.glow(960, 560, 640, (255, 255, 230), 160)
    cv.poly([(720, 260), (720 - 220 * u, 200), (720 - 220 * u, FL + 80), (720, FL)], fill=(90, 96, 120), w=8)
    for i, x in enumerate((960, 1420, 1660)):
        civ(cv, x, t, (BLUE_, ORG, GRN)[i], h=480, face=0 if i == 0 else -1, k=i, mouth="grin",
            arms=((-130, -110), (-50, -70)), brows="raised")
    big(cv, 300, 450, "٦ أيام", 130, t, 1.0, color=RED)
    big(cv, 300, 620, "بدل ١٤", 80, t, 1.8, color=WHITE)


# ---------- الأسطورة ----------
@scene(rays((100, 30, 150), (30, 10, 70), PUR))
def mirror(cv, t, d):
    cv.rrect(1000, 200, 1560, 960, 200, fill=(150, 210, 230), w=16)
    civ(cv, 640, t, (70, 180, 100), h=600, face=1, mouth="o", brows="worried", glasses=True)
    guard(cv, 1280, t, h=600, face=-1, mouth="grin", gy=FL + 20, baton=True)


@scene(flat((40, 190, 140), (20, 120, 110), (110, 76, 60), (70, 48, 40)))
def books(cv, t, d):
    cols = (RED, BLUE_, YEL, PUR, ORG)
    for i, c in enumerate(cols):
        y = 900 - i * 90
        x = 560 + (i % 2) * 40
        u = pop(t, 0.2 + i * 0.25)
        if u > 0.1:
            cv.rrect(x - 320 * u, y - 40, x + 320 * u, y + 40, 12, fill=c, w=7)
            text(cv, x, y, "علم النفس", 40, color=WHITE, stroke=3, stroke_color=INK_)
    cv.rrect(1100, 300, 1820, 740, 30, fill=INK_, w=10)
    cv.vgrad((1130, 330, 1790, 710), (80, 100, 200), (30, 30, 80))
    cv.poly([(1400, 430), (1400, 610), (1560, 520)], fill=WHITE, w=6)
    big(cv, 960, 200, "في كلّ كتاب", 100, t)


@scene(office_bg)
def apple(cv, t, d):
    zim(cv, 420, t, h=680, face=1)
    cv.poly([(900, 720), (1500, 720), (1450, 960), (950, 960)], fill=(170, 116, 70), w=8)
    for i in range(10):
        x = 970 + (i % 5) * 110 + (i // 5) * 40
        y = 700 - (i // 5) * 90
        bad = t > 1.0 + i * 0.35
        cv.circle(x, y, 55, fill=(110, 80, 50) if bad else RED, w=6)
        cv.line([(x, y - 55), (x + 10, y - 80)], w=8, c=(80, 110, 50))
    cv.line([(900, 800), (1500, 800)], w=8, c=(110, 70, 44))


@scene(rays((70, 50, 40), (26, 18, 16), YEL))
def archive(cv, t, d):
    for x in (120, 1400):
        for r_ in range(4):
            y = 240 + r_ * 160
            cv.rect(x, y, x + 400, y + 140, fill=(150, 106, 68), w=7)
            for k in range(5):
                cv.rect(x + 18 + k * 76, y + 18, x + 84 + k * 76, y + 134, fill=(TEAL, ORG, PUR, GRN, RED)[(k + r_) % 5], w=4)
    u = ease((t - 0.8) / 1.2)
    cv.rect(720, 620 - 60 * u, 1200, 960, fill=(210, 170, 110), w=9)
    cv.rect(700, 560 - 260 * u, 1220, 640 - 260 * u, fill=(180, 140, 90), w=9)
    cv.glow(960, 620, 380 * u + 1, (255, 230, 150), 160)
    text(cv, 960, 790, "١٩٧١", 90, color=(90, 60, 30))


# ---------- التسجيل ----------
def recorder_(cv, x, y, t, s=1.0, play=True):
    cv.rrect(x - 340 * s, y - 200 * s, x + 340 * s, y + 190 * s, 30 * s, fill=(60, 66, 90), w=9)
    for dx in (-160, 160):
        tape_reel(cv, x + dx * s, y - 40 * s, r=110 * s)
        if play:
            for k in range(3):
                a = t * 3 + k * 2.1
                cv.line([(x + dx * s, y - 40 * s), (x + dx * s + 90 * s * math.cos(a), y - 40 * s + 90 * s * math.sin(a))],
                        w=10, c=(220, 224, 236))
    for i, c in enumerate((RED, YEL, GRN)):
        cv.circle(x - 80 * s + i * 80 * s, y + 130 * s, 26 * s, fill=c, w=5)


@scene(rays((20, 90, 130), (10, 30, 60), WHITE))
def recorder(cv, t, d):
    recorder_(cv, 1300, 640, t, play=t > 1.0)
    civ(cv, 450, t, (170, 90, 60), h=640, face=1, glasses=True, mouth="flat")
    cv.rrect(230, 930, 670, 1020, 20, fill=YEL, w=6)
    text(cv, 450, 975, "ديفيد جافي", 50, color=INK_)


@scene(rays((190, 30, 50), (60, 8, 30), YEL))
def tape_play(cv, t, d):
    recorder_(cv, 960, 720, t)
    for i in range(36):
        hh = 10 + 130 * Dg.level("J", t) * abs(math.sin(t * 9 + i * 0.9))
        cv.line([(260 + i * 40, 320 - hh), (260 + i * 40, 320 + hh)], w=18, c=YEL)
    if t > d * 0.62:
        big(cv, 960, 210, "الحارس القاسي", 140, t, d * 0.62, color=WHITE)


@scene(rays((255, 90, 60), (170, 20, 70), WHITE))
def shock(cv, t, d):
    civ(cv, 420, t, BLUE_, h=600, face=1, mouth="o", brows="raised", arms=((-150, -110), (30, 20)))
    civ(cv, 1500, t, PUR, h=600, face=-1, mouth="o", brows="raised", arms=((150, 160), (-30, -70)))
    cv.rot_rect(960, 520, 780, 260, -6, WHITE, INK_, 10)
    text(cv, 960, 520, "ليس تلقائيًّا", 130, color=RED)


@scene(office_bg)
def orientation(cv, t, d):
    zim(cv, 380, t, h=640, face=1, who=None, mouth="o" if int(t * 4) % 2 else "flat", arms=((-20, -50), (100, 85)))
    for i, x in enumerate((1120, 1360, 1600)):
        guard(cv, x, t, h=460, face=-1, k=i)
    for k, (lbl, c, t0) in enumerate((("الملل", BLUE_, 1.2), ("الخوف", RED, 2.4))):
        p = pop(t, t0)
        if p > 0.1:
            cv.rrect(700 - 160 * p, 300 + k * 170 - 65 * p, 700 + 160 * p, 300 + k * 170 + 65 * p, 40, fill=c, w=7)
            text(cv, 700, 300 + k * 170, lbl, 70 * p, color=WHITE)


@scene(rays((40, 40, 60), (8, 8, 16), YEL, cx=960, cy=100))
def actor(cv, t, d):
    cv.poly([(860, 0), (1060, 0), (1400, FL + 80), (520, FL + 80)], fill=(255, 240, 190, 60), out=None)
    o, head, r = guard(cv, 960, t, h=640, face=0, arms=((100, 95), (-20, -80)))
    theater_mask(cv, 1420 + 14 * math.sin(t * 2), 450, s=1.8, happy=False)
    theater_mask(cv, 500 - 14 * math.sin(t * 2), 450, s=1.8, happy=True)
    big(cv, 960, 210, "تمثيل؟", 130, t, 1.0)


@scene(flat((120, 200, 240), (70, 150, 210), (110, 76, 60), (70, 48, 40)))
def exam(cv, t, d):
    civ(cv, 600, t, (240, 150, 50), h=640, face=1, mouth="o", brows="worried", arms=((200, 280), (-20, -100)))
    cv.rect(960, 760, 1760, 800, fill=(130, 80, 50), w=7)
    for i, c in enumerate((RED, GRN, PUR)):
        cv.rrect(1050, 720 - i * 50, 1420, 765 - i * 50, 8, fill=c, w=5)
    cv.rot_rect(1580, 690, 220, 130, -8, WHITE, INK_, 6)
    text(cv, 1580, 690, "امتحان", 50, color=INK_)
    big(cv, 1350, 300, "أريد أن أذاكر", 90, t, 1.5)


# ---------- الخاتمة ----------
@scene(flat((250, 190, 60), (240, 140, 60), (80, 60, 90), (50, 40, 60)))
def bbc(cv, t, d):
    cv.line([(960, 120), (960, H)], w=14, c=WHITE)
    guard(cv, 250, t, h=420, face=1, k=1, mouth="flat")
    guard(cv, 560, t, h=420, face=1, k=2, mouth="o", brows="worried")
    for i, x in enumerate((1180, 1420, 1660)):
        prisoner(cv, x, t, str(i + 1), h=460, face=0, k=i, mouth="grin", brows="neutral",
                 arms=((-150, -110), (-30, -70)))
    text(cv, 440, 240, "٢٠٠٢", 110, color=WHITE, stroke=8, stroke_color=INK_)
    big(cv, 1420, 240, "اتّحدوا", 110, t, 1.5, color=BLUE_)


@scene(rays((30, 30, 90), (90, 20, 60), YEL, cx=420))
def authority(cv, t, d):
    civ(cv, 420, t, (60, 70, 120), h=800, face=1, gy=1100, mouth="o" if int(t * 4) % 2 else "flat",
        arms=((-10, -20), (100, 85)))
    for k in range(3):
        u = (t * 0.8 + k / 3) % 1
        cv.arc(560, 420, 80 + 420 * u, -35, 35, w=14, c=(255, 214, 40))
    guard(cv, 1500, t, h=580, face=-1, mouth="flat", look=(-1, 0))
    p = pop(t, 1.0)
    if p > 0.1:
        bubble(cv, 1040, 260, 620 * p, 200 * p, "القسوة مطلوبة", size=64 * p, tail=(-1, 1))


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
    text(cv, 665, 760, "المكان أم القائد؟", 62, color=INK_)


if __name__ == "__main__":
    missing = {x[3] for x in M.S} - set(SC)
    assert not missing, missing
    run(SC, M.S, DIR, hook_scene=("night_guard", 1.2, 4.0))
