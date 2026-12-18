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
HOOK = False   # True while drawing the hook picture (no timer under the big text)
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


# ---------- people ----------
THIEF = dict(glasses=False, scarf=False, hair=False, coat=(40, 44, 54), long_coat=True)
PARTNER = dict(glasses=False, scarf=False, hair=False, coat=(86, 66, 50))
BUYER = dict(glasses=True, scarf=False, coat=(46, 48, 62), long_coat=True)
VISITOR = dict(glasses=False, scarf=True)


def person(cv, who, x, gy, h, face, t, arms=((80, 95), (100, 85)), rest="smile", **kw):
    """character() whose mouth follows this speaker's voice and who nods a little on loud syllables."""
    kw.setdefault("wink", blink(t, 2.3, (hash(str(who)) % 7) * 0.3))
    m = kw.pop("mouth", rest)
    if who and Dg.speaking(who, t):
        m = Dg.mouth(who, t, m)
        gy += Dg.nod(who, t)
    return character(cv, x, gy, h=h, face=face, arms=arms, mouth=m, **kw)


def beanie(cv, head, r, color=(30, 30, 36)):
    hx, hy = head
    cv.chord([hx - 1.02 * r, hy - 1.15 * r, hx + 1.02 * r, hy + 0.55 * r], 180, 360, fill=color, w=4)
    cv.rect(hx - 1.04 * r, hy - 0.42 * r, hx + 1.04 * r, hy - 0.18 * r, fill=tuple(c + 30 for c in color), w=4)
    cv.circle(hx, hy - 1.2 * r, 0.2 * r, fill=tuple(c + 30 for c in color), w=3)


def thief(cv, x, gy, h, face, t, **kw):
    o, head, r = person(cv, "THIEF", x, gy, h, face, t, **dict(THIEF, **kw))
    beanie(cv, head, r)
    return o, head, r


def partner(cv, x, gy, h, face, t, **kw):
    o, head, r = person(cv, "PARTNER", x, gy, h, face, t, **dict(PARTNER, **kw))
    beanie(cv, head, r, color=(120, 30, 40))
    return o, head, r


def buyer(cv, x, gy, h, face, t, **kw):
    o, head, r = person(cv, "BUYER", x, gy, h, face, t, **dict(BUYER, **kw))
    hx, hy = head
    cv.poly([(hx - 0.1 * r, hy + 1.05 * r), (hx + 0.1 * r, hy + 1.05 * r), (hx + 0.06 * r, hy + 1.9 * r),
             (hx - 0.06 * r, hy + 1.9 * r)], fill=(190, 40, 50), w=2)   # tie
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


def scream(cv, cx, cy, w=360, h=460, t=0.0, frame=(120, 86, 50)):
    """The Scream: wavy orange-red sky, blue fjord, a bridge rail and the pale screaming figure."""
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    cv.rect(x0 - 26, y0 - 26, x1 + 26, y1 + 26, fill=frame, w=6)
    sky = [(230, 110, 40), (240, 160, 60), (210, 70, 40), (245, 190, 80), (220, 100, 50)]
    nb = len(sky)
    for k, c in enumerate(sky):
        ya, yb = y0 + h * 0.5 * k / nb, y0 + h * 0.5 * (k + 1) / nb
        top = [(x0 + w * j / 20, ya + (0 if k == 0 else 10 * math.sin(j * 0.9 + k + t))) for j in range(21)]
        bot = [(x0 + w * j / 20, yb + (0 if k == nb - 1 else 10 * math.sin(j * 0.9 + k + 1 + t))) for j in range(20, -1, -1)]
        cv.poly(top + bot, fill=c, out=None)
    cv.rect(x0, y0 + h * 0.5, x1, y1, fill=(40, 70, 110), out=None)       # fjord
    for k in range(4):
        pts = [(x0 + w * 0.35 + w * 0.6 * j / 16, y0 + h * (0.55 + 0.07 * k) + 8 * math.sin(j * 0.8 + k)) for j in range(17)]
        cv.line(pts, w=4, c=(70, 110, 160))
    cv.poly([(x0, y0 + h * 0.62), (x0 + w * 0.45, y0 + h * 0.5), (x0 + w * 0.5, y1), (x0, y1)], fill=(80, 60, 40), out=None)
    cv.poly([(x0, y1), (x1, y0 + h * 0.62), (x1, y0 + h * 0.7), (x0 + w * 0.25, y1)], fill=(170, 110, 60), out=None)  # bridge
    cv.line([(x0, y1 - h * 0.12), (x1, y0 + h * 0.56)], w=5, c=(60, 40, 30))
    fx, fy = cx - w * 0.05, y1 - h * 0.18
    cv.poly([(fx - w * 0.16, y1), (fx - w * 0.1, fy), (fx + w * 0.1, fy), (fx + w * 0.16, y1)], fill=(40, 34, 40), out=None)
    hx, hy = fx, fy - h * 0.13
    cv.ell(hx, hy, w * 0.085, h * 0.12, fill=(226, 214, 170), w=3)
    for sx in (-1, 1):
        cv.ell(hx + sx * w * 0.035, hy - h * 0.02, w * 0.018, h * 0.03, fill=(40, 30, 30), out=None)
        cv.ell(hx + sx * w * 0.095, hy + h * 0.02, w * 0.03, h * 0.07, fill=(226, 214, 170), w=3)   # hands on cheeks
    cv.ell(hx, hy + h * 0.06, w * 0.02, h * 0.035, fill=(40, 30, 30), out=None)
    cv.rect(x0, y0, x1, y1, fill=None, w=5)


