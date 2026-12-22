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
    cv.chord([hx - 0.85 * r, hy - 0.55 * r, hx + 0.85 * r, hy + 1.15 * r], 0, 180, fill=color, w=4)
    cv.ell(hx, hy + 0.5 * r, 0.25 * r, 0.12 * r, fill=(60, 30, 30), out=None)   # mouth gap


# ---------- people ----------
LOOK = {
    "IAN": dict(glasses=False, scarf=True, hair=True, coat=(70, 80, 110), long_coat=True),
    "KAY": dict(glasses=False, scarf=False, hair=False, coat=(170, 60, 80), long_coat=True),
    "GAVIN": dict(glasses=True, scarf=False, hair=True, coat=(90, 110, 80)),
    "ALAN": dict(glasses=False, scarf=True, hair=True, coat=(130, 90, 60)),
    "WATCHMAN": dict(glasses=False, scarf=False, hair=False, coat=(40, 40, 50), long_coat=True, mustache=True),
    "NEWSBOY": dict(glasses=False, scarf=True, hair=False, coat=(120, 110, 90)),
}
STONE_C = (176, 150, 120)


def student(cv, who, x, gy, h, face, t, **kw):
    o, head, r = person(cv, who, x, gy, h, face, t, **dict(LOOK[who], **kw))
    hx, hy = head
    if who == "KAY":   # long brown hair
        hc = (110, 66, 40)
        cv.chord([hx - 1.08 * r, hy - 1.12 * r, hx + 1.08 * r, hy + 0.9 * r], 180, 360, fill=hc, w=4)
        for s in (-1, 1):
            cv.rrect(hx + s * 1.02 * r - 0.28 * r, hy - 0.4 * r, hx + s * 1.02 * r + 0.28 * r, hy + 1.6 * r, 0.25 * r, fill=hc, w=4)
    if who == "WATCHMAN":   # peaked cap
        cv.chord([hx - 0.95 * r, hy - 1.35 * r, hx + 0.95 * r, hy - 0.25 * r], 180, 360, fill=(30, 30, 40), w=4)
        cv.rect(hx - 1.05 * r, hy - 0.85 * r, hx + 1.05 * r, hy - 0.7 * r, fill=(20, 20, 26), w=3)
    if who == "NEWSBOY":
        flat_cap(cv, head, r)
    return o, head, r


def flat_cap(cv, head, r, color=(110, 100, 86)):
    hx, hy = head
    cv.chord([hx - 1.0 * r, hy - 1.3 * r, hx + 1.0 * r, hy - 0.2 * r], 180, 360, fill=color, w=4)
    cv.poly([(hx, hy - 0.75 * r), (hx + 1.4 * r, hy - 0.62 * r), (hx + 0.9 * r, hy - 0.5 * r)], fill=color, w=3)


def bobby(cv, who, x, gy, h, face, t, rest="flat", **kw):
    kw.setdefault("wink", blink(t, 2.1, 0.4))
    m = kw.pop("mouth", rest)
    if Dg.speaking(who, t):
        m = Dg.mouth(who, t, m)
        gy += Dg.nod(who, t)
    return police(cv, x, gy, h=h, face=face, mouth=m, **kw)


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


def night_bg(cv, ground=1500, seed=4, snow_t=None):
    cv.vgrad((0, 0, W, ground), (10, 14, 36), (40, 46, 80))
    rnd = random.Random(seed)
    for _ in range(70):
        cv.circle(rnd.uniform(0, W), rnd.uniform(0, ground * 0.6), rnd.uniform(1.5, 3.5), fill=(255, 255, 255, rnd.randint(120, 240)), out=None)
    cv.circle(860, 230, 70, fill=(250, 246, 220), w=3)


def snow(cv, t, n=60):
    rnd = random.Random(9)
    for _ in range(n):
        x0, sp, ph = rnd.uniform(0, W), rnd.uniform(80, 160), rnd.uniform(0, H)
        y = (ph + sp * t) % H
        cv.circle(x0 + 20 * math.sin(t + ph), y, rnd.uniform(4, 9), fill=(255, 255, 255, 220), out=None)


