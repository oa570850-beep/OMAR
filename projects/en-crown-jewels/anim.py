"""Frame-by-frame animation of "He Stole the King's Crown" (vertical 1080x1920).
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


# ---------- people ----------
BLOOD_P = dict(glasses=False, scarf=False, mustache=True, coat=(34, 32, 40), long_coat=True)   # as a priest
BLOOD = dict(glasses=False, scarf=False, mustache=True, coat=(120, 36, 40), long_coat=True)
EDW = dict(glasses=True, scarf=False, hair=False, coat=(170, 34, 44))
WIFE = dict(glasses=False, scarf=False, hair=False, coat=(110, 70, 120), long_coat=True)
SON = dict(glasses=False, scarf=False, coat=(50, 84, 150))
KING = dict(glasses=False, scarf=False, hair=False, mustache=True, coat=(130, 24, 50), long_coat=True)
GUARD = dict(glasses=False, scarf=False, coat=(176, 36, 40))
MAN = dict(glasses=False, scarf=False, coat=(58, 58, 68), long_coat=True)


def person(cv, who, x, gy, h, face, t, arms=((80, 95), (100, 85)), rest="smile", **kw):
    """character() whose mouth follows this speaker's voice and who nods a little on loud syllables."""
    kw.setdefault("wink", blink(t, 2.3, (hash(who) % 7) * 0.3))
    m = kw.pop("mouth", rest)
    if who and Dg.speaking(who, t):
        m = Dg.mouth(who, t, m)
        gy += Dg.nod(who, t)
    return character(cv, x, gy, h=h, face=face, arms=arms, mouth=m, **kw)


def priest_hat(cv, head, r, dy=0.0, ang=0.0):
    hx, hy = head
    hy += dy
    cv.ell(hx, hy - 0.82 * r, 1.45 * r, 0.22 * r, fill=(24, 22, 26), w=4)
    cv.rrect(hx - 0.72 * r, hy - 1.55 * r, hx + 0.72 * r, hy - 0.84 * r, 0.2 * r, fill=(24, 22, 26), w=4)
    cv.rect(hx - 0.72 * r, hy - 1.0 * r, hx + 0.72 * r, hy - 0.88 * r, fill=(80, 70, 60), out=None)


def collar(cv, head, r):
    hx, hy = head
    cv.rect(hx - 0.2 * r, hy + 1.02 * r, hx - 0.02 * r, hy + 1.45 * r, fill=(250, 250, 250), w=3)
    cv.rect(hx + 0.02 * r, hy + 1.02 * r, hx + 0.2 * r, hy + 1.45 * r, fill=(250, 250, 250), w=3)


def white_fringe(cv, head, r):
    hx, hy = head
    for sx in (-1, 1):
        cv.ell(hx + sx * 0.9 * r, hy - 0.1 * r, 0.26 * r, 0.42 * r, fill=(236, 236, 240), w=3)
    cv.arc(hx - 0.3 * r, hy - 0.55 * r, 0.25 * r, 200, 300, w=4, c=(255, 255, 255))


def blood_p(cv, x, gy, h, face, t, **kw):
    o, head, r = person(cv, "BLOOD", x, gy, h, face, t, **dict(BLOOD_P, **kw))
    collar(cv, head, r)
    priest_hat(cv, head, r)
    return o, head, r


def edwards(cv, x, gy, h, face, t, **kw):
    o, head, r = person(cv, "EDWARDS", x, gy, h, face, t, **dict(EDW, **kw))
    white_fringe(cv, head, r)
    return o, head, r


def wife(cv, x, gy, h, face, t, **kw):
    o, head, r = person(cv, None, x, gy, h, face, t, **dict(WIFE, **kw))
    long_hair(cv, head, r, color=(120, 70, 40))
    return o, head, r


def king(cv, x, gy, h, face, t, **kw):
    o, head, r = person(cv, "KING", x, gy, h, face, t, **dict(KING, **kw))
    long_hair(cv, head, r, color=(40, 28, 26))
    crown(cv, head[0], head[1] - 0.78 * r, s=r / 230)
    return o, head, r


