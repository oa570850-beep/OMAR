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


def cone(cv, x, y, s=1.0, c=(255, 150, 180)):
    cv.poly([(x - 90 * s, y), (x + 90 * s, y), (x, y + 260 * s)], fill=(230, 170, 90), w=7)
    for k in (-1, 0, 1):
        cv.line([(x - 60 * s, y + (60 + 45 * k) * s), (x + 40 * s, y + (110 + 45 * k) * s)], w=4, c=(170, 115, 55))
    cv.circle(x, y - 40 * s, 100 * s, fill=c, w=7)
    cv.circle(x, y - 160 * s, 74 * s, fill=(255, 244, 210), w=7)


def bolt(cv, x, y, s=1.0, c=(255, 220, 40)):
    cv.poly([(x, y - 110 * s), (x - 60 * s, y + 20 * s), (x - 5 * s, y + 10 * s), (x - 30 * s, y + 120 * s),
             (x + 65 * s, y - 25 * s), (x + 10 * s, y - 15 * s), (x + 40 * s, y - 110 * s)], fill=c, w=6)


def profile(cv, cold=True, pain=0.0, warm=False):
    cv.circle(520, 950, 390, fill=(255, 222, 196), w=10)
    cv.circle(680, 830, 28, fill=(40, 30, 30), out=None)
    cv.poly([(895, 880), (990, 990), (890, 1010)], fill=(255, 222, 196), w=8)
    cv.chord([530, 1000, 900, 1220], 0, 180, fill=(90, 40, 50), w=8)
    cv.line([(535, 1110), (895, 1110)], w=26, c=(255, 120, 60) if warm else (90, 190, 255) if cold else (230, 120, 140))
    if pain > 0:
        cv.glow(720, 690, 230 * pain, (255, 40, 40), 220)
        bolt(cv, 720, 690, 1.1 * pain)


def bite_act(cv, t, d):
    hurt = t > d * 0.55
    o, head, r = sami(cv, 430, 1860, 940, 1, t, arms=((100, 95), (80, 85)) if not hurt else ((-140, -90), (-40, -90)),
                      rest="o" if hurt else "grin", brows="worried" if hurt else "raised", sweat=hurt)
    if not hurt:
        cone(cv, 820, 1180 - 40 * abs(math.sin(t * 5)), 1.1)
    else:
        hx, hy = head
        for k, dx in enumerate((-260, 0, 260)):
            bolt(cv, hx + dx + 12 * math.sin(t * 30 + k), hy - 300 + abs(dx) * 0.3, 0.9 * pop(t, d * 0.55))
        card(cv, 540, 430, "آآآه", size=140, w=300, h=130, color=(190, 50, 70), u=pop(t, d * 0.55))


def palate_act(cv, t, d):
    profile(cv)
    if t < d * 0.6:
        cone(cv, 900, 1330, 0.7)
    u = pop(t, d * 0.55)
    card(cv, 540, 1560, "سقف الفم", size=90, w=320, h=100, color=(30, 110, 200), u=u)
    if u > 0.3:
        cv.line([(600, 1455), (700, 1150)], w=14, c=(255, 255, 255))


def vessel_act(cv, t, d):
    wide_ = t > d * 0.55
    h = 70 if not wide_ else 70 + 200 * ease(clamp((t - d * 0.55) / 0.5))
    if not wide_:
        h = 190 - 120 * ease(clamp(t / (d * 0.4)))
    cv.rrect(60, 950 - h, 1020, 950 + h, min(h, 80), fill=(220, 60, 70), w=12)
    for k in range(7):
        x = 100 + (t * 260 + k * 140) % 880
        cv.ell(x, 950 + (k % 3 - 1) * h * 0.5, 40, min(30, h * 0.35), fill=(150, 20, 40), w=4)
    card(cv, 540, 480, "تتّسع" if wide_ else "تنقبض", size=120, w=320, h=130, color=(190, 50, 70) if wide_ else (30, 110, 200),
         u=pop(t, d * 0.55 if wide_ else 0.2))
    sami(cv, 540, 1860, 520, 0, t, arms=((100, 95), (80, 85)), rest="o", brows="raised", look=(0, -1))


def nerve_act(cv, t, d):
    brain(cv, 540, 600, s=0.9, glow=(255, 110, 110))
    pts = [(330, 1500), (420, 1300), (520, 1200), (500, 1000), (540, 760)]
    cv.line(pts, w=34, c=(255, 200, 60))
    u = (t * 0.9) % 1
    i = min(3, int(u * 4))
    f = u * 4 - i
    x, y = (pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f)
    cv.glow(x, y, 150, (255, 255, 200), 230)
    bolt(cv, x, y, 0.8)
    cv.circle(320, 1540, 90, fill=(90, 190, 255), w=8)
    card(cv, 790, 1450, "ألم", size=110, w=200, h=110, color=(190, 50, 70), u=pop(t, d * 0.5))


def wrong_act(cv, t, d):
    moved = t > d * 0.55
    profile(cv, pain=pop(t, d * 0.55))
    card(cv, 300, 1560, "البرد هنا", size=68, w=240, h=85, color=(30, 110, 200), u=pop(t, 0.3))
    card(cv, 780, 430, "الألم هنا", size=68, w=240, h=85, color=(190, 50, 70), u=pop(t, d * 0.55))


def warm_act(cv, t, d):
    profile(cv, cold=False, warm=True)
    cv.glow(700, 1110, 200, (255, 140, 60), 170)
    card(cv, 540, 430, "لسانك إلى أعلى", size=80, w=400, h=100, color=(200, 90, 20), u=pop(t, 0.3))
    if t > d * 0.55:
        u = pop(t, d * 0.55)
        cv.rrect(820, 1450, 820 + 180 * u, 1450 + 230 * u, 30, fill=(255, 190, 120), w=8)
        for k in range(3):
            waves_from(cv, 870 + 40 * k, 1440, t + k, 250, 290, (255, 255, 255), n=2, r0=20, step=90)


def slow_act(cv, t, d):
    sami(cv, 360, 1860, 900, 1, t, arms=((100, 95), (-10, -60)), rest="grin", brows="raised", wink=(t % 1.5) < 0.2)
    cone(cv, 790, 1180 + 14 * math.sin(t * 2), 1.0)
    for k in range(4):
        heart(cv, 650 + 90 * k, 800 - 220 * ((t * 0.4 + k / 4) % 1), s=0.5)
    card(cv, 540, 450, "على مهل", size=120, w=340, h=120, color=(30, 130, 70), u=pop(t, 0.3))


def comment_act(cv, t, d):
    def q_icon(cv, x, y):
        text(cv, x, y, "؟", 70, color=(240, 80, 110))
    bubbles(cv, t, y=560, last=q_icon)
    sami(cv, 540, 1820, 1000, 0, t, talk=True, arms=((-60, -100), (80, 85)), rest="smile", brows="raised")


SCENES = {
    "bite": (grad((40, 110, 220), (16, 36, 100)), bite_act),
    "palate": (grad((20, 160, 170), (10, 70, 110)), palate_act),
    "vessel": (grad((100, 60, 190), (40, 24, 90)), vessel_act),
    "nerve": (grad((200, 60, 130), (80, 24, 90)), nerve_act),
    "wrong": (grad((240, 140, 50), (140, 50, 80)), wrong_act),
    "warm": (grad((235, 70, 90), (110, 20, 70)), warm_act),
    "slow": (grad((40, 170, 110), (14, 80, 80)), slow_act),
    "comment": (grad((40, 110, 220), (16, 36, 100)), comment_act),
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
