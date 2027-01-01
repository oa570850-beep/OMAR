"""مشاهد متحركة لفيديو سطو ستوكهولم (1920x1080). python3 anim.py N DUR OUT | still N T OUT | hook"""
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


OC, KC, EC, BC, SC_, CC, PC = (60, 64, 84), (214, 70, 130), (30, 160, 170), (140, 80, 200), (70, 160, 90), (240, 140, 50), (44, 72, 150)
HK, HE, HB = (236, 186, 70), (70, 44, 32), (170, 70, 40)
BRICK = (150, 100, 80)


def heart_(cv, x, y, s, c=(240, 60, 90)):
    cv.circle(x - 22 * s, y, 26 * s, fill=c, out=None)
    cv.circle(x + 22 * s, y, 26 * s, fill=c, out=None)
    cv.poly([(x - 46 * s, y + 10 * s), (x + 46 * s, y + 10 * s), (x, y + 62 * s)], fill=c, out=None)


def chip(cv, x, y, s, t, t0, c=YEL, size=60, w=220, col=INK_):
    p = pop(t, t0)
    if p > 0.1:
        cv.rrect(x - w * p, y - 62 * p, x + w * p, y + 62 * p, 34, fill=c, w=7)
        text(cv, x, y, s, size * p, color=col)


def fem(cv, x, t, coat, hair, h=540, face=1, who=None, mouth="flat", gy=FL + 40, **kw):
    r = 0.16 * h
    hy = gy - 2 * 0.194 * h - 0.30 * h - 0.92 * r
    cv.ell(x, hy + 0.45 * r + breathe(t), 1.25 * r, 1.55 * r, fill=hair, w=4)
    return person(cv, x, t, coat, h=h, face=face, who=who, mouth=mouth, long_coat=True, gy=gy, **kw)


def kri(cv, x, t, h=560, face=1, **kw):
    kw.setdefault("who", "K")
    return fem(cv, x, t, KC, HK, h=h, face=face, **kw)


def eli(cv, x, t, h=520, face=1, **kw):
    return fem(cv, x, t, EC, HE, h=h, face=face, **kw)


def bir(cv, x, t, h=530, face=-1, **kw):
    return fem(cv, x, t, BC, HB, h=h, face=face, **kw)


def sven(cv, x, t, h=560, face=-1, **kw):
    return person(cv, x, t, SC_, h=h, face=face, glasses=True, **kw)


def gun(cv, hd, face, s=1.0):
    x, y = hd
    cv.line([(x - 20 * face * s, y), (x + 120 * face * s, y + 26 * s)], w=26 * s, c=(30, 30, 38))
    cv.line([(x + 20 * face * s, y + 8 * s), (x + 8 * face * s, y + 66 * s)], w=22 * s, c=(30, 30, 38))


def olsson(cv, x, t, h=620, face=1, armed=False, who="O", mouth="flat", **kw):
    r = 0.16 * h
    gy = kw.get("gy", FL + 40)
    hy = gy - 2 * 0.194 * h - 0.30 * h - 0.92 * r
    cv.ell(x, hy - 0.1 * r + breathe(t), 1.3 * r, 1.25 * r, fill=(60, 36, 26), w=4)
    kw.setdefault("brows", "angry" if Dg.speaking("O", t) else "neutral")
    o, head, rr = person(cv, x, t, OC, h=h, face=face, who=who, mouth=mouth, hair=False, **kw)
    shades(cv, head, rr, face)
    cv.chord([head[0] - 1.05 * rr, head[1] - 1.3 * rr, head[0] + 1.05 * rr, head[1] + 0.1 * rr], 180, 360, fill=(60, 36, 26), w=4)
    if armed:
        gun(cv, o[0] if face >= 0 else o[1], face, h / 620)
    return o, head, rr


def clark_(cv, x, t, h=600, face=-1, mouth="smile", **kw):
    r = 0.16 * h
    gy = kw.get("gy", FL + 40)
    hy = gy - 2 * 0.194 * h - 0.30 * h - 0.92 * r
    cv.ell(x, hy + 0.3 * r + breathe(t), 1.25 * r, 1.4 * r, fill=(100, 70, 40), w=4)
    return person(cv, x, t, CC, h=h, face=face, mouth=mouth, **kw)


def cop(cv, x, t, h=540, face=1, who=None, mouth="flat", **kw):
    o, head, r = person(cv, x, t, PC, h=h, face=face, who=who, mouth=mouth, **kw)
    hx, hy = head
    cv.chord([hx - 1.05 * r, hy - 1.5 * r, hx + 1.05 * r, hy - 0.2 * r], 180, 360, fill=(30, 48, 104), w=4)
    cv.ell(hx + face * 0.35 * r, hy - 0.85 * r, 1.05 * r, 0.15 * r, fill=(24, 30, 60), w=3)
    cv.circle(hx, hy - 1.15 * r, 0.14 * r, fill=YEL, w=3)
    return o, head, r


def vault_bg(cv, light=True):
    cv.vgrad((0, 0, W, FL), (96, 104, 124), (64, 70, 90))
    cv.vgrad((0, FL, W, H), (70, 62, 66), (40, 34, 40))
    for x in range(0, W, 240):
        cv.line([(x, 0), (x, FL)], w=5, c=(52, 56, 74))
        for y in range(60, FL, 200):
            cv.circle(x + 20, y, 9, fill=(150, 156, 176), out=None)
    for y in range(180, FL, 230):
        cv.line([(0, y), (W, y)], w=5, c=(52, 56, 74))
    cv.line([(0, FL), (W, FL)], w=8, c=INK_)
    if light:
        cv.glow(960, 40, 620, (255, 230, 170), 110)
        cv.line([(960, 0), (960, 70)], w=10, c=INK_)
        cv.chord([900, 50, 1020, 150], 180, 360, fill=(255, 236, 180), w=6)


def dark_bg(cv):
    vault_bg(cv, False)
    cv.rect(0, 0, W, H, fill=(6, 6, 20, 120), out=None)


def street(cv):
    day_sky(cv, ground=FL, sun=(1760, 150))
    for i, c in enumerate(((214, 120, 90), (236, 180, 110), (150, 150, 190))):
        x = 60 + i * 640
        cv.rect(x, 260 + 40 * (i % 2), x + 520, FL, fill=c, w=8)
        for r_ in range(3):
            for k in range(4):
                cv.rect(x + 45 + k * 120, 320 + r_ * 150, x + 115 + k * 120, 420 + r_ * 150, fill=(255, 236, 180), w=4)