def museum(cv, gy, x0=60, x1=1020, top=500):
    pale = (226, 214, 190)
    cv.rect(x0, top, x1, gy, fill=pale, w=6)
    cv.poly([(x0 - 30, top), (540, top - 170), (x1 + 30, top)], fill=(214, 200, 176), w=6)
    text(cv, 540, top - 60, "NATIONAL GALLERY", 44, color=(70, 60, 50))
    for k in range(5):
        x = x0 + 90 + k * (x1 - x0 - 180) / 4
        cv.rect(x - 26, top + 20, x + 26, gy, fill=(236, 226, 204), w=4)
    for k in range(4):
        x = x0 + 190 + k * (x1 - x0 - 380) / 3
        cv.rrect(x - 50, top + 120, x + 50, top + 330, 40, fill=(60, 66, 90), w=4)


def snow(cv, t, n=40, seed=4, y1=1920):
    rnd = random.Random(seed)
    for _ in range(n):
        x0, sp, ph = rnd.uniform(0, W), rnd.uniform(60, 140), rnd.uniform(0, 30)
        y = (ph * 60 + t * sp) % y1
        cv.circle(x0 + 20 * math.sin(t + ph), y, rnd.uniform(5, 10), fill=(255, 255, 255, 200), out=None)


def ladder(cv, x0, y0, x1, y1, w=90):
    for s in (-1, 1):
        cv.line([(x0 + s * w / 2, y0), (x1 + s * w / 2, y1)], w=12, c=(150, 110, 60))
    for k in range(1, 12):
        u = k / 12
        x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        cv.line([(x - w / 2, y), (x + w / 2, y)], w=8, c=(150, 110, 60))


def wall_window(cv, cx, cy, broken=0.0):
    cv.rect(cx - 150, cy - 170, cx + 150, cy + 170, fill=(255, 230, 170) if broken else (60, 70, 100), w=10)
    if not broken:
        cv.line([(cx, cy - 170), (cx, cy + 170)], w=6)
        cv.line([(cx - 150, cy), (cx + 150, cy)], w=6)
        cv.line([(cx - 110, cy - 130), (cx - 40, cy - 60)], w=6, c=(255, 255, 255, 120))


def fireworks(cv, t, x, y, t0, col, r=160):
    u = ((t - t0) % 2.2) / 2.2
    if u > 0.8:
        return
    a = int(255 * (1 - u / 0.8))
    for k in range(14):
        ang = 2 * math.pi * k / 14
        rr = r * ease(u / 0.5)
        cv.circle(x + rr * math.cos(ang), y + rr * math.sin(ang) + 40 * u * u, 9, fill=col + (a,), out=None)


def rings(cv, cx, cy, r=70):
    cols = [(40, 110, 210), (20, 20, 20), (210, 40, 50), (240, 190, 40), (40, 160, 80)]
    pos = [(-2.2, 0), (0, 0), (2.2, 0), (-1.1, 1), (1.1, 1)]
    for (px, py), c in zip(pos, cols):
        cv.circle(cx + px * r, cy + py * r, r, fill=None, out=c, w=16)