def stone_block(cv, x, y, w=300, h=150, split=0.0, label=False):
    """The Stone of Destiny, seen from the front; split pulls the two halves apart."""
    gap = 60 * split
    for k, (x0, x1) in enumerate(((x - w / 2 - gap / 2, x - gap / 2), (x + gap / 2, x + w / 2 + gap / 2))):
        cv.rect(x0, y - h, x1, y, fill=STONE_C, w=5)
        cv.line([(x0 + 10, y - h + 30), (x1 - 10, y - h + 30)], w=2, c=(140, 116, 90))
    if split:
        cv.line([(x - gap / 2, y - h), (x - gap / 2 + 14, y - h / 2), (x - gap / 2, y)], w=5)
        cv.line([(x + gap / 2, y - h), (x + gap / 2 + 14, y - h / 2), (x + gap / 2, y)], w=5)
    for rx in (x - w / 2 + 40, x + w / 2 - 40):   # iron rings
        cv.circle(rx + (gap / 2 if rx > x else -gap / 2), y - h / 2, 18, fill=None, w=6, out=(70, 70, 76))


def gothic_interior(cv, seed=2):
    cv.vgrad((0, 0, W, H), (64, 58, 72), (28, 24, 32))
    for x in (180, 540, 900):   # tall pointed arches
        cv.poly([(x - 140, 1400), (x - 140, 600), (x, 300), (x + 140, 600), (x + 140, 1400)], fill=(44, 40, 54), w=6)
        cv.poly([(x - 60, 1000), (x - 60, 700), (x, 560), (x + 60, 700), (x + 60, 1000)], fill=(70, 90, 140), w=4)   # stained glass
        cv.line([(x, 560), (x, 1000)], w=4)
        cv.line([(x - 60, 800), (x + 60, 800)], w=4)
    cv.vgrad((0, 1400, W, H), (90, 80, 76), (50, 44, 42))
    for k in range(9):
        cv.line([(k * 135, 1400), (k * 135 - 80, H)], w=3, c=(60, 54, 50))


def coronation_chair(cv, x, gy, stone=True, s=1.0):
    wd = (140, 96, 50)
    cv.poly([(x - 150 * s, gy - 520 * s), (x, gy - 760 * s), (x + 150 * s, gy - 520 * s)], fill=wd, w=6)   # gable top
    cv.rect(x - 150 * s, gy - 520 * s, x + 150 * s, gy - 260 * s, fill=wd, w=6)
    cv.rect(x - 180 * s, gy - 260 * s, x + 180 * s, gy - 220 * s, fill=wd, w=6)   # seat
    for lx in (x - 170 * s, x + 150 * s):
        cv.rect(lx, gy - 220 * s, lx + 20 * s, gy, fill=wd, w=4)
    if stone:
        stone_block(cv, x, gy - 30 * s, w=260 * s, h=120 * s)


def lantern(cv, x, y, t):
    cv.glow(x, y, 260, (255, 210, 120), 120 + int(20 * math.sin(t * 9)))
    cv.rect(x - 26, y - 36, x + 26, y + 36, fill=(255, 220, 130), w=4)
    cv.line([(x, y - 36), (x, y - 70)], w=4)


def saltire(cv, x0, y0, x1, y1, wave=0.0):
    cv.poly([(x0, y0), (x1, y0 + wave), (x1, y1 + wave), (x0, y1)], fill=(20, 80, 170), w=5)
    cv.line([(x0 + 8, y0 + 8), (x1 - 8, y1 + wave - 8)], w=24, c=(255, 255, 255))
    cv.line([(x0 + 8, y1 - 8), (x1 - 8, y0 + wave + 8)], w=24, c=(255, 255, 255))


def old_car(cv, x, gy, s=1.0):
    c = (40, 50, 60)
    cv.rrect(x - 420 * s, gy - 300 * s, x + 420 * s, gy - 80 * s, 50 * s, fill=c, w=6)
    cv.rrect(x - 260 * s, gy - 520 * s, x + 220 * s, gy - 290 * s, 60 * s, fill=c, w=6)
    cv.rrect(x - 230 * s, gy - 490 * s, x + 190 * s, gy - 300 * s, 30 * s, fill=(70, 90, 120, 200), w=4)
    for wx in (x - 260 * s, x + 260 * s):
        cv.circle(wx, gy - 70 * s, 80 * s, fill=(26, 26, 30), w=6)
        cv.circle(wx, gy - 70 * s, 30 * s, fill=(170, 170, 176), w=3)
    cv.circle(x + 400 * s, gy - 230 * s, 26 * s, fill=(255, 240, 170), w=4)