def bank_front(cv):
    street(cv)
    cv.rect(560, 220, 1360, FL, fill=(238, 226, 206), w=9)
    cv.poly([(520, 220), (960, 90), (1400, 220)], fill=(190, 150, 110), w=9)
    text(cv, 960, 290, "البنك", 90, color=INK_)
    for x in (620, 780, 1080, 1240):
        cv.rect(x, 380, x + 60, FL - 40, fill=(250, 244, 230), w=6)
    cv.rect(890, 560, 1030, FL, fill=(90, 70, 60), w=7)


def bank_hall(cv):
    flat((250, 226, 190), (230, 190, 150), (130, 100, 80), (90, 68, 56))(cv)
    for x in (140, 520, 1400, 1780):
        cv.rect(x - 50, 150, x + 50, 700, fill=(244, 240, 232), w=7)
    cv.rect(760, 180, 1160, 330, fill=(60, 80, 130), w=7)
    text(cv, 960, 255, "البنك", 80, color=WHITE)


def counter(cv):
    cv.rect(100, 780, 1820, 940, fill=(150, 104, 68), w=8)
    cv.rect(80, 750, 1840, 800, fill=(180, 128, 84), w=8)


NIGHT = flat((26, 34, 82), (60, 50, 110), (50, 50, 66), (28, 28, 40))
OFFICE = office_bg


def calendar(cv, x, y, top, num, s=1.0):
    cv.rrect(x - 220 * s, y - 200 * s, x + 220 * s, y + 200 * s, 30, fill=WHITE, w=10)
    cv.rect(x - 220 * s, y - 200 * s, x + 220 * s, y - 90 * s, fill=RED, w=8)
    text(cv, x, y - 145 * s, top, 60 * s, color=WHITE)
    text(cv, x, y + 55 * s, num, 180 * s, color=INK_)


def clock(cv, x, y, r, t, sp=4.0):
    cv.circle(x, y, r, fill=WHITE, w=12)
    for i in range(12):
        a = i * math.pi / 6
        cv.line([(x + 0.8 * r * math.cos(a), y + 0.8 * r * math.sin(a)), (x + 0.92 * r * math.cos(a), y + 0.92 * r * math.sin(a))], w=8, c=INK_)
    for a, ln, w in ((t * sp, 0.75, 10), (t * sp / 12, 0.5, 18)):
        cv.line([(x, y), (x + ln * r * math.cos(a), y + ln * r * math.sin(a))], w=w, c=RED)


def bubble(cv, x, y, s, t, t0, w=250, size=56):
    p = pop(t, t0)
    if p > 0.1:
        cv.rrect(x - w * p, y - 66 * p, x + w * p, y + 66 * p, 40, fill=WHITE, w=7)
        cv.poly([(x - 30, y + 60 * p), (x + 30, y + 60 * p), (x - 40, y + 120 * p)], fill=WHITE, out=None)
        text(cv, x, y, s, size * p, color=INK_)


def phone_(cv, x, y, t, ring=True):
    cv.rrect(x - 90, y - 30, x + 90, y + 60, 24, fill=(190, 40, 50), w=7)
    j = 10 * math.sin(t * 40) if ring else 0
    cv.arc(x + j, y - 50, 80, 200, 340, w=34, c=(150, 30, 40))
    if ring:
        for k in (-1, 1):
            cv.arc(x, y - 40, 150, 250 + 40 * k, 290 + 40 * k, w=9, c=WHITE)


def money(cv, x, y, n=5):
    for i in range(n):
        cv.rect(x - 90, y - i * 30, x + 90, y + 34 - i * 30, fill=(110, 190, 110), w=5)
        cv.circle(x, y + 17 - i * 30, 12, fill=(70, 140, 80), out=None)


def car(cv, x, y, t, c=(40, 90, 190)):
    cv.rrect(x - 260, y - 130, x + 260, y - 20, 40, fill=c, w=8)
    cv.poly([(x - 130, y - 130), (x - 60, y - 215), (x + 90, y - 215), (x + 170, y - 130)], fill=(150, 210, 250), w=8)
    for dx in (-160, 160):
        cv.circle(x + dx, y - 20, 58, fill=(30, 30, 36), w=6)
        cv.circle(x + dx, y - 20, 22, fill=(190, 190, 200), out=None)


def hostages(cv, t, mood="flat", brows="worried", y=FL + 60, sit=False):
    kri(cv, 420, t, h=520, face=1, gy=y, mouth=mood, brows=brows, who=None, sit=sit)
    eli(cv, 700, t, h=490, face=1, gy=y, mouth=mood, brows=brows, sit=sit)
    bir(cv, 960, t, h=500, face=1, gy=y, mouth=mood, brows=brows, sit=sit)
    sven(cv, 1220, t, h=510, face=1, gy=y, mouth=mood, brows=brows, sit=sit)


def roof(cv, holes, t, drilling=False):
    cv.rect(0, 0, W, 240, fill=BRICK, w=8)
    for i in range(holes):
        x = 300 + i * 260
        cv.ell(x, 238, 46, 20, fill=(10, 8, 12), out=None)
    if drilling:
        x = 300 + holes * 260 + 6 * math.sin(t * 60)
        cv.line([(x, 150), (x, 300 + 20 * math.sin(t * 7))], w=24, c=(190, 195, 205))
        cv.poly([(x - 26, 300), (x + 26, 300), (x, 360)], fill=(160, 165, 175), w=4)
        for k in range(10):
            u = (t * 1.6 + k / 10) % 1
            cv.circle(x + (k - 5) * 26 * u, 260 + 520 * u, 9, fill=(220, 200, 180), out=None)


# ---------- المشاهد ----------
@scene(dark_bg)
def vault_dark(cv, t, d):
    cv.glow(960, 420, 520, (255, 220, 150), 80)
    olsson(cv, 1500, t, armed=True, face=-1, who=None)
    kri(cv, 520, t, who=None, brows="worried")
    calendar(cv, 960, 400, "أيّام", "٦", pop(t, 0.8))


@scene(street)
def turn_back(cv, t, d):
    cop(cv, 280, t, face=1, h=600, arms=((20, -20), (100, 85)))
    turned = t > d * 0.5
    kri(cv, 960, t, h=620, face=1 if turned else -1, who=None, mouth="o" if turned else "flat", brows="worried",
        arms=((-10, -30), (100, 85)) if turned else None)
    olsson(cv, 1550, t, h=600, face=-1, who=None)
    if turned:
        heart_(cv, 1260, 300 - 20 * math.sin(t * 3), 1.4 * pop(t, d * 0.5))


