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
    cv.chord([hx - 0.85 * r, hy - 0.2 * r, hx + 0.85 * r, hy + 1.15 * r], 0, 180, fill=color, w=4)
    cv.ell(hx, hy + 0.5 * r, 0.25 * r, 0.12 * r, fill=(60, 30, 30), out=None)   # mouth gap


# ---------- people ----------
JERSEY = (200, 40, 50)
COACH_L = dict(glasses=False, scarf=False, coat=(40, 60, 110))
BOY_L = dict(glasses=False, scarf=False, coat=JERSEY)
BOY2_L = dict(glasses=False, scarf=False, coat=(230, 180, 40))
DIVER_L = dict(glasses=False, scarf=False, hair=False, coat=(30, 34, 40))
OFFICER_L = dict(glasses=False, scarf=False, coat=(70, 90, 60))


def kid(cv, who, x, gy, h, face, t, look=BOY_L, **kw):
    return person(cv, who, x, gy, h, face, t, **dict(look, **kw))


def coach(cv, x, gy, h, face, t, **kw):
    return person(cv, "COACH", x, gy, h, face, t, **dict(COACH_L, **kw))


def diver(cv, who, x, gy, h, face, t, lamp=True, **kw):
    o, head, r = person(cv, who, x, gy, h, face, t, **dict(DIVER_L, **kw))
    hx, hy = head
    cv.chord([hx - 1.05 * r, hy - 1.1 * r, hx + 1.05 * r, hy + 0.3 * r], 180, 360, fill=(240, 200, 40), w=4)   # helmet
    if lamp:
        cv.glow(hx + face * 0.4 * r, hy - 0.75 * r, 2.2 * r, (255, 250, 200), 160)
        cv.circle(hx + face * 0.4 * r, hy - 0.75 * r, 0.2 * r, fill=(255, 255, 220), w=3)
    tx = x - (face or 1) * 0.12 * h
    cv.rrect(tx - 0.05 * h, hy + 1.2 * r, tx + 0.05 * h, hy + 3.2 * r, 0.04 * h, fill=(200, 200, 210), w=4)   # tank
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


def cave_bg(cv, seed=1, light=0.0):
    cv.vgrad((0, 0, W, H), (40, 36, 34), (20, 18, 18))
    rnd = random.Random(seed)
    for _ in range(14):   # rocks
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        cv.ell(x, y, rnd.uniform(80, 200), rnd.uniform(50, 120), fill=(60, 54, 50, 160), out=None)
    for k in range(9):   # stalactites
        x = 40 + k * 125 + rnd.uniform(-20, 20)
        hh = rnd.uniform(80, 220)
        cv.poly([(x - 34, 0), (x + 34, 0), (x, hh)], fill=(74, 66, 60), w=3)


def water(cv, level, t, c=(60, 110, 140, 200)):
    pts = [(x, level + 10 * math.sin(x / 70 + t * 3)) for x in range(0, W + 41, 40)]
    cv.poly(pts + [(W, H), (0, H)], fill=c, out=None)
    cv.line(pts, w=5, c=(170, 210, 230))


def rain(cv, t, n=40, seed=3, c=(200, 220, 255, 150)):
    rnd = random.Random(seed)
    for _ in range(n):
        x, sp, ph = rnd.uniform(0, W + 200), rnd.uniform(1400, 2000), rnd.uniform(0, 3)
        y = (ph * 700 + t * sp) % (H + 200) - 100
        cv.line([(x - 0.15 * y % W, y), (x - 0.15 * y % W - 12, y + 50)], w=3, c=c)


def flashlight(cv, x, y, ang, t, power=1.0):
    a = math.radians(ang)
    f = power * (0.85 + 0.15 * math.sin(t * 13))
    L = 700 * f
    p1 = (x + L * math.cos(a - 0.3), y + L * math.sin(a - 0.3))
    p2 = (x + L * math.cos(a + 0.3), y + L * math.sin(a + 0.3))
    cv.poly([(x, y), p1, p2], fill=(255, 250, 200, int(70 * f)), out=None)
    cv.rot_rect(x, y, 60, 26, -ang, fill=(60, 60, 70), lw=3)


