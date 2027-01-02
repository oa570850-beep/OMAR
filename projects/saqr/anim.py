"""مشاهد متحركة لفيديو صقر قريش (1920x1080). python3 anim.py N DUR OUT | still N T OUT | hook"""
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


# ---------- شخصيات ومناظر القصة ----------
AC, BC2, SOL, WH = (30, 130, 110), (150, 100, 60), (34, 32, 42), (245, 242, 232)
BEARD_ = (60, 40, 30)
SAND = flat((255, 190, 90), (255, 140, 80), (226, 176, 100), (170, 120, 70))
DUSK = flat((60, 40, 110), (240, 120, 80), (90, 60, 70), (44, 30, 44))
PALACE = flat((250, 222, 170), (226, 180, 130), (150, 90, 70), (96, 56, 48))


def turban(cv, head, r, col, face=1):
    hx, hy = head
    cv.chord([hx - 1.12 * r, hy - 1.55 * r, hx + 1.12 * r, hy + 0.05 * r], 180, 360, fill=col, w=5)
    cv.line([(hx - 1.02 * r, hy - 0.72 * r), (hx + 1.02 * r, hy - 0.78 * r)], w=max(6, r * 0.16), c=INK_)
    cv.line([(hx - face * 0.9 * r, hy - 0.6 * r), (hx - face * 1.25 * r, hy + 0.8 * r)], w=max(8, r * 0.26), c=col)


def amir(cv, x, t, h=600, face=1, who=None, col=WH, coat=AC, beard_=False, **kw):
    kw.setdefault("long_coat", True)
    kw.setdefault("hair", False)
    o, head, r = person(cv, x, t, coat, h=h, face=face, who=who, **kw)
    turban(cv, head, r, col, face or 1)
    if beard_:
        beard(cv, head, r, face)
    return o, head, r


def badr(cv, x, t, h=580, face=-1, **kw):
    return amir(cv, x, t, h=h, face=face, col=(200, 120, 50), coat=BC2, beard_=True, **kw)


def brother(cv, x, t, h=430, face=1, **kw):
    return amir(cv, x, t, h=h, face=face, col=(240, 200, 90), coat=(70, 100, 180), **kw)


def soldier(cv, x, t, h=540, face=-1, who=None, spear=True, **kw):
    kw.setdefault("brows", "angry")
    o, head, r = amir(cv, x, t, h=h, face=face, who=who, col=SOL, coat=SOL, beard_=True, **kw)
    if spear:
        hd = o[0] if face >= 0 else o[1]
        cv.line([(hd[0], hd[1] - 0.55 * h), (hd[0], hd[1] + 0.22 * h)], w=12, c=(110, 80, 50))
        cv.poly([(hd[0] - 20, hd[1] - 0.55 * h), (hd[0], hd[1] - 0.66 * h), (hd[0] + 20, hd[1] - 0.55 * h)], fill=(200, 205, 215), w=4)
    return o, head, r


def flag(cv, x, y, t, col=(20, 18, 26), s=1.0, k=0.0):
    cv.line([(x, y), (x, y - 330 * s)], w=12 * s, c=(110, 80, 50))
    pts = [(x, y - 330 * s)]
    pts += [(x + 40 * s * i, y - 330 * s + 16 * s * math.sin(t * 5 + i + k)) for i in range(1, 6)]
    pts += [(x + 40 * s * i, y - 200 * s + 16 * s * math.sin(t * 5 + i + k)) for i in range(5, 0, -1)]
    pts += [(x, y - 200 * s)]
    cv.poly(pts, fill=col, w=5)


def palm(cv, x, y, s=1.0, t=0.0):
    sway = 10 * math.sin(t * 1.3)
    cv.line([(x, y), (x + 20 * s, y - 200 * s), (x + sway, y - 420 * s)], w=44 * s, c=(130, 90, 55))
    for a in (180, 215, 250, 290, 325, 360):
        ra = math.radians(a)
        mx, my = x + sway + 130 * s * math.cos(ra), y - 420 * s + 130 * s * math.sin(ra)
        ex, ey = x + sway + 250 * s * math.cos(ra), y - 420 * s + 130 * s * math.sin(ra) + 70 * s
        cv.line([(x + sway, y - 420 * s), (mx, my), (ex, ey)], w=30 * s, c=(40, 140, 70))
    for dx in (-30, 10, 40):
        cv.circle(x + sway + dx * s, y - 395 * s, 20 * s, fill=(170, 90, 30), w=3)


def water(cv, t, top=620):
    cv.vgrad((0, top, W, H), (50, 150, 220), (20, 70, 140))
    for i in range(34):
        x = (i * 263 + t * 160) % (W + 200) - 100
        y = top + 30 + (i * 89) % (H - top - 50)
        cv.arc(x, y, 60, 200, 340, w=8, c=(190, 230, 255))


def river(cv, t, top=600):
    day_sky(cv, ground=top, sun=(1700, 150))
    cv.rect(0, top - 70, W, top, fill=(120, 170, 80), w=6)
    water(cv, t, top)


def swimmer(cv, x, y, t, col, k=0.0, s=1.0, back=False):
    b = 12 * math.sin(t * 5 + k)
    r = 74 * s
    cv.circle(x, y + b, r, fill=(205, 210, 222), w=6)
    turban(cv, (x, y + b), r, col, -1 if back else 1)
    d = -1 if back else 1
    for ex in (-0.3, 0.3):
        cv.circle(x + (ex + 0.18 * d) * r, y + b + 0.05 * r, 0.11 * r, fill=INK_, out=None)
    a = math.sin(t * 7 + k)
    cv.line([(x - d * r, y + b + 0.6 * r), (x - d * 1.9 * r, y + b - 0.6 * r * a), (x - d * 2.6 * r, y + b + 0.5 * r)], w=20 * s, c=INK_)
    cv.ell(x, y + b + r, 1.7 * r, 0.34 * r, fill=(70, 170, 235), w=4)


def tent(cv, x, y, s=1.0, col=(190, 140, 90)):
    cv.poly([(x - 260 * s, y), (x, y - 300 * s), (x + 260 * s, y)], fill=col, w=8)
    cv.poly([(x - 70 * s, y), (x, y - 190 * s), (x + 70 * s, y)], fill=(60, 40, 34), w=6)


def ship(cv, x, y, t, s=1.0):
    b = 10 * math.sin(t * 2)
    cv.poly([(x - 220 * s, y - 60 * s + b), (x + 220 * s, y - 60 * s + b), (x + 140 * s, y + 40 * s + b), (x - 140 * s, y + 40 * s + b)], fill=(140, 90, 56), w=8)
    cv.line([(x, y - 60 * s + b), (x, y - 380 * s + b)], w=14 * s, c=(90, 60, 40))
    cv.poly([(x + 8, y - 370 * s + b), (x + 200 * s, y - 130 * s + b), (x + 8, y - 110 * s + b)], fill=WH, w=7)