@scene(flat((40, 30, 70), (80, 40, 100), (60, 40, 50), (36, 26, 34)))
def tv_crowd(cv, t, d):
    cv.rrect(520, 150, 1400, 660, 50, fill=(70, 50, 60), w=12)
    cv.vgrad((570, 195, 1350, 615), (90, 130, 240), (60, 40, 120))
    kri(cv, 800, t, h=330, who=None, gy=600)
    olsson(cv, 1100, t, h=350, face=-1, who=None, gy=600)
    for i, x in enumerate((220, 480, 1440, 1700)):
        person(cv, x, t, (BLUE_, ORG, GRN, PUR)[i], h=420, face=1 if x < 960 else -1, mouth="o", brows="raised", k=i, gy=FL + 120)
    for i, x in enumerate((330, 1600)):
        q(cv, x, 300, 170, t, 0.5 + i * 0.5)


@scene(rays((60, 50, 150), (20, 16, 60), YEL))
def question_big(cv, t, d):
    q(cv, 960, 520, 520, t, 0.2)
    kri(cv, 330, t, h=600, who=None, mouth="flat", brows="raised")
    olsson(cv, 1600, t, h=620, face=-1, who=None)


@scene(street)
def city(cv, t, d):
    for i in range(3):
        x = (t * (90 + 30 * i) + i * 700) % 2300 - 200
        person(cv, x, t, (BLUE_, ORG, GRN)[i], h=300, face=1, mouth="smile", k=i, gy=FL + 40 + 40 * i)
    calendar(cv, 960, 520, "أغسطس ١٩٧٣", "٢٣", pop(t, 1.0) * 0.9)


@scene(bank_front)
def bank_day(cv, t, d):
    x = 200 + 620 * ease(t / d)
    fem(cv, x, t, EC, HE, h=340, face=1, mouth="smile", gy=FL + 60)
    person(cv, 1700 - 300 * ease(t / d), t, ORG, h=360, face=-1, gy=FL + 60)
    bir(cv, 1500, t, h=330, mouth="smile", gy=FL + 80)
    chip(cv, 300, 180, "ساحة نورمالمستوري", t, 0.6, size=48, w=270)


@scene(bank_hall)
def enter(cv, t, d):
    u = ease(t / 1.4)
    olsson(cv, -200 + 760 * u, t, h=660, armed=True, face=1, gy=FL + 80,
           arms=((-40, -80), (100, 85)) if t > 1.4 else None, mouth="o" if Dg.speaking("O", t) else "flat")
    for i, x in enumerate((1200, 1480, 1740)):
        fem(cv, x, t, (EC, BC, KC)[i], (HE, HB, HK)[i], h=430, face=-1, mouth="o", brows="worried", gy=FL + 80,
            arms=((-120, -100), (300, 280)))
    chip(cv, 420, 250, "أولسون", t, 1.6, c=RED, col=WHITE, w=180)


@scene(cell_bg((110, 112, 124), (74, 76, 90), door=True))
def prison_leave(cv, t, d):
    x = 900 + 760 * ease((t - d * 0.4) / (d * 0.5))
    person(cv, x, t, (190, 190, 200), h=600, face=1, mouth="smile", gy=FL + 60)
    cv.rrect(180, 180, 700, 420, 24, fill=WHITE, w=9)
    text(cv, 440, 250, "إجازةٌ من السجن", 52, color=INK_)
    text(cv, 440, 350, "لم يعد" if t > d * 0.55 else "مؤقّتة", 70, color=RED)


@scene(bank_front)
def police_arrive(cv, t, d):
    car(cv, -300 + 800 * ease(t / 1.6), FL + 130, t, c=(30, 60, 140))
    if int(t * 5) % 2:
        cv.glow(-300 + 800 * ease(t / 1.6), FL - 110, 160, (255, 60, 60), 200)
    cop(cv, 1500, t, face=-1, h=520, gy=FL + 90, mouth="o", brows="worried", arms=((100, 85), (190, 180)))
    cop(cv, 1720, t, face=-1, h=500, gy=FL + 90)
    if t > d * 0.45:
        big(cv, 960, 470, "إطلاق نار", 130, t, d * 0.45, color=RED)


@scene(rays((200, 60, 100), (90, 20, 60), WHITE))
def three_hostages(cv, t, d):
    for i, (x, fn, name) in enumerate(((430, kri, "كريستين"), (960, eli, "إليزابيث"), (1490, bir, "بيرغيتا"))):
        fn(cv, x, t, h=600, mouth="flat", brows="worried", face=0, **({"who": None} if fn is kri else {}))
        chip(cv, x, 200, name, t, 0.4 + i * 0.8, w=200)


@scene(bank_hall)
def sven_found(cv, t, d):
    u = ease((t - d * 0.35) / 0.8)
    sven(cv, 1300, t, h=600, mouth="o" if u > 0.5 else "flat", brows="worried", gy=FL + 100 + 260 * (1 - u))
    counter(cv)
    olsson(cv, 420, t, h=600, armed=True, who=None, gy=FL + 120)
    chip(cv, 1300, 420, "سفين", t, d * 0.45, w=160)


@scene(bank_front)
def police_wait(cv, t, d):
    for i, x in enumerate((220, 470, 1450, 1700)):
        cop(cv, x, t, h=480, face=1 if x < 960 else -1, k=i, gy=FL + 100)
    clock(cv, 960, 420, 170, t)
    q(cv, 960, 760, 170, t, 0.6)


@scene(flat((250, 190, 60), (240, 130, 60), (110, 80, 70), (70, 50, 46)))
def demands(cv, t, d):
    olsson(cv, 420, t, h=700, armed=False, gy=FL + 60, arms=((-20, -60), (100, 85)))
    money(cv, 1050, 760, int(1 + 7 * ease(t / (d * 0.5))))
    chip(cv, 1050, 240, "٣ ملايين كرونة", t, 0.8, w=290)
    if t > d * 0.5:
        car(cv, 2200 - 650 * ease((t - d * 0.5) / 1.2), FL + 60, t)