def timer(cv, x, y, sec, s=1.0):
    cv.rrect(x - 190 * s, y - 80 * s, x + 190 * s, y + 80 * s, 26 * s, fill=(20, 20, 26), out=(240, 60, 60), w=8)
    text(cv, x, y + 4, f"00:{int(sec):02d}", 96 * s, color=(255, 80, 80))


def note_card(cv, x, y, s):
    if not s:
        return
    cv.rot_rect(x, y, 520 * s, 260 * s, -4, fill=(252, 250, 236), lw=5)
    cv.circle(x, y - 115 * s, 14 * s, fill=(210, 40, 50), w=3)
    text(cv, x, y - 40 * s, "THANKS FOR THE", 46 * s, color=(30, 30, 40))
    text(cv, x, y + 30 * s, "POOR SECURITY!", 52 * s, color=(200, 30, 40))
    text(cv, x + 160 * s, y + 90 * s, ":)", 40 * s, color=(30, 30, 40))


def gallery_bg_(cv, seed=1):
    cv.vgrad((0, 0, W, FLOOR), (186, 70, 60), (140, 50, 46))          # deep red gallery wall
    cv.rect(0, FLOOR - 40, W, FLOOR, fill=(240, 230, 210), w=4)
    floor(cv, c0=(150, 120, 90), c1=(90, 70, 54))


# ---------- scenes: (background, actors) ----------
def follow_bg(cv):
    en.follow_bg(cv)


def follow_act(cv, t, d, comments=False):
    """Sketch tips his hat and points to the subscribe button; his mouth follows the narrator's voice."""
    tip = 0.25 * max(0.0, math.sin(t * 2 * math.pi * 0.7))
    o, _, _ = en.detective(cv, 540, 1800 + breathe(t) + Dg.nod("NARRATOR", t), h=1000, face=0, hat_tilt=tip,
                           arms=((-120 + 10 * math.sin(t * 3), -150), (40, -30)),
                           mouth=Dg.mouth("NARRATOR", t, "grin"), brows="raised", wink=blink(t))
    en.hand_magnifier(cv, o[1], s=0.9)
    s = 1 + 0.05 * math.sin(t * 2 * math.pi * 1.2)
    en.subscribe_btn(cv, 470, 520, s)
    en.bell(cv, 900, 520, s=1.1, swing=18 * math.sin(t * 9) * (0.5 + 0.5 * math.sin(t * 1.3)))
    if comments:
        for (x, y, f), k in zip(((230, 760, (250, 248, 240)), (850, 820, (220, 240, 255))), (0, 1)):
            comment_bubble(cv, x, y, w=300, h=120, fill=f)
            for j in range(3):
                up = 10 * max(0, math.sin(t * 6 - j * 0.9 - k))
                cv.circle(x - 60 + j * 60, y - up, 14, fill=(120, 120, 130), out=None)


def end_act(cv, t, d):
    follow_act(cv, t, d, comments=True)


def olympics_bg(cv):
    night_sky(cv, ground=1300, moon=(860, 260), seed=4)
    mountains(cv, 1300, color=(200, 210, 230), seed=3, peaks=4)
    cv.vgrad((0, 1300, W, H), (236, 240, 248), (190, 200, 220))
    rings(cv, 540, 640, r=80)


def olympics_act(cv, t, d):
    fireworks(cv, t, 250, 330, 0.0, (255, 200, 80))
    fireworks(cv, t, 820, 420, 0.8, (120, 200, 255))
    fireworks(cv, t, 560, 260, 1.5, (255, 110, 140))
    u = (t % 3.0) / 3.0   # a ski jumper flies across
    x, y = -100 + 1300 * u, 1000 - 380 * math.sin(math.pi * u)
    cv.line([(x - 70, y + 30), (x + 70, y - 10)], w=8, c=(200, 40, 50))
    cv.line([(x - 60, y + 44), (x + 80, y + 6)], w=8, c=(200, 40, 50))
    cv.circle(x, y - 30, 20, fill=SKIN, w=4)
    cv.line([(x, y - 10), (x + 30, y + 20)], w=6)
    for k in range(9):   # cheering crowd
        hx = 60 + k * 120
        bob = 14 * abs(math.sin(t * 6 + k))
        cv.rrect(hx - 50, 1700 - bob, hx + 50, 1920, 30, fill=[(200, 50, 60), (40, 90, 180), (240, 190, 50)][k % 3], w=4)
        cv.circle(hx, 1650 - bob, 44, fill=SKIN, w=4)
        if k % 2:
            cv.line([(hx + 40, 1720 - bob), (hx + 70, 1580 - bob)], w=6)
            cv.rect(hx + 60, 1530 - bob, hx + 120, 1580 - bob, fill=(210, 40, 50), out=None)
            cv.line([(hx + 70, 1555 - bob), (hx + 110, 1555 - bob)], w=8, c=(255, 255, 255))


