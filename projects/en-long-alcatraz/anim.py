"""Animated scenes of the long video "Escape from Alcatraz" (horizontal 1920x1080, frame by frame).
Each scene = a static background drawn once + actors drawn on every frame at time t.
python3 anim.py N DUR OUT [--fade-in] [--fade-out] | still N T OUT | hook   (see ../en-long-common/anim_core.py)"""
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
import make_script as M  # noqa: E402

wide.setup(os.path.join(DIR, "images"))

FL = 880
UNI = (120, 140, 170)  # prison shirt
MORRIS = dict(glasses=False, scarf=False, coat=UNI)
JOHN = dict(glasses=False, scarf=False, coat=(110, 132, 160), mustache=True)
CLAR = dict(glasses=False, scarf=False, coat=(130, 150, 176))
WEST = dict(glasses=True, scarf=False, coat=(116, 136, 164))
GUARD = dict(glasses=False, scarf=False, coat=(52, 58, 74))
WALL0, WALL1 = (150, 150, 146), (190, 188, 180)
NIGHT_TINT = (0, 6, 30, 120)


# ---------- props ----------
def guard(cv, x, gy, h=600, face=0, **kw):
    kw.setdefault("mouth", "flat")
    o, head, r = character(cv, x, gy, h=h, face=face, **dict(GUARD, **kw))
    cap(cv, head, r, face=face, color=(36, 40, 56))
    return o, head, r


def bars(cv, x0, y0, x1, y1, n=8, c=(70, 74, 84)):
    for k in range(n + 1):
        x = x0 + k * (x1 - x0) / n
        cv.rect(x - 9, y0, x + 9, y1, fill=c, w=3)
    cv.rect(x0 - 10, y0, x1 + 10, y0 + 22, fill=c, w=3)
    cv.rect(x0 - 10, (y0 + y1) / 2 - 10, x1 + 10, (y0 + y1) / 2 + 10, fill=c, w=3)


def bunk(cv, x0, x1, y):
    cv.rect(x0, y, x1, y + 34, fill=(200, 196, 186), w=5)
    cv.rect(x0, y - 18, x1, y, fill=(110, 120, 140), w=4)
    cv.line([(x0 + 10, y + 34), (x0 + 10, FL)], w=8, c=(80, 80, 86))
    cv.line([(x1 - 10, y + 34), (x1 - 10, FL)], w=8, c=(80, 80, 86))


def vent(cv, x, y, s=1.0, hole=False, fake=False):
    if hole:
        cv.rrect(x - 70 * s, y - 50 * s, x + 70 * s, y + 50 * s, 14 * s, fill=(14, 14, 16), w=4 * s)
        return
    c = (170, 166, 156) if not fake else (176, 170, 158)
    cv.rect(x - 60 * s, y - 40 * s, x + 60 * s, y + 40 * s, fill=c, w=5 * s)
    for k in range(5):
        yy = y - 28 * s + k * 14 * s
        cv.line([(x - 50 * s, yy), (x + 50 * s, yy)], w=4 * s, c=(90, 90, 96))


def note(cv, x, y, s=1.0, c=(255, 255, 255), a=255, double=False):
    col = tuple(c[:3]) + (int(a),)
    cv.ell(x, y, 22 * s, 16 * s, fill=col, out=None)
    cv.line([(x + 18 * s, y), (x + 18 * s, y - 80 * s)], w=6 * s, c=col)
    if double:
        cv.ell(x + 60 * s, y - 10 * s, 22 * s, 16 * s, fill=col, out=None)
        cv.line([(x + 78 * s, y - 10 * s), (x + 78 * s, y - 90 * s)], w=6 * s, c=col)
        cv.line([(x + 18 * s, y - 80 * s), (x + 78 * s, y - 90 * s)], w=10 * s, c=col)
    else:
        cv.line([(x + 18 * s, y - 80 * s), (x + 44 * s, y - 50 * s)], w=6 * s, c=col)


def dummy_head(cv, x, y, s=1.0, ang=0.0):
    cv.ell(x, y, 62 * s, 54 * s, fill=(226, 196, 166), w=4 * s)
    a = math.radians(ang)
    cv.chord([x - 64 * s, y - 60 * s, x + 64 * s, y + 20 * s], 180 + ang, 360 + ang, fill=(80, 56, 36), w=4 * s)
    for sx in (-1, 1):
        ex, ey = x + sx * 20 * s * math.cos(a), y + 6 * s + sx * 20 * s * math.sin(a)
        cv.line([(ex - 9 * s, ey), (ex + 9 * s, ey)], w=4 * s)


def raincoat(cv, x, y, s=1.0, ang=0, c=(70, 90, 70)):
    a = math.radians(ang)
    pts = [(-60, -70), (60, -70), (80, 70), (-80, 70)]
    cv.poly([(x + (px * math.cos(a) - py * math.sin(a)) * s, y + (px * math.sin(a) + py * math.cos(a)) * s) for px, py in pts],
            fill=c, w=4 * s)


def raft(cv, x, y, s=1.0, inflate=1.0, c=(58, 80, 60)):
    h = 40 + 50 * inflate
    cv.rrect(x - 330 * s, y - h * s, x + 330 * s, y + h * s * 0.6, h * s * 0.8, fill=c, w=6 * s)
    for k in range(-2, 3):
        cv.line([(x + k * 120 * s, y - h * s + 8), (x + k * 120 * s, y + h * s * 0.6 - 8)], w=3 * s, c=(40, 56, 42))


def paddle(cv, x0, y0, x1, y1, s=1.0):
    cv.line([(x0, y0), (x1, y1)], w=10 * s, c=(140, 100, 60))
    cv.ell(x1, y1, 22 * s, 40 * s, fill=(160, 120, 70), w=4 * s)


def accordion(cv, x, y, s=1.0, squeeze=0.0):
    w = (140 - 60 * squeeze) * s
    cv.rect(x - w / 2 - 40 * s, y - 70 * s, x - w / 2, y + 70 * s, fill=(160, 30, 40), w=4 * s)
    cv.rect(x + w / 2, y - 70 * s, x + w / 2 + 40 * s, y + 70 * s, fill=(160, 30, 40), w=4 * s)
    for k in range(7):
        xx = x - w / 2 + k * w / 6
        cv.line([(xx, y - 64 * s), (xx + w / 12, y + 64 * s)], w=3 * s, c=(240, 230, 220))
    cv.rect(x - w / 2, y - 64 * s, x + w / 2, y + 64 * s, fill=None, w=4 * s)


def spoon(cv, x, y, s=1.0, ang=-40):
    a = math.radians(ang)
    ex, ey = x + 110 * s * math.cos(a), y + 110 * s * math.sin(a)
    cv.line([(x, y), (ex, ey)], w=8 * s, c=(200, 204, 212))
    cv.ell(ex + 18 * s * math.cos(a), ey + 18 * s * math.sin(a), 22 * s, 16 * s, fill=(210, 214, 222), w=3 * s)