def castle(cv, x, y, s=1.0, col=(232, 200, 150)):
    cv.rect(x - 300 * s, y - 260 * s, x + 300 * s, y, fill=col, w=8)
    for i in range(-3, 4):
        cv.rect(x + i * 95 * s - 30 * s, y - 310 * s, x + i * 95 * s + 30 * s, y - 260 * s, fill=col, w=6)
    cv.chord([x - 130 * s, y - 440 * s, x + 130 * s, y - 180 * s], 180, 360, fill=(70, 150, 170), w=8)
    cv.chord([x - 70 * s, y - 150 * s, x + 70 * s, y - 10 * s], 180, 360, fill=(70, 46, 40), w=6)
    cv.rect(x - 70 * s, y - 82 * s, x + 70 * s, y, fill=(70, 46, 40), out=None)


def throne_(cv, x, y):
    cv.rrect(x - 190, y - 520, x + 190, y - 120, 60, fill=(190, 40, 60), w=10)
    cv.rect(x - 230, y - 200, x + 230, y - 130, fill=(230, 180, 60), w=8)
    for dx in (-200, 200):
        cv.rect(x + dx - 20, y - 130, x + dx + 20, y, fill=(230, 180, 60), w=6)


def arches(cv):
    flat((246, 220, 176), (222, 184, 140), (150, 110, 80), (100, 70, 56))(cv)
    for i in range(7):
        x = 160 + i * 270
        for k in range(8):
            cv.arc(x + 135, 360, 130, 180 + k * 22.5, 180 + (k + 1) * 22.5, w=44, c=(200, 60, 50) if k % 2 else WH)
        cv.rect(x - 22, 360, x + 22, FL, fill=(120, 130, 150), w=6)


def land(cv, pts, col=(214, 180, 112)):
    cv.poly(pts, fill=col, w=7)


def map_bg(cv):
    cv.vgrad((0, 0, W, H), (80, 170, 220), (30, 100, 160))
    land(cv, [(0, 0), (480, 0), (430, 190), (180, 300), (0, 300)], (170, 200, 120))  # أوروبا
    land(cv, [(40, 330), (420, 320), (600, 250), (900, 260), (1500, 300), (1600, 0), (W, 0), (W, 1000), (1300, 1000),
              (1180, 640), (760, 600), (620, 500), (240, 520), (40, 470)])


def moon(cv, x, y):
    cv.glow(x, y, 240, (220, 230, 255), 110)
    cv.circle(x, y, 80, fill=(240, 244, 255), out=None)
    cv.circle(x + 36, y - 20, 70, fill=(30, 36, 80), out=None)


def night(cv):
    NIGHT(cv)
    moon(cv, 1650, 190)
    rnd = random.Random(3)
    for _ in range(60):
        cv.circle(rnd.randint(0, W), rnd.randint(0, 560), rnd.randint(2, 5), fill=WHITE, out=None)


def falcon_(cv, x, y, t, s=1.0):
    f = math.sin(t * 4) * 90
    br = (120, 78, 44)
    for k in (-1, 1):
        cv.poly([(x + k * 30 * s, y), (x + k * 240 * s, y - (60 + f) * s), (x + k * 460 * s, y - (20 + 1.5 * f) * s),
                 (x + k * 300 * s, y + (20 - 0.3 * f) * s), (x + k * 40 * s, y + 70 * s)], fill=br, w=8)
    cv.ell(x, y + 30 * s, 60 * s, 120 * s, fill=(160, 110, 64), w=7)
    cv.circle(x, y - 90 * s, 55 * s, fill=(235, 220, 190), w=7)
    cv.poly([(x - 18 * s, y - 90 * s), (x + 18 * s, y - 90 * s), (x, y - 40 * s)], fill=YEL, w=4)
    for dx in (-22, 22):
        cv.circle(x + dx * s, y - 108 * s, 9 * s, fill=INK_, out=None)
    cv.poly([(x - 60 * s, y + 130 * s), (x + 60 * s, y + 130 * s), (x, y + 240 * s)], fill=br, w=6)


def mule_(cv, x, y, t):
    br = (140, 110, 90)
    for dx in (-130, -60, 60, 130):
        cv.line([(x + dx, y - 130), (x + dx, y)], w=30, c=br)
    cv.ell(x, y - 170, 190, 90, fill=br, w=8)
    cv.poly([(x + 130, y - 220), (x + 250, y - 320), (x + 320, y - 260), (x + 200, y - 160)], fill=br, w=7)
    for dx in (245, 280):
        cv.poly([(x + dx, y - 315), (x + dx + 6, y - 410), (x + dx + 34, y - 310)], fill=br, w=5)
    cv.circle(x + 265, y - 270, 9, fill=INK_, out=None)
    cv.line([(x - 185, y - 180), (x - 240, y - 80 + 20 * math.sin(t * 3))], w=14, c=(80, 60, 48))


# ---------- المشاهد ----------
@scene(night)
def hunted(cv, t, d):
    amir(cv, 960, t, h=640, face=0, brows="worried", mouth="o", gy=FL + 80)
    for i, x in enumerate((250, 1670)):
        soldier(cv, x + (1 if x < 960 else -1) * 120 * ease(t / d), t, h=500, face=1 if x < 960 else -1, k=i)
    chip(cv, 960, 160, "مطلوب", t, 0.6, c=RED, col=WHITE, w=200, size=80)


@scene(NIGHT)
def river_edge(cv, t, d):
    river(cv, t)
    amir(cv, 520, t, h=540, face=1, brows="worried", mouth="o", gy=610, sweat=True)
    for i, x in enumerate((110, 250)):
        flag(cv, x - 80, 560, t, s=0.8, k=i)
    q(cv, 1300, 330, 200, t, 0.8)


@scene(DUSK)
def throne_dream(cv, t, d):
    u = ease((t - d * 0.4) / 1.0)
    if u > 0.05:
        cv.glow(1330, 520, 460 * u, (255, 220, 120), 140)
        throne_(cv, 1330, FL + 60)
        amir(cv, 1330, t, h=460, face=-1, sit=True, beard_=True, gy=FL + 30)
    amir(cv, 520, t, h=560, face=1, mouth="flat", brows="worried")
    chip(cv, 520, 200, "١٩ سنة", t, 0.5, w=210)


@scene(rays((255, 160, 40), (150, 40, 50), YEL))
def falcon(cv, t, d):
    falcon_(cv, 960, 420, t, 1.2)
    chip(cv, 960, 830, "صقر قريش", t, d * 0.5, c=(20, 24, 60), col=YEL, w=330, size=90)


@scene(rays((60, 50, 150), (20, 16, 60), YEL))
def question(cv, t, d):
    q(cv, 960, 500, 500, t, 0.2)
    amir(cv, 360, t, h=600, brows="raised")
    for i in range(2):
        soldier(cv, 1500 + i * 170, t, h=470, k=i)