@scene(rays((30, 90, 180), (10, 30, 80), WHITE))
def demand_friend(cv, t, d):
    olsson(cv, 480, t, h=680, gy=FL + 60, arms=((-10, -40), (100, 85)))
    cv.rrect(1120, 200, 1640, 850, 30, fill=(250, 246, 232), w=10)
    u = pop(t, 0.8)
    if u > 0.3:
        clark_(cv, 1380, t, h=420, gy=720)
    text(cv, 1380, 280, "كلارك أولوفسون", 54, color=INK_)
    text(cv, 1380, 790, "في السجن", 60, color=RED)
    for x in range(1160, 1640, 90):
        cv.line([(x, 340), (x, 730)], w=12, c=(90, 92, 110))


@scene(cell_bg((100, 90, 130), (60, 54, 90), door=True))
def clark(cv, t, d):
    clark_(cv, 960, t, h=700, face=0, gy=FL + 80, mouth="smile")
    chip(cv, 380, 380, "لصٌّ مشهور", t, 0.5, w=250)
    chip(cv, 1540, 380, "في السجن", t, 1.4, c=RED, col=WHITE, w=220)


@scene(bank_front)
def clark_enters(cv, t, d):
    x = 180 + 760 * ease(t / (d * 0.75))
    cop(cv, x - 220, t, h=430, face=1, gy=FL + 80)
    clark_(cv, x, t, h=480, face=1, gy=FL + 80)
    chip(cv, 1600, 520, "إلى الداخل", t, 1.0, w=210)


@scene(street)
def car_refused(cv, t, d):
    car(cv, 960, FL + 120, t)
    money(cv, 520, FL + 40, 6)
    cop(cv, 1560, t, h=600, face=-1, mouth="o" if int(t * 4) % 2 else "flat", arms=((100, 85), (180, 170)), gy=FL + 80)
    u = pop(t, d * 0.55)
    if u > 0.1:
        cv.circle(960, 380, 170 * u, fill=RED, w=10)
        cv.rect(860, 355, 1060, 405, fill=WHITE, out=None)
    chip(cv, 960, 150, "لا خروج مع الرهائن", t, d * 0.6, w=360)


@scene(bank_front)
def deadlock(cv, t, d):
    olsson(cv, 360, t, h=480, face=1, who=None, gy=FL + 80)
    cop(cv, 1560, t, h=480, face=-1, gy=FL + 80)
    for k in (-1, 1):
        x = 960 + k * (260 - 40 * abs(math.sin(t * 2)))
        cv.line([(x, 520), (x - k * 130, 520)], w=40, c=RED)
        cv.poly([(x - k * 110, 470), (x - k * 200, 520), (x - k * 110, 570)], fill=RED, w=5)
    q(cv, 960, 300, 200, t, 0.8)


@scene(vault_bg)
def vault(cv, t, d):
    hostages(cv, t, y=FL + 80)
    olsson(cv, 1620, t, h=600, face=-1, who=None, armed=True, gy=FL + 100)


@scene(NIGHT)
def snipers(cv, t, d):
    cv.rect(100, 460, 620, FL, fill=(44, 44, 70), w=8)
    cv.rect(1300, 380, 1820, FL, fill=(44, 44, 70), w=8)
    cop(cv, 300, t, h=300, face=1, gy=480)
    cop(cv, 1560, t, h=300, face=-1, gy=400)
    gun(cv, (370, 300), 1, 1.0)
    gun(cv, (1490, 220), -1, 1.0)
    for i, x in enumerate((760, 1130)):
        cv.line([(x - 40, FL + 60), (x, 700), (x + 40, FL + 60)], w=12, c=INK_)
        cv.rrect(x - 80, 610, x + 70, 710, 20, fill=(60, 60, 70), w=8)
        cv.circle(x + 90, 660, 34, fill=(90, 200, 255), w=7)
    if int(t * 2) % 2:
        chip(cv, 960, 220, "على الهواء", t, 0.2, c=RED, col=WHITE, w=230)


@scene(dark_bg)
def fear(cv, t, d):
    j = 6 * math.sin(t * 30)
    kri(cv, 500 + j, t, h=600, who=None, mouth="o", brows="worried", gy=FL + 60, sweat=True)
    eli(cv, 800 - j, t, h=560, mouth="o", brows="worried", gy=FL + 60)
    bir(cv, 1100 + j, t, h=570, face=1, mouth="o", brows="worried", gy=FL + 60)
    cv.ell(1600, FL + 70, 220, 46, fill=(0, 0, 0, 160), out=None)
    olsson(cv, 1600, t, h=760, face=-1, who=None, armed=True, gy=FL + 100)


@scene(vault_bg)
def threat(cv, t, d):
    olsson(cv, 960, t, h=720, face=1, who=None, armed=True, mouth="o" if int(t * 5) % 2 else "flat", brows="angry", gy=FL + 100,
           arms=((-30, -70), (220, 250)))
    kri(cv, 320, t, h=480, who=None, brows="worried", gy=FL + 80)
    sven(cv, 1620, t, h=480, brows="worried", gy=FL + 80)
    for k in range(3):
        u = (t * 1.5 + k / 3) % 1
        cv.arc(960, 420, 200 + 250 * u, 200, 340, w=10, c=RED)


@scene(vault_bg)
def clock_wait(cv, t, d):
    clock(cv, 960, 340, 210, t, 9)
    kri(cv, 360, t, h=480, who=None, gy=FL + 80, mouth="flat")
    olsson(cv, 1560, t, h=540, face=-1, who=None, gy=FL + 90, mouth="flat")


@scene(OFFICE)
def palme(cv, t, d):
    person(cv, 1420, t, (90, 90, 105), h=620, face=-1, glasses=True, mouth="o" if t > d * 0.5 else "flat",
           brows="worried", arms=((100, 85), (200, 250)))
    cv.rect(760, 790, 1300, 960, fill=(130, 84, 56), w=8)
    phone_(cv, 960, 740, t, ring=t < d * 0.5)
    chip(cv, 420, 300, "رئيس الوزراء", t, 0.5, w=250)
    chip(cv, 420, 460, "أولوف بالمه", t, 1.1, w=250)
    if t > d * 0.55:
        cv.circle(420, 720, 130, fill=(240, 240, 245), w=8)
        olsson(cv, 420, t, h=200, who=None, gy=860)


@scene(vault_bg)
def kristin_phone(cv, t, d):
    kri(cv, 760, t, h=720, face=1, mouth="smile", gy=FL + 100, arms=((-40, -110), (100, 85)))
    phone_(cv, 1200, 700, t, ring=False)
    cv.line([(880, 420), (1000, 640), (1130, 690)], w=7, c=INK_)
    olsson(cv, 1620, t, h=520, face=-1, who=None, gy=FL + 90)
    chip(cv, 320, 330, "كريستين ٢٣ سنة", t, 0.6, w=270, size=52)