def tent(cv, x, gy, w=280, c=(40, 110, 200)):
    cv.poly([(x - w / 2, gy), (x, gy - w * 0.6), (x + w / 2, gy)], fill=c, w=5)
    cv.poly([(x - 30, gy), (x, gy - w * 0.4), (x + 30, gy)], fill=(20, 30, 50), w=3)


# ---------- scenes: (background, actors) ----------
def entrance_bg(cv):
    day_sky(cv, ground=1400, sun=(860, 240))
    cv.poly([(0, 1400), (0, 700), (260, 520), (540, 600), (820, 480), (1080, 640), (1080, 1400)], fill=(60, 120, 70), w=5)
    cv.chord([300, 900, 780, 1700], 180, 360, fill=(20, 18, 18), w=6)   # the cave mouth
    cv.vgrad((0, 1400, W, H), (130, 110, 70), (90, 76, 50))
    for x in (90, 1000):   # jungle trees
        cv.line([(x, 1400), (x, 950)], w=24, c=(90, 60, 40))
        for k in range(5):
            cv.ell(x + 90 * math.cos(k * 1.3), 920 + 60 * math.sin(k * 1.3), 120, 50, fill=(50, 140, 60), w=3)
    text(cv, 540, 860, "THAM LUANG CAVE", 48, color=(255, 255, 255), stroke=4, stroke_color=(30, 30, 30))


def entrance_act(cv, t, d):
    walk_in = ease((t - Dg.at("BOY", 0, 0.5)) / 2.0)
    for k, (x0, who, look) in enumerate(((180, None, BOY2_L), (330, "BOY", BOY_L), (900, None, BOY_L))):
        x = x0 + (540 - x0) * walk_in * 0.6
        if walk_in:
            legs, arms, bob = walk(t + k * 0.2)
        else:
            legs, arms, bob = None, ((-150, -170) if who and Dg.speaking(who, t) else (100, 95), (80, 85)), breathe(t, k)
        kid(cv, who, x, 1860 + bob, 600, 1 if x0 < 540 else -1, t, look=look, arms=arms, legs=legs, rest="grin")
        cv.ell(x, 1860 - 0.62 * 600, 26, 26, fill=(255, 255, 255), out=None)
        text(cv, x, 1860 - 0.62 * 600, str(k + 3), 30, color=JERSEY)
    coach(cv, 700, 1860 + breathe(t), 820, -1, t, arms=(talk_arm("COACH", t), (80, 85)), rest="smile")
    cv.circle(560, 1880, 46, fill=(255, 255, 255), w=4)   # football
    cv.poly([(560 + 18 * math.cos(math.radians(a)), 1880 + 18 * math.sin(math.radians(a))) for a in range(0, 360, 72)], fill=(30, 30, 30), out=None)


def flood_bg(cv):
    cave_bg(cv, 2)


def flood_act(cv, t, d):
    lvl = 1900 - 520 * ease(t / d)
    up = ease((t - Dg.at("COACH", 0)) / 2.0)
    for k, (x, who, look) in enumerate(((260, "BOY2", BOY2_L), (480, None, BOY_L), (700, None, BOY2_L))):
        kid(cv, who, x, 1820 - 300 * up + 5 * math.sin(t * 20 + k), 560, 1, t, look=look,
            arms=((-120, -150), (-60, -30)), rest="o", brows="worried", sweat=True)
    coach(cv, 880, 1840 - 300 * up, 760, -1, t, arms=((-160, -200), (80, 85)), rest="flat", brows="angry")
    water(cv, lvl, t)
    flashlight(cv, 880, 1560 - 300 * up, -150, t)
    if Dg.speaking("BOY2", t):
        shout(cv, 260, 760, 150, "WATER!", size=52)