@scene(map_bg)
def map_route(cv, t, d):
    pts = [(1560, 330), (1760, 300), (1470, 520), (1200, 520), (800, 470), (330, 440), (300, 200)]
    names = ("دمشق", "الفرات", "فلسطين", "مصر", "إفريقية", "المغرب", "قرطبة")
    u = ease(t / (d * 0.85)) * (len(pts) - 1)
    for i in range(len(pts) - 1):
        f = min(1, max(0, u - i))
        if f > 0:
            (x0, y0), (x1, y1) = pts[i], pts[i + 1]
            cv.line([(x0, y0), (x0 + (x1 - x0) * f, y0 + (y1 - y0) * f)], w=14, c=RED)
    for i, ((x, y), n) in enumerate(zip(pts, names)):
        if u >= i - 0.05:
            cv.circle(x, y, 22, fill=YEL, w=6)
            text(cv, x, y + 66, n, 48, color=WHITE, stroke=8, stroke_color=INK_)


@scene(map_bg)
def map_empire(cv, t, d):
    cv.glow(1000, 450, 900 * ease(t / d), (80, 200, 110), 120)
    flag(cv, 1560, 420, t, col=WH, s=0.8)
    chip(cv, 1560, 500, "دمشق", t, 0.6, w=160)
    chip(cv, 180, 420, "المحيط", t, d * 0.4, w=170)
    chip(cv, 1720, 160, "الصين", t, d * 0.55, w=160)
    big(cv, 960, 820, "دولة بني أميّة", 120, t, 1.0)


@scene(PALACE)
def child_palace(cv, t, d):
    castle(cv, 1420, FL, 1.2)
    amir(cv, 520, t, h=620, col=(240, 220, 160), coat=(120, 50, 140), beard_=True, face=1)
    amir(cv, 880, t, h=330, face=-1, mouth="smile", gy=FL + 50)
    chip(cv, 520, 200, "جدّه الخليفة هشام", t, 0.8, w=330, size=50)
    chip(cv, 930, 440, "عبد الرحمن", t, 1.6, w=220, size=46)


@scene(flat((150, 215, 255), (200, 235, 255), (110, 180, 90), (60, 120, 64)))
def garden(cv, t, d):
    palm(cv, 260, FL + 40, 1.2, t)
    palm(cv, 1700, FL + 40, 1.0, t + 2)
    for i in range(14):
        cv.circle(420 + i * 80, FL + 70 + (i % 3) * 20, 20, fill=(RED, YEL, PUR)[i % 3], w=4)
    amir(cv, 820, t, h=420, face=1)
    amir(cv, 1160, t, h=600, face=-1, col=(240, 220, 160), coat=(120, 50, 140), beard_=True)
    chip(cv, 960, 160, "الرصافة", t, 0.8, c=GRN, col=WHITE, w=200)


@scene(DUSK)
def prophecy(cv, t, d):
    amir(cv, 960, t, h=700, face=0, brows="neutral", gy=FL + 90)
    for i in range(9):
        a = i * 0.7 + t * 0.6
        cv.circle(960 + 470 * math.cos(a), 430 + 260 * math.sin(a), 12, fill=YEL, out=None)
    chip(cv, 960, 150, "سيكون له شأن", t, d * 0.5, w=310)


@scene(flat((170, 90, 80), (100, 50, 70), (90, 60, 56), (50, 32, 36)))
def cracks(cv, t, d):
    castle(cv, 960, FL, 1.8)
    u = ease(t / d)
    path = [(960, 140), (900, 300), (1010, 430), (930, 580), (990, 700), (950, FL)]
    n = max(2, int(len(path) * u) + 1)
    cv.line(path[:n], w=22, c=INK_)
    cv.line([(640, 500), (700, 600), (660, 700)], w=14, c=INK_)
    for k in range(10):
        v = (t * 0.7 + k / 10) % 1
        cv.rect(500 + k * 100, 250 + 600 * v, 524 + k * 100, 274 + 600 * v, fill=(200, 170, 130), w=3)


@scene(DUSK)
def black_flags(cv, t, d):
    for i in range(7):
        x = 1990 - 1800 * ease(t / d) + i * 230
        flag(cv, x - 60, FL - 30, t, s=1.2, k=i)
        soldier(cv, x, t, h=420, spear=False, k=i)
    calendar(cv, 320, 280, "ميلادي", "٧٥٠", pop(t, 0.6) * 0.75)


@scene(OFFICE)
def chase_list(cv, t, d):
    cv.rrect(620, 130, 1300, 880, 30, fill=(240, 226, 190), w=10)
    text(cv, 960, 220, "أمراء أميّة", 66, color=INK_)
    for i in range(6):
        y = 340 + 90 * i
        cv.line([(700, y), (1220, y)], w=14, c=(150, 130, 100))
        if t > 0.8 + 0.7 * i and i < 5:
            cv.line([(690, y - 20), (1230, y + 14)], w=18, c=RED)
    soldier(cv, 300, t, h=600, face=1)
    soldier(cv, 1650, t, h=600)


@scene(PALACE)
def false_safety(cv, t, d):
    soldier(cv, 1420, t, h=640, spear=False, mouth="grin", brows="neutral", arms=((100, 85), (200, 200)))
    cv.line([(1620, 250), (1580, 760)], w=24, c=(200, 205, 215))
    for i in range(3):
        u = ease((t - i * 0.9) / (d * 0.7))
        amir(cv, -100 + (760 - i * 230) * u, t, h=460, col=(WH, (240, 200, 90), (200, 120, 50))[i], mouth="smile")
    bubble(cv, 1280, 150, "لكم الأمان", t, 0.5, w=250)


@scene(night)
def lesson(cv, t, d):
    amir(cv, 960, t, h=720, face=0, brows="worried", gy=FL + 100)
    p = pop(t, 0.8)
    if p > 0.1:
        bubble(cv, 420, 300, "أمان", t, 0.8, w=190, size=90)
        cv.line([(420 - 210 * p, 230), (420 + 210 * p, 370)], w=28, c=RED)


@scene(flat((150, 215, 255), (220, 240, 255), (150, 180, 90), (100, 120, 60), floor=760))
def village(cv, t, d):
    water(cv, t, 900)
    for i, x in enumerate((330, 760, 1560)):
        tent(cv, x, 820, 0.9 - 0.1 * (i == 1), ((190, 140, 90), (170, 110, 80), (200, 160, 110))[i])
    palm(cv, 1200, 800, 1.1, t)
    palm(cv, 100, 800, 0.9, t + 1)
    amir(cv, 980, t, h=380, mouth="smile", gy=880)


