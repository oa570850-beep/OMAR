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


FOOD = [(230, 120, 60), (240, 200, 80), (130, 190, 90), (200, 80, 80), (250, 160, 120), (170, 120, 80)]


def menu_card(cv, x0, y0, x1, y1, rows=10, flip=0.0):
    cv.rrect(x0, y0, x1, y1, 24, fill=(250, 244, 226), w=6)
    text(cv, (x0 + x1) / 2, y0 + 60, "قائمة الطعام", 50, color=(150, 60, 40))
    rnd = random.Random(int(flip * 7) + 3)
    rh = (y1 - y0 - 130) / rows
    for k in range(rows):
        y = y0 + 120 + k * rh
        cv.circle(x1 - 50, y + rh / 2, rh * 0.32, fill=FOOD[(k + int(flip * 3)) % 6], w=3)
        cv.line([(x0 + 40, y + rh / 2), (x1 - 100 - rnd.uniform(0, 120), y + rh / 2)], w=6, c=(150, 140, 120))


def jar(cv, x, y, s=1.0, c=(200, 60, 80)):
    cv.rrect(x - 40 * s, y - 100 * s, x + 40 * s, y, 14 * s, fill=c, w=4)
    cv.rect(x - 44 * s, y - 124 * s, x + 44 * s, y - 100 * s, fill=(240, 236, 220), w=4)
    cv.rect(x - 30 * s, y - 70 * s, x + 30 * s, y - 36 * s, fill=(250, 248, 240), out=None)


def shelf_jars(cv, n, x0, x1, y0, rows, t, s):
    cols = [(200, 60, 80), (240, 150, 40), (130, 60, 140), (220, 90, 120), (110, 170, 70), (240, 200, 60)]
    per = math.ceil(n / rows)
    k = 0
    for r in range(rows):
        cv.rect(x0 - 20, y0 + r * 170 * s + 4, x1 + 20, y0 + r * 170 * s + 24, fill=(130, 90, 60), w=4)
        for c in range(per):
            if k >= n:
                break
            u = pop(t, 0.1 + 0.03 * k)
            if u:
                x = x0 + (c + 0.5) * (x1 - x0) / per
                jar(cv, x, y0 + r * 170 * s, s * u, cols[k % 6])
            k += 1


def cart_meter(cv, x, y, pct, t, t0):
    u = ease(clamp((t - t0) / 1.0))
    v = pct * u
    cv.rrect(x - 380, y - 60, x + 380, y + 60, 30, fill=(40, 30, 60), w=5)
    cv.rrect(x - 374, y - 54, x - 374 + 748 * v / 100, y + 54, 26, fill=(120, 220, 140) if pct > 10 else (240, 90, 90), out=None)
    text(cv, x, y + 4, f"{int(round(v))}٪ اشتروا", 56, color=(255, 255, 255))


def timer_ring(cv, x, y, r, frac):
    cv.circle(x, y, r, fill=(250, 248, 240), w=8)
    if frac > 0.005:
        cv.arc(x, y, r * 0.62, -90, -90 + 360 * frac, w=int(r * 0.6), c=(240, 90, 90, 200))
    cv.circle(x, y, r * 0.1, fill=(35, 25, 22), out=None)
    cv.rect(x - 20, y - r - 40, x + 20, y - r, fill=(120, 120, 130), w=4)


# ---------- scenes ----------
def menu_bg(cv):
    purple_room(cv, 13)
    table(cv, 60, 1020, 1350, FLOOR)


def menu_act(cv, t, d):
    flip = t * 0.9
    menu_card(cv, 140, 540, 940, 1260, rows=8, flip=flip)
    if (t % 1.1) < 0.25:   # turning a page
        cv.poly([(940, 540), (940 - 600 * ((t % 1.1) / 0.25), 560), (940 - 600 * ((t % 1.1) / 0.25), 1240), (940, 1260)],
                fill=(240, 232, 210), w=4)
    o, head, r = sami(cv, 540, 1900 + breathe(t), 820, 0, t, arms=((-40, -20), (-40, -20)), rest="o", brows="worried",
                      look=(math.sin(t * 3), -1), sweat=t > 2)
    question(cv, 880, 1500, 1.0 + 0.1 * math.sin(t * 5))
    text(cv, 820, 1700, "٥٠ طبقًا", 70 * pop(t, 0.1), color=(255, 220, 90), stroke=5, stroke_color=(35, 25, 22))


def movie_bg(cv):
    cv.vgrad((0, 0, W, H), (24, 20, 40), (12, 10, 20))


def movie_act(cv, t, d):
    cv.rrect(80, 250, 1000, 860, 20, fill=(20, 20, 26), w=10)
    off = (t * 220) % 200
    for r in range(4):
        for c in range(5):
            x, y = 120 + c * 176, 300 + r * 200 - off
            if 270 < y < 800:
                cv.rect(x, y, x + 150, y + 170, fill=FOOD[(r * 5 + c + int(t * 1.1)) % 6], w=3)
    cv.glow(540, 560, 500, (120, 160, 255), 60)
    sleep = t > d * 0.62
    o, head, r = sami(cv, 540, 1830 if not sleep else 1850, 820, 0, t, arms=((40, 20), (80, 85)),
                      rest="flat" if not sleep else "o", brows="worried", wink=1.0 if sleep else None)
    if sleep:
        hx, hy = head
        zzz(cv, hx + r * 1.2, hy - r * 1.4, s=1.0)


def overload_bg(cv):
    cv.vgrad((0, 0, W, H), (40, 30, 70), (20, 16, 36))


