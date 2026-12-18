"""Animated scenes of the long video "D.B. Cooper" (horizontal 1920x1080, frame by frame).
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
import anim_core  # noqa: E402
import make_script as M  # noqa: E402

wide.setup(os.path.join(DIR, "images"))

CF = 840  # cabin floor
COOPER = dict(glasses=False, scarf=False, coat=(46, 46, 54), hair=True)
FLO = dict(glasses=False, scarf=False, coat=(52, 86, 150))
TINA = dict(glasses=False, scarf=False, coat=(52, 86, 150))
PILOT = dict(glasses=False, scarf=False, coat=(30, 36, 60), mustache=True)
AGENT = dict(glasses=False, scarf=False, coat=(70, 72, 80))
GREEN_BILL = (150, 190, 140)
NWRED = (196, 40, 44)


# ---------- props ----------
def qmark(cv, x, y, s, c=GOLD):
    text(cv, x, y, "?", s, color=c, stroke=6)


def shirt_tie(cv, head, r, face=0):
    hx, hy = head
    x = hx + face * 0.15 * r
    cv.poly([(x - 0.28 * r, hy + 1.0 * r), (x + 0.28 * r, hy + 1.0 * r), (x, hy + 1.75 * r)], fill=(245, 245, 240), w=3)
    cv.poly([(x - 0.08 * r, hy + 1.05 * r), (x + 0.08 * r, hy + 1.05 * r), (x + 0.1 * r, hy + 1.9 * r), (x, hy + 2.05 * r),
             (x - 0.1 * r, hy + 1.9 * r)], fill=(14, 14, 16), out=None)


def shades(cv, head, r, face=0):
    hx, hy = head
    if face == 0:
        for sx in (-1, 1):
            cv.rrect(hx + sx * 0.36 * r - 0.26 * r, hy - 0.12 * r, hx + sx * 0.36 * r + 0.26 * r, hy + 0.2 * r, 0.08 * r,
                     fill=(20, 20, 26), w=3)
        cv.line([(hx - 0.12 * r, hy - 0.04 * r), (hx + 0.12 * r, hy - 0.04 * r)], w=4)
    else:
        x = hx + face * 0.45 * r
        cv.rrect(x - 0.22 * r, hy - 0.12 * r, x + 0.22 * r, hy + 0.2 * r, 0.08 * r, fill=(20, 20, 26), w=3)


def cooper(cv, x, gy, h=600, face=0, sunglasses=False, **kw):
    kw.setdefault("mouth", "flat")
    o, head, r = character(cv, x, gy, h=h, face=face, **dict(COOPER, **kw))
    shirt_tie(cv, head, r, face)
    if sunglasses:
        shades(cv, head, r, face)
    return o, head, r


def woman(cv, x, gy, h=560, face=0, kind=FLO, hair=(70, 46, 30), **kw):
    kw.setdefault("mouth", "smile")
    o, head, r = character(cv, x, gy, h=h, face=face, **dict(kind, **kw))
    long_hair(cv, head, r, color=hair)
    return o, head, r


def pilot(cv, x, gy, h=560, face=0, **kw):
    o, head, r = character(cv, x, gy, h=h, face=face, **dict(PILOT, **kw))
    cap(cv, head, r, face=face, color=(24, 28, 50))
    return o, head, r


def briefcase(cv, hand, s=1.0):
    hx, hy = hand
    cv.arc(hx, hy + 14 * s, 20 * s, 180, 360, w=7 * s, c=OUT)
    cv.rrect(hx - 70 * s, hy + 14 * s, hx + 70 * s, hy + 110 * s, 10 * s, fill=(26, 26, 30), w=4 * s)
    cv.rect(hx - 10 * s, hy + 40 * s, hx + 10 * s, hy + 54 * s, fill=GOLD, w=2 * s)


def money_bag(cv, x, y, s=1.0):
    cv.circle(x, y, 90 * s, fill=(200, 170, 110), w=6 * s)
    cv.poly([(x - 40 * s, y - 80 * s), (x + 40 * s, y - 80 * s), (x + 20 * s, y - 120 * s), (x - 20 * s, y - 120 * s)],
            fill=(200, 170, 110), w=5 * s)
    text(cv, x, y + 10 * s, "$", 100 * s, color=(90, 130, 60))


def bill(cv, x, y, s=1.0, ang=0, c=GREEN_BILL):
    cv.rot_rect(x, y, 150 * s, 66 * s, ang, fill=c, lw=3 * s)
    text(cv, x, y + 2 * s, "$20", 30 * s, color=(40, 80, 40))


def bundle(cv, x, y, s=1.0, c=GREEN_BILL):
    for k in range(4):
        cv.rect(x - 80 * s, y - 34 * s - k * 9 * s, x + 80 * s, y + 34 * s - k * 9 * s, fill=c, w=3 * s)
    cv.rect(x - 14 * s, y - 62 * s, x + 14 * s, y + 8 * s, fill=(240, 230, 200), w=3 * s)
    text(cv, x + 44 * s, y - 26 * s, "$20", 26 * s, color=(40, 80, 40))


def chute_pack(cv, x, y, s=1.0, color=(110, 120, 80)):
    cv.rrect(x - 70 * s, y - 90 * s, x + 70 * s, y + 90 * s, 22 * s, fill=color, w=4 * s)
    cv.line([(x - 70 * s, y - 20 * s), (x + 70 * s, y - 20 * s)], w=5 * s, c=(60, 64, 40))
    cv.circle(x + 30 * s, y + 30 * s, 12 * s, fill=(200, 200, 210), w=3 * s)
    cv.line([(x - 40 * s, y - 90 * s), (x - 40 * s, y - 130 * s)], w=8 * s, c=(60, 64, 40))
    cv.line([(x + 40 * s, y - 90 * s), (x + 40 * s, y - 130 * s)], w=8 * s, c=(60, 64, 40))


def canopy(cv, x, y, s=1.0, color=(230, 230, 220)):
    cv.chord([x - 150 * s, y - 90 * s, x + 150 * s, y + 90 * s], 180, 360, fill=color, w=4 * s)
    for k in (-1, 0, 1):
        cv.line([(x + k * 75 * s, y - 2 * s), (x + k * 75 * s, y - 80 * s + abs(k) * 15 * s)], w=3 * s, c=(160, 160, 150))
    for k in (-150, -75, 75, 150):
        cv.line([(x + k * s, y), (x, y + 180 * s)], w=2 * s, c=(70, 70, 70))


def tiny_jumper(cv, x, y, s=1.0, ang=0):
    a = math.radians(ang)
    for dx, dy, ex, ey in ((0, 0, -26, 26), (0, 0, 26, 26), (0, -30, -34, -50), (0, -30, 34, -50)):
        cv.line([(x + dx * s, y + dy * s), (x + ex * s, y + ey * s)], w=6 * s, c=OUT)
    cv.line([(x, y), (x, y - 40 * s)], w=10 * s, c=(46, 46, 54))
    cv.circle(x, y - 54 * s, 13 * s, fill=SKIN, w=3 * s)


def jet(cv, x, y, s=1.0, face=1, ang=0.0, stairs=0.0, gear=False, night=False, door_stairs=False):
    """Side view of a three-engine jet (727 style). face: 1 = flying right. stairs: back airstair lowered 0..1."""
    a = math.radians(ang)

    def P(u, v):
        ru = u * math.cos(a) + v * math.sin(a)
        rv = -u * math.sin(a) + v * math.cos(a)
        return (x + face * ru * s, y + rv * s)

    body = (238, 238, 242) if not night else (150, 154, 168)
    tail = NWRED if not night else (120, 40, 46)
    # back stairs (behind the body)
    if stairs > 0:
        sa = math.radians(10 + 45 * stairs)
        hinge = (-470, 50)
        end = (hinge[0] - 190 * math.cos(sa), hinge[1] + 190 * math.sin(sa))
        cv.line([P(*hinge), P(*end)], w=16 * s, c=(90, 90, 100))
        for k in range(1, 6):
            u = hinge[0] + (end[0] - hinge[0]) * k / 6
            v = hinge[1] + (end[1] - hinge[1]) * k / 6
            cv.line([P(u, v - 8), P(u, v + 8)], w=4 * s, c=(60, 60, 70))
    if gear:
        for u in (240, -120):
            cv.line([P(u, 40), P(u, 105)], w=8 * s, c=(70, 70, 76))
            cv.circle(*P(u, 115), 20 * s, fill=(30, 30, 34), w=3 * s)
    # wing (far side)
    cv.poly([P(110, 20), P(-60, 20), P(-230, 95), P(-170, 95)], fill=tuple(c - 30 for c in body), w=4 * s)
    # fuselage
    pts = [P(-420, -58), P(420, -58)]
    pts += [P(420 + 110 * math.cos(math.radians(th)), 58 * math.sin(math.radians(th))) for th in range(-90, 91, 15)]
    pts += [P(-420, 58), P(-575, -18), P(-580, -44)]
    cv.poly(pts, fill=body, w=5 * s)
    cv.poly([P(-410, 8), P(470, 8), P(480, 22), P(-420, 22)], fill=tail, out=None)
    for k in range(22):
        cv.circle(*P(-370 + k * 36, -16), 8 * s, fill=(60, 80, 110) if not night else (250, 230, 160), out=None)
    cv.poly([P(455, -44), P(500, -28), P(505, -14), P(452, -14)], fill=(50, 60, 80), w=3 * s)
    # tail fin, engines
    cv.poly([P(-400, -56), P(-520, -56), P(-610, -255), P(-545, -255)], fill=tail, w=5 * s)
    cv.poly([P(-520, -250), P(-660, -262), P(-660, -244), P(-520, -236)], fill=tail, w=4 * s)
    cv.poly([P(-400, -60), P(-480, -60), P(-480, -95), P(-410, -95)], fill=tuple(c - 20 for c in body), w=4 * s)
    cv.poly([P(-380, -66), P(-520, -66), P(-530, -36), P(-380, -36)], fill=tuple(c - 10 for c in body), w=4 * s)
    if door_stairs:
        cv.rect(*P(380, -50), *P(420, 40), fill=(40, 40, 46), w=3 * s) if face > 0 else None


def clouds(cv, t, y=300, c=(90, 96, 120, 160), n=6, sp=60, seed=2):
    rnd = random.Random(seed)
    for k in range(n):
        x0, yy, r = rnd.uniform(0, W), y + rnd.uniform(-160, 160), rnd.uniform(90, 160)
        x = (x0 - sp * t) % (W + 600) - 300
        for dx, dr in ((-r, 0.7), (0, 1.0), (r, 0.75)):
            cv.circle(x + dx, yy, r * dr, fill=c, out=None)


def flash(cv, t, every=3.1, off=0.7):
    u = (t + off) % every
    if u < 0.12:
        cv.rect(0, 0, W, H, fill=(230, 235, 255, 90), out=None)


# ---------- backgrounds ----------
def cabin_bg(cv, sky="day", seats=(160, 460, 760, 1060, 1360, 1660)):
    cv.vgrad((0, 0, W, CF), (226, 222, 212), (196, 190, 178))
    cv.rect(0, 40, W, 190, fill=(236, 232, 224), w=4)
    for x in range(0, W, 320):
        cv.line([(x, 40), (x, 190)], w=3, c=(170, 166, 156))
    cv.rect(0, 190, W, 205, fill=(150, 146, 138), out=None)
    skies = {"day": ((120, 170, 225), (200, 220, 240)), "dusk": ((60, 60, 110), (230, 140, 90)),
             "night": ((10, 14, 30), (26, 30, 52))}
    s0, s1 = skies[sky]
    for x in range(110, W, 300):
        cv.rrect(x - 50, 300, x + 50, 440, 40, fill=(160, 156, 148), w=4)
        cv.vgrad((x - 38, 312, x + 38, 428), s0, s1)
        cv.rrect(x - 38, 312, x + 38, 428, 32, fill=None, w=4)
    cv.vgrad((0, CF, W, H), (96, 70, 80), (56, 40, 48))
    cv.line([(0, CF), (W, CF)], w=6, c=(40, 30, 34))
    for x in seats:
        seat(cv, x)


def seat(cv, x, color=(58, 92, 150)):
    """Seat for a passenger facing left (front of the plane on the left)."""
    cv.rrect(x + 30, CF - 360, x + 90, CF - 95, 24, fill=color, w=5)
    cv.rect(x + 36, CF - 360, x + 84, CF - 320, fill=(236, 236, 230), w=3)
    cv.rrect(x - 90, CF - 120, x + 90, CF - 80, 14, fill=color, w=5)
    cv.line([(x - 60, CF - 80), (x - 60, CF)], w=8, c=(90, 90, 96))
    cv.line([(x + 60, CF - 80), (x + 60, CF)], w=8, c=(90, 90, 96))


def cockpit_bg(cv, night=False):
    cv.vgrad((0, 0, W, H), (54, 58, 70), (30, 32, 40))
    s0, s1 = ((10, 14, 34), (30, 36, 70)) if night else ((110, 160, 220), (200, 220, 240))
    win = [(0, 60), (560, 120), (600, 480), (0, 540)]
    cv.poly(win, fill=s0, out=None)
    cv.poly([(0, 330), (585, 330), (600, 480), (0, 540)], fill=s1, out=None)
    cv.poly(win, fill=None, w=14)
    cv.line([(280, 90), (300, 505)], w=14)
    cv.rrect(-40, 560, 760, 760, 30, fill=(40, 42, 50), w=6)
    for k in range(9):
        x, y = 60 + (k % 5) * 140, 610 + (k // 5) * 90
        cv.circle(x, y, 34, fill=(16, 18, 22), w=4)
        cv.line([(x, y), (x + 22 * math.cos(k), y - 22 * math.sin(k))], w=4, c=(240, 240, 240))
    cv.rect(0, 760, W, H, fill=(34, 34, 40), out=None)
    cv.rrect(900, 380, 1050, 900, 30, fill=(70, 60, 54), w=6)  # captain's seat back


def terminal_bg(cv, plane=True):
    cv.vgrad((0, 0, W, 860), (210, 206, 196), (180, 176, 166))
    for x in range(80, W, 360):
        cv.rect(x, 120, x + 300, 520, fill=(150, 190, 225), w=6)
        cv.line([(x + 150, 120), (x + 150, 520)], w=5)
    if plane:
        jet(cv, 1300, 420, s=0.5, face=-1)
    cv.vgrad((0, 860, W, H), (150, 140, 130), (110, 100, 94))
    cv.line([(0, 860), (W, 860)], w=6)


def tarmac_bg(cv, sky="day", city="PORTLAND"):
    if sky == "night":
        night_sky(cv, ground=760, moon=(1700, 140), seed=4)
    elif sky == "dusk":
        dusk_sky(cv, ground=760, sun=(1600, 640))
    else:
        day_sky(cv, ground=760, sun=(1650, 170))
    cv.vgrad((0, 760, W, H), (96, 96, 102), (60, 60, 66))
    if not city:
        return
    cv.rect(0, 740, 700, 760, fill=(120, 116, 110), w=4)
    cv.rect(40, 560, 640, 740, fill=(196, 190, 176), w=5)
    for x in range(70, 620, 90):
        cv.rect(x, 600, x + 60, 680, fill=(150, 190, 225) if sky == "day" else (250, 220, 140), w=3)
    text(cv, 340, 525, city, 44, color=(240, 240, 240), stroke=4)


def storm_bg(cv):
    cv.vgrad((0, 0, W, H), (10, 12, 22), (24, 28, 44))
    rnd = random.Random(5)
    for _ in range(14):
        x, y, r = rnd.uniform(0, W), rnd.uniform(40, 420), rnd.uniform(120, 220)
        cv.circle(x, y, r, fill=(30, 34, 52, 200), out=None)
    for k in range(40):  # forest silhouette
        x = k * 52
        hh = 120 + (k * 37 % 90)
        cv.poly([(x - 40, 1080), (x, 1080 - hh - 120), (x + 40, 1080)], fill=(10, 18, 16), out=None)


def office_bg(cv, seed=3, wall0=(120, 110, 96), wall1=(170, 160, 140)):
    room(cv, floor_y=820, seed=seed, wall0=wall0, wall1=wall1)


def map_bg(cv):
    cv.vgrad((0, 0, W, H), (70, 120, 170), (50, 96, 150))
    land = [(560, 0), (W, 0), (W, H), (1180, H), (1120, 900), (1000, 780), (900, 640), (760, 520), (640, 360), (600, 200)]
    cv.poly(land, fill=(214, 196, 150), w=6)
    cv.poly([(560, 0), (420, 0), (470, 140), (600, 200)], fill=(214, 196, 150), w=6)


def forest_bg(cv, day=True):
    if day:
        day_sky(cv, ground=820, sun=None)
    else:
        cv.vgrad((0, 0, W, 820), (40, 50, 60), (90, 100, 100))
    cv.vgrad((0, 820, W, H), (70, 90, 60), (40, 56, 38))
    for k in range(16):
        x = 40 + k * 125
        cv.rect(x - 12, 420, x + 12, 840, fill=(80, 56, 40), out=None)
        cv.poly([(x - 110, 640), (x, 220 + (k % 3) * 50), (x + 110, 640)], fill=(40, 100, 60), w=4)


def river_bg(cv):
    day_sky(cv, ground=600, sun=(1700, 150))
    cv.poly([(0, 600), (W, 600), (W, 760), (0, 700)], fill=(80, 130, 170), w=4)
    cv.vgrad((0, 700, W, H), (226, 206, 160), (196, 172, 128))
    cv.poly([(0, 700), (W, 760), (W, 790), (0, 720)], fill=(206, 186, 140), out=None)
    for k in range(5):
        x = 300 + k * 380
        cv.line([(x, 640), (x + 120, 640)], w=4, c=(200, 225, 240))


def dark_wall_bg(cv):
    cv.vgrad((0, 0, W, H), (40, 38, 40), (18, 18, 20))


def corkboard(cv, x0, y0, x1, y1):
    cv.rect(x0 - 24, y0 - 24, x1 + 24, y1 + 24, fill=(120, 80, 50), w=6)
    cv.rect(x0, y0, x1, y1, fill=(196, 150, 100), w=4)


# ---------- scenes ----------
def airport_bg(cv):
    tarmac_bg(cv, "dusk")
    jet(cv, 1180, 640, s=0.75, face=-1, gear=True)
    for k in range(6):  # front stairs to the door
        cv.rect(1440 + k * 30, 700 + k * 22, 1520 + k * 30, 712 + k * 22, fill=(200, 200, 206), w=3)


def airport_act(cv, t, d):
    legs, arms, bob = walk(t, rate=1.4)
    x = -100 + 1450 * t / d
    o, head, r = cooper(cv, x, 980 + bob, h=440, face=1, arms=(arms[0], (85, 85)), legs=legs)
    briefcase(cv, o[1], 0.7)
    rain(cv, t, n=40, c=(220, 220, 240, 70))


def storm_act(cv, t, d):
    clouds(cv, t, y=500, c=(36, 40, 60, 200), sp=90)
    x = 300 + 900 * t / d
    jet(cv, x, 420 + 10 * math.sin(t * 2), s=0.6, face=1, night=True, stairs=1.0 if t > 0.5 * d else 0)
    if t > 0.6 * d:
        u = (t - 0.6 * d) / (0.4 * d)
        tiny_jumper(cv, x - 330 * 0.6 - 80 * u, 520 + 420 * u ** 1.4, s=0.8, ang=0)
    rain(cv, t, n=110)
    flash(cv, t)


def wanted_bg(cv):
    dark_wall_bg(cv)
    corkboard(cv, 560, 120, 1360, 980)


def wanted_act(cv, t, d):
    s = pop(t, 0.3, 0.35) or 0
    if s:
        cv.rot_rect(960, 540, 520 * s, 720 * s, -3, fill=(246, 240, 220), lw=6)
        if s > 0.6:
            text(cv, 960, 250, "WANTED BY THE FBI", 44, color=(170, 30, 30))
            o, head, r = cooper(cv, 960, 950, h=560, face=0, sunglasses=True, arms=((100, 95), (80, 85)))
            cv.rect(700, 790, 1220, 900, fill=(246, 240, 220), out=None)
            text(cv, 960, 830, "D.B. COOPER", 72, color=OUT)
    k = pop(t, 1.4, 0.3)
    if k:
        qmark(cv, 1330, 300, 220 * k)
    sw = 80 * math.sin(t * 0.9)
    cv.glow(960 + sw, 500, 420, (255, 240, 200), 60)


def counter_bg(cv):
    terminal_bg(cv)


def counter_act(cv, t, d):
    for k in range(4):  # holiday travellers walking past
        x = (k * 520 + 160 * t) % (W + 400) - 200
        mini_person(cv, x, 1040, s=1.6 + 0.1 * (k % 2), color=[(170, 60, 60), (60, 120, 170), (90, 150, 90), (200, 150, 60)][k])
    character(cv, 1500, 900, h=460, face=-1, arms=((100, 95), (150, 160)), mouth=talk(t, t > 0.5 * d),
              wink=blink(t, 2.5), glasses=False, scarf=False, coat=(150, 46, 50))
    cv.rrect(980, 640, 1760, 900, 14, fill=(150, 46, 50), w=6)
    cv.rect(980, 620, 1760, 650, fill=(220, 216, 206), w=5)
    text(cv, 1370, 760, "NORTHWEST ORIENT", 48, color=(255, 255, 255), stroke=3)
    we = 0.35 * d
    if t < we:
        legs, arms, bob = walk(t)
        o, head, r = cooper(cv, -100 + 900 * t / we, 1020 + bob, h=560, face=1, arms=(arms[0], (85, 85)), legs=legs)
        briefcase(cv, o[1], 0.8)
    else:
        u = t - we
        reach = ease(u / 0.6) if u < 2.5 else 1 - ease((u - 2.5) / 0.6)
        o, head, r = cooper(cv, 800, 1020 + breathe(t), h=560, face=1, arms=((80 - 70 * reach, 85 - 80 * reach), (85, 85)),
                            wink=blink(t))
        briefcase(cv, o[1], 0.8)
        if 0.2 < reach:
            bill(cv, o[0][0] + 40, o[0][1], 0.7, ang=-8)
        tk = pop(t, we + 2.8, 0.25)
        if tk:
            cv.rot_rect(1150, 600, 200 * tk, 90 * tk, 6, fill=(250, 246, 236), lw=4)
            text(cv, 1150, 602, "SEATTLE", 30 * tk, color=OUT)


def portrait_bg(cv):
    cv.vgrad((0, 0, W, H), (40, 54, 76), (20, 26, 40))
    cv.glow(960, 460, 520, (255, 220, 150), 70)


def portrait_act(cv, t, d):
    o, head, r = cooper(cv, 960, 1180 + breathe(t), h=980, face=0, arms=((95, 90), (80, 85)), wink=blink(t),
                        look=(0.3 * math.sin(t * 0.8), 0))
    briefcase(cv, o[1], 1.2)
    hx, hy = head
    labels = [("WHITE SHIRT", (hx - 0.2 * r, hy + 1.4 * r), (480, 600)), ("BLACK TIE", (hx, hy + 1.6 * r), (1440, 560)),
              ("RAINCOAT", (hx - 1.0 * r, hy + 2.6 * r), (440, 860)), ("BRIEFCASE", (o[1][0], o[1][1] + 80), (1500, 900))]
    for k, (lab, (px, py), (lx, ly)) in enumerate(labels):
        s = pop(t, 0.6 + k * 0.9, 0.25)
        if s:
            cv.line([(lx, ly), (px, py)], w=5, c=GOLD)
            cv.circle(px, py, 10, fill=GOLD, out=None)
            cv.rrect(lx - 170 * s, ly - 40 * s, lx + 170 * s, ly + 40 * s, 14, fill=GOLD, w=4)
            text(cv, lx, ly + 2, lab, 40 * s, color=OUT)


def boarding_bg(cv):
    cabin_bg(cv, "day")
    cv.rrect(1800, 230, 1900, CF, 10, fill=(170, 166, 156), w=5)
    text(cv, 1850, 270, "EXIT", 30, color=(200, 40, 40))


def boarding_act(cv, t, d):
    for x, k in ((460, 0), (1060, 1)):
        character(cv, x - 10, CF, h=500, face=-1, sit=True, arms=((70, 10), (80, 20)), mouth="smile",
                  wink=blink(t, 2.4, k), glasses=k == 0, scarf=False, coat=[(120, 80, 60), (90, 110, 80)][k])
    we = 0.55 * d
    if t < we:
        legs, arms, bob = walk(t, rate=1.3)
        o, head, r = cooper(cv, -100 + 1760 * t / we, 1000 + bob, h=560, face=1, arms=(arms[0], (85, 85)), legs=legs)
        briefcase(cv, o[1], 0.75)
    else:
        o, head, r = cooper(cv, 1650, CF, h=520, face=-1, sit=True, arms=((70, 10), (100, 40)), wink=blink(t))
        cv.rrect(1700, CF - 90, 1800, CF - 20, 8, fill=(26, 26, 30), w=4)
    s = pop(t, we + 0.2)
    if s:
        cv.rrect(1650 - 80 * s, 230 - 40 * s, 1650 + 80 * s, 230 + 40 * s, 12, fill=GOLD, w=4)
        text(cv, 1650, 232, "18C", 44 * s, color=OUT)


def drink_bg(cv):
    cabin_bg(cv, "day", seats=(760, 1060, 1360))


def drink_act(cv, t, d):
    tilt = 8 * ease(t / (0.4 * d))  # take-off: the horizon tilts in the windows
    for x in range(110, W, 300):
        cv.line([(x - 36, 380 + tilt * 2), (x + 36, 380 - tilt * 2)], w=4, c=(255, 255, 255, 150))
    puff = (t * 0.8) % 1
    o, head, r = cooper(cv, 1350, CF, h=560, face=-1, sit=True, arms=((150, 200 - 20 * math.sin(t * 1.5)), (100, 40)),
                        wink=blink(t))
    hx, hy = o[0]
    cv.line([(hx - 6, hy), (hx - 46, hy - 6)], w=7, c=(240, 240, 230))
    for k in range(3):
        v = (puff + k / 3) % 1
        cv.circle(hx - 50 + 20 * math.sin(v * 6 + k), hy - 20 - 140 * v, 10 + 26 * v, fill=(220, 220, 225, int(130 * (1 - v))), out=None)
    u = clamp((t - 0.3 * d) / (0.35 * d))
    legs, arms, bob = walk(t)
    ax = lerp(-120, 900, ease(u))
    moving = 0.01 < u < 0.99
    o2, h2, r2 = woman(cv, ax, 1010 + (bob if moving else 0), h=560, face=1, legs=legs if moving else None,
                       arms=((-10, -20), arms[1] if moving else (85, 85)), mouth=talk(t, u >= 1 and t < 0.85 * d))
    cv.rect(o2[0][0] - 20, o2[0][1] - 50, o2[0][0] + 20, o2[0][1], fill=(230, 180, 90, 200), w=3)
    s = pop(t, 0.75 * d)
    if s:
        text(cv, 960, 600, "BOURBON & SODA", 54 * s, color=GOLD, stroke=5)


def note_bg(cv):
    cabin_bg(cv, "day", seats=(1060, 1360, 1660))
    cv.rrect(1820, 600, 1900, CF, 8, fill=(170, 166, 156), w=4)


def note_act(cv, t, d):
    o, head, r = cooper(cv, 1360, CF, h=560, face=-1, sit=True,
                        arms=((170 - 30 * ease(t / 1.2), 175 - 30 * ease(t / 1.2)), (100, 40)), wink=blink(t))
    woman(cv, 980, CF, h=540, face=1, sit=True, arms=((-10 + 20 * ease((t - 1.2) / 0.6), 10), (70, 30)),
          mouth=talk(t, t > 2 and t < 4), wink=blink(t, 2.7, 0.4))
    u = ease((t - 0.6) / 1.0)
    ex, ey = lerp(o[0][0], 1180, u), lerp(o[0][1], CF - 230, u)
    cv.rot_rect(ex, ey, 110, 70, -6, fill=(250, 248, 240), lw=4)
    cv.line([(ex - 55, ey - 30), (ex, ey + 4), (ex + 55, ey - 30)], w=3)


def purse_bg(cv):
    cabin_bg(cv, "day", seats=(1060,))


def purse_act(cv, t, d):
    o, head, r = woman(cv, 760, 1010 + breathe(t), h=760, face=1, arms=((60, 80), (80, 85)), mouth="grin", wink=blink(t),
                       brows="raised")
    u = clamp((t - 0.8) / 1.2)
    nx, ny = lerp(o[0][0] + 40, 1080, ease(u)), lerp(o[0][1] - 20, 860, u * u)
    cv.rrect(960, 820, 1200, 1000, 30, fill=(150, 60, 70), w=6)
    cv.arc(1080, 820, 80, 180, 360, w=10, c=(90, 40, 46))
    if u < 1:
        cv.rot_rect(nx, ny, 110, 70, -10 + 60 * u, fill=(250, 248, 240), lw=4)
    cv.rect(960, 820, 1200, 850, fill=(150, 60, 70), w=5)
    s = pop(t, 2.4)
    if s:
        bubble(cv, 520, 360, 420 * s, 120 * s, "555-0123?" if s > 0.9 else "", size=48, tail=(1, 1))


def whisper_bg(cv):
    cabin_bg(cv, "day", seats=(1360,))


def whisper_act(cv, t, d):
    lean = ease(t / 0.8)
    o, head, r = cooper(cv, 1350 - 30 * lean, CF, h=600, face=-1, sit=True, arms=((100, 40), (110, 50)),
                        mouth=talk(t, 0.5 < t < 3.0), wink=blink(t))
    shock = t > 3.0
    sx = 4 * math.sin(t * 40) if shock and t < 3.5 else 0
    woman(cv, 850 + sx, CF, h=560, face=1, sit=True, arms=((-120, -150), (-60, -100)) if shock else ((-10, 10), (70, 30)),
          mouth="o" if shock else "smile", brows="worried" if shock else "neutral", sweat=shock, look=(1, 0))
    s = pop(t, 0.8, 0.3)
    if s:
        bubble(cv, 1220, 220, 620 * s, 150 * s, "I HAVE A BOMB." if s > 0.9 else "", size=56, tail=(1, 1), color=(170, 20, 20))


def briefcase_bg(cv):
    cv.vgrad((0, 0, W, H), (40, 34, 36), (16, 14, 16))


def briefcase_act(cv, t, d):
    op = ease((t - 0.5) / 1.6)
    cv.rrect(560, 560, 1360, 900, 30, fill=(26, 26, 30), w=8)
    cv.rect(590, 590, 1330, 870, fill=(70, 30, 30), w=5)
    if op > 0.05:
        cv.glow(960, 700, 380 * op, (255, 60, 50), int(80 * op * (0.7 + 0.3 * math.sin(t * 6))))
        for k in range(8):
            x = 640 + k * 62
            cv.rrect(x, 640, x + 46, 840, 14, fill=(210, 40, 40), w=4)
        cv.rrect(1180, 660, 1310, 840, 12, fill=(40, 40, 46), w=4)
        cv.rect(1220, 640, 1270, 662, fill=(150, 150, 160), w=3)
        for k in range(6):
            pts = [(670 + k * 62, 650), (900 + 40 * math.sin(k), 600 + 20 * k), (1200, 680 + k * 10)]
            cv.line(pts, w=5, c=[(240, 200, 40), (60, 120, 230), (240, 240, 240)][k % 3])
    h = 330 * (1 - op)  # the lid lifts away
    cv.poly([(560, 560), (1360, 560), (1360, 560 - 30 - 330 * op), (560, 560 - 30 - 330 * op)], fill=(30, 30, 34), w=8)
    cv.rect(930, 520 - 330 * op, 990, 545 - 330 * op, fill=GOLD, w=3)


def demands_bg(cv):
    cv.vgrad((0, 0, W, H), (24, 30, 46), (10, 12, 20))
    cv.rot_rect(380, 540, 460, 620, -4, fill=(250, 246, 234), lw=6)
    for k in range(7):
        cv.line([(220, 330 + k * 70), (520 - (k % 3) * 40, 330 + k * 70 - 6)], w=6, c=(60, 60, 80))


def demands_act(cv, t, d):
    items = [(840, "$200,000"), (1240, "4 PARACHUTES"), (1640, "FUEL TRUCK")]
    for k, (x, lab) in enumerate(items):
        s = pop(t, 0.6 + k * 1.7, 0.3)
        if not s:
            continue
        cv.circle(x, 480, 170 * s, fill=(40, 50, 72), w=6)
        if k == 0:
            for j in range(3):
                bundle(cv, x - 50 + j * 50, 520 - j * 40, s=0.9 * s)
        elif k == 1:
            for j in range(4):
                chute_pack(cv, x - 105 + j * 70, 500 + (j % 2) * 20, s=0.45 * s)
        else:
            cv.rrect(x - 140 * s, 420 * s + 480 * (1 - s), x + 40 * s, 560, 14, fill=(220, 220, 226), w=5)
            cv.rrect(x + 40 * s, 450, x + 140 * s, 560, 12, fill=(196, 40, 44), w=5)
            for wx in (x - 100 * s, x + 90 * s):
                cv.circle(wx, 575, 30 * s, fill=(30, 30, 34), w=4)
        cv.rrect(x - 180 * s, 700 - 44 * s, x + 180 * s, 700 + 44 * s, 16, fill=GOLD, w=4)
        text(cv, x, 702, lab, 40 * s, color=OUT)


def cockpit_act(cv, t, d):
    pilot(cv, 820, 1060, h=560, face=-1, sit=True, arms=((150, 190 + 10 * math.sin(t * 3)), (160, 180)),
          mouth=talk(t, t > 1.5), brows="raised", wink=blink(t))
    cv.circle(640, 560, 18, fill=(30, 30, 30), w=3)
    for k in range(3):
        v = ((t * 1.4) + k / 3) % 1
        cv.arc(560, 300, 60 + 220 * v, 200, 250, w=6, c=(255, 220, 120, int(255 * (1 - v))))
    u = ease(t / 1.0)
    woman(cv, 1500 - 120 * u, 1040 + breathe(t), h=600, face=-1, arms=((100, 95), (-30, -60)), mouth=talk(t, t < 1.6),
          brows="worried", wink=blink(t, 2.2))
    s = pop(t, 2.2)
    if s:
        for k, (lab, x) in enumerate((("FBI", 1260), ("POLICE", 1500), ("AIRLINE", 1740))):
            ss = pop(t, 2.2 + 0.4 * k)
            if ss:
                cv.rrect(x - 110 * ss, 140 - 40 * ss, x + 110 * ss, 140 + 40 * ss, 14, fill=(250, 248, 240), w=4)
                text(cv, x, 142, lab, 38 * ss, color=OUT)
                old_phone(cv, x, 260, s=0.5 * ss)


def boss_bg(cv):
    office_bg(cv, 4)
    cv.rect(1300, 180, 1700, 460, fill=(140, 180, 220), w=6)
    jet(cv, 1500, 320, s=0.22, face=1)
    table_desk(cv, 500, 1400, 760, 900, color=(110, 80, 60))


def boss_act(cv, t, d):
    nod = 6 * math.sin(t * 5) if t > 1.5 else 0
    o, head, r = character(cv, 900, 1000 + nod * 0.3, h=620, face=0, arms=((-140, -170), (80, 85)), mouth=talk(t, t < 3.5),
                           brows="raised", wink=blink(t), glasses=True, scarf=False, coat=(60, 60, 70), mustache=True)
    old_phone(cv, o[0][0] - 10, o[0][1] + 10, s=0.5)
    s = pop(t, 0.45 * d, 0.3)
    if s:
        money_bag(cv, 1250, 660, s=0.9 * s)
        stamp(cv, 520, 380, "APPROVED", 56 * s, color=(40, 140, 60), ang=-8)


def circling_bg(cv):
    dusk_sky(cv, ground=820, sun=(300, 700))
    mountains(cv, 820, color=(70, 76, 100), seed=3)
    cv.vgrad((0, 820, W, H), (60, 80, 110), (40, 56, 80))


def circling_act(cv, t, d):
    ang = t * 2 * math.pi / 5.5
    x, y = 960 + 620 * math.cos(ang), 420 + 170 * math.sin(ang)
    face = -1 if math.sin(ang) > 0 else 1
    for k in range(40):
        a2 = ang - k * 0.06
        cv.circle(960 + 620 * math.cos(a2), 420 + 170 * math.sin(a2), 5, fill=(255, 255, 255, 200 - k * 5), out=None)
    jet(cv, x, y, s=0.22 + 0.05 * math.sin(ang), face=face)
    clock_face(cv, 1720, 900, 110, hour=int(3 + 2 * t / d) % 12, minute=int(60 * (2 * t / d % 1)))


def passengers_bg(cv):
    cabin_bg(cv, "dusk", seats=(260, 760, 1260, 1660))


def passengers_act(cv, t, d):
    o, head, r = character(cv, 250, CF, h=500, face=-1, sit=True, arms=((120, 170), (60, 170)), mouth="flat",
                           wink=blink(t, 2.6), glasses=True, scarf=False, coat=(120, 80, 60))
    flip = (t % 3) < 0.3
    newspaper(cv, o[0][0] - 150, o[0][1] - 110, o[0][0] + 60, o[0][1] + 60, ang=-4 + (8 if flip else 0), seed=3)
    character(cv, 750, CF, h=500, face=-1, sit=True, arms=((70, 10), (80, 20)), mouth="o", wink=True,
              glasses=False, scarf=False, coat=(90, 110, 80), look=(0, 1))
    zzz(cv, 700, 380 - 10 * math.sin(t * 2), s=0.8)
    character(cv, 1250, CF, h=500, face=-1, sit=True, arms=((70, 10), (80, 20)), mouth="smile", wink=blink(t, 3.1, 1),
              glasses=False, scarf=False, coat=(160, 120, 70))
    point = ease((t - 0.45 * d) / 0.6)
    o, head, r = cooper(cv, 1650, CF, h=540, face=-1, sit=True,
                        arms=((70 - 110 * point, 10 - 100 * point), (100, 40)), wink=blink(t), look=(-1, -1) if point > 0.5 else (0, 0))
    if point > 0.9:
        s = pop(t, 0.45 * d + 0.6)
        bubble(cv, 1460, 170, 420 * s, 110 * s, "AIR BASE" if s > 0.9 else "", size=44, tail=(1, 1))


def fbi_money_bg(cv):
    office_bg(cv, 6, wall0=(90, 96, 110), wall1=(140, 146, 156))
    table_desk(cv, 200, 1720, 700, 900, color=(100, 76, 56))


def fbi_money_act(cv, t, d):
    for k in range(10):
        s = pop(t, 0.2 + k * 0.25, 0.2)
        if s:
            bundle(cv, 320 + (k % 5) * 130, 660 - (k // 5) * 60, s=0.8 * s)
    o, head, r = character(cv, 1250, 960, h=640, face=-1, arms=((170, 200), (150, 190)), mouth="flat", brows="raised",
                           wink=blink(t), **AGENT)
    cx, cy = o[0]
    cv.rrect(cx - 90, cy - 70, cx + 30, cy + 20, 12, fill=(40, 40, 46), w=4)
    cv.circle(cx - 90, cy - 25, 30, fill=(90, 120, 160), w=4)
    if (t % 1.1) < 0.12:
        cv.glow(cx - 110, cy - 30, 260, (255, 255, 240), 180)
    n = min(10000, int(10000 * ease(t / (0.85 * d))))
    text(cv, 1640, 260, f"{n:,}", 110, color=GOLD, stroke=6)
    text(cv, 1640, 360, "BILLS PHOTOGRAPHED", 40, color=(255, 255, 255), stroke=4)


def parachutes_bg(cv):
    office_bg(cv, 7, wall0=(150, 140, 110), wall1=(200, 190, 160))
    canopy(cv, 1650, 280, s=1.2, color=(230, 120, 60))
    text(cv, 1650, 540, "SKYDIVING SCHOOL", 44, color=OUT)
    table_desk(cv, 200, 1100, 700, 900, color=(120, 90, 60))


def parachutes_act(cv, t, d):
    for k in range(4):
        s = pop(t, 0.4 + 0.5 * k)
        if s:
            chute_pack(cv, 330 + k * 200, 600, s=0.8 * s, color=[(110, 120, 80), (110, 120, 80), (60, 80, 120), (60, 80, 120)][k])
    s = pop(t, 0.5 * d)
    if s:
        no_sign(cv, 1650, 780, 90 * s)
        text(cv, 1650, 780, "ARMY", 40 * s, color=OUT)
    legs, arms, bob = walk(t)
    x = 1130 + 50 * math.sin(t * 0.5)
    character(cv, x, 1000 + bob * 0.3, h=560, face=-1, arms=((100, 95), (-30, -60 + 15 * math.sin(t * 4))), mouth=talk(t),
              wink=blink(t), glasses=False, scarf=False, coat=(200, 90, 50))


def landing_bg(cv):
    tarmac_bg(cv, "dusk", city="SEATTLE")
    for k in range(12):
        cv.circle(80 + k * 160, 900, 10, fill=(255, 230, 150), out=None)


def landing_act(cv, t, d):
    u = clamp(t / (0.6 * d))
    x = lerp(-300, 1250, 1 - (1 - u) ** 2)
    y = lerp(300, 820, ease(min(1, u * 1.4)))
    ang = 6 * (1 - ease(min(1, u * 1.6)))
    jet(cv, x, y, s=0.6, face=1, ang=ang, gear=True)
    if 0.65 < u < 0.8:
        for k in range(5):
            cv.circle(x - 120 - k * 40, 885, 20 + k * 8, fill=(200, 200, 200, 120 - k * 20), out=None)
    for k in range(12):
        if (t * 3 + k) % 2 < 1:
            cv.glow(80 + k * 160, 900, 30, (255, 230, 150), 160)


def exchange_bg(cv):
    tarmac_bg(cv, "night", city=None)
    jet(cv, 900, 560, s=0.95, face=-1, gear=True, night=True)
    cv.glow(1300, 860, 500, (255, 240, 200), 50)
    for k in range(9):  # stairs to the front door
        cv.rect(560 - k * 34, 560 + k * 38, 640 - k * 34, 572 + k * 38, fill=(200, 200, 206), w=3)


def exchange_act(cv, t, d):
    u = clamp(t / (0.45 * d))
    legs, arms, bob = walk(t, rate=1.2)
    if u < 1:
        k = u * 9
        x, gy = 280 + 300 * u, 940 - 38 * k
        o, head, r = character(cv, x, gy + bob, h=300, face=1, arms=((150, 190), arms[1]), legs=legs, mouth="flat",
                               glasses=False, scarf=False, coat=(150, 46, 50))
        money_bag(cv, o[0][0], o[0][1] - 20, s=0.5)
    v = clamp((t - 0.55 * d) / (0.45 * d))
    if v > 0:
        for j in range(5):  # passengers walk down and away
            w = clamp(v * 1.6 - j * 0.15)
            if w <= 0:
                continue
            k = min(9, w * 18)
            x = 590 - 34 * k - max(0, w - 0.5) * 900
            gy = 600 + 38 * k
            mini_person(cv, x, gy, s=1.5, color=[(170, 60, 60), (60, 120, 170), (90, 150, 90), (200, 150, 60), (120, 90, 160)][j])
        s = pop(t, 0.6 * d)
        if s:
            text(cv, 1450, 240, "36 PASSENGERS FREE", 56 * s, color=(120, 230, 140), stroke=5)


def orders_bg(cv):
    cabin_bg(cv, "night", seats=(1660,))
    cv.rrect(40, 230, 220, CF, 10, fill=(150, 146, 138), w=5)


def orders_act(cv, t, d):
    o, head, r = cooper(cv, 1250, 1000 + breathe(t), h=600, face=-1, arms=((-160 + 15 * math.sin(t * 3), -200), (85, 85)),
                        mouth=talk(t, t < 0.7 * d), wink=blink(t))
    woman(cv, 820, 1000 + breathe(t, 1), h=560, face=1, kind=TINA, hair=(200, 160, 80), arms=((100, 95), (80, 85)),
          mouth="flat", brows="worried", wink=blink(t, 2.6))
    for k in range(3):
        s = pop(t, 0.5 + 0.4 * k)
        if s:
            pilot(cv, 250 + k * 150, 1000, h=360 * s, face=1, mouth="o", brows="worried", wink=blink(t, 2.0, k))


def mexico_map_bg(cv):
    map_bg(cv)
    for name, (x, y) in (("SEATTLE", (760, 140)), ("RENO", (1060, 520)), ("MEXICO CITY", (1500, 980))):
        cv.circle(x, y, 18, fill=(200, 40, 40), w=4)
        text(cv, x + 30, y - 34, name, 40, color=OUT, anchor="lm")


def mexico_map_act(cv, t, d):
    u = ease(t / (0.7 * d))
    pts = [(760, 140), (1060, 520), (1500, 980)]
    for k in range(40):
        v = k / 40
        if v > u:
            break
        x = lerp(760, 1500, v)
        y = lerp(140, 980, v) - 120 * math.sin(math.pi * v)
        cv.circle(x, y, 6, fill=(30, 30, 40), out=None)
    for k, lab in enumerate(("UNDER 10,000 FT", "SLOW", "GEAR DOWN", "STAIRS OPEN")):
        s = pop(t, 0.8 + k * 0.9)
        if s:
            cv.rrect(160 - 0 * s, 300 + k * 120 - 40 * s, 160 + 400 * s, 300 + k * 120 + 40 * s, 14, fill=GOLD, w=4)
            text(cv, 160 + 200 * s, 302 + k * 120, lab, 38 * s, color=OUT)


def takeoff_bg(cv):
    tarmac_bg(cv, "night", city="SEATTLE")
    for k in range(12):
        cv.circle(80 + k * 160, 900, 10, fill=(255, 230, 150), out=None)


def takeoff_act(cv, t, d):
    u = t / d
    x = lerp(200, 2200, u ** 1.5)
    lift = max(0, u - 0.35)
    jet(cv, x, 820 - 900 * lift ** 1.4, s=0.55, face=1, ang=10 * min(1, lift * 4), gear=lift < 0.15, night=True)
    rain(cv, t, n=90)
    flash(cv, t, every=4.0)


def alone_bg(cv):
    cabin_bg(cv, "night", seats=(460, 760, 1060, 1360, 1660))
    cv.rect(0, 0, W, H, fill=(0, 0, 20, 110), out=None)


def alone_act(cv, t, d):
    u = clamp(t / (0.45 * d))
    if u < 1:
        legs, arms, bob = walk(t)
        woman(cv, lerp(1450, -200, u), 1000 + bob, h=540, face=-1, kind=TINA, hair=(200, 160, 80), legs=legs, arms=arms,
              mouth="flat", brows="worried")
    o, head, r = cooper(cv, 1650, CF, h=520, face=-1, sit=True, arms=((70, 10), (100, 40)), wink=blink(t), look=(-1, 0))
    for x in range(110, W, 300):  # rain drops on the windows
        for k in range(3):
            v = (t * 0.7 + k / 3 + x * 0.001) % 1
            cv.line([(x - 20 + k * 18, 320 + 100 * v), (x - 24 + k * 18, 334 + 100 * v)], w=3, c=(180, 200, 255, 160))
    flash(cv, t, every=3.6)


def red_light_bg(cv):
    cockpit_bg(cv, night=True)


def red_light_act(cv, t, d):
    on = (t % 0.8) < 0.4
    cv.circle(400, 480, 26, fill=(255, 40, 40) if on else (90, 20, 20), w=4)
    if on:
        cv.glow(400, 480, 120, (255, 40, 40), 150)
    talking = 0.8 < t < 2.6
    o, head, r = pilot(cv, 820, 1060, h=560, face=-1, sit=True, arms=((-100, -60), (160, 180)), mouth=talk(t, talking),
                       brows="worried", wink=blink(t))
    s = pop(t, 0.9)
    if s and t < 0.65 * d:
        bubble(cv, 1260, 300, 620 * s, 130 * s, "EVERYTHING OK BACK THERE?" if s > 0.9 else "", size=36, tail=(-1, 1))
    s2 = pop(t, 0.65 * d, 0.3)
    if s2:
        shout(cv, 1450, 600, 180 * s2, "NO!", size=110 * s2, seed=3)


def jump_bg(cv):
    storm_bg(cv)


def jump_act(cv, t, d):
    jt = 0.5 * d
    jerk = 6 * math.exp(-((t - jt) / 0.15) ** 2) if t > jt - 0.4 else 0
    x = 1100 + 40 * math.sin(t * 0.5)
    jet(cv, x, 380, s=0.9, face=1, night=True, stairs=1.0, ang=jerk)
    hinge_x, hinge_y = x - 470 * 0.9, 380 + 50 * 0.9
    sx, sy = hinge_x - 190 * 0.9 * math.cos(math.radians(55)), hinge_y + 190 * 0.9 * math.sin(math.radians(55))
    if t < jt:  # Cooper climbs down to the end of the stairs
        u = ease(t / jt)
        px, py = lerp(hinge_x, sx, u), lerp(hinge_y, sy, u)
        legs, arms, bob = walk(t, rate=0.8, amp=14)
        o, head, r = cooper(cv, px, py + 6, h=170, face=-1, legs=legs, arms=((60, 80), (120, 100)))
        chute_pack(cv, px + 18, py - 90, s=0.28)
    else:
        u = (t - jt) / (d - jt)
        tiny_jumper(cv, sx - 200 * u, sy + 40 + 700 * u ** 1.6, s=1.3 - 0.6 * u, ang=0)
    rain(cv, t, n=130, slant=-0.4)
    flash(cv, t, every=2.7, off=0.2)
    clouds(cv, t, y=820, c=(26, 30, 46, 210), sp=140, seed=7)


def follow_bg(cv):
    wide.follow_bg(cv)


def follow_act(cv, t, d):
    wide.follow_act(cv, t, d)


def empty_bg(cv):
    cabin_bg(cv, "night", seats=(160, 460, 760, 1060, 1360, 1660))
    cv.rect(0, 0, W, H, fill=(0, 0, 20, 140), out=None)


def empty_act(cv, t, d):
    for k in range(2):
        u = clamp(t / (0.5 * d) - k * 0.15)
        legs, arms, bob = walk(t + k * 0.4, rate=1.5)
        x = lerp(-150, 900 - k * 260, ease(u))
        moving = u < 1
        o, head, r = character(cv, x, 1010 + (bob if moving else 0), h=560, face=1, legs=legs if moving else None,
                               arms=((-20 + 10 * math.sin(t * 2 + k), -10), arms[1] if moving else (85, 85)), mouth="o",
                               brows="raised", wink=blink(t, 2.4, k), **AGENT)
        hx, hy = o[0]
        ang = 10 * math.sin(t * 1.5 + k)
        a0, a1 = math.radians(ang - 9), math.radians(ang + 9)
        cv.poly([(hx, hy), (hx + 900 * math.cos(a0), hy + 900 * math.sin(a0)), (hx + 900 * math.cos(a1), hy + 900 * math.sin(a1))],
                fill=(255, 245, 190, 60), out=None)
    s = pop(t, 0.6 * d)
    if s:
        qmark(cv, 1660, 520, 240 * s)


def tie_bg(cv):
    cv.vgrad((0, 0, W, H), (64, 96, 150), (40, 62, 110))
    cv.rrect(300, 360, 1620, 860, 60, fill=(58, 92, 150), w=8)


def tie_act(cv, t, d):
    s = pop(t, 0.3)
    if s:
        cv.poly([(760, 420), (860, 420), (880, 760), (810, 840), (740, 760)], fill=(16, 16, 18), w=5)
        cv.poly([(760, 420), (860, 420), (840, 470), (780, 470)], fill=(30, 30, 34), w=4)
    s2 = pop(t, 1.2)
    if s2:
        cv.rrect(700, 560 - 14 * s2, 920, 560 + 14 * s2, 8, fill=(230, 226, 220), w=4)
        sparkle(cv, 900, 545, twinkle(t, 2))
    for k in range(8):
        s3 = pop(t, 2.0 + 0.15 * k, 0.2)
        if s3:
            x, y = 1100 + (k % 4) * 110, 560 + (k // 4) * 120
            cv.rot_rect(x, y, 90 * s3, 24 * s3, 15 * k, fill=(240, 236, 220), lw=3)
            cv.rot_rect(x + 34 * math.cos(math.radians(15 * k)), y + 34 * math.sin(math.radians(15 * k)), 22 * s3, 24 * s3, 15 * k,
                        fill=(210, 150, 80), lw=3)
    mx = 960 + 520 * math.sin(t * 0.6)
    en.magnifier(cv, mx, 620 + 40 * math.cos(t * 0.8), s=1.0)


def manhunt_bg(cv):
    forest_bg(cv, day=False)


def manhunt_act(cv, t, d):
    for k in range(6):
        legs, arms, bob = walk(t + k * 0.37, rate=1.3)
        x = (k * 360 + 130 * t) % (W + 400) - 200
        character(cv, x, 1000 + bob - (k % 2) * 40, h=360, face=1, legs=legs, arms=arms, mouth="flat", wink=blink(t, 2.5, k),
                  glasses=False, scarf=False, coat=(80, 96, 60))
    hx = 1800 - 900 * (t / d)
    cv.rrect(hx - 110, 160, hx + 90, 240, 40, fill=(60, 70, 60), w=5)
    cv.line([(hx + 90, 200), (hx + 260, 190)], w=10)
    bl = 200 * math.cos(t * 40)
    cv.line([(hx - bl, 140), (hx + bl, 140)], w=8, c=(30, 30, 30))
    cv.line([(hx, 140), (hx, 160)], w=6)
    for k in range(10):
        a = math.radians(70 + 40 * math.sin(t * 0.7) + k * 3)
        cv.line([(hx, 240), (hx + 900 * math.cos(a) - 400, 240 + 900 * math.sin(a))], w=6, c=(255, 250, 200, 18))


def legend_bg(cv):
    cv.vgrad((0, 0, W, H), (200, 70, 60), (120, 30, 40))
    rays(cv, 960, 540, color=(255, 220, 150, 30), n=24)


def legend_act(cv, t, d):
    s = pop(t, 0.3, 0.35)
    if s:
        ang = -6 + 12 * (1 - min(1, s))
        cv.rot_rect(560, 520, 620 * s, 760 * s, ang, fill=(240, 236, 224), lw=6)
        if s > 0.9:
            text(cv, 560, 230, "THE DAILY NEWS", 40, color=OUT)
            text(cv, 560, 320, "D.B. COOPER", 78, color=OUT)
            text(cv, 560, 400, "STILL MISSING", 46, color=(170, 30, 30))
            for k in range(6):
                cv.line([(320, 480 + k * 48), (800, 480 + k * 48)], w=8, c=(160, 156, 150))
    sw = 6 * math.sin(t * 2)
    s2 = pop(t, 1.6, 0.3)
    if s2:
        cx, cy = 1350, 500
        cv.line([(cx, 120), (cx, 200)], w=5)
        a = math.radians(sw)
        body = [(-170, 0), (-260, 80), (-200, 160), (-150, 120), (-150, 480), (150, 480), (150, 120), (200, 160), (260, 80), (170, 0)]
        cv.poly([(cx + (px * math.cos(a) - py * math.sin(a)) * s2, 200 + (px * math.sin(a) + py * math.cos(a)) * s2) for px, py in body],
                fill=(250, 250, 250), w=6)
        if s2 > 0.9:
            text(cv, cx + sw * 5, 380, "D.B. COOPER", 40, color=OUT)
            text(cv, cx + sw * 5, 440, "WHERE ARE YOU?", 30, color=(170, 30, 30))


def river_act(cv, t, d):
    for k, (x, c) in enumerate(((300, (170, 60, 60)), (460, (60, 120, 170)))):
        character(cv, x, 960 + breathe(t, k), h=440, face=1, arms=((100, 95), (80, 85)), mouth=talk(t, k == 0 and t % 4 < 2),
                  wink=blink(t, 2.5, k), glasses=False, scarf=False, coat=c)
    rk = 20 * math.sin(t * 5)
    o, head, r = character(cv, 1100, 1000, h=300, face=-1, arms=((130 + rk, 150 + rk), (120 + rk, 140 + rk)), mouth="smile",
                           wink=blink(t), glasses=False, scarf=False, coat=(230, 160, 60))
    cv.line([(o[0][0], o[0][1]), (o[0][0] - 120, o[0][1] + 90)], w=7, c=(120, 80, 50))
    cv.line([(o[0][0] - 150, o[0][1] + 90), (o[0][0] - 90, o[0][1] + 92)], w=8, c=(90, 90, 96))
    for k in range(3):
        v = (t * 1.3 + k / 3) % 1
        cv.circle(o[0][0] - 130 - 40 * v, o[0][1] + 80 - 60 * v + 80 * v * v, 8, fill=(196, 172, 128), out=None)


def found_bg(cv):
    river_bg(cv)


def found_act(cv, t, d):
    s = [pop(t, 0.5 + 0.6 * k, 0.4) for k in range(3)]
    for k in range(3):
        if s[k]:
            x = 760 + k * 220
            bundle(cv, x, 900 + 60 * (1 - min(1, s[k])), s=1.1 * s[k], c=(150, 160, 120))
            sparkle(cv, x + 70, 820, twinkle(t, k))
    o, head, r = character(cv, 400, 1010, h=520, face=1, arms=((-60, -90), (-30, -60)) if t > 2 else ((60, 80), (40, 70)),
                           mouth="o" if t > 2 else "smile", brows="raised" if t > 2 else "neutral", wink=blink(t),
                           glasses=False, scarf=False, coat=(230, 160, 60))
    s4 = pop(t, 0.55 * d, 0.3)
    if s4:
        text(cv, 1000, 580, "$5,800", 130 * s4, color=GOLD, stroke=8)


def match_bg(cv):
    office_bg(cv, 8, wall0=(90, 96, 110), wall1=(140, 146, 156))
    cv.rect(1100, 120, 1760, 900, fill=(250, 248, 240), w=6)
    text(cv, 1430, 180, "FBI SERIAL LIST", 44, color=OUT)
    for k in range(12):
        text(cv, 1430, 260 + k * 52, f"L{40000000 + k * 7357:08d}A", 36, color=(70, 70, 80))


def match_act(cv, t, d):
    bill(cv, 560, 520, s=3.2, ang=-4, c=(150, 160, 120))
    text(cv, 560, 610, "L40007357A", 44, color=(40, 60, 40))
    u = ease(t / (0.4 * d))
    en.magnifier(cv, lerp(300, 560, u), 600, s=1.0)
    hl = pop(t, 0.45 * d)
    if hl:
        cv.rect(1150, 286, 1710, 334, fill=(255, 220, 60, 120), out=None)
        cv.check(1700, 520, 200 * hl, w=26)
        text(cv, 760, 860, "MATCH!", 110 * hl, color=(120, 230, 140), stroke=8)


def missing_bg(cv):
    forest_bg(cv, day=True)
    cv.poly([(1200, 820), (W, 760), (W, H), (1100, H)], fill=(80, 130, 170), w=5)


def missing_act(cv, t, d):
    for k in range(9):
        rnd = random.Random(k)
        x0, sp = rnd.uniform(200, 1200), rnd.uniform(60, 140)
        x = x0 + sp * t
        y = 300 + rnd.uniform(-100, 100) + 40 * math.sin(t * 2 + k)
        bill(cv, x, y, s=0.8, ang=20 * math.sin(t * 3 + k))
    s = pop(t, 0.4 * d)
    if s:
        qmark(cv, 700, 600, 200 * s)
        qmark(cv, 1500, 560, 160 * s)
    s2 = pop(t, 0.6 * d)
    if s2:
        text(cv, 960, 820, "$194,200 NEVER FOUND", 64 * s2, color=GOLD, stroke=6)


def suspects_bg(cv):
    dark_wall_bg(cv)
    corkboard(cv, 160, 120, 1760, 960)


def suspects_act(cv, t, d):
    pins = []
    for k in range(15):
        s = pop(t, 0.2 + 0.28 * k, 0.2)
        x, y = 300 + (k % 5) * 330, 250 + (k // 5) * 260
        pins.append((x, y - 90))
        if s:
            cv.rect(x - 110 * s, y - 100 * s, x + 110 * s, y + 100 * s, fill=(240, 236, 226), w=4)
            cv.circle(x, y - 20 * s, 36 * s, fill=SKIN, w=3)
            cv.rrect(x - 50 * s, y + 20 * s, x + 50 * s, y + 90 * s, 16 * s, fill=[(60, 60, 70), (100, 80, 60), (60, 90, 70)][k % 3], w=3)
            cv.circle(x, y - 90 * s, 9, fill=(200, 40, 40), out=None)
    u = clamp(t / (0.8 * d))
    n = int(len(pins) * u)
    for a, b in zip(pins[:n], pins[1:n + 1]):
        cv.line([a, b], w=4, c=(200, 40, 40))
    s = pop(t, 0.7 * d)
    if s:
        cv.rrect(960 - 320 * s, 540 - 70 * s, 960 + 320 * s, 540 + 70 * s, 20, fill=GOLD, w=6)
        text(cv, 960, 543, "800+ SUSPECTS", 70 * s, color=OUT)


def comic_bg(cv):
    cv.vgrad((0, 0, W, H), (30, 60, 110), (14, 30, 60))
    cv.rect(560, 60, 1360, 1020, fill=(250, 246, 230), w=8)
    cv.rect(600, 100, 1320, 300, fill=(240, 80, 60), w=6)
    text(cv, 960, 200, "DAN COOPER", 90, color=(255, 240, 80), stroke=6)


def comic_act(cv, t, d):
    cv.rect(600, 330, 1320, 980, fill=(150, 200, 240), w=6)
    fall = (t * 120) % 500
    canopy(cv, 960, 420 + fall * 0.3, s=1.1, color=(250, 250, 250))
    o, head, r = character(cv, 960, 820 + fall * 0.3, h=300, face=0, arms=((-120, -100), (-60, -80)), mouth="grin",
                           wink=blink(t), glasses=False, scarf=False, coat=(60, 90, 60))
    cap(cv, head, r, face=0, color=(40, 60, 40))
    s = pop(t, 0.5 * d)
    if s:
        stamp(cv, 1500, 820, "FRENCH COMIC", 44 * s, color=(240, 200, 60), ang=10)


def survive_bg(cv):
    forest_bg(cv, day=False)
    cv.rect(0, 0, W, H, fill=(0, 0, 20, 120), out=None)
    cv.vgrad((960, 0, W, 760), (120, 190, 240), (240, 220, 180))
    cv.vgrad((960, 760, W, H), (240, 220, 170), (220, 196, 150))
    cv.glow(1700, 160, 200, (255, 230, 150), 170)
    palm(cv, 1700, 900, h=520)
    cv.line([(960, 0), (960, H)], w=10, c=(250, 250, 250))


def survive_act(cv, t, d):
    canopy(cv, 480, 360 + 6 * math.sin(t * 1.4), s=1.2, color=(220, 220, 210))
    rain(cv, t, n=40)
    lean = 4 * math.sin(t * 1.5)
    cv.poly([(1250, 895), (1480, 895), (1480, 915), (1250, 915)], fill=(220, 60, 60), w=4)
    cv.poly([(1440, 900), (1500, 700), (1525, 705), (1470, 905)], fill=(220, 60, 60), w=4)
    for lx in (1270, 1460):
        cv.line([(lx, 915), (lx - 10, 990)], w=6)
    o, head, r = cooper(cv, 1360, 990, h=460, face=0, sit=True, sunglasses=True, arms=((-160, -10 + lean), (-20, -170 - lean)),
                        mouth="grin")
    s = pop(t, 0.5 * d)
    if s:
        cv.circle(960, 540, 110 * s, fill=GOLD, w=6)
        text(cv, 960, 545, "?", 150 * s, color=OUT)


def closed_bg(cv):
    office_bg(cv, 9, wall0=(70, 74, 86), wall1=(110, 114, 126))
    table_desk(cv, 300, 1620, 760, 900, color=(100, 76, 56))


def closed_act(cv, t, d):
    folder(cv, 620, 300, 1300, 760, label="NORJAK")
    s = pop(t, 0.35 * d, 0.2)
    if s:
        stamp(cv, 960, 560, "UNSOLVED", 90 * (2 - s if s < 1 else 1), color=(200, 40, 40), ang=-10)
    u = ease(t / (0.35 * d))
    hy = lerp(120, 470, u) if t < 0.4 * d else lerp(470, 160, ease((t - 0.4 * d) / 0.5))
    cv.rrect(1350, hy - 40, 1450, hy + 60, 12, fill=(120, 80, 50), w=5)
    cv.rect(1330, hy + 60, 1470, hy + 90, fill=(40, 40, 46), w=5)


def security_bg(cv):
    terminal_bg(cv, plane=False)
    cv.rect(820, 380, 880, 880, fill=(170, 176, 186), w=6)
    cv.rect(1140, 380, 1200, 880, fill=(170, 176, 186), w=6)
    cv.rect(820, 340, 1200, 400, fill=(170, 176, 186), w=6)


def security_act(cv, t, d):
    for k in range(3):
        legs, arms, bob = walk(t + k * 0.5)
        x = (k * 700 + 220 * t) % (W + 500) - 250
        character(cv, x, 1010 + bob, h=520, face=1, legs=legs, arms=arms, mouth="smile", wink=blink(t, 2.4, k),
                  glasses=k == 1, scarf=False, coat=[(170, 60, 60), (60, 120, 170), (90, 150, 90)][k])
        if 860 < x < 1160:
            cv.glow(1010, 360, 120, (255, 60, 60), 160)
            cv.circle(1010, 370, 20, fill=(255, 60, 60), w=3)
    character(cv, 1500, 1000, h=560, face=-1, arms=((100, 95), (-20, -60)), mouth="flat", wink=blink(t), **AGENT)


def end_bg(cv):
    wide.follow_bg(cv)


def end_act(cv, t, d):
    wide.follow_act(cv, t, d)
    for (x, y, f), k in zip(((360, 760, (250, 248, 240)), (860, 820, (220, 240, 255))), (0, 1)):
        comment_bubble(cv, x, y, w=320, h=120, fill=f)
        for j in range(3):
            up = 10 * max(0, math.sin(t * 6 - j * 0.9 - k))
            cv.circle(x - 60 + j * 60, y - up, 14, fill=(120, 120, 130), out=None)


SCENES = {
    "airport": (airport_bg, airport_act), "storm": (storm_bg, storm_act), "wanted": (wanted_bg, wanted_act),
    "counter": (counter_bg, counter_act), "portrait": (portrait_bg, portrait_act), "boarding": (boarding_bg, boarding_act),
    "drink": (drink_bg, drink_act), "note": (note_bg, note_act), "purse": (purse_bg, purse_act),
    "whisper": (whisper_bg, whisper_act), "briefcase": (briefcase_bg, briefcase_act), "demands": (demands_bg, demands_act),
    "cockpit": (lambda cv: cockpit_bg(cv), cockpit_act), "boss": (boss_bg, boss_act), "circling": (circling_bg, circling_act),
    "passengers": (passengers_bg, passengers_act), "fbi_money": (fbi_money_bg, fbi_money_act),
    "parachutes": (parachutes_bg, parachutes_act), "landing": (landing_bg, landing_act), "exchange": (exchange_bg, exchange_act),
    "orders": (orders_bg, orders_act), "mexico_map": (mexico_map_bg, mexico_map_act), "takeoff_night": (takeoff_bg, takeoff_act),
    "alone": (alone_bg, alone_act), "red_light": (red_light_bg, red_light_act), "jump": (jump_bg, jump_act),
    "follow": (follow_bg, follow_act), "empty": (empty_bg, empty_act), "tie": (tie_bg, tie_act),
    "manhunt": (manhunt_bg, manhunt_act), "legend": (legend_bg, legend_act), "river": (river_bg, river_act),
    "found": (found_bg, found_act), "match": (match_bg, match_act), "missing": (missing_bg, missing_act),
    "suspects": (suspects_bg, suspects_act), "comic": (comic_bg, comic_act), "survive": (survive_bg, survive_act),
    "closed": (closed_bg, closed_act), "security": (security_bg, security_act), "end": (end_bg, end_act),
}
VIG = {"storm": 0.5, "jump": 0.5, "alone": 0.55, "empty": 0.6, "follow": 0.35, "end": 0.35}

# ---------- dialogue version: every character speaks with its own voice (no narrator) ----------
import dialog as Dg  # noqa: E402

Dg.auto(DIR)


def _cooper_asks(cv, t, d, k):
    on = t > Dg.at("COOPER", k, 0.1)
    cooper(cv, 1380, 1010 + breathe(t), h=760, face=0, sunglasses=True, brows="raised",
           arms=((-160 + 10 * math.sin(t * 3), -175), (60, 40)) if on else ((80, 95), (100, 85)))
    Dg.subscribe(cv, t, on)
    if not on:
        qmark(cv, 700, 420, 160 + 10 * math.sin(t * 4))


def follow_act(cv, t, d):
    _cooper_asks(cv, t, d, 1)


def end_act(cv, t, d):
    _cooper_asks(cv, t, d, 1)
    if t < Dg.at("COOPER", 1, 0.1):
        comment_bubble(cv, 700, 420, 420, 120)


SCENES["follow"] = (follow_bg, follow_act)
SCENES["end"] = (end_bg, end_act)
COATS = {(46, 46, 54): ("COOPER",), (52, 86, 150): ("FLO", "TINA"), (30, 36, 60): ("PILOT",), (70, 72, 80): ("AGENT",),
         (150, 46, 50): ("TICKET", "WORKER"), (60, 60, 70): ("PRESIDENT",), (120, 80, 60): ("PASSENGER",),
         (200, 90, 50): ("SKYDIVER",), (80, 96, 60): ("SOLDIER",), (170, 60, 60): ("DAD", "PASSENGER"),
         (230, 160, 60): ("BRIAN",)}
Dg.install(globals(), COATS, rest={"COOPER": "flat", "AGENT": "flat", "PILOT": "flat"})

if __name__ == "__main__":
    run(SCENES, M.S, DIR, hook_scene=M.HOOK_SCENE, vig=VIG)