@scene(OFFICE)
def palme_listen(cv, t, d):
    person(cv, 960, t, (90, 90, 105), h=700, face=0, glasses=True, mouth="o", brows="raised", arms=((-60, -120), (100, 85)), gy=FL + 100)
    cv.line([(850, 330), (790, 420)], w=40, c=(150, 30, 40))
    for i, x in enumerate((420, 1500)):
        q(cv, x, 420, 220, t, 0.6 + 0.6 * i)


@scene(vault_bg)
def kristin_fear(cv, t, d):
    kri(cv, 520, t, h=700, face=1, mouth="o", brows="worried", gy=FL + 100)
    p = pop(t, 0.6)
    cv.circle(1360, 450, 320 * p, fill=(240, 240, 248), w=10)
    if p > 0.8:
        cop(cv, 1240, t, h=300, face=1, gy=640)
        cop(cv, 1480, t, h=300, face=-1, gy=640)
        gun(cv, (1300, 500), 1, 0.7)
        cv.circle(760, 420, 18, fill=WHITE, w=5)
        cv.circle(840, 390, 30, fill=WHITE, w=5)


@scene(OFFICE)
def rejected(cv, t, d):
    person(cv, 1450, t, (90, 90, 105), h=560, face=-1, glasses=True, mouth="flat", arms=((100, 85), (190, 160)))
    cv.rrect(560, 300, 1100, 780, 20, fill=WHITE, w=9)
    text(cv, 830, 390, "طلب الخروج", 62, color=INK_)
    for k in range(4):
        cv.line([(620, 480 + 60 * k), (1040, 480 + 60 * k)], w=10, c=(180, 175, 160))
    u = pop(t, 0.9)
    if u > 0.1:
        cv.rot_rect(830, 590, 380 * u, 150 * u, -12, (228, 30, 50), WHITE, 10)
        text(cv, 830, 590, "مرفوض", 90 * u, color=WHITE)


@scene(flat((250, 150, 90), (210, 80, 110), (90, 60, 70), (60, 40, 50)))
def flip(cv, t, d):
    u = ease((t - d * 0.35) / 1.0)
    cv.line([(960, 0), (960, H)], w=14, c=WHITE)
    chip(cv, 480, 200, "داخل الخزنة", t, 0.3, c=GRN if u > 0.5 else RED, col=WHITE, w=260)
    chip(cv, 1440, 200, "خارج الخزنة", t, 0.5, c=RED if u > 0.5 else GRN, col=WHITE, w=260)
    kri(cv, 330, t, h=480, who=None, mouth="smile" if u > 0.5 else "o")
    olsson(cv, 660, t, h=500, face=-1, who=None)
    cop(cv, 1280, t, h=480)
    cop(cv, 1600, t, h=480, face=-1)
    big(cv, 1440, 330, "الخطر", 120, t, d * 0.45, color=RED)


@scene(vault_bg)
def jacket(cv, t, d):
    u = ease((t - d * 0.4) / 1.2)
    kri(cv, 760, t, h=640, who=None, mouth="smile" if u > 0.9 else "o", brows="worried", gy=FL + 90)
    ox = 1500 - 420 * u
    olsson(cv, ox, t, h=660, face=-1, who=None, gy=FL + 90, arms=((100, 85), (190, 185)))
    jx, jy = ox - 260 + (760 - ox + 260) * u, 620
    cv.poly([(jx - 130, jy - 60), (jx + 130, jy - 60), (jx + 170, jy + 210), (jx + 50, jy + 190), (jx, jy + 40),
             (jx - 50, jy + 190), (jx - 170, jy + 210)], fill=(150, 110, 80), w=8)
    for k in range(6):
        if u < 0.9:
            cv.circle(600 + 60 * k, 260 + 40 * math.sin(t * 5 + k), 7, fill=WHITE, out=None)


@scene(vault_bg)
def retry(cv, t, d):
    kri(cv, 700, t, h=640, who=None, mouth="sad", brows="worried", gy=FL + 90, arms=((-50, -110), (100, 85)))
    phone_(cv, 960, 800, t, ring=False)
    olsson(cv, 1380, t, h=640, face=-1, who=None, gy=FL + 90, mouth="smile", arms=((100, 85), (180, 220)))
    bubble(cv, 1320, 220, "حاولي مرّةً أخرى", t, d * 0.45, w=330)


@scene(bank_hall)
def rope(cv, t, d):
    x = 700 + 300 * math.sin(t * 0.9)
    eli(cv, x, t, h=620, face=1 if math.cos(t * 0.9) > 0 else -1, mouth="smile", gy=FL + 90)
    cv.line([(x, 640), ((x + 1650) / 2, 800 + 20 * math.sin(t * 3)), (1650, 640)], w=16, c=(180, 140, 90))
    cv.rect(1640, 150, 1900, FL + 90, fill=(110, 116, 136), w=10)
    cv.circle(1770, 520, 80, fill=(150, 156, 176), w=9)
    olsson(cv, 1540, t, h=500, face=-1, who=None, gy=FL + 100)
    chip(cv, 380, 260, "خارج الخزنة", t, 0.5, w=250)
    if t > d * 0.5:
        q(cv, x + 180, 300, 150, t, d * 0.5)


@scene(vault_bg)
def bullet(cv, t, d):
    u = pop(t, 0.8)
    cv.ell(960, 760, 420, 110, fill=(255, 214, 186), w=9)
    cv.glow(960, 600, 330, (255, 220, 120), 150)
    if u > 0.1:
        cv.rrect(915, 640 - 120 * u, 1005, 740, 16, fill=(210, 165, 60), w=8)
        cv.chord([915, 570 - 120 * u, 1005, 690 - 120 * u], 180, 360, fill=(170, 120, 70), w=8)
    kri(cv, 280, t, h=560, who=None, mouth="smile", brows="raised", gy=FL + 100)
    olsson(cv, 1640, t, h=580, face=-1, who=None, gy=FL + 100)
    big(cv, 960, 230, "تذكار", 120, t, 1.4)


@scene(vault_bg)
def sven_leg(cv, t, d):
    sven(cv, 620, t, h=680, face=1, mouth="o", brows="worried", gy=FL + 90, sweat=True)
    olsson(cv, 1350, t, h=660, face=-1, who=None, armed=True, gy=FL + 90, mouth="o" if int(t * 4) % 2 else "flat")
    bubble(cv, 1300, 210, "على ساقك فقط", t, d * 0.45, w=300)