def guard(cv, x, gy, h, face, t, **kw):
    o, head, r = person(cv, None, x, gy, h, face, t, **dict(GUARD, **kw))
    hx, hy = head
    cv.rrect(hx - 0.7 * r, hy - 1.9 * r, hx + 0.7 * r, hy - 0.75 * r, 0.5 * r, fill=(30, 28, 32), w=4)   # tall black hat
    return o, head, r


# ---------- props ----------
def crown(cv, x, y, s=1.0, flat=0.0):
    """The King's crown: gold band with jewels, red velvet cap, two arches, orb and cross. flat 0..1 = squashed."""
    k = 1 - 0.72 * flat
    wd = 1 + 0.4 * flat
    bw, bh = 150 * s * wd, 54 * s
    top = y - bh - 150 * s * k
    cv.ell(x, y - bh - 40 * s * k, bw * 0.86, 70 * s * k + 6, fill=VELVET, w=4 * s + 1)
    for a in (-1, 1):
        pts = [(x + a * bw * 0.92 * math.cos(math.radians(q)), y - bh - (top - (y - bh)) * -math.sin(math.radians(q)))
               for q in range(0, 91, 10)]
        cv.oline(pts, 16 * s + 2, GOLD, ow=3)
    cv.oline([(x, y - bh), (x, top)], 14 * s + 2, GOLD, ow=3)
    cv.circle(x, top - 16 * s, 20 * s + 2, fill=GOLD, w=3)
    cv.rect(x - 5 * s, top - 70 * s * (0.6 + 0.4 * k), x + 5 * s, top - 30 * s, fill=GOLD, w=2)
    cv.rect(x - 18 * s, top - 58 * s * (0.6 + 0.4 * k), x + 18 * s, top - 48 * s * (0.6 + 0.4 * k), fill=GOLD, w=2)
    for j in range(5):   # little crosses on the band
        px = x - bw + (j + 0.5) * 2 * bw / 5
        cv.poly([(px - 18 * s, y - bh), (px, y - bh - 34 * s * k), (px + 18 * s, y - bh)], fill=GOLD, w=3)
    cv.rrect(x - bw, y - bh, x + bw, y, 10 * s, fill=GOLD, w=4 * s + 1)
    for j, c in enumerate(((210, 40, 60), (60, 110, 220), (60, 180, 110), (60, 110, 220), (210, 40, 60))):
        px = x - bw + (j + 0.5) * 2 * bw / 5
        cv.ell(px, y - bh / 2, 15 * s, 18 * s, fill=c, w=2)
    if flat > 0.3:   # dents
        for j in range(3):
            px = x - bw * 0.6 + j * bw * 0.6
            cv.line([(px, y - bh), (px + 14 * s, y - bh * 0.4), (px - 6 * s, y)], w=3, c=(120, 90, 30))


def cushion(cv, x, y, s=1.0):
    cv.rrect(x - 210 * s, y - 30 * s, x + 210 * s, y + 40 * s, 30 * s, fill=VELVET, w=4)
    for sx in (-1, 1):
        cv.circle(x + sx * 215 * s, y + 40 * s, 14 * s, fill=GOLD, w=3)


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


def hammer(cv, hand, ang, s=1.0):
    a = math.radians(ang)
    ex, ey = hand[0] + 150 * s * math.cos(a), hand[1] + 150 * s * math.sin(a)
    cv.line([(hand[0] - 20 * s * math.cos(a), hand[1] - 20 * s * math.sin(a)), (ex, ey)], w=14 * s, c=(130, 86, 50))
    cv.rot_rect(ex, ey, 110 * s, 60 * s, -math.degrees(a) + 90, fill=(90, 90, 100), lw=5)


def rope(cv, x, y0, y1, r):
    for k in range(3):
        y = y0 + (y1 - y0) * (k + 0.5) / 3
        cv.ell(x, y, r, 16, fill=None, out=(190, 150, 90), w=10)


def tag(cv, x, y, s, label, size=58, fill=(255, 196, 40)):
    """Gold name ribbon that pops in."""
    if not s:
        return
    w = len(label) * size * 0.36 + 60
    cv.rrect(x - w * s, y - 50 * s, x + w * s, y + 50 * s, 18 * s, fill=fill, w=6 * s)
    text(cv, x, y + 3, label, size * s, color=(20, 20, 24))