@scene(night)
def spy(cv, t, d):
    tent(cv, 1350, FL + 40, 1.4)
    palm(cv, 300, FL + 40, 1.2, t)
    x = 380 + 220 * ease(t / d)
    soldier(cv, x, t, h=460, face=1, spear=False, look=(1, 0))
    for dx in (-60, 60):
        cv.circle(1800 + dx * 0.5, 620, 14, fill=YEL, out=None)
        cv.circle(120 + dx * 0.5, 700, 14, fill=YEL, out=None)


@scene(cell_bg((110, 80, 70), (70, 48, 50)))
def tent_child(cv, t, d):
    cv.rrect(220, 780, 900, 930, 40, fill=(170, 60, 60), w=8)
    amir(cv, 560, t, h=480, face=1, sit=True, mouth="flat", brows="worried", gy=FL + 10)
    x = 2000 - 760 * ease(t / 1.6)
    brother(cv, x, t, h=330, face=-1, mouth="o", brows="worried", gy=FL + 80)
    for k in range(3):
        u = (t * 1.5 + k / 3) % 1
        cv.circle(x - 80, 640 + 160 * u, 10, fill=(90, 190, 255), out=None)


@scene(DUSK)
def flags_near(cv, t, d):
    tent(cv, 280, FL + 40, 1.0)
    amir(cv, 520, t, h=560, face=1, mouth="o", brows="raised", gy=FL + 80)
    for i in range(4):
        x = 1900 - 650 * ease(t / d) + i * 190
        flag(cv, x - 50, FL, t, s=1.3, k=i)
        soldier(cv, x, t, h=380, spear=False, k=i)
    big(cv, 960, 200, "الرايات السود", 110, t, d * 0.4, color=WHITE)


@scene(DUSK)
def run_out(cv, t, d):
    amir(cv, 900, t, h=760, face=1, who="A", brows="worried", gy=FL + 120, arms=((100, 85), (-20, -10)))
    water(cv, t, 960)
    for i in range(3):
        flag(cv, 100 + i * 190, 760, t, s=0.8, k=i)
    cv.line([(1350, 520), (1650, 520)], w=40, c=YEL)
    cv.poly([(1630, 460), (1760, 520), (1630, 580)], fill=YEL, w=5)
    chip(cv, 1550, 320, "النهر", t, 0.8, c=(40, 130, 210), col=WHITE, w=180)


@scene(DUSK)
def run_brothers(cv, t, d):
    off = (t * 260) % 240
    for i in range(10):
        cv.line([(i * 240 - off, FL + 110), (i * 240 - off + 90, FL + 110)], w=10, c=(140, 110, 100))
    x = 760 + 520 * ease(t / d)
    hop = abs(math.sin(t * 9)) * 40
    amir(cv, x, t, h=520, gy=FL + 40 - hop, mouth="o", brows="worried", arms=((20, -40), (160, 220)))
    brother(cv, x - 280, t, h=380, gy=FL + 40 - (40 - hop), mouth="o", brows="worried", arms=((20, -40), (160, 220)))
    for i in range(2):
        soldier(cv, 120 + i * 180, t, h=300, face=1, k=i, gy=FL - 40)


@scene(NIGHT)
def swim(cv, t, d):
    river(cv, t, 420)
    u = ease(t / d)
    swimmer(cv, 500 + 700 * u, 700, t, WH)
    swimmer(cv, 260 + 620 * u, 860, t, (240, 200, 90), k=2, s=0.75)
    for k in range(8):
        v = (t * 1.8 + k / 8) % 1
        cv.circle(420 + 700 * u - 30 * k, 760 - 90 * math.sin(math.pi * v), 12, fill=WHITE, out=None)


@scene(NIGHT)
def soldiers_shore(cv, t, d):
    river(cv, t, 620)
    for i in range(5):
        soldier(cv, 160 + i * 210, t, h=400, face=1, k=i, gy=640, arms=((100, 85), (10, -20)) if i % 2 else None)
    swimmer(cv, 1500, 820, t, WH, s=0.7)
    swimmer(cv, 1300, 920, t, (240, 200, 90), k=2, s=0.55)


@scene(NIGHT)
def soldiers_call(cv, t, d):
    river(cv, t, 620)
    soldier(cv, 420, t, h=680, face=1, who="S", spear=True, brows="neutral", gy=700, arms=((100, 85), (-20, -50)))
    bubble(cv, 1180, 250, "لكما الأمان", t, 0.3, w=300, size=70)
    swimmer(cv, 1560, 860, t, (240, 200, 90), k=2, s=0.6)


@scene(NIGHT)
def swim_shout(cv, t, d):
    water(cv, t, 300)
    day_sky(cv, ground=300)
    water(cv, t, 300)
    swimmer(cv, 1240, 560, t, WH, s=1.6, back=True)
    swimmer(cv, 520, 760, t, (240, 200, 90), k=2, s=1.1)
    bubble(cv, 900, 170, "اسبح ولا تلتفت", t, 0.4, w=370, size=70)


@scene(NIGHT)
def brother_back(cv, t, d):
    river(cv, t, 620)
    for i in range(3):
        soldier(cv, 140 + i * 180, t, h=400, face=1, k=i, gy=640)
    swimmer(cv, 1150 - 480 * ease(t / d), 800, t, (240, 200, 90), s=0.8, back=True)
    swimmer(cv, 1400 + 260 * ease(t / d), 900, t, WH, k=1, s=0.7)


@scene(night)
def grief(cv, t, d):
    water(cv, t, 760)
    cv.rect(0, 700, 760, 800, fill=(90, 80, 60), w=6)
    amir(cv, 420, t, h=560, face=1, mouth="sad", brows="worried", gy=760, arms=((100, 85), (-30, -60)))
    swimmer_y = 880 + 140 * ease(t / d)
    cv.ell(1400, swimmer_y, 200, 30, fill=(60, 140, 210), w=4)
    turban(cv, (1400, swimmer_y), 70, (240, 200, 90))


@scene(DUSK)
def walk_alone(cv, t, d):
    x = 500 + 800 * ease(t / d)
    amir(cv, x, t, h=520, mouth="flat", brows="angry", gy=FL + 40 - 10 * abs(math.sin(t * 5)))
    for i in range(8):
        cv.ell(x - 130 - i * 110, FL + 70 + 14 * (i % 2), 30, 12, fill=(60, 40, 40), out=None)


@scene(night)
def night_walk(cv, t, d):
    cv.poly([(0, FL), (400, 640), (900, FL)], fill=(46, 44, 74), w=6)
    cv.poly([(700, FL), (1300, 600), (1920, FL)], fill=(38, 36, 62), w=6)
    amir(cv, 300 + 900 * ease(t / d), t, h=430, coat=(60, 64, 90), col=(90, 90, 110), gy=FL + 40 - 10 * abs(math.sin(t * 5)))