def island(cv, x, y, s=1.0, night=False):
    rock = (120, 104, 90) if not night else (50, 46, 50)
    cv.poly([(x - 520 * s, y), (x - 420 * s, y - 120 * s), (x - 200 * s, y - 170 * s), (x + 160 * s, y - 180 * s),
             (x + 420 * s, y - 110 * s), (x + 540 * s, y)], fill=rock, w=5 * s)
    wall = (226, 220, 206) if not night else (100, 100, 110)
    cv.rect(x - 260 * s, y - 330 * s, x + 260 * s, y - 170 * s, fill=wall, w=5 * s)
    for k in range(12):
        cv.rect(x - 235 * s + k * 40 * s, y - 300 * s, x - 215 * s + k * 40 * s, y - 220 * s,
                fill=(70, 80, 100) if not night else (240, 210, 120), w=2 * s)
    cv.rect(x + 300 * s, y - 330 * s, x + 330 * s, y - 180 * s, fill=wall, w=4 * s)  # lighthouse
    cv.poly([(x + 290 * s, y - 330 * s), (x + 340 * s, y - 330 * s), (x + 315 * s, y - 370 * s)], fill=(60, 60, 66), w=3 * s)
    cv.rect(x - 400 * s, y - 280 * s, x - 330 * s, y - 220 * s, fill=(200, 196, 186) if not night else (90, 90, 96), w=4 * s)
    cv.line([(x - 390 * s, y - 220 * s), (x - 390 * s, y - 150 * s)], w=5 * s)
    cv.line([(x - 340 * s, y - 220 * s), (x - 340 * s, y - 150 * s)], w=5 * s)