def stars(cv, x, y, t, r=90, n=5):
    for k in range(n):
        a = t * 4 + k * 2 * math.pi / n
        px, py = x + r * math.cos(a), y + 0.35 * r * math.sin(a)
        cv.poly([(px + 18 * math.cos(math.pi / 2 * j + (j % 2) * 0.8), py + 18 * math.sin(math.pi / 2 * j + (j % 2) * 0.8))
                 for j in range(4)], fill=(255, 230, 90), w=2)


# ---------- scenes: (background, actors) ----------
def tower_bg(cv):
    day_sky(cv, ground=1380, sun=(860, 300))
    cv.vgrad((0, 1380, W, 1520), (120, 150, 170), (90, 120, 140))      # the Thames
    for k in range(6):
        cv.line([(80 + k * 170, 1430 + (k % 2) * 40), (150 + k * 170, 1430 + (k % 2) * 40)], w=4, c=(220, 235, 245, 160))
    cv.vgrad((0, 1520, W, H), (150, 140, 110), (96, 86, 70))
    tower_of_london(cv, 540, 1390, s=1.25)


def tower_act(cv, t, d):
    s = 1.25
    flag(cv, 540 - 300 * s, 1390 - 520 * s - 300 * s + 70, t, s=0.9)
    flag(cv, 540 + 300 * s, 1390 - 520 * s - 300 * s + 70, t + 0.5, s=0.9)
    for k in range(3):   # ravens
        x = (200 + 300 * k + 60 * t) % 1200 - 60
        y = 380 + 60 * k + 20 * math.sin(t * 2 + k)
        fl = 20 * math.sin(t * 10 + k)
        cv.line([(x - 40, y - fl), (x, y), (x + 40, y - fl)], w=7, c=(30, 30, 36))
    cv.glow(540, 1200, 260 * pop(t, 0.6 * d, 0.4), (255, 220, 120), 80) if t > 0.6 * d else None
    o, head, r = edwards(cv, 800, 1840 + breathe(t), 820, -1, t, arms=((100, 95), (60, -40)), brows="raised")
    sw = 10 * math.sin(t * 5)
    for k in range(3):   # jingling keys
        cv.circle(o[1][0] + k * 14 - 14, o[1][1] - 30 + sw * (k - 1) * 0.3, 16, fill=None, out=GOLD, w=6)
    s2 = pop(t, 0.62 * d)
    if s2:
        tag(cv, 800, 820, s2, "THE OLD KEEPER", 48)


def jewel_room_bg(cv, seed=2):
    stone_wall(cv, 0, FLOOR, seed=seed)
    floor(cv)
    arch_window(cv, 160, 520, 200, 300)
    cv.glow(560, 620, 420, (255, 220, 140), 130)
    cv.rect(300, 800, 820, 900, fill=(110, 76, 50), w=6)                 # display stand
    cushion(cv, 560, 790, s=1.0)


def jewel_display(cv, t, flat=0.0, gone=False, bars_on=True):
    if not gone:
        crown(cv, 560, 760, s=1.25, flat=flat)
        for k in range(4):
            a = t * 2 + k * 1.6
            cv.circle(560 + 160 * math.cos(a), 560 + 60 * math.sin(a * 1.3), 8 + 4 * math.sin(t * 6 + k),
                      fill=(255, 255, 220, 200), out=None)
    if bars_on:
        bars(cv, 300, 380, 820, 900, n=6, c=(60, 62, 70))


def visit_bg(cv):
    jewel_room_bg(cv, 2)


def visit_act(cv, t, d):
    jewel_display(cv, t)
    stop = min(Dg.at("BLOOD", 0) - 0.4, 0.45 * d)
    edwards(cv, 860, 1840 + breathe(t), 800, -1, t, arms=((150, 100), (60, 95)), brows="raised")
    if t < stop:
        legs, arms, bob = walk(t)
        x = -200 + 520 * t / stop
        wife(cv, x - 210, 1800 + bob, 760, 1, t, arms=arms, legs=legs)
        blood_p(cv, x, 1840 + bob, 820, 1, t, arms=arms, legs=legs)
    else:
        u = t - stop
        wife(cv, 110, 1800 + breathe(t, 1), 760, 1, t, arms=((100, 100), (80, 85)))
        look = (0, -1) if t > Dg.at("BLOOD", 0) - 0.2 else (0, 0)
        arm = (-60, -100) if Dg.speaking("BLOOD", t) else (80, 95)
        blood_p(cv, 320, 1840 + breathe(t), 820, 1, t, arms=(arm, (100, 85)), brows="raised", look=look)
        if Dg.speaking("BLOOD", t) or t > Dg.at("BLOOD", 0, 1.0):
            for k in range(3):   # sparkle in his eyes
                cv.circle(320 + 90 + k * 18, 1110 - 40 * ((u * 2 + k / 3) % 1), 6, fill=(255, 230, 120), out=None)