# ---------- scenes ----------
def plan_bg(cv):
    room(cv, floor_y=FLOOR, seed=5, wall0=(120, 100, 80), wall1=(170, 140, 110), floor0=(140, 110, 84), floor1=(90, 70, 56))
    window(cv, 700, 260, 1000, 640, night=True)
    cv.rect(60, 240, 560, 900, fill=(236, 226, 196), w=6)   # map: London -> Glasgow
    cv.poly([(250, 300), (330, 320), (360, 460), (300, 560), (380, 680), (430, 840), (300, 860), (220, 760), (260, 600),
             (200, 480), (230, 360)], fill=(140, 190, 120), w=4)
    cv.circle(400, 800, 14, fill=(220, 40, 40), out=None)
    text(cv, 400, 760, "LONDON", 26, color=(60, 40, 30))
    cv.circle(270, 470, 14, fill=(30, 60, 170), out=None)
    text(cv, 270, 430, "GLASGOW", 26, color=(60, 40, 30))
    cv.rect(560, 1180, 1040, 1230, fill=(130, 90, 60), w=5)
    cv.rect(580, 1230, 610, FLOOR, fill=(110, 76, 50), w=4)
    cv.rect(990, 1230, 1020, FLOOR, fill=(110, 76, 50), w=4)


def plan_act(cv, t, d):
    u = ease(clamp((t - 0.5) / 1.5))
    if u:
        pts = [(400 - 130 * v, 800 - 330 * v - 60 * math.sin(math.pi * v)) for v in (i / 12 * u for i in range(13))]
        cv.line(pts, w=8, c=(220, 40, 40))
    o, head, r = student(cv, "IAN", 330, 1860 + breathe(t), 820, 1, t, arms=((-150, -150) if Dg.speaking("IAN", t) else (100, 95), (80, 85)),
                         rest="grin", brows="raised")
    student(cv, "KAY", 810, 1860 + breathe(t, 1), 760, -1, t, arms=((-120, -150), (-60, -30)) if t > Dg.at("KAY", 0) - 0.2 else ((100, 95), (80, 85)),
            rest="o" if t > Dg.at("KAY", 0) - 0.2 else "smile", brows="raised")


def hide_bg(cv):
    gothic_interior(cv)
    coronation_chair(cv, 540, 1420, s=0.9)


def hide_act(cv, t, d):
    lantern(cv, 890, 1180, t)
    student(cv, "WATCHMAN", 860, 1880 + breathe(t), 820, -1, t,
            arms=((-150, -170) if Dg.speaking("WATCHMAN", t) else (-40, -60), (80, 85)),
            rest="smile" if t > Dg.at("WATCHMAN", 1) - 0.2 else "flat", brows="raised" if t > Dg.at("WATCHMAN", 1) - 0.2 else "angry")
    caught = t < Dg.at("IAN", 0)
    student(cv, "IAN", 200 + (3 * math.sin(t * 30) if caught else 0), 1880, 780, 1, t,
            arms=((-120, -150), (-60, -30)) if caught else ((-60, -20), (100, 95)), rest="o" if caught else "grin",
            brows="worried", sweat=True)
    if caught:
        s = pop(t, 0.2)
        if s:
            text(cv, 200, 880, "!", 120 * s, color=(255, 220, 80), stroke=6, stroke_color=(30, 30, 30))


def breakin_bg(cv):
    night_bg(cv, ground=1500)
    cv.rect(0, 380, W, 1500, fill=(96, 92, 100), w=6)   # abbey wall
    for x in (120, 960):
        cv.poly([(x - 70, 1100), (x - 70, 720), (x, 600), (x + 70, 720), (x + 70, 1100)], fill=(60, 70, 110), w=5)
    for k in range(0, W, 80):
        cv.rect(k, 340, k + 50, 380, fill=(96, 92, 100), w=5)   # battlements
    cv.poly([(330, 1500), (330, 820), (540, 640), (750, 820), (750, 1500)], fill=(50, 40, 40), w=8)   # big doorway
    cv.vgrad((0, 1500, W, H), (210, 214, 230), (170, 176, 196))   # snowy street