def ledge_bg(cv):
    cave_bg(cv, 3)
    cv.poly([(0, 1500), (1080, 1440), (1080, 1920), (0, 1920)], fill=(70, 62, 56), w=6)
    water(cv, 1760, 0, c=(40, 80, 110, 220))


def ledge_act(cv, t, d):
    power = 0.6 if t < 0.5 * d else 0.35
    flashlight(cv, 560, 1300, -70, t, power)
    for k, x in enumerate((150, 330, 760, 930)):
        who = "BOY" if k == 1 else "BOY2" if k == 2 else None
        kid(cv, who, x, 1500 + breathe(t, k), 520, 1 if x < 540 else -1, t, sit=True, look=BOY_L if k % 2 else BOY2_L,
            arms=((100, 30), (80, 20)), rest="flat", brows="worried")
    calm = Dg.speaking("COACH", t)
    coach(cv, 540, 1500 + 6 * math.sin(t * 1.2), 640, 0, t, sit=True, arms=((150, 60), (30, 120)), rest="smile",
          wink=calm or blink(t))
    if calm:
        r = 160 + 60 * math.sin(t * 1.2)
        cv.circle(540, 1200, r, fill=None, out=(180, 220, 255, 120), w=6)
        text(cv, 540, 820, "IN… OUT…", 60, color=(200, 230, 255), stroke=4, stroke_color=(20, 20, 30))
    text(cv, 880, 600, "DAY " + str(min(9, 5 + int(4 * t / d))), 64, color=(255, 230, 140), stroke=4, stroke_color=(20, 20, 20))


def search_bg(cv):
    cv.vgrad((0, 0, W, 1400), (90, 100, 110), (130, 140, 140))
    cv.poly([(0, 1400), (0, 820), (540, 700), (1080, 860), (1080, 1400)], fill=(50, 100, 60), w=5)
    cv.chord([380, 1100, 700, 1600], 180, 360, fill=(20, 18, 18), w=6)
    cv.vgrad((0, 1400, W, H), (110, 90, 60), (70, 56, 40))
    tent(cv, 150, 1420, c=(40, 110, 200))
    tent(cv, 930, 1420, c=(220, 120, 40))


def search_act(cv, t, d):
    rain(cv, t)
    for k in range(4):   # reporters and helpers
        x = 120 + k * 280
        bob = 6 * abs(math.sin(t * 4 + k))
        person(cv, None, x, 1700 - bob, 460, 1 if x < 540 else -1, t, rest="o", brows="worried",
               **dict(glasses=False, scarf=False, coat=[(60, 60, 70), (200, 60, 60), (40, 120, 90), (90, 90, 140)][k]))
        if k in (0, 3):
            cv.rect(x + 40, 1430 - bob, x + 110, 1480 - bob, fill=(30, 30, 30), w=3)   # camera
    o, head, r = person(cv, "OFFICER", 540, 1880 + breathe(t), 840, 0, t, arms=(talk_arm("OFFICER", t), (60, 100)),
                        rest="flat", brows="angry", **OFFICER_L)
    old_phone(cv, o[1][0], o[1][1] - 20, s=0.6)
    s = pop(t, Dg.at("OFFICER", 0, 0.5))
    if s:
        text(cv, 540, 600, "WORLD NEWS", 70 * s, color=(255, 80, 80), stroke=5, stroke_color=(255, 255, 255))


def follow_bg(cv):
    en.follow_bg(cv)


def follow_act(cv, t, d):
    follow_char(cv, t, lambda cv, t: kid(cv, "BOY", 540, 1820 + breathe(t), 900, 0, t,
                                         arms=((-120 + 10 * math.sin(t * 3), -150), (40, 90)), brows="raised", rest="grin"))


def found_bg(cv):
    ledge_bg(cv)