@scene(night)
def stone_sleep(cv, t, d):
    for x, r_ in ((680, 90), (1300, 60), (1440, 100)):
        cv.ell(x, FL + 60, r_, r_ * 0.6, fill=(120, 116, 130), w=7)
    amir(cv, 960, t, h=480, sit=True, mouth="sad", brows="worried", gy=FL + 60)
    u = pop(t, d * 0.5)
    if u > 0.1:
        cv.circle(1450, 340, 220 * u, fill=(240, 240, 248), w=8)
        if u > 0.8:
            brother(cv, 1450, t, h=260, face=0, gy=500, mouth="sad")


@scene(cell_bg((100, 76, 66), (64, 46, 44), door=True))
def knock(cv, t, d):
    cv.rect(1250, 260, 1600, FL + 40, fill=(140, 96, 60), w=10)
    amir(cv, 520, t, h=620, mouth="o", brows="worried", sweat=True, gy=FL + 80)
    if int(t * 3) % 2 == 0:
        big(cv, 1420, 160, "طَق طَق", 110, t, 0.3, color=WHITE)


@scene(SAND)
def badr_arrives(cv, t, d):
    amir(cv, 620, t, h=580, mouth="smile", brows="raised")
    badr(cv, 2000 - 800 * ease(t / (d * 0.7)), t, mouth="smile")
    cv.rrect(1420, 780, 1620, 930, 40, fill=(170, 120, 60), w=8)
    for i in range(5):
        cv.circle(1450 + i * 38, 775, 22, fill=(YEL, RED, TEAL)[i % 3], w=4)
    chip(cv, 1200, 220, "بدر", t, d * 0.5, w=150)


@scene(SAND)
def badr_promise(cv, t, d):
    amir(cv, 520, t, h=640, mouth="smile", gy=FL + 80)
    badr(cv, 1360, t, h=640, who="B", gy=FL + 80, arms=((100, 85), (200, 240)))
    heart_(cv, 940, 300 + 10 * math.sin(t * 3), 1.6 * pop(t, 1.0))


@scene(SAND)
def desert(cv, t, d):
    cv.circle(1550, 200, 120, fill=(255, 240, 150), out=None)
    cv.glow(1550, 200, 330, (255, 240, 150), 120)
    cv.poly([(0, FL), (500, 680), (1100, FL)], fill=(236, 180, 100), w=7)
    cv.poly([(800, FL), (1500, 620), (1920, 780), (1920, FL)], fill=(220, 160, 90), w=7)
    x = 250 + 900 * ease(t / d)
    amir(cv, x + 260, t, h=400, mouth="sad", sweat=True)
    badr(cv, x, t, h=400, face=1, mouth="sad", sweat=True)


@scene(flat((140, 200, 240), (220, 230, 220), (150, 120, 80), (100, 80, 56)))
def berber(cv, t, d):
    for x, hh in ((300, 380), (760, 480), (1500, 420)):
        cv.poly([(x - 420, FL), (x, FL - hh), (x + 420, FL)], fill=(130, 110, 100), w=7)
        cv.poly([(x - 70, FL - hh + 80), (x, FL - hh), (x + 70, FL - hh + 80)], fill=WH, w=6)
    tent(cv, 1550, FL + 60, 1.0, (200, 90, 60))
    amir(cv, 400 + 400 * ease(t / d), t, h=420, mouth="smile")
    amir(cv, 1250, t, h=450, face=-1, col=(60, 100, 170), coat=(190, 80, 50), beard_=True, mouth="smile", arms=((100, 85), (180, 160)))
    chip(cv, 960, 160, "أخواله", t, 0.8, w=180)


@scene(PALACE)
def governor(cv, t, d):
    throne_(cv, 520, FL + 60)
    amir(cv, 520, t, h=500, col=(90, 40, 110), coat=(120, 30, 60), beard_=True, sit=True, brows="angry", gy=FL + 30)
    x = 1300 + 300 * math.sin(t * 1.4)
    soldier(cv, x, t, h=520, face=1 if math.cos(t * 1.4) > 0 else -1)
    chip(cv, 1300, 220, "والي إفريقية", t, 0.6, w=260)


@scene(night)
def years(cv, t, d):
    n = min(5, 1 + int(5 * t / (d * 0.8)))
    for i in range(5):
        x = 340 + 310 * i
        tent(cv, x, FL + 20, 0.5, (190, 140, 90) if i < n else (90, 80, 90))
        if i < n:
            chip(cv, x, 600, ("سنة ١", "سنة ٢", "سنة ٣", "سنة ٤", "سنة ٥")[i], t, 0.1, w=110, size=44)
    amir(cv, 340 + 310 * (n - 1), t, h=280, brows="worried", gy=FL + 90)


@scene(rays((60, 70, 220), (110, 30, 160), WHITE))
def you(cv, t, d):
    person(cv, 960, t, ORG, h=640, face=0, mouth="o", brows="raised")
    chip(cv, 420, 540, "أنجو فقط", t, 0.6, c=BLUE_, size=80, w=250, col=WHITE)
    chip(cv, 1500, 540, "أحلم من جديد", t, 1.2, c=GRN, size=70, w=300, col=WHITE)
    big(cv, 960, 220, "لو كنتَ مكانه؟", 110, t)


@scene(DUSK)
def shore_look(cv, t, d):
    water(cv, t, 660)
    cv.poly([(1300, 660), (1500, 590), (1700, 630), (1920, 570), (1920, 660)], fill=(70, 90, 70), w=6)
    cv.poly([(0, 780), (700, 760), (900, FL + 200), (0, H)], fill=(214, 170, 100), w=7)
    amir(cv, 420, t, h=540, face=1, beard_=True, gy=840, arms=((100, 85), (-30, -70)))


@scene(map_bg)
def andalus_map(cv, t, d):
    p = pop(t, 0.6)
    land(cv, [(60, 40), (420, 30), (400, 180), (200, 280), (60, 250)], (90, 190, 110))
    cv.circle(230, 150, 210 * p, fill=None, out=YEL, w=14)
    text(cv, 360, 420, "الأندلس", 90 * p, color=YEL, stroke=10, stroke_color=INK_)
    chip(cv, 600, 620, "المغرب", t, 1.4, w=170)
    for i, x in enumerate((110, 250)):
        soldier(cv, x, t, h=190, face=1, k=i, gy=250)


@scene(DUSK)
def memory(cv, t, d):
    amir(cv, 480, t, h=600, mouth="flat", beard_=True)
    p = pop(t, 0.6)
    cv.circle(1350, 450, 340 * p, fill=(250, 246, 232), w=10)
    if p > 0.8:
        flag(cv, 1180, 660, t, col=WH, s=0.8)
        amir(cv, 1330, t, h=300, col=(240, 220, 160), coat=(120, 50, 140), beard_=True, gy=660)
        amir(cv, 1500, t, h=200, face=-1, gy=660)
        q(cv, 1350, 190, 130, t, 1.4)