@scene(vault_bg)
def sven_thanks(cv, t, d):
    sven(cv, 960, t, h=720, face=0, mouth="smile", brows="raised", gy=FL + 100)
    for i in range(6):
        heart_(cv, 430 + i * 210, 560 - 330 * ((t * 0.28 + i / 6) % 1), 0.9)
    chip(cv, 1540, 300, "الساق فقط", t, 1.0, w=230)


@scene(rays((120, 60, 180), (40, 20, 90), YEL))
def gift(cv, t, d):
    o = ease((t - d * 0.4) / 0.8)
    cv.rect(760, 520, 1160, 860, fill=(230, 60, 80), w=10)
    cv.rect(730, 450 - 140 * o, 1190, 540 - 140 * o, fill=(240, 90, 100), w=10)
    cv.rect(930, 520, 990, 860, fill=YEL, w=6)
    cv.circle(900, 420 - 140 * o, 60, fill=YEL, w=8)
    cv.circle(1020, 420 - 140 * o, 60, fill=YEL, w=8)
    olsson(cv, 360, t, h=560, who=None)
    kri(cv, 1560, t, h=540, face=-1, who=None, mouth="smile")
    if o > 0.5:
        big(cv, 960, 180, "لم يؤذِني", 110, t, d * 0.45)


@scene(rays((60, 70, 220), (110, 30, 160), WHITE))
def you(cv, t, d):
    person(cv, 960, t, ORG, h=640, face=0, mouth="o", brows="raised")
    chip(cv, 420, 540, "أصمد", t, 0.6, c=GRN, size=90, w=250, col=WHITE)
    chip(cv, 1500, 540, "أتعلّق به", t, 1.2, c=RED, size=90, w=270, col=WHITE)
    big(cv, 960, 220, "لو كنتَ مكانهم؟", 110, t)
    cv.rrect(560, 850, 1360, 930, 40, fill=WHITE, w=6)
    text(cv, 960, 890, "اكتب جوابك في التعليقات", 40, color=INK_)


@scene(OFFICE)
def police_plan(cv, t, d):
    cv.rrect(560, 320, 1360, 820, 20, fill=(40, 80, 140), w=10)
    for x0, y0, x1, y1 in ((640, 520, 1280, 760), (880, 620, 1040, 760)):
        cv.line([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], w=8, c=WHITE)
    for i in range(3):
        u = pop(t, 1.0 + 0.7 * i)
        if u > 0.1:
            x = 720 + 240 * i
            cv.circle(x, 520, 30 * u, fill=RED, w=6)
    cop(cv, 320, t, h=560, face=1, arms=((0, -20), (100, 85)))
    cop(cv, 1620, t, h=560, face=-1)


@scene(flat((130, 190, 240), (200, 220, 245), (150, 150, 160), (110, 110, 120), floor=640))
def drill(cv, t, d):
    cv.rect(260, 640, 1660, H, fill=(80, 86, 106), w=10)
    cv.rect(260, 640, 1660, 740, fill=BRICK, w=8)
    for i in range(int(3 * ease(t / d)) + 1):
        cv.ell(520 + 190 * i, 642, 40, 16, fill=(10, 8, 12), out=None)
    x = 1300 + 5 * math.sin(t * 60)
    cop(cv, 1180, t, h=380, face=1, gy=640, arms=((20, 20), (60, 40)))
    cv.rrect(x - 50, 380, x + 50, 480, 20, fill=ORG, w=8)
    cv.line([(x, 480), (x, 660)], w=22, c=(190, 195, 205))
    for k in range(12):
        u = (t * 2 + k / 12) % 1
        cv.circle(x + (k - 6) * 30 * u, 640 - 160 * math.sin(math.pi * u), 10, fill=(200, 160, 130), out=None)
    hostages_y = H - 10
    for i, (fn, px) in enumerate(((eli, 500), (bir, 700), (sven, 900))):
        fn(cv, px, t, h=260, mouth="o", brows="worried", gy=hostages_y, look=(0, -1))


@scene(vault_bg)
def drill_inside(cv, t, d):
    roof(cv, int(3 * ease(t / d)) + 1, t, drilling=True)
    sh = 4 * math.sin(t * 40)
    hostages(cv, t, mood="o", y=FL + 90)
    olsson(cv, 1620 + sh, t, h=520, face=-1, who=None, armed=True, gy=FL + 100, look=(0, -1))


@scene(vault_bg)
def police_talk(cv, t, d):
    roof(cv, 4, t)
    cv.circle(300, 238, 70, fill=(10, 8, 12), w=8)
    bubble(cv, 520, 380, "من فوق", t, 0.3, w=170)
    olsson(cv, 1500, t, h=600, face=-1, who=None, armed=True, gy=FL + 100, look=(0, -1))
    kri(cv, 760, t, h=500, who=None, mouth="o", brows="worried", gy=FL + 90, look=(0, -1))
    for k in range(3):
        u = (t * 1.3 + k / 3) % 1
        cv.arc(300, 250, 90 + 220 * u, 30, 100, w=10, c=YEL)


@scene(dark_bg)
def olsson_shout(cv, t, d):
    roof(cv, 4, t)
    olsson(cv, 960, t, h=760, face=0, gy=FL + 140, arms=((-120, -90), (300, 270)), mouth="o" if int(t * 6) % 2 else "grin")
    for k in (-1, 1):
        cv.line([(960 + k * 340, 420), (960 + k * 470, 370)], w=20, c=RED)
        cv.line([(960 + k * 350, 520), (960 + k * 500, 520)], w=20, c=RED)


@scene(vault_bg)
def team(cv, t, d):
    kri(cv, 380, t, h=480, who=None, sit=True, gy=FL + 110, mouth="smile")
    olsson(cv, 690, t, h=540, who=None, sit=True, gy=FL + 110, mouth="smile")
    eli(cv, 970, t, h=450, sit=True, gy=FL + 110, mouth="smile")
    bir(cv, 1240, t, h=460, sit=True, gy=FL + 110, mouth="smile")
    sven(cv, 1520, t, h=470, sit=True, gy=FL + 110, mouth="smile")
    for i in range(4):
        cv.circle(610 + i * 230, 960, 34, fill=(240, 200, 120), w=6)
    heart_(cv, 960, 260 + 12 * math.sin(t * 2), 1.5 * pop(t, 0.8))