def museum_bg(cv):
    night_sky(cv, ground=1400, moon=(900, 200), seed=5)
    cv.glow(540, 1400, 700, (255, 150, 90), 120)
    cv.vgrad((0, 1400, W, H), (220, 226, 236), (170, 180, 200))
    museum(cv, 1400)


def museum_act(cv, t, d):
    s = pop(t, 0.35 * d, 0.4)
    if s:
        cv.glow(540, 760, 420 * s, (255, 200, 120), 140)
        scream(cv, 540, 760, 360 * s, 460 * s, t)
    snow(cv, t, 30)
    look = (0, -1)
    thief(cv, 300, 1860 + breathe(t), 820, 1, t, arms=((60, 95), (110, 85)), look=look, rest="grin")
    partner(cv, 760, 1860 + breathe(t, 1), 780, -1, t, arms=((-100, -60), (100, 85)), look=look, rest="grin")


def wall_bg(cv):
    night_sky(cv, ground=1500, moon=(880, 220), seed=6)
    cv.rect(0, 380, W, 1500, fill=(200, 188, 166), w=6)
    for k in range(10):
        cv.line([(0, 380 + k * 112), (W, 380 + k * 112)], w=3, c=(150, 140, 120))
    cv.vgrad((0, 1500, W, H), (232, 236, 244), (180, 190, 210))


def ladder_act(cv, t, d):
    wall_window(cv, 700, 720)
    ladder(cv, 420, 1720, 640, 860)
    up = ease(t / (0.85 * d))
    lx, ly = 420 + (590 - 420) * up, 1720 + (1080 - 1720) * up
    ph = math.sin(t * 8)
    thief(cv, lx, ly, 600, 1, t, arms=((-60 + 30 * ph, -60), (-80 - 30 * ph, -80)),
          legs=((60 + 25 * ph, 110), (100 - 25 * ph, 90)), rest="flat", brows="angry")
    partner(cv, 250, 1860 + breathe(t), 780, 1, t, arms=((-20, -60) if Dg.speaking("PARTNER", t) else (10, -10), (0, -20)),
            rest="grin", look=(1, -1))
    snow(cv, t, 40)


def fifty_act(cv, t, d):
    br = t > 0.12 * d
    wall_window(cv, 700, 720, broken=br)
    ladder(cv, 420, 1720, 640, 860)
    if br and t < 0.12 * d + 0.6:
        u = (t - 0.12 * d) / 0.6
        rnd = random.Random(2)
        for _ in range(16):
            a = rnd.uniform(0, 2 * math.pi)
            cv.poly([(700 + 300 * u * math.cos(a), 720 + 300 * u * math.sin(a) + 300 * u * u),
                     (720 + 300 * u * math.cos(a), 740 + 300 * u * math.sin(a) + 300 * u * u),
                     (690 + 300 * u * math.cos(a), 750 + 300 * u * math.sin(a) + 300 * u * u)], fill=(200, 230, 255), w=2)
    down = ease((t - 0.35 * d) / (0.55 * d))
    lx, ly = 590 + (470 - 590) * down, 1080 + (1720 - 1080) * down
    ph = math.sin(t * 8) * (0 < down < 1)
    o, head, r = thief(cv, lx, ly, 600, 1, t, arms=((-30, -80), (-30 - 20 * ph, 10)),
                       legs=((60 + 25 * ph, 110), (100 - 25 * ph, 90)), rest="grin", brows="angry")
    if t > 0.3 * d:
        scream(cv, o[1][0] + 110, o[1][1] - 20, 200, 250, t)
    partner(cv, 170, 1860 + breathe(t), 780, 1, t, arms=((10, -10), (0, -20)), rest="grin", look=(1, -1))
    if not HOOK:
        timer(cv, 540, 260, min(50, 50 * t / (0.95 * d)))
    snow(cv, t, 30)


def alarm_bg(cv):
    room(cv, floor_y=FLOOR, seed=8, wall0=(60, 66, 80), wall1=(96, 104, 120))
    table_desk(cv, 120, 960, 1300, 1700)