@scene(SAND)
def send_badr(cv, t, d):
    amir(cv, 520, t, h=660, who="A", beard_=True, gy=FL + 90, arms=((100, 85), (-10, -10)))
    badr(cv, 1400, t, h=640, gy=FL + 90)
    u = ease((t - 0.6) / 1.2)
    x = 780 + 380 * u
    cv.rrect(x - 90, 560, x + 90, 690, 16, fill=(245, 228, 180), w=8)
    cv.circle(x, 625, 30, fill=RED, w=5)


@scene(SAND)
def badr_ask(cv, t, d):
    badr(cv, 960, t, h=760, who="B", face=-1, brows="worried", gy=FL + 120)
    for i, x in enumerate((380, 1560)):
        q(cv, x, 420, 220, t, 0.5 + 0.5 * i)


@scene(SAND)
def answer(cv, t, d):
    amir(cv, 640, t, h=700, who="A", beard_=True, gy=FL + 110, arms=((100, 85), (0, -10)))
    badr(cv, 1300, t, h=660, mouth="smile", gy=FL + 110)
    chip(cv, 960, 150, "نحيا معًا", t, d * 0.6, c=GRN, col=WHITE, w=250)


@scene(DUSK)
def boat_go(cv, t, d):
    water(cv, t, 660)
    ship(cv, 600 + 1000 * ease(t / d), 780, t, 1.0 - 0.35 * ease(t / d))
    cv.poly([(0, 850), (480, 830), (640, H), (0, H)], fill=(214, 170, 100), w=7)
    amir(cv, 220, t, h=420, beard_=True, gy=920, arms=((100, 85), (-40, -80)))


@scene(DUSK)
def waiting(cv, t, d):
    water(cv, t, 700)
    cv.rect(0, 800, 800, H, fill=(214, 170, 100), w=7)
    amir(cv, 420, t, h=480, beard_=True, sit=True, brows="worried", gy=900)
    for i in range(3):
        u = pop(t, 0.6 + i * 1.2)
        if u > 0.1:
            x = 1000 + 300 * i
            moon_y = 250 + 40 * (i % 2)
            cv.circle(x, moon_y, 70 * u, fill=(240, 244, 255), w=6)
    q(cv, 1300, 520, 180, t, 1.0)


@scene(flat((90, 60, 100), (150, 80, 90), (100, 66, 56), (60, 40, 40)))
def gather(cv, t, d):
    cv.rect(1500, 300, 1800, FL, fill=(140, 96, 60), w=10)
    badr(cv, 1350, t, face=1 if t < d * 0.3 else -1, mouth="o" if int(t * 4) % 2 else "flat")
    for i in range(4):
        u = pop(t, 0.8 + 1.1 * i)
        if u > 0.2:
            amir(cv, 220 + 250 * i, t, h=450 * min(1, u), col=(WH, (90, 130, 200), (190, 80, 60), (120, 160, 90))[i],
                 coat=((90, 70, 120), (60, 100, 90), (130, 90, 50), (80, 80, 140))[i], mouth="smile", k=i)


@scene(PALACE)
def doubt(cv, t, d):
    badr(cv, 1500, t, face=-1, mouth="flat")
    for i in range(3):
        amir(cv, 300 + 300 * i, t, h=500, col=(WH, (90, 130, 200), (190, 80, 60))[i], coat=((90, 70, 120), (60, 100, 90), (130, 90, 50))[i],
             beard_=i != 1, mouth="o" if int(t * 3 + i) % 3 == 0 else "flat", brows="worried", k=i)
    bubble(cv, 620, 220, "من يضمن لنا", t, 0.6, w=300)
    q(cv, 1150, 300, 160, t, 1.4)


@scene(NIGHT)
def sail(cv, t, d):
    day_sky(cv, ground=640, sun=(300, 200))
    water(cv, t, 640)
    u = ease(t / d)
    ship(cv, 1650 - 550 * u, 720, t, 0.25 + 0.65 * u)
    cv.poly([(0, 820), (560, 800), (760, H), (0, H)], fill=(214, 170, 100), w=7)
    amir(cv, 300, t, h=460, beard_=True, mouth="o" if u > 0.5 else "flat", brows="raised", gy=920)


@scene(SAND)
def messenger(cv, t, d):
    water(cv, t, 900)
    amir(cv, 520, t, h=620, beard_=True, mouth="o" if t < d * 0.5 else "smile")
    amir(cv, 1350, t, h=620, face=-1, col=(90, 130, 200), coat=(60, 100, 90), beard_=True, mouth="smile")
    bubble(cv, 1320, 150, "تمّام أبو غالب", t, d * 0.5, w=320)


@scene(rays((255, 200, 40), (240, 110, 50), WHITE))
def joy(cv, t, d):
    hop = 30 * abs(math.sin(t * 5))
    amir(cv, 960, t, h=700, face=0, beard_=True, mouth="grin", gy=FL + 100 - hop, arms=((-130, -100), (310, 280)))
    chip(cv, 380, 260, "تمّ أمرنا", t, d * 0.4, c=(20, 24, 60), col=YEL, w=250)
    chip(cv, 1540, 260, "غلبنا", t, d * 0.65, c=(20, 24, 60), col=YEL, w=190)


@scene(NIGHT)
def landing(cv, t, d):
    day_sky(cv, ground=640, sun=(1650, 180))
    cv.poly([(900, 640), (1300, 480), (1600, 560), (1920, 440), (1920, 640)], fill=(110, 160, 90), w=6)
    water(cv, t, 640)
    ship(cv, 300 + 520 * ease(t / (d * 0.7)), 800, t)
    cv.poly([(1250, 760), (1920, 720), (1920, H), (1100, H)], fill=(214, 170, 100), w=7)
    for i in range(3):
        amir(cv, 1450 + i * 170, t, h=330, face=-1, col=(WH, (190, 80, 60), (90, 130, 200))[i], gy=900, mouth="smile", k=i)
    chip(cv, 960, 150, "المنكّب", t, 1.0, w=200)
    chip(cv, 960, 300, "٧٥٥ م", t, 1.8, w=160)


@scene(SAND)
def first_step(cv, t, d):
    water(cv, t, 930)
    x = 400 + 500 * ease(t / d)
    amir(cv, x, t, h=680, beard_=True, mouth="smile", brows="neutral", gy=FL + 60 - 12 * abs(math.sin(t * 4)))
    for i in range(6):
        cv.ell(x - 150 - 120 * i, FL + 80 + 12 * (i % 2), 32, 13, fill=(150, 100, 60), out=None)
    flag(cv, 1650, FL + 60, t, col=WH)


@scene(SAND)
def join(cv, t, d):
    amir(cv, 960, t, h=600, face=0, beard_=True, mouth="smile", gy=FL + 100)
    cols = ((90, 70, 120), (60, 100, 90), (130, 90, 50), (80, 80, 140), (150, 60, 60), (60, 60, 70))
    for i, x in enumerate((200, 1720, 420, 1500, 630, 1290)):
        u = ease((t - 0.5 * i) / 0.8)
        if u > 0:
            amir(cv, x + (-1 if x < 960 else 1) * 500 * (1 - u), t, h=420, face=1 if x < 960 else -1, coat=cols[i],
                 col=(WH, (240, 200, 90))[i % 2], k=i)