def breakin_act(cv, t, d):
    t_open = Dg.at("GAVIN", 0) - 0.6
    ang = ease(clamp((t - t_open) / 0.6))
    if ang:
        cv.glow(540, 1150, 260, (255, 210, 120), int(110 * ang))
    cv.poly([(350, 1500), (350, 840), (540 - 190 * ang, 680 + 60 * ang), (540 - 190 * ang, 1500 - 40 * ang)], fill=(120, 76, 44), w=6)
    cv.poly([(730, 1500), (730, 840), (540 + 190 * ang, 680 + 60 * ang), (540 + 190 * ang, 1500 - 40 * ang)], fill=(110, 70, 40), w=6)
    student(cv, "GAVIN", 820, 1880 + breathe(t), 760, -1, t, arms=((-160, -150), (40, 90)) if ang else ((100, 95), (80, 85)),
            rest="grin" if ang else "flat", brows="raised")
    student(cv, "ALAN", 200, 1880 + breathe(t, 1), 740, 1, t, arms=((30, 40), (60, 40)), rest="flat")
    snow(cv, t)
    if ang:
        text(cv, 540, 560, "CREAK…", 60 * pop(t, t_open), color=(255, 230, 160), stroke=4, stroke_color=(30, 20, 20))


def drag_bg(cv):
    gothic_interior(cv, 3)
    coronation_chair(cv, 860, 1420, stone=False, s=0.7)


def drag_act(cv, t, d):
    t_crack = Dg.at("GAVIN", 0) - 0.3
    pull = ease(t / d)
    sx = 820 - 180 * pull
    split = ease(clamp((t - t_crack) / 0.4))
    cv.line([(sx + 130, 1620), (980, 1620)], w=4, c=(60, 40, 30, 120))   # scrape marks
    cv.rect(sx - 180, 1600, sx + 180, 1640, fill=(120, 60, 50), w=4)   # a coat under the stone
    stone_block(cv, sx, 1600, w=280, h=140, split=split)
    lean = 8 * math.sin(t * 5)
    student(cv, "ALAN", 140 - lean, 1880, 720, -1, t, arms=((40, 20), (40, 20)), rest="o", brows="worried", sweat=True)
    student(cv, "GAVIN", 360 - lean, 1880, 700, -1, t, arms=((40, 20), (40, 20)) if not split else ((-120, -150), (-60, -30)),
            rest="o", brows="worried", sweat=True)
    if split:
        text(cv, 700, 1250, "CRACK!", 120 * pop(t, t_crack), color=(255, 220, 80), stroke=7, stroke_color=(40, 20, 10))
    text(cv, 540, 470, "152 KG", 90, color=(255, 255, 255), stroke=6, stroke_color=(30, 20, 20))


def follow_bg(cv):
    en.follow_bg(cv)


def follow_act(cv, t, d):
    follow_char(cv, t, lambda cv, t: student(cv, "KAY", 540, 1820, 980, 0, t,
                                             arms=((-120 + 10 * math.sin(t * 3), -150), (40, 90)), brows="raised", rest="grin"))


def keys_bg(cv):
    cv.vgrad((0, 0, W, H), (8, 8, 14), (20, 18, 26))


