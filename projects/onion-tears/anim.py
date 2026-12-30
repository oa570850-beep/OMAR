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




# ---------- Arabic daily-problems series: Sami, the narrator's end scenes ----------
SAMI_L = dict(glasses=True, scarf=True)
WALL0, WALL1 = (70, 56, 80), (120, 96, 120)


def sami(cv, x, gy, h, face, t, talk=False, **kw):
    """Sami, the series character; with talk=True his mouth follows the narrator's voice."""
    return person(cv, "NARRATOR" if talk else None, x, gy, h, face, t, **dict(SAMI_L, **kw))


def purple_room(cv, seed=1):
    room(cv, floor_y=FLOOR, seed=seed, wall0=WALL0, wall1=WALL1)


def note(cv, x, y, s=1.0, c=(255, 220, 90), double=False):
    """A music note (eighth note, or two joined notes)."""
    s *= 1.8
    if double:
        for dx in (0, 70 * s):
            cv.ell(x + dx, y, 26 * s, 19 * s, fill=c, w=4)
            cv.line([(x + dx + 22 * s, y - 4 * s), (x + dx + 22 * s, y - 110 * s)], w=7 * s)
        cv.poly([(x + 22 * s, y - 110 * s), (x + 92 * s, y - 110 * s), (x + 92 * s, y - 86 * s), (x + 22 * s, y - 86 * s)], fill=(35, 25, 22), out=None)
        return
    cv.ell(x, y, 26 * s, 19 * s, fill=c, w=4)
    cv.line([(x + 22 * s, y - 4 * s), (x + 22 * s, y - 110 * s)], w=7 * s)
    cv.line([(x + 22 * s, y - 110 * s), (x + 52 * s, y - 78 * s), (x + 50 * s, y - 50 * s)], w=7 * s)


def swirl_notes(cv, cx, cy, t, n=6, rad=260, s=0.8, alpha=1.0, speed=0.8):
    cols = [(255, 220, 90), (120, 200, 255), (255, 140, 170), (150, 230, 150)]
    for k in range(n):
        a = t * speed + k * 2 * math.pi / n
        x, y = cx + rad * math.cos(a), cy + rad * 0.45 * math.sin(a) - 30 * math.sin(t * 3 + k)
        c = cols[k % 4]
        note(cv, x, y, s * (0.8 + 0.2 * math.sin(t * 4 + k)), c + (int(255 * alpha),), double=(k % 3 == 0))


def follow_btn(cv, x, y, t, t_press):
    pressed = t > t_press
    s = 1 + 0.04 * math.sin(t * 7) if not pressed else 1.0
    if not pressed:
        cv.glow(x, y, 380, (255, 80, 110), 90)
    cv.rrect(x - 300 * s, y - 80 * s, x + 300 * s, y + 80 * s, 80 * s, fill=(120, 120, 128) if pressed else (240, 40, 80), w=6)
    text(cv, x, y + 2, "تمّت المتابعة" if pressed else "تابعني", 84 if not pressed else 56, color=(255, 255, 255))
    u = ease(clamp(t / max(0.1, t_press)))
    hx, hy = x + 420 - 200 * u, y + 220 - 180 * u
    if pressed:   # the hand moves away after the click
        v = ease(clamp((t - t_press - 0.3) / 0.5))
        hx, hy = hx + 260 * v, hy + 160 * v
    if t > t_press and t < t_press + 0.25:
        cv.glow(hx - 20, hy - 30, 120, (255, 255, 255), 160)
    cursor_hand(cv, hx, hy + (10 if abs(t - t_press) < 0.12 else 0), s=0.8)


def bubbles(cv, t, y=720, last=None):
    for (x, yy, f), k in zip(((230, y, (250, 248, 240)), (850, y + 70, (220, 240, 255))), (0, 1)):
        comment_bubble(cv, x, yy, w=300, h=120, fill=f)
        if last and k == 1:
            last(cv, x, yy)
            continue
        for j in range(3):
            up = 10 * max(0, math.sin(t * 6 - j * 0.9 - k))
            cv.circle(x - 60 + j * 60, yy - up, 14, fill=(120, 120, 130), out=None)


def follow_scene_bg(cv):
    purple_room(cv, 21)
    cv.glow(540, 520, 600, (255, 200, 150), 110)


def follow_scene_act(cv, t, d):
    follow_btn(cv, 540, 410, t, 1.4)
    bubbles(cv, t)
    sami(cv, 540, 1800, 1000, 0, t, talk=True, arms=((-140 + 12 * math.sin(t * 5), -100), (80, 90)), rest="grin", brows="raised")
    if t > 1.4:
        u = (t - 1.4) % 1.2
        for k in range(3):   # little hearts float up after the press
            heart(cv, (150, 930, 120)[k], 1100 - 300 * ((u + k * 0.3) % 1), s=0.5)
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