@scene(PALACE)
def offer(cv, t, d):
    soldier(cv, 1600, t, h=540, face=-1, spear=False, brows="neutral", mouth="smile", arms=((100, 85), (190, 190)))
    amir(cv, 360, t, h=600, beard_=True)
    money(cv, 960, 860, int(2 + 8 * ease(t / (d * 0.6))))
    chip(cv, 560, 160, "صلح", t, 0.8, w=150)
    chip(cv, 960, 160, "مال", t, 1.6, w=140)
    chip(cv, 1380, 160, "مصاهرة", t, 2.4, w=200)


@scene(DUSK)
def choice(cv, t, d):
    amir(cv, 960, t, h=620, face=0, beard_=True, brows="worried", gy=FL + 100)
    chip(cv, 380, 420, "أعيش آمنًا", t, 0.5, c=GRN, col=WHITE, w=270)
    chip(cv, 1540, 420, "أقاتل", t, 1.2, c=RED, col=WHITE, w=180)
    q(cv, 960, 220, 200, t, 1.6)


@scene(DUSK)
def armies(cv, t, d):
    u = ease(t / d)
    for i in range(4):
        x = 140 + i * 170 + 150 * u
        amir(cv, x, t, h=380, col=WH, coat=(60, 100, 90), gy=FL + 20 + 60 * (i % 2), k=i)
        soldier(cv, W - x, t, h=380, gy=FL + 20 + 60 * (i % 2), k=i)
    flag(cv, 1800, FL - 40, t, col=(160, 40, 40))
    big(cv, 960, 220, "الميدان", 130, t, d * 0.4)


@scene(NIGHT)
def river_armies(cv, t, d):
    river(cv, t, 560)
    cv.rect(0, 900, W, H, fill=(214, 170, 100), w=7)
    for i in range(6):
        amir(cv, 260 + i * 290, t, h=300, col=WH, coat=(60, 100, 90), face=0, gy=990, k=i)
        soldier(cv, 300 + i * 270, t, h=210, face=0, gy=520, k=i)
    calendar(cv, 960, 250, "مايو", "٧٥٦", pop(t, 0.5) * 0.7)


@scene(DUSK)
def swim_memory(cv, t, d):
    water(cv, t, 760)
    amir(cv, 500, t, h=600, beard_=True, brows="angry", gy=780)
    p = pop(t, 0.5)
    cv.circle(1350, 420, 320 * p, fill=(40, 90, 160), w=10)
    if p > 0.8:
        swimmer(cv, 1380, 450, t, WH, s=1.1)


@scene(flat((130, 190, 240), (230, 220, 200), (180, 140, 90), (120, 90, 60)))
def turban_(cv, t, d):
    u = ease((t - d * 0.35) / 1.2)
    y = 700 - 380 * u
    cv.line([(960, FL + 60), (960, y - 60)], w=20, c=(110, 80, 50))
    cv.poly([(940, y - 60), (960, y - 130), (980, y - 60)], fill=(200, 205, 215), w=4)
    pts = [(960, y - 50)] + [(960 + 60 * i, y - 40 + 26 * math.sin(t * 5 + i)) for i in range(1, 6)]
    pts += [(960 + 60 * i, y + 70 + 26 * math.sin(t * 5 + i)) for i in range(5, 0, -1)] + [(960, y + 60)]
    cv.poly(pts, fill=WH, w=7)
    amir(cv, 800, t, h=520, coat=(60, 100, 90), mouth="smile", arms=((100, 85), (10, -20)))
    for i in range(3):
        amir(cv, 180 + 200 * i if i < 2 else 1680, t, h=420, coat=(90, 70, 120), face=1 if i < 2 else -1, mouth="o", k=i)


@scene(night)
def whisper(cv, t, d):
    for i, x in enumerate((420, 720, 1250, 1550)):
        amir(cv, x, t, h=480, coat=(60, 100, 90), face=1 if i % 2 == 0 else -1, brows="worried", mouth="o" if int(t * 3 + i) % 2 else "flat", k=i)
    bubble(cv, 570, 240, "سيفرّ ويتركنا", t, 0.6, w=320)
    bubble(cv, 1400, 260, "فرسه سريع", t, d * 0.5, w=280)


@scene(SAND)
def mule(cv, t, d):
    x = 760 + 200 * ease(t / d)
    mule_(cv, x, FL + 80, t)
    amir(cv, x - 10, t, h=420, beard_=True, sit=True, gy=FL - 100)
    for i in range(3):
        amir(cv, 1450 + 170 * i, t, h=340, coat=(60, 100, 90), face=-1, mouth="o", brows="raised", k=i)
    chip(cv, 420, 220, "ترك فرسه", t, 0.8, w=240)


@scene(DUSK)
def mule_speech(cv, t, d):
    mule_(cv, 760, FL + 100, t)
    amir(cv, 750, t, h=600, who="A", beard_=True, sit=True, gy=FL - 60, arms=((100, 85), (-30, -60)))
    for i in range(3):
        amir(cv, 1400 + 200 * i, t, h=380, coat=(60, 100, 90), face=-1, mouth="smile", k=i)
    chip(cv, 1500, 220, "أنا باقٍ", t, d * 0.55, c=RED, col=WHITE, w=220)


@scene(rays((255, 210, 60), (230, 100, 40), WHITE))
def victory(cv, t, d):
    for i, x in enumerate((230, 520, 1400, 1690)):
        hop = 50 * abs(math.sin(t * 5 + i))
        amir(cv, x, t, h=400, coat=(60, 100, 90), face=0, mouth="grin", gy=FL + 60 - hop, arms=((-130, -100), (310, 280)), k=i)
    amir(cv, 960, t, h=620, face=0, beard_=True, mouth="smile", gy=FL + 100)
    big(cv, 960, 160, "النصر", 140, t, d * 0.4, color=WHITE)


@scene(arches)
def mercy(cv, t, d):
    amir(cv, 500, t, h=640, beard_=True, mouth="flat", arms=((100, 85), (0, 10)))
    soldier(cv, 830, t, h=480, face=-1, spear=False, mouth="flat", arms=((100, 85), (100, 85)))
    for i, (h_, x) in enumerate(((440, 1280), (380, 1500), (280, 1680))):
        fem(cv, x, t, ((150, 60, 90), (60, 100, 150), (190, 120, 60))[i], (60, 40, 40), h=h_, face=-1, mouth="smile", k=i)
    chip(cv, 1400, 230, "أنتم آمنون", t, d * 0.4, c=GRN, col=WHITE, w=270)