def disguise_bg(cv):
    dark_bg(cv, (40, 34, 50), (14, 12, 20))
    spotlight(cv, 540, 1840, top=0, w=420)


def disguise_act(cv, t, d):
    t0 = Dg.at("NARRATOR", 0, 0.45)
    off = ease((t - t0) / 0.6)
    o, head, r = person(cv, "BLOOD", 540, 1850 + breathe(t), 1050, 0, t,
                        arms=((150 - 120 * off, 90 - 160 * off), (30, 85)), brows="angry" if off > 0.5 else "raised",
                        rest="grin" if off > 0.5 else "smile",
                        **dict(BLOOD_P if off < 0.5 else BLOOD, wink=off > 0.5 and Dg.speaking("BLOOD", t)))
    hx, hy = head
    if off < 1:
        priest_hat(cv, (hx - 420 * off, hy), r, dy=-500 * off * off)
    if off < 0.5:
        collar(cv, head, r)
    s = pop(t, t0 + 0.3)
    tag(cv, 540, 470, s, "COLONEL THOMAS BLOOD", 54, fill=(255, 196, 40))
    if t > Dg.at("BLOOD", 0, 0.0):
        for k in range(2):   # sly shine on the mustache
            cv.circle(hx + (k * 2 - 1) * 0.45 * r, hy + 0.42 * r, 6, fill=(255, 255, 255, 180), out=None)


def friends_bg(cv):
    jewel_room_bg(cv, 3)


def friends_act(cv, t, d):
    jewel_display(cv, t)
    laugh = 8 * abs(math.sin(t * 7)) if t < Dg.at("EDWARDS", 0) else 0
    blood_p(cv, 240, 1700 - laugh, 760, 1, t, sit=True, arms=((40, -30), (100, 85)),
            rest="grin", look=(1, -1) if (t % 3) > 2.0 else (0, 0))
    edwards(cv, 840, 1700 - laugh, 760, -1, t, sit=True, arms=((150, 200), (80, 85)), rest="grin", brows="raised")
    table(cv, 340, 740, 1500, 1760)
    mug(cv, 450, 1490, s=0.8)
    mug(cv, 630, 1490, s=0.8, color=(230, 210, 170))
    if (t % 3) > 2.0:   # Blood's eyes keep going back to the crown
        thought_bubble(cv, 300, 1000, 160, 110, (260, 1180))
        crown(cv, 300, 1040, s=0.45)
    if t > Dg.at("EDWARDS", 0):
        cv.glow(840, 1000, 140, (255, 120, 140), 70)


def trap_bg(cv):
    jewel_room_bg(cv, 4)
    cv.glow(160, 520, 300, (255, 200, 140), 120)


def trap_act(cv, t, d):
    jewel_display(cv, t, bars_on=t < 0.55 * d)
    tie = ease((t - 0.55 * d) / 0.5)
    sx = 3 * math.sin(t * 30) * tie
    o, head, r = edwards(cv, 820 + sx, 1720, 760, -1, t, sit=True, arms=((100, 95), (80, 85)) if tie else ((60, 95), (120, 85)),
                         brows="worried" if tie else "neutral", rest="o" if tie else "smile", sweat=tie > 0.5)
    if tie:
        cv.rect(760, 1400, 880, 1720, fill=None, out=None)
        rope(cv, 820, head[1] + 1.3 * r, head[1] + 1.3 * r + 260 * tie, 0.75 * r)
        cv.rect(head[0] - 0.7 * r, head[1] + 0.3 * r, head[0] + 0.7 * r, head[1] + 0.6 * r, fill=(240, 240, 230), w=3)  # gag
    enter = ease(t / (0.45 * d))
    for k, x0 in enumerate((-300, -480)):
        legs, arms, bob = walk(t + k * 0.3) if enter < 1 else (None, ((90, 85), (90, 85)), 0)
        x = x0 + (560 if k == 0 else 680) * enter
        person(cv, None, x, 1840 + bob, 760, 1, t, arms=arms, legs=legs, rest="grin", brows="angry", **MAN)
    legs, arms, bob = walk(t) if enter < 1 else (None, ((-40, -60), (90, 85)), 0)
    blood_p(cv, -160 + 600 * enter, 1860 + bob, 840, 1, t, arms=arms, legs=legs, rest="grin", brows="angry")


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