def skyline(cv, y, night=False, x0=0, x1=700):
    rnd = random.Random(3)
    c = (150, 160, 180) if not night else (30, 34, 56)
    x = x0
    while x < x1:
        w, h = rnd.uniform(40, 90), rnd.uniform(60, 220)
        cv.rect(x, y - h, x + w, y, fill=c, out=None)
        if night:
            for k in range(int(h // 30)):
                if rnd.random() < 0.6:
                    cv.rect(x + 10, y - h + 12 + k * 30, x + 18, y - h + 20 + k * 30, fill=(255, 220, 140), out=None)
        x += w + 4


# ---------- backgrounds ----------
def cell_bg(cv, dark=False, vent_state="vent"):
    cv.vgrad((0, 0, W, FL), WALL0, WALL1)
    for y in range(80, FL, 90):
        cv.line([(0, y), (W, y)], w=2, c=(130, 128, 124))
    cv.vgrad((0, FL, W, H), (110, 106, 100), (70, 66, 62))
    cv.line([(0, FL), (W, FL)], w=6)
    bunk(cv, 160, 900, 650)
    cv.rrect(1400, 600, 1520, 700, 20, fill=(236, 236, 236), w=5)  # sink
    cv.rect(1440, 700, 1480, FL, fill=(220, 220, 220), w=4)
    if vent_state:
        vent(cv, 1180, 760, s=1.2, hole=vent_state == "hole")
    if dark:
        cv.rect(0, 0, W, H, fill=NIGHT_TINT, out=None)


def block_bg(cv, night=False):
    """Three cells seen from the walkway; bars are drawn by the scene."""
    cv.vgrad((0, 0, W, H), (120, 120, 118), (90, 88, 86))
    for k in range(3):
        x0 = 120 + k * 580
        cv.vgrad((x0, 160, x0 + 520, 880), WALL0, WALL1)
        bunk(cv, x0 + 30, x0 + 330, 660)
        vent(cv, x0 + 430, 790, s=0.7)
    cv.vgrad((0, 880, W, H), (130, 126, 120), (90, 86, 80))
    cv.line([(0, 880), (W, 880)], w=6)
    if night:
        cv.rect(0, 0, W, H, fill=NIGHT_TINT, out=None)


def block_bars(cv):
    for k in range(3):
        x0 = 120 + k * 580
        bars(cv, x0, 160, x0 + 520, 880, n=7)


def corridor_bg(cv):
    cv.vgrad((0, 0, W, H), (40, 40, 44), (20, 20, 24))
    for x in (300, 520, 1380, 1600):
        cv.rect(x - 18, 0, x + 18, H, fill=(90, 80, 70), w=4)
    for y in (220, 520, 820):
        cv.rect(0, y - 14, W, y + 14, fill=(100, 90, 80), w=4)
    for k in range(5):
        vent(cv, 900 + (k - 2) * 260, 980, s=0.5, hole=k == 2)


def bay_bg(cv, night=False):
    if night:
        night_sky(cv, ground=640, moon=(1650, 150), seed=6)
    else:
        day_sky(cv, ground=640, sun=(1650, 160))
    skyline(cv, 640, night, 0, 640)
    cv.vgrad((0, 640, W, H), (60, 110, 150) if not night else (14, 26, 46), (30, 70, 110) if not night else (6, 12, 26))


def roof_bg(cv):
    night_sky(cv, ground=700, moon=(1650, 150), seed=8)
    skyline(cv, 700, True, 1100, W)
    cv.vgrad((0, 700, W, H), (70, 70, 80), (40, 40, 48))
    cv.line([(0, 700), (W, 700)], w=6)


def shore_bg(cv):
    night_sky(cv, ground=520, moon=(300, 140), seed=9)
    skyline(cv, 520, True, 1200, W)
    cv.vgrad((0, 520, W, H), (14, 26, 46), (6, 12, 26))
    rnd = random.Random(4)
    for _ in range(16):
        x, y, r = rnd.uniform(0, 900), rnd.uniform(860, 1080), rnd.uniform(60, 140)
        cv.circle(x, y, r, fill=(50, 46, 50), w=4)


def office_bg(cv, seed=5, wall0=(110, 104, 92), wall1=(160, 150, 130)):
    room(cv, floor_y=820, seed=seed, wall0=wall0, wall1=wall1)


# ---------- scenes ----------
def count_guard_bg(cv):
    block_bg(cv)
    for k in range(3):
        x0 = 120 + k * 580
        cv.ell(x0 + 110, 600, 56, 48, fill=(226, 196, 166), w=4)
        cv.chord([x0 + 50, 548, x0 + 170, 620], 180, 360, fill=(80, 56, 36), w=4)
        cv.rrect(x0 + 160, 610, x0 + 330, 670, 20, fill=(150, 160, 180), w=4)
    block_bars(cv)


def count_guard_act(cv, t, d):
    u = ease(t / (0.55 * d))
    legs, arms, bob = walk(t, rate=1.2)
    moving = u < 1
    o, head, r = guard(cv, lerp(-100, 1260, u), 1020 + (bob if moving else 0), h=640, face=1 if moving else -1,
                       legs=legs if moving else None, arms=arms if moving else ((100, 95), (80, 85)),
                       brows="neutral" if moving else "raised", look=(0, 0) if moving else (-1, 0), wink=blink(t))
    if not moving:
        s = pop(t, 0.7 * d)
        if s:
            qmark(cv, 1150, 360, 170 * s)


def head_falls_bg(cv):
    cell_bg(cv, vent_state="vent")


def head_falls_act(cv, t, d):
    t0 = 0.3 * d
    if t < t0:
        dummy_head(cv, 280, 600)
        ang, hx, hy = 0, 280, 600
    else:
        u = (t - t0) / (0.4 * d)
        uu = min(1, u)
        hx = 280 + 700 * uu
        hy = 600 + (FL - 60 - 600) * min(1, uu * 2) - (120 * math.sin(math.pi * min(1, uu * 2)) if uu < 0.5 else 0)
        hy -= 40 * abs(math.sin(uu * 3 * math.pi)) * (1 - uu)
        ang = 720 * uu
        dummy_head(cv, hx, hy, ang=ang)
    cv.rrect(320, 610, 900, 680, 24, fill=(150, 160, 180), w=4)
    reach = ease((t - 0.1 * d) / (0.2 * d))
    o, head, r = guard(cv, 1500, 1000, h=680, face=-1, arms=((180 - 10 * reach, 180 - 10 * reach), (85, 85)),
                       mouth="o" if t > t0 else "flat", brows="worried" if t > t0 else "raised", wink=blink(t),
                       sweat=t > t0 + 1)
    bars(cv, 1080, 120, 1920, FL, n=8)
    if t > 0.75 * d:
        s = pop(t, 0.75 * d)
        text(cv, 620, 300, "FAKE!", 120 * s, color=(230, 50, 50), stroke=8)


def title_island_bg(cv):
    bay_bg(cv, night=True)


def title_island_act(cv, t, d):
    island(cv, 1060, 760 + 4 * math.sin(t), s=1.0, night=True)
    a = t * 1.2
    cv.poly([(1375, 395), (1375 + 900 * math.cos(a), 395 + 300 * math.sin(a) - 60),
             (1375 + 900 * math.cos(a + 0.15), 395 + 300 * math.sin(a + 0.15) - 60)], fill=(255, 250, 200, 50), out=None)
    cv.glow(1375, 395, 60, (255, 250, 200), 180)
    waves(cv, t, 760, 1060, c=(200, 220, 255, 50))
    for k in range(3):
        s = pop(t, 0.6 * d + k * 0.3)
        if s:
            character(cv, 300 + k * 160, 1040, h=300 * s, face=0, arms=((100, 95), (80, 85)), mouth="flat", wink=blink(t, 2, k),
                      **[MORRIS, JOHN, CLAR][k])
            qmark(cv, 300 + k * 160, 640, 90 * s)


def island_bg(cv):
    bay_bg(cv)


def island_act(cv, t, d):
    island(cv, 1100, 780, s=1.1)
    waves(cv, t, 800, 1060)
    bx = (300 + 90 * t) % (W + 400) - 200
    cv.poly([(bx - 90, 900), (bx + 90, 900), (bx + 60, 930), (bx - 60, 930)], fill=(230, 230, 230), w=4)
    cv.rect(bx - 30, 860, bx + 20, 900, fill=(220, 220, 220), w=3)
    for k in range(3):
        gx = (k * 700 + 40 * t) % (W + 200) - 100
        cv.arc(gx, 200 + 40 * k, 26, 200, 340, w=5)
        cv.arc(gx + 50, 200 + 40 * k, 26, 200, 340, w=5)
    s = pop(t, 0.4 * d)
    if s:
        text(cv, 300, 520, "SAN FRANCISCO", 46 * s, color=(255, 255, 255), stroke=5)


def famous_bg(cv):
    cv.vgrad((0, 0, W, H), (40, 40, 44), (18, 18, 22))
    for x in (480, 1440):
        cv.rect(x - 300, 160, x + 300, 860, fill=(236, 230, 214), w=6)


def famous_act(cv, t, d):
    for k, (x, name) in enumerate(((480, "AL CAPONE"), (1440, "MACHINE GUN KELLY"))):
        s = pop(t, 0.3 + k * 1.2, 0.3)
        if not s:
            continue
        o, head, r = character(cv, x, 760, h=520 * s, face=0, arms=((100, 95), (80, 85)), mouth="flat",
                               brows="angry", wink=blink(t, 2.4, k), glasses=False, scarf=False,
                               coat=[(70, 60, 60), (60, 66, 80)][k], mustache=k == 1)
        if k == 0:
            fedora(cv, head, r, color=(60, 50, 50))
        cv.rect(x - 200, 770, x + 200, 840, fill=(20, 20, 24), w=4)
        text(cv, x, 806, name, 40 * min(1, s), color=(255, 255, 255))
        for j in range(5):
            cv.line([(x - 300, 260 + j * 120), (x - 270, 260 + j * 120)], w=4, c=(120, 120, 120))
    s = pop(t, 0.6 * d)
    if s:
        cv.rrect(960 - 470 * s, 600 - 56 * s, 960 + 470 * s, 600 + 56 * s, 18, fill=GOLD, w=5)
        text(cv, 960, 603, "NOBODY ESCAPES", 64 * s, color=OUT)


def cell_life_bg(cv):
    cell_bg(cv)


def cell_life_act(cv, t, d):
    character(cv, 560, FL, h=520, face=1, sit=True, arms=((40, -30), (60, -20)), mouth="flat", brows="worried",
              wink=blink(t), look=(1, -1), **MORRIS)
    for k in range(4):
        v = (t * 0.4 + k / 4) % 1
        x = 1300 + 200 * v + 30 * math.sin(v * 9)
        y = 300 - 160 * v
        note(cv, x, y, s=0.8, a=255 * (1 - v), double=k % 2 == 1)
    s = pop(t, 0.3, 0.3)
    if s:
        cv.line([(160, 900), (1520, 900)], w=6, c=GOLD)
        cv.rrect(840 - 130 * s, 900 - 36 * s, 840 + 130 * s, 900 + 36 * s, 12, fill=GOLD, w=4)
        text(cv, 840, 902, "9 FEET", 40 * s, color=OUT)
    bars(cv, 0, 0, W, H, n=10, c=(70, 74, 84, 200))


def defenses_bg(cv):
    bay_bg(cv)
    island(cv, 1000, 780, s=1.15)


def defenses_act(cv, t, d):
    labels = [("WALLS", (700, 380)), ("FENCES", (1300, 590)), ("GUARD TOWERS", (560, 600)), ("COLD WATER", (1300, 940))]
    for k, (lab, (x, y)) in enumerate(labels):
        s = pop(t, 0.4 + 0.9 * k)
        if s:
            cv.rrect(x - 190 * s, y - 40 * s, x + 190 * s, y + 40 * s, 14, fill=GOLD, w=4)
            text(cv, x, y + 2, lab, 38 * s, color=OUT)
    waves(cv, t, 800, 1060, sp=120)
    for k in range(5):
        v = (t * 0.5 + k / 5) % 1
        x = 300 + 1400 * v
        cv.arrow(x, 990 + 20 * k % 60, x + 90, 990 + 20 * k % 60, c=(200, 230, 255, 160), w=6, head=18)


def tries_bg(cv):
    cv.vgrad((0, 0, W, H), (30, 40, 60), (12, 16, 26))


def tries_act(cv, t, d):
    n = min(36, int(36 * ease(t / (0.7 * d))))
    for k in range(n):
        x, y = 260 + (k % 12) * 120, 250 + (k // 12) * 190
        col = [(200, 60, 60), (230, 180, 60), (90, 130, 200)][k % 3]
        mini_person(cv, x, y + 90, s=1.3, color=col)
        if k % 3 == 0:
            cv.line([(x - 30, y - 10), (x + 30, y + 80)], w=6, c=(240, 60, 60))
    text(cv, 960, 860, f"{n} TRIED · 0 CONFIRMED", 64, color=GOLD, stroke=6)


def morris_bg(cv):
    cv.vgrad((0, 0, W, H), (70, 74, 90), (30, 32, 44))
    for k in range(9):
        cv.line([(1100, 180 + k * 80), (1800, 180 + k * 80)], w=3, c=(110, 114, 130))
        text(cv, 1080, 180 + k * 80, f"{7 - k // 2}'", 26, color=(170, 170, 180), anchor="rm")


def morris_act(cv, t, d):
    turn = 1 if (t % 4) < 2 else 0
    o, head, r = character(cv, 1450, 1060 + breathe(t), h=800, face=turn, arms=((100, 95), (80, 85)),
                           mouth="smile" if t > 2 else "flat", brows="raised", wink=blink(t), **MORRIS)
    cv.rect(1300, 820, 1600, 900, fill=(20, 20, 24), w=4)
    text(cv, 1450, 860, "FRANK MORRIS", 36, color=(255, 255, 255))
    s = pop(t, 0.5 * d)
    if s:
        cv.circle(520, 460, 210 * s, fill=(250, 248, 240), w=6)
        text(cv, 520, 420, "IQ", 60 * s, color=OUT)
        text(cv, 520, 510, "133", 120 * s, color=(40, 140, 60))
        for k in range(6):
            a = t * 2 + k
            sparkle(cv, 520 + 260 * math.cos(a), 460 + 260 * math.sin(a), 0.6 * twinkle(t, k))


def anglins_bg(cv):
    cv.vgrad((0, 0, W, H), (70, 74, 90), (30, 32, 44))
    cv.glow(960, 500, 600, (255, 220, 150), 50)


def anglins_act(cv, t, d):
    for k, (x, kw, name) in enumerate(((620, JOHN, "JOHN"), (1300, CLAR, "CLARENCE"))):
        we = 0.35 * d
        u = clamp(t / we)
        legs, arms, bob = walk(t + k * 0.3)
        moving = u < 1
        xx = lerp(-200 if k == 0 else W + 200, x, ease(u))
        o, head, r = character(cv, xx, 1000 + (bob if moving else breathe(t, k)), h=720, face=(1 if k == 0 else -1) if moving else 0,
                               legs=legs if moving else None, arms=arms if moving else (wave_arm(t - we) if k == 0 else (80, 85), (80, 85)),
                               mouth=talk(t, not moving and t < 0.8 * d) if k == 0 else "grin", wink=blink(t, 2.2, k), **kw)
        if not moving:
            s = pop(t, we + 0.2 + 0.3 * k)
            cv.rrect(x - 140 * s, 160 - 40 * s, x + 140 * s, 160 + 40 * s, 14, fill=GOLD, w=4)
            text(cv, x, 162, name, 40 * s, color=OUT)
    s = pop(t, 0.6 * d)
    if s:
        cv.rrect(960 - 260 * s, 300 - 40 * s, 960 + 260 * s, 300 + 40 * s, 14, fill=(250, 248, 240), w=4)
        text(cv, 960, 302, "BANK ROBBERS", 40 * s, color=(170, 30, 30))


def plan_bg(cv):
    block_bg(cv, night=True)


def plan_act(cv, t, d):
    who = [(260, MORRIS), (840, JOHN), (1420, CLAR)]
    for k, (x, kw) in enumerate(who):
        lean = 30 * ease(t / 1.0)
        character(cv, x + 260 + lean * (1 if k < 2 else -1) * 0, 870, h=520, face=1 if k < 2 else -1, sit=True,
                  arms=((20, -40 + 20 * math.sin(t * 3 + k)), (60, 20)), mouth=talk(t + k, (int(t / 1.5) % 3) == k),
                  wink=blink(t, 2.5, k), **kw)
    block_bars(cv)
    for k in range(3):
        v = (t * 0.6 + k / 3) % 1
        bubble(cv, 600 + k * 580 + 40 * math.sin(v * 6), 200 - 60 * v, 120, 70, "...", size=40)
    s = pop(t, 0.55 * d)
    if s:
        text(cv, 960, 100, "LATE 1961", 70 * s, color=GOLD, stroke=6)


def vent_bg(cv):
    cv.vgrad((0, 0, W, H), WALL0, WALL1)
    for y in range(80, H, 90):
        cv.line([(0, y), (W, y)], w=2, c=(130, 128, 124))


def vent_act(cv, t, d):
    vent(cv, 960, 560, s=3.0)
    for k in range(10):  # crumbling concrete
        rnd = random.Random(k)
        x, sp = 960 + rnd.uniform(-200, 200), rnd.uniform(0.6, 1.2)
        v = (t * sp * 0.5 + rnd.random()) % 1
        cv.circle(x, 700 + 300 * v * v, 6 + rnd.uniform(0, 8), fill=(160, 156, 146, int(255 * (1 - v))), out=None)
    for k in range(6):
        a = math.radians(30 + 60 * k)
        cv.line([(960 + 190 * math.cos(a), 560 + 130 * math.sin(a)), (960 + 260 * math.cos(a + 0.2), 560 + 170 * math.sin(a + 0.2))],
                w=4, c=(110, 106, 100))
    s = pop(t, 0.5 * d)
    if s:
        cv.rrect(1300, 860 - 40 * s, 1300 + 460 * s, 860 + 40 * s, 14, fill=GOLD, w=4)
        text(cv, 1300 + 230 * s, 862, "6 x 10 INCHES", 38 * s, color=OUT)
        cv.rrect(160, 160 - 40 * s, 160 + 460 * s, 160 + 40 * s, 14, fill=(250, 248, 240), w=4)
        text(cv, 160 + 230 * s, 162, "SALTY SEA AIR", 38 * s, color=OUT)


def digging_bg(cv):
    cell_bg(cv, dark=True, vent_state=None)


def digging_act(cv, t, d):
    vent(cv, 1180, 760, s=1.2, hole=t > 0.6 * d)
    if t <= 0.6 * d:
        vent(cv, 1180, 760, s=1.2)
    scrape = 12 * math.sin(t * 14)
    use_drill = t > 0.5 * d
    o, head, r = character(cv, 980, FL, h=560, face=1, sit=True, arms=((-10 + scrape * 0.5, -20 + scrape), (20, 10)),
                           brows="raised", mouth="flat", wink=blink(t), look=(1, 0.5), **MORRIS)
    hx, hy = o[0]
    if use_drill:
        cv.rrect(hx - 20, hy - 40, hx + 90, hy + 20, 14, fill=(200, 60, 60), w=4)
        cv.line([(hx + 90, hy - 10), (hx + 150 + scrape, hy - 10)], w=8, c=(200, 200, 210))
    else:
        spoon(cv, hx, hy, s=1.0, ang=-10)
    for k in range(6):
        v = (t * 1.5 + k / 6) % 1
        cv.circle(1110 + 40 * v * math.cos(k), 800 + 70 * v, 6, fill=(170, 166, 156, int(255 * (1 - v))), out=None)
    s = pop(t, 0.55 * d)
    if s:
        cv.rrect(140, 120, 140 + 520 * s, 210, 14, fill=GOLD, w=4)
        text(cv, 140 + 260 * s, 167, "VACUUM-MOTOR DRILL", 36 * s, color=OUT)


def music_bg(cv):
    block_bg(cv)


def music_act(cv, t, d):
    sq = 0.5 + 0.5 * math.sin(t * 3)
    o, head, r = character(cv, 380, 870, h=520, face=0, sit=True, arms=((150, 100), (30, 80)), mouth="grin",
                           wink=blink(t), **MORRIS)
    accordion(cv, 380, 640, s=0.9, squeeze=sq)
    scrape = 10 * math.sin(t * 14)
    for k, (x, kw) in enumerate(((960, JOHN), (1540, CLAR))):
        character(cv, x + 240, 870, h=520, face=1, sit=True, arms=((-10 + scrape * 0.5, -20 + scrape), (20, 10)),
                  mouth="flat", wink=blink(t, 2.3, k), look=(1, 0.5), **kw)
    block_bars(cv)
    for k in range(6):
        v = (t * 0.5 + k / 6) % 1
        x = 380 + 1300 * v
        note(cv, x, 140 + 40 * math.sin(v * 12 + k), s=0.9, c=GOLD, double=k % 2 == 1)


def fake_vent_bg(cv):
    cell_bg(cv, vent_state="hole")


def fake_vent_act(cv, t, d):
    u = ease((t - 0.4) / 1.4)
    fx = lerp(800, 1180, u)
    fy = lerp(560, 760, u)
    vent(cv, fx, fy, s=1.2, fake=True)
    character(cv, 700, FL, h=560, face=1, sit=True, arms=((-20 + 60 * u, 10 + 50 * u), (10 + 50 * u, 30)), mouth="smile",
              wink=blink(t), **JOHN)
    s = pop(t, 0.5 * d)
    if s:
        stamp(cv, 1500, 400, "CARDBOARD", 48 * s, color=(200, 140, 40), ang=8)
    lx = lerp(-200, 2100, clamp((t - 0.55 * d) / (0.45 * d)))
    if 0.55 * d < t:
        legs, arms, bob = walk(t, rate=1.2)
        guard(cv, lx, 1060 + bob, h=640, face=1, legs=legs, arms=arms, wink=blink(t), look=(1, 0))
    bars(cv, 0, 0, W, H, n=10, c=(70, 74, 84, 200))


def workshop_bg(cv):
    corridor_bg(cv)


def workshop_act(cv, t, d):
    u = clamp(t / (0.6 * d))
    o, head, r = character(cv, 900, lerp(1150, 330, ease(u)), h=420, face=0,
                           arms=((-110 + 30 * math.sin(t * 6), -130), (-70 - 30 * math.sin(t * 6), -50)),
                           legs=((70 + 20 * math.sin(t * 6), 100), (110 - 20 * math.sin(t * 6), 80)), mouth="flat",
                           wink=blink(t), **CLAR)
    if t > 0.6 * d:
        s = pop(t, 0.6 * d)
        cv.rrect(1200, 60, 1840, 180, 20, fill=(250, 220, 120, 200), w=5)
        text(cv, 1520, 120, "TOP OF THE CELL BLOCK", 40 * s, color=OUT)
    cv.glow(900, lerp(1150, 330, ease(u)) - 200, 200, (255, 220, 150), 70)


def dummy_make_bg(cv):
    corridor_bg(cv)
    table_desk(cv, 400, 1500, 760, 1000, color=(110, 84, 60))


def dummy_make_act(cv, t, d):
    for k, (x, stage) in enumerate(((620, 0.3), (960, 1.2), (1300, 2.1))):
        s = pop(t, stage)
        if s:
            cv.ell(x, 690, 70 * s, 64 * s, fill=[(236, 236, 230), (226, 210, 186), (226, 196, 166)][k], w=4)
            if k == 2:
                dummy_head(cv, x, 690, s=1.1)
    for k, (x, lab) in enumerate(((620, "SOAP"), (960, "PAPER"), (1300, "PAINT"))):
        s = pop(t, 0.3 + 0.9 * k)
        if s:
            cv.rrect(x - 110 * s, 860 - 34 * s, x + 110 * s, 860 + 34 * s, 12, fill=GOLD, w=4)
            text(cv, x, 862, lab, 36 * s, color=OUT)
    brush = 30 * math.sin(t * 8)
    o, head, r = character(cv, 1640, 1060, h=560, face=-1, arms=((170 + brush * 0.3, 200 + brush), (100, 95)), mouth="smile",
                           brows="raised", wink=blink(t), **MORRIS)
    cv.line([(o[0][0], o[0][1]), (o[0][0] - 90, o[0][1] - 20)], w=8, c=(140, 100, 60))
    cv.ell(o[0][0] - 100, o[0][1] - 22, 14, 10, fill=(226, 196, 166), w=3)


def dummy_bed_bg(cv):
    cell_bg(cv, dark=True)


def dummy_bed_act(cv, t, d):
    cv.rrect(320, 610, 900, 680, 24, fill=(150, 160, 180), w=4)
    dummy_head(cv, 280, 600)
    for k in range(3):
        v = (t * 0.35 + k / 3) % 1
        text(cv, 330 + 60 * k + 40 * v, 520 - 120 * v, "Z", 40 + 20 * k, color=(230, 230, 255, int(255 * (1 - v))), stroke=3)
    lx = lerp(2100, -300, clamp(t / d))
    legs, arms, bob = walk(t, rate=1.1)
    cv.glow(lx - 200, 620, 200, (255, 240, 180), 80)
    guard(cv, lx, 1060 + bob, h=660, face=-1, legs=legs, arms=((150, 190), arms[1]), wink=blink(t), look=(-1, 0))
    bars(cv, 0, 0, W, H, n=10, c=(70, 74, 84, 200))
    s = pop(t, 0.5 * d)
    if s:
        stamp(cv, 1400, 260, "REAL HAIR", 50 * s, color=(220, 180, 60), ang=-6)


def raft_build_bg(cv):
    corridor_bg(cv)


def raft_build_act(cv, t, d):
    n = min(50, int(50 * ease(t / (0.6 * d))))
    for k in range(n):
        rnd = random.Random(k)
        raincoat(cv, 260 + (k % 10) * 150, 300 + (k // 10) * 110, s=0.55, ang=rnd.uniform(-15, 15),
                 c=[(70, 90, 70), (80, 100, 76), (60, 80, 64)][k % 3])
    text(cv, 960, 200, f"{n} RAINCOATS", 70, color=GOLD, stroke=6)
    if t > 0.65 * d:
        s = pop(t, 0.65 * d, 0.4)
        cv.rect(0, 760, W, H, fill=(20, 20, 24), out=None)
        raft(cv, 960, 860, s=1.0 * s, inflate=0.2)
        text(cv, 960, 760, "6 FT x 14 FT", 44 * s, color=(255, 255, 255), stroke=4)


def raft_pump_bg(cv):
    corridor_bg(cv)


def raft_pump_act(cv, t, d):
    sq = 0.5 + 0.5 * math.sin(t * 4)
    inf = clamp(t / (0.8 * d))
    raft(cv, 1100, 860, s=1.0, inflate=inf)
    o, head, r = character(cv, 420, 1040, h=560, face=1, sit=True, arms=((40, -30), (140, 200)), mouth="flat",
                           brows="raised", wink=blink(t), **JOHN)
    accordion(cv, 560, 820, s=0.8, squeeze=sq)
    cv.line([(640, 840), (760, 870), (780, 860)], w=10, c=(40, 40, 46))
    paddle(cv, 1500, 520, 1700, 380, s=1.0)
    paddle(cv, 1560, 560, 1780, 440, s=1.0)
    for x in (300, 520, 1380, 1600):
        cv.glow(x, 220, 60, (255, 160, 100), 60 + int(30 * math.sin(t * 3 + x)))


def roof_vent_bg(cv):
    roof_bg(cv)


def roof_vent_act(cv, t, d):
    cv.rect(820, 560, 1100, 700, fill=(90, 90, 100), w=6)
    lift = 30 * ease((t - 0.3 * d) / (0.3 * d))
    cv.rect(800, 520 - lift, 1120, 570 - lift, fill=(120, 120, 130), w=6)
    for k in range(6):
        cv.line([(830 + k * 50, 530 - lift), (830 + k * 50, 560 - lift)], w=4, c=(70, 70, 76))
    if lift > 5:
        for k, x in enumerate((830, 1090)):
            cv.circle(x, 545 - lift, 10, fill=(250, 250, 250), w=3)
    s = pop(t, 0.65 * d)
    if s:
        stamp(cv, 960, 860, "READY", 80 * s, color=(80, 200, 100), ang=-6)
    text(cv, 1560, 320, "JUNE 1962", 60, color=GOLD, stroke=5)


def night_climb_bg(cv):
    corridor_bg(cv)
    cv.rect(0, 0, W, H, fill=(0, 0, 20, 90), out=None)


def night_climb_act(cv, t, d):
    for k, kw in enumerate((MORRIS, JOHN, CLAR)):
        u = clamp(t / d * 1.3 - k * 0.15)
        y = lerp(1250, 250, ease(u))
        x = 360 + k * 600
        cv.rect(x - 18 + 60, 0, x + 18 + 60, H, fill=(90, 80, 70), w=4)
        ph = t * 6 + k
        character(cv, x, y, h=380, face=0, arms=((-110 + 25 * math.sin(ph), -140), (-70 - 25 * math.sin(ph), -40)),
                  legs=((70 + 20 * math.sin(ph), 100), (110 - 20 * math.sin(ph), 80)), mouth="flat", wink=blink(t, 2, k), **kw)


def west_bg(cv):
    cell_bg(cv, dark=True, vent_state=None)


def west_act(cv, t, d):
    push = 14 * math.sin(t * 10)
    vent(cv, 1180, 760, s=1.2, fake=True)
    cv.rect(1100, 700, 1260, 820, fill=(140, 140, 136, 140), w=5)
    o, head, r = character(cv, 980, FL, h=560, face=1, sit=True, arms=((-10 + push, -20 + push), (0 + push, -10 + push)),
                           mouth="flat", brows="worried", sweat=True, wink=blink(t), **WEST)
    cv.rect(1080, 880, 1280, 920, fill=None, out=None)
    s = pop(t, 0.6 * d)
    if s:
        cv.rrect(140, 140, 140 + 560 * s, 230, 16, fill=(220, 60, 60), w=4)
        text(cv, 140 + 280 * s, 187, "STUCK!", 56 * s, color=(255, 255, 255))
    bars(cv, 0, 0, W, H, n=10, c=(70, 74, 84, 200))


def fences_bg(cv):
    roof_bg(cv)
    cv.rect(0, 700, 760, H, fill=(80, 80, 90), w=5)
    cv.rect(330, 700, 360, H, fill=(110, 110, 116), w=4)
    for x in range(820, W, 30):
        cv.line([(x, 700), (x, 1000)], w=2, c=(150, 150, 160))
    for y in range(700, 1000, 30):
        cv.line([(820, y), (1500, y)], w=2, c=(150, 150, 160))
    cv.rect(820, 690, 1500, 1000, fill=None, out=(120, 120, 130), w=6)
    for x in range(820, 1500, 24):
        cv.line([(x, 680), (x + 12, 664), (x + 24, 680)], w=3, c=(180, 180, 190))


def fences_act(cv, t, d):
    for k, kw in enumerate((MORRIS, JOHN, CLAR)):
        u = clamp(t / d * 1.25 - k * 0.12)
        if u < 0.35:
            v = u / 0.35
            x, y = 345, lerp(720, 1060, v)
            arms = ((-80, -100), (-100, -80))
            legs = None
        elif u < 0.7:
            v = (u - 0.35) / 0.35
            x = lerp(345, 1160, v)
            y = 1060 - 380 * math.sin(math.pi * clamp((x - 820) / 680)) if 820 < x < 1500 else 1060
            legs, arms, _ = walk(t + k, rate=2.2, amp=34, arm=36)
        else:
            v = (u - 0.7) / 0.3
            x, y = lerp(1160, 2100, v), 1060
            legs, arms, _ = walk(t + k, rate=2.2, amp=34, arm=36)
        character(cv, x, y, h=300, face=1, arms=arms, legs=legs, mouth="flat", wink=blink(t, 2, k), **kw)
    if (t % 3) < 1:
        a = t * 2
        cv.poly([(1700, 200), (1700 - 1500 * math.cos(a % 1), 1080), (1700 - 1500 * math.cos(a % 1) - 200, 1080)],
                fill=(255, 250, 200, 30), out=None)
    s = pop(t, 0.2 * d)
    if s:
        text(cv, 560, 640, "50 FT PIPE", 44 * s, color=GOLD, stroke=4)


def raft_launch_bg(cv):
    shore_bg(cv)


def raft_launch_act(cv, t, d):
    u = ease(t / d)
    rx, ry = lerp(900, 1500, u), lerp(760, 640, u) + 8 * math.sin(t * 2)
    s = lerp(0.9, 0.5, u)
    raft(cv, rx, ry, s=s, inflate=1.0)
    for k, kw in enumerate((MORRIS, JOHN, CLAR)):
        x = rx + (k - 1) * 200 * s
        row = math.sin(t * 3 + k)
        o, head, r = character(cv, x, ry - 10 * s, h=420 * s, face=1, sit=True, arms=((40 + 30 * row, 70 + 30 * row), (20 + 30 * row, 50)),
                               mouth="flat", wink=blink(t, 2, k), **kw)
        paddle(cv, o[0][0], o[0][1], o[0][0] + 60 * s, o[0][1] + 140 * s, s=s)
    waves(cv, t, 560, 1060, c=(200, 220, 255, 40), sp=-30)
    cv.rect(0, 0, W, H, fill=(0, 0, 0, int(140 * clamp((t - 0.7 * d) / (0.3 * d)))), out=None)


def follow_bg(cv):
    wide.follow_bg(cv)


def follow_act(cv, t, d):
    wide.follow_act(cv, t, d)


def alarm_bg(cv):
    block_bg(cv)
    for k in range(3):
        x0 = 120 + k * 580
        cv.rrect(x0 + 160, 610, x0 + 330, 670, 20, fill=(150, 160, 180), w=4)


def alarm_act(cv, t, d):
    on = (t % 0.6) < 0.3
    if on:
        cv.rect(0, 0, W, H, fill=(255, 0, 0, 40), out=None)
    cv.circle(960, 70, 40, fill=(255, 40, 40) if on else (120, 20, 20), w=5)
    if on:
        cv.glow(960, 70, 200, (255, 40, 40), 150)
    for k, x in enumerate((230, 810, 1390)):
        dummy_head(cv, x, 600 + 10 * math.sin(t * 6 + k), s=0.9, ang=20 * math.sin(t * 3 + k))
    block_bars(cv)
    for k in range(3):
        legs, arms, bob = walk(t * 1.6 + k * 0.4, rate=1.8, amp=32, arm=34)
        x = (k * 640 + 420 * t) % (W + 400) - 200
        guard(cv, x, 1060 + bob, h=600, face=1, legs=legs, arms=arms, mouth="o", brows="worried", wink=blink(t, 2, k))


def search_bg(cv):
    bay_bg(cv)


def search_act(cv, t, d):
    island(cv, 1500, 760, s=0.6)
    waves(cv, t, 700, 1060, sp=60)
    for k in range(2):
        bx = (k * 900 + 150 * t) % (W + 400) - 200
        cv.poly([(bx - 140, 900 + k * 80), (bx + 140, 900 + k * 80), (bx + 100, 950 + k * 80), (bx - 100, 950 + k * 80)],
                fill=(230, 230, 236), w=5)
        cv.rect(bx - 50, 840 + k * 80, bx + 40, 900 + k * 80, fill=(220, 60, 60), w=4)
    px = 2000 - 1100 * (t / d)
    cv.ell(px, 220, 110, 26, fill=(220, 220, 226), w=4)
    cv.poly([(px - 20, 210), (px + 60, 150), (px + 80, 150), (px + 40, 215)], fill=(200, 200, 206), w=4)
    s = pop(t, 0.5 * d)
    if s:
        paddle(cv, 700, 1000, 900, 920, s=s)
        raincoat(cv, 400, 960, s=0.6 * s, ang=30)
        sparkle(cv, 920, 900, twinkle(t, 1))


def package_bg(cv):
    cv.vgrad((0, 0, W, H), (30, 60, 90), (12, 30, 50))


def package_act(cv, t, d):
    bob = 10 * math.sin(t * 2)
    op = ease((t - 0.35 * d) / (0.3 * d))
    cv.rrect(760, 480 + bob, 1160, 700 + bob, 30, fill=(40, 60, 44), w=6)
    if op > 0.05:
        for k in range(3):
            x, y = 640 + k * 320, 300 - 80 * op + (k % 2) * 40
            cv.rot_rect(x, y, 260 * op, 180 * op, -8 + 8 * k, fill=(250, 246, 232), lw=5)
            if k == 1:
                for j in range(2):
                    mini_person(cv, x - 40 + 80 * j, y + 60 * op, s=0.9 * op, color=(120, 130, 150))
            else:
                for j in range(4):
                    cv.line([(x - 90 * op, y - 50 * op + j * 30 * op), (x + 90 * op, y - 50 * op + j * 30 * op)], w=4, c=(90, 90, 110))
    waves(cv, t, 700, 1060, c=(200, 220, 255, 60))
    s = pop(t, 0.7 * d)
    if s:
        text(cv, 960, 820, "ANGLIN FAMILY LETTERS", 54 * s, color=GOLD, stroke=5)


def no_bodies_bg(cv):
    bay_bg(cv)


def no_bodies_act(cv, t, d):
    island(cv, 1100, 780, s=1.0)
    waves(cv, t, 800, 1060)
    for k, lab in enumerate(("NO BODIES", "NO WITNESSES", "NO TRACE")):
        s = pop(t, 0.4 + 0.8 * k)
        if s:
            no_sign(cv, 360 + k * 600, 170, 90 * s)
            text(cv, 360 + k * 600, 310, lab, 44 * s, color=(255, 255, 255), stroke=5)
    s = pop(t, 0.65 * d, 0.3)
    if s:
        stamp(cv, 1000, 470, "CLOSED 1963", 64 * s, color=(220, 50, 50), ang=-8)


def marshals_bg(cv):
    office_bg(cv, 6, wall0=(70, 74, 86), wall1=(110, 114, 126))
    table_desk(cv, 300, 1620, 760, 900, color=(100, 76, 56))


def marshals_act(cv, t, d):
    folder(cv, 640, 300, 1280, 760, label="MORRIS · ANGLIN")
    s = pop(t, 0.3 * d)
    if s:
        stamp(cv, 960, 640, "DROWNED?", 70 * s, color=(90, 90, 200), ang=-10)
    s2 = pop(t, 0.6 * d)
    if s2:
        stamp(cv, 1500, 300, "STILL OPEN", 60 * s2, color=(40, 160, 70), ang=8)
    character(cv, 1600, 1000, h=560, face=-1, arms=((100, 95), (-150, -170)), mouth=talk(t, t < 0.7 * d), wink=blink(t),
              glasses=True, scarf=False, coat=(60, 60, 70), mustache=True)


def brazil_bg(cv):
    cv.vgrad((0, 0, W, H), (40, 30, 30), (20, 16, 16))


def brazil_act(cv, t, d):
    s = pop(t, 0.3, 0.4)
    if s:
        ang = -4 + 4 * (1 - min(1, s))
        cv.rot_rect(800, 520, 900 * s, 640 * s, ang, fill=(240, 232, 210), lw=8)
        if s > 0.9:
            cv.vgrad((390, 240, 1210, 760), (190, 200, 150), (150, 140, 100))
            palm(cv, 1100, 760, h=420)
            for k, kw in enumerate((JOHN, CLAR)):
                character(cv, 640 + k * 260, 740, h=420, face=0, arms=((100, 95), (80, 85)), mouth="smile",
                          wink=blink(t, 2.4, k), **dict(kw, coat=(200, 190, 160)))
                shades = 0
            text(cv, 800, 800, "BRAZIL, 1975?", 44, color=OUT)
    s2 = pop(t, 0.6 * d)
    if s2:
        qmark(cv, 1500, 400, 240 * s2)
    en.magnifier(cv, 800 + 300 * math.sin(t * 0.7), 480, s=1.0)


def letter_bg(cv):
    cv.vgrad((0, 0, W, H), (60, 50, 40), (30, 24, 20))


def letter_act(cv, t, d):
    s = pop(t, 0.3, 0.4)
    if s:
        cv.rot_rect(960, 540, 900 * s, 880 * s, 3, fill=(250, 246, 234), lw=6)
    if s > 0.9:
        text(cv, 960, 180, "SAN FRANCISCO, 2013", 34, color=(120, 110, 100))
        lines = ["My name is", "John Anglin.", "We all made it", "that night…", "but barely!"]
        n = int(len(lines) * clamp((t - 0.6) / (0.6 * d)) + 0.999)
        for k, ln in enumerate(lines[:n]):
            text(cv, 960, 300 + k * 110, ln, 64, color=(40, 50, 120))
    s2 = pop(t, 0.75 * d)
    if s2:
        stamp(cv, 1520, 860, "REAL?", 60 * s2, color=(200, 40, 40), ang=-10)


def currents_bg(cv):
    cv.vgrad((0, 0, W, H), (70, 120, 170), (50, 96, 150))
    cv.poly([(0, 0), (700, 0), (760, 200), (640, 420), (0, 460)], fill=(200, 190, 150), w=6)
    cv.poly([(0, 700), (520, 640), (700, 760), (760, 1080), (0, 1080)], fill=(200, 190, 150), w=6)
    cv.poly([(1500, 0), (W, 0), (W, 1080), (1400, 1080), (1300, 700), (1420, 400)], fill=(200, 190, 150), w=6)
    text(cv, 260, 220, "MARIN", 46, color=OUT)
    text(cv, 1700, 540, "SAN FRANCISCO", 40, color=OUT)
    cv.rect(560, 520, 1060, 540, fill=(220, 70, 50), w=3)
    text(cv, 810, 590, "GOLDEN GATE", 30, color=(255, 255, 255), stroke=3)
    cv.circle(1180, 560, 40, fill=(120, 104, 90), w=4)
    text(cv, 1180, 640, "ALCATRAZ", 34, color=(255, 255, 255), stroke=3)


def currents_act(cv, t, d):
    for k in range(18):
        rnd = random.Random(k)
        y0 = rnd.uniform(470, 700)
        v = (t * 0.25 + rnd.random()) % 1
        x = lerp(1300, 300, v)
        y = y0 + 40 * math.sin(v * 5)
        cv.arrow(x + 50, y, x, y, c=(255, 255, 255, int(200 * (1 - v))), w=5, head=14)
    u = ease(t / (0.8 * d))
    pts = [(1180, 560)]
    for k in range(1, 30):
        v = k / 30 * u
        pts.append((lerp(1180, 620, v), lerp(560, 400, v) - 80 * math.sin(math.pi * v)))
    if len(pts) > 1:
        for a, b in zip(pts[::2], pts[1::2]):
            cv.line([a, b], w=8, c=GOLD)
    s = pop(t, 0.8 * d)
    if s:
        cv.circle(620, 400, 40 * s, fill=GOLD, w=5)
        cv.check(620, 400, 50 * s, c=OUT, w=8)


def museum_bg(cv):
    cell_bg(cv, vent_state="hole")


def museum_act(cv, t, d):
    for k in range(3):
        legs, arms, bob = walk(t + k * 0.5, rate=1.1)
        x = (k * 700 + 120 * t) % (W + 400) - 200
        o, head, r = character(cv, x, 1060 + bob, h=520, face=1, legs=legs, arms=((-30, -60) if k == 1 else arms[0], arms[1]),
                               mouth="o" if k == 1 else "smile", wink=blink(t, 2.4, k), glasses=k == 2, scarf=False,
                               coat=[(220, 120, 60), (90, 140, 200), (120, 170, 100)][k])
        if k == 1:
            cv.rrect(o[0][0] - 30, o[0][1] - 40, o[0][0] + 30, o[0][1], 6, fill=(40, 40, 46), w=3)
            if (t % 2.5) < 0.1:
                cv.glow(o[0][0], o[0][1] - 20, 120, (255, 255, 255), 180)
    s = pop(t, 0.3 * d)
    if s:
        cv.rrect(1180 - 260 * s, 300 - 50 * s, 1180 + 260 * s, 300 + 50 * s, 16, fill=GOLD, w=4)
        text(cv, 1180, 302, "THE REAL HOLE", 44 * s, color=OUT)
        cv.arrow(1180, 360, 1180, 680, c=GOLD, w=10, head=30)


def end_bg(cv):
    wide.follow_bg(cv)


def end_act(cv, t, d):
    wide.follow_act(cv, t, d)
    for (x, y, f), k in zip(((360, 760, (250, 248, 240)), (860, 820, (220, 240, 255))), (0, 1)):
        comment_bubble(cv, x, y, w=320, h=120, fill=f)
        for j in range(3):
            up = 10 * max(0, math.sin(t * 6 - j * 0.9 - k))
            cv.circle(x - 60 + j * 60, y - up, 14, fill=(120, 120, 130), out=None)


SCENES = {k[:-4]: (globals()[k[:-4] + "_bg"], globals()[k]) for k in list(globals()) if k.endswith("_act") and k[:-4] + "_bg" in globals()}
VIG = {"follow": 0.35, "end": 0.35, "raft_launch": 0.55, "fences": 0.5, "night_climb": 0.5}

# ---------- dialogue version: every character speaks with its own voice (no narrator) ----------
import dialog as Dg  # noqa: E402

Dg.auto(DIR)


def _morris_asks(cv, t, d, k):
    on = t > Dg.at("MORRIS", k, 0.1)
    character(cv, 1380, 1010 + breathe(t), h=760, face=0, brows="raised",
              arms=((-160 + 10 * math.sin(t * 3), -175), (60, 40)) if on else ((80, 95), (100, 85)), **MORRIS)
    Dg.subscribe(cv, t, on)
    if not on:
        qmark(cv, 700, 420, 160 + 10 * math.sin(t * 4))


def follow_act(cv, t, d):
    _morris_asks(cv, t, d, 1)


def end_act(cv, t, d):
    _morris_asks(cv, t, d, 1)
    if t < Dg.at("MORRIS", 1, 0.1):
        comment_bubble(cv, 700, 420, 420, 120)


SCENES["follow"] = (follow_bg, follow_act)
SCENES["end"] = (end_bg, end_act)
COATS = {MORRIS["coat"]: ("MORRIS",), JOHN["coat"]: ("JOHN",), CLAR["coat"]: ("CLARENCE",), WEST["coat"]: ("WEST",),
         GUARD["coat"]: ("GUARD",), (60, 60, 70): ("WARDEN", "MARSHAL"), (90, 140, 200): ("GUIDE",),
         (220, 120, 60): ("TOURIST",)}
Dg.install(globals(), COATS, rest={"MORRIS": "flat", "GUARD": "flat", "WARDEN": "flat"})

if __name__ == "__main__":
    run(SCENES, M.S, DIR, hook_scene=M.HOOK_SCENE, vig=VIG)