def keys_act(cv, t, d):
    t_found = Dg.at("IAN", 1) - 0.3
    found = t > t_found
    lx = 540 + 260 * math.sin(t * 1.3) if not found else 640
    cv.glow(lx, 1500, 360, (255, 200, 120), 170)
    cv.ell(lx, 1620, 300, 90, fill=(70, 56, 46), out=None)
    kx, ky = 660, 1610
    if abs(lx - kx) < 300:
        cv.circle(kx, ky, 22, fill=None, w=6, out=(230, 200, 90))   # car keys
        cv.line([(kx + 20, ky), (kx + 80, ky)], w=8, c=(230, 200, 90))
        cv.line([(kx + 60, ky), (kx + 60, ky + 18)], w=6, c=(230, 200, 90))
    o, head, r = student(cv, "IAN", lx - 160, 1880 - (40 if not found else 0), 760, 1, t,
                         arms=((40, 70), (150, 170)) if found else ((70, 100), (60, 40)),
                         rest="grin" if found else "o", brows="raised" if found else "worried", sweat=not found)
    cv.line([(lx - 60, 1380), (lx - 40, 1330)], w=4, c=(240, 230, 210))   # a match
    cv.glow(lx - 40, 1320, 40, (255, 180, 60), 230)
    if found:
        s = pop(t, t_found)
        cv.glow(kx, ky, 140 * s, (255, 230, 120), 160)
        text(cv, 540, 700, "FOUND THEM!", 90 * s, color=(255, 220, 80), stroke=6, stroke_color=(30, 20, 10))
    else:
        text(cv, 540, 700, "?", 140, color=(255, 255, 255, 160))


def cop_bg(cv):
    night_bg(cv, ground=1560, seed=7)
    cv.rect(0, 560, W, 1560, fill=(60, 58, 70), out=None)
    for x in (60, 360, 660, 960):
        cv.rect(x, 700, x + 160, 900, fill=(240, 210, 120, 160), w=4)
    cv.vgrad((0, 1560, W, H), (60, 60, 66), (34, 34, 38))
    cv.line([(140, 1560), (140, 820)], w=10, c=(30, 30, 34))   # street lamp
    cv.glow(140, 800, 220, (255, 220, 150), 120)
    cv.circle(140, 800, 30, fill=(255, 236, 180), w=4)


def cop_act(cv, t, d):
    old_car(cv, 440, 1700, s=1.0)
    # Ian and Kay in the car, seen through the windows
    ok = t > Dg.at("KAY", 0) - 0.2
    student(cv, "IAN", 300, 1500, 520, 1, t, sit=True, arms=((40, 10), (60, 40)) if not ok else ((40, -40), (60, 40)), rest="o" if not ok else "grin",
            brows="worried" if not ok else "raised")
    student(cv, "KAY", 520, 1500, 520, 1, t, sit=True, arms=((-30, -60) if Dg.speaking("KAY", t) else (100, 95), (80, 85)),
            rest="grin" if ok else "o", brows="raised")
    cv.rrect(20, 1400, 860, 1620, 50, fill=(40, 50, 60), w=6)
    for wx in (180, 700):
        cv.circle(wx, 1630, 80, fill=(26, 26, 30), w=6)
        cv.circle(wx, 1630, 30, fill=(170, 170, 176), w=3)
    if ok:
        for k in range(3):
            u = ((t - Dg.at("KAY", 0)) * 0.6 + k / 3) % 1
            hx, hy, a = 420 + 60 * math.sin(k * 2 + t), 1000 - 260 * u, int(255 * (1 - u))
            cv.circle(hx - 16, hy, 20, fill=(255, 90, 120, a), out=None)
            cv.circle(hx + 16, hy, 20, fill=(255, 90, 120, a), out=None)
            cv.poly([(hx - 35, hy + 8), (hx + 35, hy + 8), (hx, hy + 48)], fill=(255, 90, 120, a), out=None)
    bobby(cv, "POLICEMAN", 950, 1880 + breathe(t), 820, -1, t, arms=((-60, -100), (80, 85)) if Dg.speaking("POLICEMAN", t) else ((40, 70), (80, 85)),
          brows="raised" if t > Dg.at("POLICEMAN", 1) - 0.2 else "angry", rest="smile" if t > Dg.at("POLICEMAN", 1) - 0.2 else "flat")
    cv.glow(760, 1200, 160, (255, 240, 180), 90)   # his torch


def news_bg(cv):
    cv.vgrad((0, 0, W, 1500), (170, 180, 196), (210, 214, 224))
    for k, x in enumerate((0, 280, 560, 840)):
        cv.rect(x, 360 - 60 * (k % 2), x + 270, 1500, fill=(150 - 10 * k, 120, 100), w=5)
        for wy in (480, 760, 1040):
            cv.rect(x + 50, wy, x + 120, wy + 120, fill=(90, 110, 140), w=4)
            cv.rect(x + 150, wy, x + 220, wy + 120, fill=(90, 110, 140), w=4)
    cv.vgrad((0, 1500, W, H), (120, 116, 110), (80, 76, 70))