def found_act(cv, t, d):
    rise = ease(t / 1.4)
    o, head, r = diver(cv, "JOHN", 820, 2100 - 360 * rise, 760, -1, t, arms=((-150, -200) if Dg.speaking("JOHN", t) else (180, 200), (100, 85)),
                       rest="grin", brows="raised")
    cheer = t > Dg.at("BOY", 0) - 0.2
    for k, x in enumerate((120, 290, 460)):
        who = "BOY" if k == 1 else None
        kid(cv, who, x, 1500 + (10 * abs(math.sin(t * 8 + k)) * -1 if cheer else 0), 520, 1, t, look=BOY_L if k % 2 else BOY2_L,
            arms=((-140, -170), (-40, -10)) if cheer else ((100, 95), (80, 85)), rest="grin" if cheer else "o",
            brows="raised")
    coach(cv, 620, 1500 + breathe(t), 640, 1, t, arms=((-100, -60), (-80, -120)) if t > Dg.at("COACH", 0) - 0.2 else ((100, 95), (80, 85)),
          rest="grin")
    water(cv, 1760, t, c=(40, 80, 110, 220))
    s = pop(t, Dg.at("BOY", 0))
    if s:
        text(cv, 300, 760, "13", 200 * s, color=(255, 210, 60), stroke=8, stroke_color=(30, 30, 30))


def plan_bg(cv):
    ledge_bg(cv)


def plan_act(cv, t, d):
    diver(cv, "RICK", 820, 1500 + breathe(t), 720, -1, t, arms=(talk_arm("RICK", t, up=(-170, -200)), (100, 85)), rest="flat")
    coach(cv, 380, 1500 + breathe(t, 1), 680, 1, t, arms=((-100, -60), (-80, -120)) if Dg.speaking("COACH", t) else ((100, 95), (80, 85)),
          rest="flat", brows="worried")
    water(cv, 1760, t, c=(40, 80, 110, 220))
    s = pop(t, Dg.at("RICK", 0, 0.3))
    if s:   # map of the tunnels
        cv.rrect(200, 380, 880, 820, 30, fill=(240, 232, 210), w=6)
        pts = [(260, 760), (380, 700), (460, 740), (560, 600), (680, 640), (820, 460)]
        cv.line(pts, w=24, c=(60, 120, 180))
        cv.circle(260, 760, 22, fill=(220, 40, 40), w=3)
        text(cv, 820, 420, "EXIT", 40 * s, color=(40, 120, 60))
        text(cv, 300, 810, "YOU ARE HERE", 28 * s, color=(200, 40, 40))


def dive_bg(cv):
    cv.vgrad((0, 0, W, H), (20, 60, 90), (6, 20, 36))
    for y0, y1 in ((0, 420), (1500, 1920)):
        rnd = random.Random(y0)
        pts = [(x, (y1 if y0 == 0 else y0) + rnd.uniform(-80, 80)) for x in range(0, W + 1, 120)]
        cv.poly(([(0, y0)] + pts + [(W, y0)]) if y0 == 0 else ([(0, y1)] + pts + [(W, y1)]), fill=(40, 36, 34), w=4)