def flatten_bg(cv):
    stone_wall(cv, 0, FLOOR, seed=5)
    floor(cv)
    cv.glow(540, 900, 520, (255, 220, 140), 120)
    table(cv, 260, 820, 1250, 1500)


def flatten_act(cv, t, d):
    t_hide = Dg.at("BLOOD", 0, 0.0) - 0.3
    hits = [0.12 * d, 0.27 * d, 0.42 * d]
    nh = sum(1 for h in hits if t > h)
    flat = min(1.0, nh / 3)
    ph = (t - 0.04 * d) % (0.15 * d) / (0.15 * d)
    swing = -150 + 120 * (1 - abs(1 - 2 * ph)) if t < hits[-1] + 0.1 else -60
    hide = ease((t - t_hide) / 0.5)
    o, head, r = person(cv, "BLOOD", 540, 1860 + breathe(t), 900, 0, t,
                        arms=((swing, swing + 30), (40 + 80 * hide, 120 - 40 * hide)), rest="grin", brows="angry", **BLOOD)
    hammer(cv, o[0], swing + 30, s=1.1)
    cx = 600 - 60 * hide
    cy = 1250 + 120 * hide
    if hide < 1:
        crown(cv, cx, cy, s=1.0 * (1 - 0.5 * hide), flat=flat)
    else:
        cv.ell(560, 1420, 120, 40, fill=GOLD, w=4)     # a gold edge sticks out of his coat
    for h in hits:
        if 0 < t - h < 0.35:
            u = (t - h) / 0.35
            shout(cv, 640, 1090, 120 * (0.6 + 0.4 * u), "BONK!", size=50, seed=int(h * 10))
            stars(cv, 600, 1150, t, r=140)
    for k in range(2):   # the second man saws the sceptre in the corner
        pass
    sw = 40 * math.sin(t * 14)
    person(cv, None, 900, 1840, 700, -1, t, arms=((150 + sw * 0.3, 180 + sw * 0.3), (110, 160)), rest="grin", **MAN)
    cv.line([(760, 1430), (1010, 1360)], w=16, c=GOLD)
    cv.circle(1010, 1360, 22, fill=GOLD, w=3)
    cv.line([(840 + sw, 1340), (880 + sw, 1450)], w=8, c=(160, 160, 170))


def son_bg(cv):
    stone_wall(cv, 0, FLOOR, seed=6)
    floor(cv)
    door_light(cv, 700, 560, 960, FLOOR)


def son_act(cv, t, d):
    t_in = 0.15 * d
    enter = ease((t - t_in) / 0.6)
    froze = t > t_in + 0.3
    o, head, r = person(cv, "BLOOD", 300, 1860, 900, 1 if not froze else 1, t,
                        arms=((70, 110), (110, 70)) if not froze else ((-110, -150), (-70, -30)),
                        rest="o" if froze else "grin", brows="worried" if froze else "neutral", sweat=froze,
                        look=(1, 0), **BLOOD)
    cv.ell(300, 1420, 110, 36, fill=GOLD, w=4)
    if t > t_in:
        talking = Dg.speaking("SON", t)
        arm = (-170, -175) if talking else (180, 160)
        person(cv, "SON", 1140 - 300 * enter, 1840, 860, -1, t, arms=(arm, (110, 85)), rest="o", brows="angry", **SON)
        s = pop(t, Dg.at("SON", 0))
        if s:
            shout(cv, 820, 620, 180 * s, "THIEF!", size=66)
    if froze:
        s = pop(t, t_in + 0.3)
        text(cv, 300, 760, "!", 200 * s, color=RED_, stroke=6, stroke_color=(255, 255, 255))