@scene(street)
def day6(cv, t, d):
    calendar(cv, 960, 450, "أغسطس", "٢٨", pop(t, 0.3))
    for i, x in enumerate((260, 500, 1420, 1660)):
        cop(cv, x, t, h=460, face=1 if x < 960 else -1, k=i, gy=FL + 90)
    chip(cv, 960, 800, "اليوم السادس", t, 1.4, c=RED, col=WHITE, w=290)


@scene(vault_bg)
def gas(cv, t, d):
    roof(cv, 4, t)
    sh = 8 * math.sin(t * 25)
    kri(cv, 420 + sh, t, h=540, who=None, mouth="o", brows="worried", gy=FL + 90, arms=((-60, -130), (100, 85)))
    eli(cv, 760 - sh, t, h=500, mouth="o", brows="worried", gy=FL + 90, arms=((-60, -130), (100, 85)))
    sven(cv, 1160 + sh, t, h=520, mouth="o", brows="worried", gy=FL + 90, arms=((100, 85), (240, 310)))
    olsson(cv, 1560 - sh, t, h=580, face=-1, who=None, gy=FL + 90, mouth="o")
    n = int(70 * ease(t / (d * 0.7)))
    rnd = random.Random(8)
    for i in range(n):
        x, y0 = 300 + (i % 4) * 260 + rnd.randint(-160, 160), rnd.randint(0, 700)
        y = 260 + (y0 + t * 140) % 720
        cv.circle(x + 30 * math.sin(t + i), y, rnd.randint(34, 80), fill=(220, 225, 200, 70), out=None)


@scene(dark_bg)
def surrender(cv, t, d):
    x0 = 760
    cv.rect(x0, 180, x0 + 400, FL + 60, fill=(255, 232, 170), w=12)
    cv.glow(960, 500, 560, (255, 220, 150), 120)
    olsson(cv, 960, t, h=640, face=0, who=None, gy=FL + 90, arms=((-70, -95), (250, 275)))
    for i in range(20):
        cv.circle((i * 173) % W, 300 + (i * 97 + t * 60) % 600, 50, fill=(220, 225, 200, 45), out=None)
    big(cv, 960, 130, "نستسلم", 130, t, d * 0.4, color=WHITE)


@scene(bank_hall)
def shield(cv, t, d):
    olsson(cv, 960, t, h=560, face=1, who=None, gy=FL + 80)
    clark_(cv, 1200, t, h=540, gy=FL + 80, mouth="flat")
    kri(cv, 720, t, h=520, face=1, who=None, brows="worried", gy=FL + 100, arms=((20, -10), (160, 190)))
    eli(cv, 1440, t, h=500, face=-1, brows="worried", gy=FL + 100, arms=((20, -10), (160, 190)))
    cop(cv, 180, t, h=560, face=1, gy=FL + 100)
    cop(cv, 1760, t, h=560, face=-1, gy=FL + 100)
    big(cv, 960, 220, "معًا", 120, t, d * 0.4)


@scene(street)
def hug(cv, t, d):
    lean = 40 * ease(t / 1.5)
    kri(cv, 760 + lean, t, h=620, face=1, who=None, mouth="smile", gy=FL + 90, arms=((-10, -30), (60, 20)))
    clark_(cv, 1080 - lean, t, h=640, face=-1, gy=FL + 90, arms=((120, 160), (190, 210)))
    cop(cv, 220, t, h=540, mouth="o", brows="raised", gy=FL + 90)
    cop(cv, 1700, t, h=540, face=-1, mouth="o", brows="raised", gy=FL + 90)
    for i in range(7):
        heart_(cv, 640 + i * 110, 430 - 300 * ((t * 0.3 + i / 7) % 1), 0.8)
    for i, x in enumerate((220, 1700)):
        q(cv, x, 240, 140, t, 1.0 + 0.4 * i)


@scene(street)
def out(cv, t, d):
    for i, (fn, x) in enumerate(((kri, 360), (eli, 660), (bir, 940), (sven, 1220))):
        fn(cv, x + 100 * ease(t / d), t, h=500, face=1, mouth="smile", brows="raised", gy=FL + 90,
           **({"who": None} if fn is kri else {}))
    cop(cv, 1660, t, h=540, face=-1, gy=FL + 90)
    chip(cv, 960, 200, "كلّهم أحياء", t, 0.8, c=GRN, col=WHITE, w=270)


@scene(rays((60, 50, 60), (24, 18, 30), WHITE))
def papers(cv, t, d):
    for i, (x, y, a, head) in enumerate(((520, 420, -8, "رهينةٌ تعانق خاطفها"), (1400, 500, 7, "هل فقدت عقلها"), (940, 720, -3, "لغز الخزنة"))):
        u = pop(t, 0.3 + 0.8 * i)
        if u > 0.2:
            cv.rot_rect(x, y, 640 * u, 320 * u, a, (248, 244, 230), INK_, 8)
            text(cv, x, y - 60 * u, head, 56 * u, color=INK_)
            for k in range(3):
                cv.line([(x - 240 * u, y + (20 + 36 * k) * u), (x + 240 * u, y + (20 + 36 * k) * u)], w=8, c=(170, 165, 150))


@scene(OFFICE)
def doctor(cv, t, d):
    person(cv, 760, t, (236, 236, 240), h=660, face=1, glasses=True, long_coat=True, mouth="o" if int(t * 4) % 2 else "smile",
           gy=FL + 80, arms=((0, -30), (100, 85)))
    cop(cv, 1300, t, h=580, face=-1, gy=FL + 80)
    cop(cv, 1600, t, h=540, face=-1, gy=FL + 80)
    chip(cv, 380, 300, "نيلس بيروت", t, 0.6, w=250)


@scene(rays((20, 160, 170), (10, 60, 100), WHITE))
def label(cv, t, d):
    u = pop(t, d * 0.35)
    kri(cv, 360, t, h=600, who=None, mouth="o", brows="worried")
    person(cv, 1600, t, (236, 236, 240), h=620, face=-1, glasses=True, long_coat=True, arms=((100, 85), (190, 200)))
    if u > 0.1:
        cv.rot_rect(960, 420, 780 * u, 300 * u, -6, YEL, INK_, 12)
        text(cv, 960, 370, "متلازمة", 100 * u, color=INK_)
        text(cv, 960, 490, "ستوكهولم", 120 * u, color=RED)