def big_title(cv, s, y, size, color=(255, 220, 90)):
    if size > 1:
        text(cv, 540, y, s, size, color=color, stroke=6, stroke_color=(35, 25, 22))


def friend(cv, x, gy, h, face, t, **kw):
    return person(cv, None, x, gy, h, face, t, glasses=False, scarf=False, **kw)


def card(cv, x, y, s, size=80, w=260, h=100, color=(40, 60, 140), u=1.0):
    if u > 0.05:
        cv.rrect(x - w * u, y - h * u, x + w * u, y + h * u, 36, fill=(250, 248, 240), w=6)
        text(cv, x, y + 4, s, size * u, color=color)


def grad(c0, c1):
    def bg(cv):
        cv.vgrad((0, 0, W, H), c0, c1)
        for k in range(16):
            a, b = math.radians(k * 22.5), math.radians(k * 22.5 + 10)
            cv.poly([(540, 900), (540 + 2000 * math.cos(a), 900 + 2000 * math.sin(a)),
                     (540 + 2000 * math.cos(b), 900 + 2000 * math.sin(b))], fill=(255, 255, 255, 28), out=None)
    return bg


def waves_from(cv, x, y, t, a0, a1, c, n=3, r0=60, step=260):
    for k in range(n):
        u = (t * 0.9 + k / n) % 1
        cv.arc(x, y, r0 + step * u, a0, a1, w=14, c=c)


def onion(cv, x, y, s=1.0, cut=False):
    cv.circle(x, y, 150 * s, fill=(190, 110, 180), w=9)
    if cut:
        for r, c in ((118, (250, 235, 245)), (85, (225, 190, 225)), (52, (250, 235, 245)), (22, (210, 160, 210))):
            cv.circle(x, y, r * s, fill=c, w=4)
    else:
        for k in (-1, 0, 1):
            cv.arc(x + 70 * k * s, y, 130 * s, 120 if k >= 0 else -60, 240 if k >= 0 else 60, w=5, c=(130, 60, 125))
        cv.poly([(x - 30 * s, y - 140 * s), (x, y - 230 * s), (x + 30 * s, y - 140 * s)], fill=(170, 200, 110), w=6)


def knife(cv, x, y, a):
    cv.rot_rect(x, y, 380, 70, a, (210, 215, 225), (60, 40, 40), 8)
    cv.rot_rect(x + 250 * math.cos(math.radians(a)), y + 250 * math.sin(math.radians(a)), 150, 60, a, (120, 80, 50), (60, 40, 40), 8)


def tear(cv, x, y, s=1.0):
    cv.poly([(x, y - 46 * s), (x - 22 * s, y), (x + 22 * s, y)], fill=(110, 200, 255), out=None)
    cv.circle(x, y + 6 * s, 24 * s, fill=(110, 200, 255), out=None)


def chop_act(cv, t, d):
    cry = t > d * 0.55
    o, head, r = sami(cv, 540, 1500, 800, 0, t, arms=((100, 95), (40, 20)), rest="sad" if cry else "grin",
                      brows="worried" if cry else "raised")
    cv.rect(60, 1380, 1020, 1920, fill=(150, 100, 65), w=10)
    onion(cv, 440, 1540, 1.0)
    knife(cv, 690, 1400 + 90 * abs(math.sin(t * 6)), 12)
    if cry:
        hx, hy = head
        for side in (-1, 1):
            for k in range(3):
                u = (t * 1.1 + k / 3) % 1
                tear(cv, hx + side * (0.45 * r + 150 * u), hy + 380 * u - 60 * math.sin(u * 3), 1.1)


def cells_act(cv, t, d):
    k = ease(clamp((t - d * 0.3) / 0.6))
    for i in range(4):
        for j in range(3):
            x, y = 250 + j * 290, 560 + i * 250
            dx = (55 * k) * (1 if x > 540 else -1 if x < 540 else 0)
            cv.rrect(x - 125 + dx, y - 105, x + 125 + dx, y + 105, 50, fill=(245, 220, 245), w=8)
            cv.circle(x - 40 + dx + 40 * k * math.sin(t * 3 + i), y, 34, fill=(255, 200, 50), w=5)
            cv.circle(x + 45 + dx - 40 * k * math.sin(t * 3 + j), y + 25, 30, fill=(90, 200, 120), w=5)
    if t > d * 0.2:
        knife(cv, 540, 200 + 1100 * ease(clamp((t - d * 0.2) / (d * 0.4))), 90)