def overload_act(cv, t, d):
    n = 3 + int(26 * clamp(t / (d * 0.7)))
    rnd = random.Random(4)
    for k in range(n):
        x, y = rnd.uniform(120, 960), rnd.uniform(260, 1100)
        cv.rrect(x - 60, y - 40, x + 60, y + 40, 16, fill=FOOD[k % 6] + (230,), w=3)
    brain(cv, 540, 1380, s=1.1, glow=(255, 90, 90) if n > 20 else None)
    if n > 20:
        for k in range(6):
            spark(cv, 540 + 240 * math.cos(k + t * 4), 1380 + 160 * math.sin(k + t * 4), s=0.6, c=(255, 200, 90), seed=k)
        text(cv, 540, 1680, "صعب القرار", 80, color=(255, 120, 120), stroke=5, stroke_color=(35, 25, 22))


def store_bg(cv):
    purple_room(cv, 15)


def jam24_act(cv, t, d):
    shelf_jars(cv, 24, 120, 960, 470, 3, t, 0.95)
    sami(cv, 220, 1880, 700, 1, t, arms=((40, 20), (80, 85)), rest="o", brows="worried", look=(1, -1))
    cart_meter(cv, 540, 1080, 3, t, d * 0.55)


def jam6_act(cv, t, d):
    shelf_jars(cv, 6, 220, 860, 600, 1, t, 1.5)
    happy = t > d * 0.3
    sami(cv, 220, 1880, 700, 1, t, arms=((-150, -170), (80, 85)) if happy else ((40, 20), (80, 85)), rest="grin" if happy else "smile",
         brows="raised")
    cart_meter(cv, 540, 1080, 30, t, d * 0.25)
    if t > d * 0.6:
        text(cv, 540, 860, "١٠ أضعاف", 120 * pop(t, d * 0.6), color=(255, 220, 90), stroke=7, stroke_color=(35, 25, 22))


def three_act(cv, t, d):
    tip_badge(cv, 160, 330, "١", r=80)
    menu_card(cv, 90, 420, 730, 1220, rows=8)
    kill = int(clamp((t - 0.6) / (d * 0.6)) * 5)
    rh = (1220 - 420 - 130) / 8
    keep = (1, 4, 6)
    j = 0
    for k in range(8):
        y = 420 + 120 + k * rh + rh / 2
        if k in keep:
            if t > d * 0.75:
                cv.circle(120, y, 22, fill=(120, 220, 140), w=3)
        else:
            if j < kill:
                cv.line([(120, y), (700, y)], w=12, c=(220, 60, 60))
            j += 1
    sami(cv, 900, 1900, 760, -1, t, arms=((-60, -100), (80, 85)), rest="smile", brows="raised")


def timer_bg(cv):
    purple_room(cv, 16)


def timer_act(cv, t, d):
    tip_badge(cv, 160, 330, "٢", r=80)
    frac = clamp(t / (d - 0.6))
    timer_ring(cv, 540, 720, 300, frac)
    secs = int(120 * (1 - frac))
    text(cv, 540, 1120, f"{secs // 60}:{secs % 60:02d}", 110, color=(255, 255, 255), stroke=5, stroke_color=(35, 25, 22))
    done = frac >= 1
    sami(cv, 540, 1900, 700, 0, t, arms=((-150, -170), (80, 85)) if done else ((100, 95), (80, 85)), rest="grin" if done else "smile",
         brows="raised")
    if done:
        text(cv, 540, 1250, "قرّرت", 80, color=(120, 220, 140), stroke=5, stroke_color=(35, 25, 22))


def good_bg(cv):
    purple_room(cv, 17)


def good_act(cv, t, d):
    tip_badge(cv, 160, 330, "٣", r=80)
    # left: chasing the perfect choice (a star that keeps running away)
    sx = 300 + 60 * math.sin(t * 4)
    cv.poly([(sx + 120 * math.cos(math.pi / 2 + k * math.pi * 4 / 5), 600 - 120 * math.sin(math.pi / 2 + k * math.pi * 4 / 5)) for k in range(5)],
            fill=(255, 220, 90), w=4)
    text(cv, 300, 760, "مثالي؟", 56, color=(200, 200, 210))
    big_x(cv, 300, 600, 120 * pop(t, 1.2))
    # right: good enough
    s = pop(t, 2.2)
    if s:
        cv.circle(780, 600, 120 * s, fill=(120, 220, 140), w=5)
        cv.line([(730, 600), (770, 650), (840, 550)], w=int(20 * s) + 1, c=(255, 255, 255))
        text(cv, 780, 760, "جيّدٌ بما يكفي", 52 * s, color=(120, 220, 140))
    sami(cv, 540, 1900 + breathe(t), 820, 0, t, arms=((-150, -160), (80, 85)) if t > 2.2 else ((100, 95), (80, 85)),
         rest="grin" if t > 2.2 else "flat", brows="raised")


def comment_bg(cv):
    purple_room(cv, 18)


def comment_act(cv, t, d):
    def q_icon(cv, x, y):
        text(cv, x, y, "؟ ؟", 60, color=(240, 80, 110))
    bubbles(cv, t, y=560, last=q_icon)
    sami(cv, 540, 1820, 1000, 0, t, talk=True, arms=((-60, -100), (80, 85)), rest="smile", brows="raised")


SCENES = {
    "menu": (menu_bg, menu_act), "movie": (movie_bg, movie_act), "overload": (overload_bg, overload_act),
    "jam24": (store_bg, jam24_act), "jam6": (store_bg, jam6_act), "three": (store_bg, three_act), "timer": (timer_bg, timer_act),
    "good": (good_bg, good_act), "comment": (comment_bg, comment_act), "follow": (follow_scene_bg, follow_scene_act),
}
VIG = {"movie": 0.6, "overload": 0.5, "follow": 0.35, "comment": 0.35}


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