def caught_bg(cv):
    day_sky(cv, ground=1380, sun=(200, 280))
    tower_of_london(cv, 760, 1380, s=0.8)
    cv.vgrad((0, 1380, W, H), (170, 160, 130), (110, 100, 84))


def caught_act(cv, t, d):
    t_c = Dg.at("NARRATOR", 0, 0.75)
    if t < t_c:
        legs, arms, bob = walk(t, rate=2.6, amp=38, arm=40)
        u = t / t_c
        bx = 200 + 340 * u
        o, head, r = person(cv, "BLOOD", bx, 1820 + bob, 860, 1, t, arms=((-150, -170), arms[1]), legs=legs, rest="grin", **BLOOD)
        crown(cv, o[0][0], o[0][1] - 10, s=0.55, flat=1.0)
        for k in range(2):
            l2, a2, b2 = walk(t + 0.2 * k, rate=2.6, amp=38, arm=40)
            guard(cv, bx - 380 - 220 * k + 120 * u, 1830 + b2, 840, 1, t, arms=((0, 0), a2[1]), legs=l2, rest="o", brows="angry")
        motion_lines(cv, bx - 200, 1300, n=3, dx=60)
    else:
        u = t - t_c
        drop = ease(u / 0.5)
        o, head, r = person(cv, "BLOOD", 560, 1840 + breathe(t), 860, -1, t, arms=((-60, -100), (110, 100)),
                            rest="grin", brows="raised", **BLOOD)
        guard(cv, 300, 1840, 840, 1, t, arms=((-10, -20), (20, 10)), brows="angry", rest="flat")
        guard(cv, 820, 1840, 840, -1, t, arms=((170, 200), (160, 190)), brows="angry", rest="flat")
        crown(cv, 680 + 120 * drop, 1180 + 520 * drop, s=0.55, flat=1.0)
        if Dg.speaking("BLOOD", t):
            stars(cv, 560, 840, t, r=110, n=4)


def king_bg(cv):
    curtains(cv, 1.0, color=(150, 26, 46))
    cv.glow(540, 800, 520, (255, 220, 140), 110)
    floor(cv, c0=(150, 40, 50), c1=(90, 20, 30))
    cv.rect(620, 760, 1000, 1700, fill=(200, 160, 70), w=6)        # throne
    cv.rect(650, 800, 970, 1380, fill=(150, 24, 44), w=4)
    cv.circle(810, 740, 60, fill=GOLD, w=5)


def king_act(cv, t, d):
    free = t > Dg.at("NARRATOR", 0, 0.62)
    laugh = Dg.speaking("KING", t)
    king(cv, 810, 1640 + (6 * abs(math.sin(t * 9)) if laugh else breathe(t)), 820, -1, t, sit=True,
         arms=((200, 160), (60, -30)) if laugh else ((150, 100), (80, 85)), rest="grin" if free else "flat",
         brows="raised" if free else "angry")
    bow = 0 if free else 1
    person(cv, "BLOOD", 280, 1850 + 20 * bow, 860, 1, t, arms=((100, 100), (80, 85)) if bow else ((-40, -100), (100, 85)),
           rest="grin" if free else "flat", brows="raised" if free else "worried", **BLOOD)
    if free:
        s = pop(t, Dg.at("NARRATOR", 0, 0.66))
        cv.rot_rect(300, 560, 360 * max(s, 0.01), 200 * max(s, 0.01), -6, fill=(244, 230, 190), lw=5)
        if s:
            text(cv, 300, 535, "LAND", 64 * s, color=(30, 30, 30))
            text(cv, 300, 600, "IN IRELAND", 40 * s, color=RED_)
        s2 = pop(t, Dg.at("NARRATOR", 0, 0.85))
        if s2:
            money_bag(cv, 480, 1520, s=0.9 * s2)


SCENES = {
    "tower": (tower_bg, tower_act), "visit": (visit_bg, visit_act), "disguise": (disguise_bg, disguise_act),
    "friends": (friends_bg, friends_act), "trap": (trap_bg, trap_act), "follow": (follow_bg, follow_act),
    "flatten": (flatten_bg, flatten_act), "son": (son_bg, son_act), "caught": (caught_bg, caught_act),
    "king": (king_bg, king_act), "end": (follow_bg, end_act),
}
VIG = {"disguise": 0.6, "follow": 0.4, "end": 0.4, "king": 0.45}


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