def news_act(cv, t, d):
    o, head, r = student(cv, "NEWSBOY", 300, 1860 + breathe(t) - 10 * abs(math.sin(t * 4)), 800, 1, t,
                         arms=((-150, -170), (40, 20)), rest="o", brows="raised")
    x, y = 470, 1180   # the paper he holds
    cv.rect(x - 10, y - 160, x + 330, y + 260, fill=(240, 236, 222), w=5)
    text(cv, x + 160, y - 110, "DAILY NEWS", 30, color=(40, 40, 40))
    text(cv, x + 160, y - 40, "STONE", 64, color=(20, 20, 20))
    text(cv, x + 160, y + 30, "STOLEN!", 64, color=(200, 30, 30))
    for k in range(4):
        cv.line([(x + 20, y + 100 + 34 * k), (x + 300, y + 100 + 34 * k)], w=4, c=(150, 150, 150))
    t_b = Dg.at("NEWSBOY", 0, 0.55)
    if t > t_b:   # road block sign drops in
        s = pop(t, t_b)
        cv.rrect(200, 300, 880, 560, 30, fill=(200, 30, 30), w=8)
        text(cv, 540, 380, "BORDER", 90 * s, color=(255, 255, 255))
        text(cv, 540, 480, "CLOSED", 90 * s, color=(255, 255, 255))


def arbroath_bg(cv):
    cv.vgrad((0, 0, W, 1450), (150, 190, 230), (230, 236, 244))
    rc = (170, 100, 80)   # red sandstone ruins
    cv.rect(80, 300, 300, 1450, fill=rc, w=6)
    cv.rect(780, 380, 1000, 1450, fill=rc, w=6)
    cv.poly([(80, 300), (190, 180), (300, 300)], fill=rc, w=6)
    cv.circle(190, 520, 70, fill=(150, 190, 230), w=6)   # the round window of Arbroath
    cv.rect(780, 330, 840, 380, fill=rc, w=4)
    cv.vgrad((0, 1450, W, H), (110, 160, 90), (70, 110, 60))


def arbroath_act(cv, t, d):
    cv.rect(320, 1280, 760, 1460, fill=(190, 180, 170), w=6)   # altar
    s = ease(clamp(t / 1.2))
    stone_block(cv, 540, 1280 - 10, w=300, h=150)
    saltire(cv, 390, 1080 + 200 * (1 - s), 690, 1260 + 40 * (1 - s), wave=10 * math.sin(t * 2))
    cv.glow(540, 1150, 400, (255, 250, 200), 60)
    if t > 1.6:
        text(cv, 540, 820, "ARBROATH ABBEY", 66 * pop(t, 1.6), color=(255, 255, 255), stroke=6, stroke_color=(40, 30, 30))
        text(cv, 540, 900, "APRIL 1951", 46 * pop(t, 1.9), color=(255, 230, 140), stroke=4, stroke_color=(40, 30, 30))


def end_bg(cv):
    en.follow_bg(cv)


def end_act(cv, t, d):
    follow_char(cv, t, lambda cv, t: student(cv, "IAN", 540, 1820, 1000, 0, t,
                                             arms=((-120 + 10 * math.sin(t * 3), -150), (40, 90)), brows="raised", rest="grin"))
    comments(cv, t)


SCENES = {
    "plan": (plan_bg, plan_act), "hide": (hide_bg, hide_act), "breakin": (breakin_bg, breakin_act), "drag": (drag_bg, drag_act),
    "follow": (follow_bg, follow_act), "keys": (keys_bg, keys_act), "cop": (cop_bg, cop_act), "news": (news_bg, news_act),
    "arbroath": (arbroath_bg, arbroath_act), "end": (end_bg, end_act),
}
VIG = {"follow": 0.4, "end": 0.4, "hide": 0.6, "drag": 0.6, "keys": 0.75, "cop": 0.5, "breakin": 0.45}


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