@scene(PALACE)
def throne(cv, t, d):
    cv.glow(960, 500, 600, (255, 220, 120), 120)
    throne_(cv, 960, FL + 60)
    amir(cv, 960, t, h=560, face=0, beard_=True, sit=True, mouth="smile", gy=FL + 30)
    for i, x in enumerate((360, 1560)):
        flag(cv, x - 60, FL + 60, t, col=WH, s=1.3, k=i)
    chip(cv, 960, 130, "أمير الأندلس", t, 0.8, w=290)


@scene(DUSK)
def revolts(cv, t, d):
    amir(cv, 960, t, h=480, face=0, beard_=True, brows="angry")
    for i, x in enumerate((180, 420, 1500, 1740)):
        v = 60 * ease(t / d) * (1 if x < 960 else -1)
        soldier(cv, x + v, t, h=440, face=1 if x < 960 else -1, k=i)
    for i, (x, y, s) in enumerate(((620, 250, "ثورات"), (1300, 250, "مؤامرات"), (960, 150, "جيوش"))):
        chip(cv, x, y, s, t, 0.5 + i, c=RED, col=WHITE, w=200)


@scene(night)
def night_guard(cv, t, d):
    tent(cv, 1300, FL + 40, 1.6, (150, 90, 80))
    cv.glow(1300, 760, 260, (255, 180, 80), 130)
    amir(cv, 560, t, h=580, beard_=True, brows="worried", arms=((100, 85), (10, -30)), look=(math.sin(t), 0))
    for dx in (0, 1):
        cv.circle(120 + 40 * dx, 620, 12, fill=YEL, out=None)


@scene(arches)
def mosque(cv, t, d):
    for i in range(int(12 * ease(t / (d * 0.8)))):
        cv.rect(1250 + (i % 4) * 120, FL + 30 - (i // 4) * 70, 1360 + (i % 4) * 120, FL + 94 - (i // 4) * 70, fill=(214, 160, 100), w=6)
    amir(cv, 420, t, h=600, beard_=True, arms=((100, 85), (0, -20)), mouth="smile")
    amir(cv, 1120, t, h=420, face=1, coat=(130, 90, 50), col=(240, 200, 90), arms=((100, 85), (20, 40)))
    chip(cv, 960, 130, "جامع قرطبة", t, 1.0, w=270)


@scene(PALACE)
def mansur(cv, t, d):
    throne_(cv, 560, FL + 60)
    amir(cv, 560, t, h=540, col=SOL, coat=SOL, beard_=True, sit=True, mouth="o" if int(t * 4) % 2 else "flat", gy=FL + 30)
    for i in range(3):
        amir(cv, 1200 + 230 * i, t, h=440, face=-1, col=(WH, (90, 130, 200), (190, 80, 60))[i], coat=((90, 70, 120), (60, 100, 90), (130, 90, 50))[i],
             beard_=True, mouth="smile" if t > d * 0.5 else "flat", k=i)
    bubble(cv, 700, 170, "من صقر قريش", t, 0.5, w=300)


@scene(night)
def lonely(cv, t, d):
    cv.rect(1160, 220, 1700, 700, fill=(90, 120, 200), w=14)
    cv.line([(1430, 220), (1430, 700)], w=12, c=INK_)
    palm(cv, 1300, 700, 0.6, t)
    amir(cv, 640, t, h=640, beard_=True, mouth="sad", brows="worried", look=(1, 0), gy=FL + 90)
    big(cv, 640, 170, "الغربة", 140, t, d * 0.4, color=WHITE)


@scene(DUSK)
def palm_(cv, t, d):
    cv.glow(1250, 450, 520, (255, 200, 120), 110)
    palm(cv, 1250, FL + 50, 1.5, t)
    amir(cv, 500 + 240 * ease(t / d), t, h=580, col=WH, beard_=True, mouth="flat", gy=FL + 60)
    chip(cv, 400, 180, "الرصافة", t, 0.8, w=190)


@scene(DUSK)
def palm_poem(cv, t, d):
    cv.circle(1500, 640, 210, fill=(255, 190, 90), out=None)
    cv.rect(0, FL, W, H, fill=(70, 44, 50), w=6)
    palm(cv, 1300, FL + 60, 1.5, t)
    amir(cv, 520, t, h=680, who="A", beard_=True, gy=FL + 90, arms=((100, 85), (-20, -50)))


@scene(DUSK)
def sunset(cv, t, d):
    y = 560 + 260 * ease(t / d)
    cv.circle(960, y, 200, fill=(255, 170, 70), out=None)
    cv.rect(0, 800, W, H, fill=(54, 34, 46), w=6)
    palm(cv, 1450, 830, 1.2, t)
    amir(cv, 520, t, h=480, beard_=True, coat=(50, 50, 70), col=(190, 190, 200), mouth="flat", gy=850)
    chip(cv, 960, 170, "٧٨٨ م", t, d * 0.55, w=170)


@scene(arches)
def legacy(cv, t, d):
    cv.glow(960, 500, 700, (255, 230, 150), 110)
    big(cv, 960, 160, "قرابة ٣ قرون", 130, t, 0.8)
    for i, x in enumerate((420, 760, 1160, 1500)):
        u = pop(t, 0.6 + 0.8 * i)
        if u > 0.2:
            amir(cv, x, t, h=(420, 450, 470, 500)[i] * min(1, u), face=0, beard_=i > 0, col=(WH, (240, 200, 90))[i % 2],
                 coat=(AC, (90, 70, 120), (130, 60, 60), (60, 80, 140))[i], mouth="smile", k=i)


@scene(rays((30, 190, 230), (40, 90, 200), WHITE))
def subscribe(cv, t, d):
    amir(cv, 1540, t, h=640, face=-1, mouth=say("N", t), arms=((100, 85), (-150 + 14 * math.sin(t * 5), -110)))
    s = 1 + 0.05 * math.sin(t * 7)
    cv.rrect(560 - 300 * s, 430 - 90 * s, 560 + 300 * s, 430 + 90 * s, 50, fill=(225, 30, 40), w=10)
    text(cv, 560, 430, "اشترك", 100 * s, color=WHITE)
    bell(cv, 1040, 430, s=1.3)
    click = (t % 1.4) < 0.15
    cursor_hand(cv, 640 + (0 if click else 14), 540 + (0 if click else 16), s=1.1)
    cv.rrect(230, 700, 1100, 820, 40, fill=YEL, w=7)
    text(cv, 665, 760, "أيّ لحظةٍ أثّرت فيك؟", 60, color=INK_)


# مفتاحان اسمهما يطابق دالة رسم مساعدة
SC["turban"] = SC.pop("turban_")
SC["palm"] = SC.pop("palm_")


if __name__ == "__main__":
    missing = {x[3] for x in M.S} - set(SC)
    assert not missing, missing
    run(SC, M.S, DIR, hook_scene=("soldiers_call", 1.0, 6.0))