def dive_act(cv, t, d):
    x = 120 + 520 * (t / d)
    sw = math.sin(t * 6)
    cv.glow(x + 260, 900, 300, (200, 240, 255), 90)
    # the diver swims to the right, holding a boy in a full-face mask
    cv.line([(x - 260, 940 + 30 * sw), (x - 120, 920)], w=10)
    cv.line([(x - 260, 900 - 30 * sw), (x - 120, 900)], w=10)
    cv.poly([(x - 300, 950 + 30 * sw), (x - 250, 940 + 30 * sw), (x - 260, 990 + 30 * sw)], fill=(40, 40, 46), w=3)
    cv.rrect(x - 140, 870, x + 80, 950, 40, fill=(60, 70, 96), w=5)
    cv.rrect(x - 100, 820, x + 40, 860, 20, fill=(200, 200, 210), w=4)
    cv.circle(x + 120, 900, 50, fill=SKIN, w=5)
    cv.chord([x + 68, 840, x + 172, 944], 180, 360, fill=(240, 200, 40), w=4)
    cv.glow(x + 175, 870, 200, (255, 250, 200), 140)
    cv.line([(x + 60, 920), (x + 200, 1040)], w=8)
    bx = x + 160
    cv.rrect(bx - 20, 1000, bx + 200, 1080, 40, fill=JERSEY, w=5)
    cv.circle(bx + 240, 1040, 46, fill=SKIN, w=5)
    cv.ell(bx + 250, 1040, 40, 36, fill=(120, 200, 230, 160), w=4)   # full-face mask
    for k in range(6):   # bubbles
        u = ((t * 1.3 + k / 6) % 1)
        cv.circle(x + 120 + 20 * math.sin(k + t * 3), 860 - 500 * u, 10 + 4 * k % 3, fill=(200, 240, 255, 150), out=(220, 250, 255), w=2)
    text(cv, 540, 600, "BOY " + str(min(13, 1 + int(13 * t / d))) + " / 13", 64, color=(255, 230, 140), stroke=4,
         stroke_color=(10, 20, 30))


def out_bg(cv):
    day_sky(cv, ground=1400, sun=(860, 280))
    cv.poly([(0, 1400), (0, 820), (540, 700), (1080, 860), (1080, 1400)], fill=(60, 120, 70), w=5)
    cv.chord([380, 1100, 700, 1600], 180, 360, fill=(20, 18, 18), w=6)
    cv.vgrad((0, 1400, W, H), (130, 110, 70), (90, 76, 50))


def out_act(cv, t, d):
    for k in range(12):   # confetti
        u = ((t * 0.4 + k / 12) % 1)
        cv.rect(80 * k + 30, 300 + 1300 * u, 80 * k + 50, 320 + 1300 * u, fill=[(255, 80, 80), (80, 200, 255), (255, 220, 60)][k % 3], out=None)
    person(cv, "OFFICER", 200, 1860 + breathe(t), 820, 1, t, arms=((-150, -170), (-30, -10)), rest="grin", brows="raised", **OFFICER_L)
    for k, x in enumerate((540, 720, 900)):
        who = "BOY2" if k == 0 else None
        hop = 25 * abs(math.sin(t * 5 + k))
        kid(cv, who, x, 1860 - hop, 600, -1, t, look=BOY2_L if k % 2 == 0 else BOY_L,
            arms=((-140, -170), (-40, -10)), rest="grin", brows="raised")
    s = pop(t, Dg.at("OFFICER", 0, 0.4))
    if s:
        text(cv, 540, 640, "ALL SAFE!", 110 * s, color=(80, 220, 110), stroke=6, stroke_color=(255, 255, 255))


def end_bg(cv):
    en.follow_bg(cv)


def end_act(cv, t, d):
    follow_char(cv, t, lambda cv, t: coach(cv, 540, 1820 + breathe(t), 1000, 0, t,
                                           arms=((-120 + 10 * math.sin(t * 3), -150), (40, 90)), brows="raised", rest="grin"))
    comments(cv, t)


SCENES = {
    "entrance": (entrance_bg, entrance_act), "flood": (flood_bg, flood_act), "ledge": (ledge_bg, ledge_act),
    "search": (search_bg, search_act), "follow": (follow_bg, follow_act), "found": (found_bg, found_act),
    "plan": (plan_bg, plan_act), "dive": (dive_bg, dive_act), "out": (out_bg, out_act), "end": (end_bg, end_act),
}
VIG = {"follow": 0.4, "end": 0.4, "flood": 0.65, "ledge": 0.7, "found": 0.65, "plan": 0.65, "dive": 0.6}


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