@scene(flat((90, 120, 200), (60, 70, 150), (80, 70, 90), (50, 44, 62)))
def never_met(cv, t, d):
    person(cv, 420, t, (236, 236, 240), h=620, face=1, glasses=True, long_coat=True, mouth="flat")
    kri(cv, 1500, t, h=600, face=-1, who=None, mouth="flat")
    for y in range(80, 1000, 90):
        cv.line([(960, y), (960, y + 50)], w=22, c=WHITE)
    chip(cv, 960, 420, "لم يلتقيا", t, d * 0.4, c=RED, col=WHITE, w=240)


@scene(OFFICE)
def kristin_answer(cv, t, d):
    kri(cv, 960, t, h=720, face=0, who=None, mouth="o" if int(t * 5) % 2 else "flat", brows="angry", gy=FL + 110,
        arms=((-20, -60), (100, 85)))
    for i, x in enumerate((420, 1500)):
        cv.line([(x, 1080), (960 + (x - 960) * 0.45, 620)], w=16, c=(60, 60, 70))
        cv.circle(960 + (x - 960) * 0.45, 600, 42, fill=(40, 40, 50), w=6)
    bubble(cv, 1480, 260, "الشرطة عرّضتنا للخطر", t, d * 0.35, w=380, size=50)


@scene(rays((40, 150, 100), (10, 60, 60), YEL))
def survive(cv, t, d):
    cv.glow(960, 560, 480, (255, 240, 180), 110)
    kri(cv, 960, t, h=720, face=0, who=None, mouth="smile", brows="raised", gy=FL + 110)
    chip(cv, 380, 420, "ليست مريضة", t, 0.8, w=260)
    chip(cv, 1540, 420, "تحاول النجاة", t, d * 0.45, c=GRN, col=WHITE, w=270)


@scene(flat((30, 22, 50), (70, 30, 70), (50, 30, 44), (28, 18, 28)))
def films(cv, t, d):
    cv.rect(420, 180, 1500, 700, fill=(240, 244, 255), w=14)
    text(cv, 960, 330, "متلازمة ستوكهولم", 80 * (1 + 0.04 * math.sin(t * 4)), color=INK_)
    olsson(cv, 760, t, h=300, who=None, gy=680)
    kri(cv, 1160, t, h=290, face=-1, who=None, gy=680)
    for i in range(10):
        x = 100 + i * 192
        cv.circle(x, 900 - 8 * abs(math.sin(t * 3 + i)), 66, fill=INK_, out=None)
        cv.rrect(x - 90, 950, x + 90, 1120, 50, fill=INK_, out=None)


@scene(OFFICE)
def books(cv, t, d):
    for i, (x, c) in enumerate(((600, (40, 80, 150)), (1320, (150, 50, 60)))):
        cv.rrect(x - 210, 260, x + 210, 840, 20, fill=c, w=10)
        cv.rect(x - 160, 320, x + 160, 440, fill=WHITE, w=5)
        text(cv, x, 380, "دليل التشخيص", 44, color=INK_)
        u = pop(t, 0.9 + 0.7 * i)
        if u > 0.1:
            cv.line([(x - 100 * u, 640 - 100 * u), (x + 100 * u, 640 + 100 * u)], w=44, c=WHITE)
            cv.line([(x + 100 * u, 640 - 100 * u), (x - 100 * u, 640 + 100 * u)], w=44, c=WHITE)
    big(cv, 960, 160, "غير مدرجة", 110, t, 2.0, color=WHITE)


@scene(OFFICE)
def court(cv, t, d):
    cv.rect(600, 560, 1320, 960, fill=(130, 84, 56), w=10)
    a = -50 + 40 * abs(math.sin(t * 3))
    cv.rot_rect(960, 480, 300, 60, a, (150, 100, 66), INK_, 8)
    olsson(cv, 300, t, h=560, who=None)
    clark_(cv, 1620, t, h=560, mouth="smile" if t > d * 0.55 else "flat")
    chip(cv, 300, 230, "١٠ سنوات", t, 0.8, c=RED, col=WHITE, w=220)
    chip(cv, 1620, 230, "أُلغيت إدانته", t, d * 0.55, c=GRN, col=WHITE, w=260)


@scene(flat((250, 200, 140), (240, 150, 120), (120, 90, 70), (80, 60, 50)))
def kristin_later(cv, t, d):
    kri(cv, 520, t, h=660, face=1, who=None, mouth="smile", glasses=True, gy=FL + 90, arms=((20, 0), (100, 85)))
    u = pop(t, 0.7)
    if u > 0.1:
        cv.rot_rect(1360, 540, 520 * u, 680 * u, 5, (150, 40, 80), INK_, 12)
        text(cv, 1360, 400, "مذكّرات", 60 * u, color=WHITE)
        text(cv, 1360, 540, "صرتُ متلازمة", 66 * u, color=YEL)
        text(cv, 1360, 640, "ستوكهولم", 80 * u, color=YEL)


@scene(dark_bg)
def dont_judge(cv, t, d):
    kri(cv, 520, t, h=640, who=None, mouth="flat", brows="worried", gy=FL + 90)
    person(cv, 1440, t, ORG, h=620, face=-1, mouth="smile" if t > d * 0.6 else "flat", brows="raised", gy=FL + 90)
    u = pop(t, 0.6)
    bubble(cv, 1420, 220, "لماذا لم تهرب", t, 0.6, w=290)
    if t > d * 0.5:
        v = pop(t, d * 0.5)
        cv.line([(1420 - 300 * v, 160), (1420 + 300 * v, 280)], w=26, c=RED)


@scene(rays((30, 190, 230), (40, 90, 200), WHITE))
def subscribe(cv, t, d):
    person(cv, 1540, t, ORG, h=640, face=-1, mouth=say("N", t), arms=((100, 85), (-150 + 14 * math.sin(t * 5), -110)))
    s = 1 + 0.05 * math.sin(t * 7)
    cv.rrect(560 - 300 * s, 430 - 90 * s, 560 + 300 * s, 430 + 90 * s, 50, fill=(225, 30, 40), w=10)
    text(cv, 560, 430, "اشترك", 100 * s, color=WHITE)
    bell(cv, 1040, 430, s=1.3)
    click = (t % 1.4) < 0.15
    cursor_hand(cv, 640 + (0 if click else 14), 540 + (0 if click else 16), s=1.1)
    cv.rrect(230, 700, 1100, 820, 40, fill=YEL, w=7)
    text(cv, 665, 760, "ضحيّةٌ أم ذكيّة؟", 66, color=INK_)


if __name__ == "__main__":
    missing = {x[3] for x in M.S} - set(SC)
    assert not missing, missing
    run(SC, M.S, DIR, hook_scene=("turn_back", 4.0, 6.0))