def gas_act(cv, t, d):
    onion(cv, 540, 1600, 1.3, cut=True)
    for i in range(16):
        u = (t * 0.5 + i / 16) % 1
        cv.circle(540 + 200 * math.sin(i * 2.4 + u * 5) * (0.3 + u), 1450 - 850 * u, 30 + 40 * u, fill=(190, 230, 90, 150), out=None)
    sami(cv, 540, 1000, 540, 0, t, arms=((100, 95), (80, 85)), rest="o", brows="worried")


def eye(cv, x, y, s, red=0.0):
    cv.ell(x, y, 340 * s, 200 * s, fill=(255, 255, 255), w=12)
    cv.circle(x, y, 140 * s, fill=(110, 80, 60), w=8)
    cv.circle(x, y, 65 * s, fill=(20, 16, 20), out=None)
    cv.circle(x + 45 * s, y - 45 * s, 24 * s, fill=(255, 255, 255), out=None)
    if red > 0.05:
        for k in (-1, 1):
            for dy in (-60, 40):
                cv.line([(x + k * 320 * s, y + dy * s), (x + k * 240 * s, y + (dy + 20) * s), (x + k * 170 * s, y + (dy - 10) * s)],
                        w=9 * red, c=(230, 50, 60))


def nerve_act(cv, t, d):
    eye(cv, 540, 850, 1.1, clamp((t - d * 0.2) / 0.5))
    for i in range(7):
        u = (t * 0.8 + i / 7) % 1
        cv.circle(150 + 130 * i, 1500 - 500 * u, 34, fill=(190, 230, 90, 140), out=None)
    card(cv, 540, 420, "خطر", size=130, w=260, h=130, color=(190, 50, 70), u=pop(t, d * 0.55))


def wash_act(cv, t, d):
    eye(cv, 540, 850, 1.1, max(0.0, 1 - t / (d * 0.8)))
    for k in range(9):
        u = (t * 0.9 + k / 9) % 1
        tear(cv, 240 + 75 * k, 1060 + 520 * u, 1.3)
    card(cv, 540, 420, "الغسيل بدأ", size=90, w=340, h=110, color=(30, 110, 200), u=pop(t, d * 0.45))


def tips_act(cv, t, d):
    items = (("سكّينٌ حادّ", 0.2), ("بصلةٌ باردة", d * 0.4), ("نافذةٌ مفتوحة", d * 0.65))
    for i, (s, t0) in enumerate(items):
        y = 450 + 400 * i
        u = pop(t, t0)
        if u < 0.05:
            continue
        card(cv, 660, y, s, size=70, w=300, h=100, u=u)
        if i == 0:
            knife(cv, 200, y, -35)
        elif i == 1:
            onion(cv, 220, y + 20, 0.75)
            for k in range(3):
                a = k * math.pi / 3 + t
                cv.line([(330 - 45 * math.cos(a), y - 120 - 45 * math.sin(a)), (330 + 45 * math.cos(a), y - 120 + 45 * math.sin(a))], w=10, c=(200, 240, 255))
        else:
            cv.rect(90, y - 130, 340, y + 130, fill=(150, 215, 250), w=10)
            cv.line([(215, y - 130), (215, y + 130)], w=8)
            for k in range(3):
                xx = 120 + (t * 160 + k * 70) % 190
                cv.line([(xx, y - 60 + 55 * k), (xx + 60, y - 60 + 55 * k)], w=9, c=(255, 255, 255))
    sami(cv, 540, 1860, 440, 0, t, arms=((-150, -110), (80, 85)), rest="grin", brows="raised", wink=(t % 1.6) < 0.2)


def comment_act(cv, t, d):
    def q_icon(cv, x, y):
        text(cv, x, y, "؟", 70, color=(240, 80, 110))
    bubbles(cv, t, y=560, last=q_icon)
    sami(cv, 540, 1820, 1000, 0, t, talk=True, arms=((-60, -100), (80, 85)), rest="smile", brows="raised")


SCENES = {
    "chop": (grad((240, 140, 50), (140, 50, 80)), chop_act),
    "cells": (grad((100, 60, 190), (40, 24, 90)), cells_act),
    "gas": (grad((40, 170, 110), (14, 80, 80)), gas_act),
    "nerve": (grad((235, 70, 90), (110, 20, 70)), nerve_act),
    "wash": (grad((40, 110, 220), (16, 36, 100)), wash_act),
    "tips": (grad((20, 160, 170), (10, 70, 110)), tips_act),
    "comment": (grad((200, 60, 130), (80, 24, 90)), comment_act),
    "follow": (follow_scene_bg, follow_scene_act),
}
VIG = {k: 0.35 for k in SCENES}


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