def alarm_act(cv, t, d):
    off = t > Dg.at("NARRATOR", 0, 0.8)
    ring = not off
    if ring:
        a = int(140 + 110 * math.sin(t * 14))
        cv.glow(820, 560, 380, (255, 40, 40), a)
    cv.rrect(700, 440, 940, 680, 30, fill=(50, 54, 64), w=6)
    cv.circle(820, 560, 80, fill=(255, 60, 60) if ring and math.sin(t * 14) > 0 else (110, 40, 40), w=6)
    text(cv, 820, 720, "ALARM", 50, color=(255, 255, 255) if ring else (150, 150, 160))
    if ring:
        for k in range(3):
            cv.arc(820, 560, 120 + 30 * k + 10 * math.sin(t * 12), -40, 40, w=6, c=(255, 230, 230))
            cv.arc(820, 560, 120 + 30 * k + 10 * math.sin(t * 12), 140, 220, w=6, c=(255, 230, 230))
    press = (-100, -60) if t < Dg.at("NARRATOR", 0, 0.85) and t > Dg.at("NARRATOR", 0, 0.65) else (60, 95)
    police(cv, 420, 1720 + breathe(t), h=820, face=1, sit=True, arms=(press, (120, 200)),
           mouth=Dg.mouth("GUARD", t, "flat" if not off else "smile"), brows="neutral", wink=blink(t),
           look=(1, -1) if ring else (0, 0))
    mug(cv, 260, 1290, s=0.8)
    if off and not Dg.speaking("GUARD", t):
        zzz(cv, 520, 900, s=1.0) if "zzz" in globals() else None


def note_bg(cv):
    gallery_bg_(cv)
    for x in (170, 910):
        cv.rect(x - 110, 520, x + 110, 820, fill=(90, 70, 50), w=6)
        cv.rect(x - 85, 545, x + 85, 795, fill=(120, 140, 110), w=3)
    for k in range(-2, 3):   # dashed empty spot and cut wires
        cv.rect(540 + k * 80 - 30, 430, 540 + k * 80 + 10, 440, fill=(240, 220, 200), out=None)
        cv.rect(540 + k * 80 - 30, 1000, 540 + k * 80 + 10, 1010, fill=(240, 220, 200), out=None)
    cv.line([(380, 330), (420, 430)], w=4, c=(60, 60, 60))
    cv.line([(700, 330), (660, 430)], w=4, c=(60, 60, 60))


def note_act(cv, t, d):
    s = pop(t, Dg.at("NARRATOR", 0, 0.7))
    note_card(cv, 540, 720, s)
    laugh = Dg.speaking("THIEF", t)
    thief(cv, 260, 1860 + (8 * abs(math.sin(t * 9)) if laugh else breathe(t)), 860, 1, t,
          arms=((-120, -60), (100, 85)) if laugh else ((100, 95), (80, 85)), rest="grin", brows="raised")
    if laugh:
        text(cv, 420, 920, "HA HA", 60, color=(255, 230, 120), stroke=4, stroke_color=(30, 30, 30))


def hotel_bg(cv):
    room(cv, floor_y=FLOOR, seed=11, wall0=(110, 90, 70), wall1=(160, 136, 104))
    window(cv, 380, 260, 700, 640, night=True)
    table_desk(cv, 260, 820, 1400, 1700, color=(90, 60, 40))


def buyer_act(cv, t, d):
    open_ = ease((t - Dg.at("BUYER", 0, 0.1)) / 0.5)
    thief(cv, 200, 1860 + breathe(t), 840, 1, t, arms=((-60, -100) if t > Dg.at("THIEF", 0) - 0.1 else (100, 95), (80, 85)),
          rest="grin", brows="raised")
    o, head, r = buyer(cv, 880, 1860 + breathe(t, 1), 860, -1, t, arms=((150, 110), (80, 85)), rest="smile")
    cv.rect(400, 1280, 700, 1400, fill=(50, 40, 34), w=6)          # briefcase
    if open_:
        cv.poly([(400, 1280), (700, 1280), (700 - 20 * open_, 1280 - 150 * open_), (400 + 20 * open_, 1280 - 150 * open_)],
                fill=(60, 48, 40), w=6)
        cv.glow(550, 1260, 200 * open_, (140, 255, 140), 120)
        for k in range(5):
            cv.rect(420 + k * 54, 1290, 466 + k * 54, 1340, fill=(120, 190, 110), w=3)
            text(cv, 443 + k * 54, 1316, "$", 30, color=(30, 80, 30))
    if t > Dg.at("THIEF", 0):
        s = pop(t, Dg.at("THIEF", 0))
        text(cv, 200, 820, "DEAL!", 80 * s, color=(255, 210, 60), stroke=5, stroke_color=(30, 30, 30)) if s else None


def undercover_act(cv, t, d):
    rev = t > Dg.at("BUYER", 0, 0.0) - 0.2
    o, head, r = thief(cv, 200, 1860 + (4 * math.sin(t * 30) if rev else breathe(t)), 840, 1, t,
                       arms=((-120, -150), (-60, -30)) if rev else ((100, 95), (80, 85)),
                       rest="o" if rev else "grin", brows="worried" if rev else "raised", sweat=rev)
    buyer(cv, 640, 1860 + breathe(t, 1), 860, -1, t, arms=((200, 160) if rev else (100, 95), (80, 85)),
          rest="grin" if rev else "smile", brows="angry" if rev else "neutral")
    cv.rect(400, 1280, 700, 1400, fill=(50, 40, 34), w=6)
    if rev:
        s = pop(t, Dg.at("BUYER", 0, 0.0) - 0.2)
        cv.rrect(380 - 90 * s, 960 - 60 * s, 380 + 90 * s, 960 + 60 * s, 14 * s, fill=(40, 40, 60), w=4)
        cv.circle(380, 950, 36 * s, fill=GOLD, w=3)
        text(cv, 380, 1005, "POLICE", 28 * s, color=(255, 255, 255))
        enter = ease((t - Dg.at("BUYER", 0, 0.3)) / 0.6)
        for k in range(2):
            police(cv, 1200 - 360 * enter + k * 170, 1860, h=820, face=-1, arms=((180, 200), (110, 85)), mouth="o",
                   brows="angry", wink=blink(t, 2.1, k))
        s2 = pop(t, Dg.at("BUYER", 0, 0.1))
        if s2:
            text(cv, 540, 640, "UNDERCOVER!", 90 * s2, color=(255, 210, 60), stroke=6, stroke_color=(30, 30, 30))


def home_bg(cv):
    gallery_bg_(cv)
    spotlight(cv, 540, FLOOR, top=0, w=320)


def home_act(cv, t, d):
    s = 1 if t > 0.3 else pop(t, 0.0, 0.3)
    scream(cv, 540, 720, 380 * s, 480 * s, t)
    for k in range(8):
        a = t * 1.5 + k * 0.8
        cv.circle(540 + 280 * math.cos(a), 720 + 330 * math.sin(a), 8 + 4 * math.sin(t * 6 + k), fill=(255, 240, 180), out=None)
    for k, (x, c) in enumerate(((160, (60, 110, 170)), (420, (170, 80, 120)), (680, (80, 140, 90)), (930, (200, 140, 60)))):
        clap = 30 * abs(math.sin(t * 8 + k))
        person(cv, None, x, 1880 + breathe(t, k), 640, 0 if k % 2 else (1 if x < 540 else -1), t,
               arms=((-130 + clap * 0.3, -40 - clap), (-50 - clap * 0.3, -140 + clap)), rest="grin", look=(0, -1),
               **dict(VISITOR, coat=c))


SCENES = {
    "olympics": (olympics_bg, olympics_act), "museum": (museum_bg, museum_act), "ladder": (wall_bg, ladder_act),
    "fifty": (wall_bg, fifty_act), "follow": (follow_bg, follow_act), "alarm": (alarm_bg, alarm_act),
    "note": (note_bg, note_act), "buyer": (hotel_bg, buyer_act), "undercover": (hotel_bg, undercover_act),
    "home": (home_bg, home_act), "end": (follow_bg, end_act),
}
VIG = {"follow": 0.4, "end": 0.4, "ladder": 0.55, "fifty": 0.55, "home": 0.55}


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
        HOOK = True
        key, frac = M.HOOK_SCENE
        n = next(i for i, s in enumerate(M.S, 1) if s[3] == key)
        import json
        dur = json.load(open(os.path.join(DIR, "timeline.json")))["durations"][n - 1]
        still(n, frac * dur, a[1], dur)
    elif a[0] == "still":
        still(int(a[1]), float(a[2]), a[3])
    else:
        render(int(a[0]), float(a[1]), a[2], "--fade-in" in a, "--fade-out" in a)
