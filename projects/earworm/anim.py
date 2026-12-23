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
# ---------- people ----------
# Sami is drawn with sami() from the Arabic common part.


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


def worm(cv, x, y, t, s=1.0):
    """A friendly green worm wearing headphones, wiggling to the beat."""
    pts = []
    for k in range(7):
        px = x - 230 * s + k * 70 * s
        py = y + 40 * s * math.sin(t * 6 - k * 0.8)
        pts.append((px, py))
    for k, (px, py) in enumerate(pts[:-1]):
        cv.circle(px, py, (44 - 2 * k) * s, fill=(130, 200, 90), w=5)
    hx, hy = pts[-1]
    cv.circle(hx, hy - 20 * s, 70 * s, fill=(150, 215, 100), w=6)
    for dx in (-22, 22):
        cv.circle(hx + dx * s, hy - 30 * s, 13 * s, fill=(255, 255, 255), w=3)
        cv.circle(hx + dx * s + 3 * s, hy - 28 * s, 6 * s, fill=(30, 30, 30), out=None)
    cv.arc(hx, hy - 8 * s, 28 * s, 20, 160, w=5 * s)
    cv.arc(hx, hy - 30 * s, 82 * s, 200, 340, w=12 * s, c=(40, 40, 50))   # headphones
    for dx in (-80, 80):
        cv.rrect(hx + dx * s - 20 * s, hy - 60 * s, hx + dx * s + 20 * s, hy + 10 * s, 12 * s, fill=(230, 60, 80), w=4)


def staff_bar(cv, x0, y0, w, k_done, k_all=8, c=(255, 220, 90)):
    """A strip of sheet music with k_done of k_all notes written in."""
    for j in range(5):
        cv.line([(x0, y0 + j * 22), (x0 + w, y0 + j * 22)], w=3, c=(250, 248, 240))
    for k in range(k_all):
        nx = x0 + 50 + k * (w - 80) / (k_all - 1)
        ny = y0 + 88 - 12 * ((k * 3) % 7)
        if k < k_done:
            note(cv, nx, ny, 0.55, c)
        else:
            cv.circle(nx, ny, 14, fill=None, w=3, out=(250, 248, 240, 120))


def gum_pack(cv, x, y, s=1.0):
    cv.rrect(x - 110 * s, y - 60 * s, x + 110 * s, y + 60 * s, 18 * s, fill=(90, 200, 220), w=5)
    cv.rect(x - 110 * s, y - 20 * s, x + 110 * s, y + 20 * s, fill=(250, 250, 250), out=None)
    text(cv, x, y + 2 * s, "علكة", 36 * s, color=(40, 120, 160))


def crossword(cv, x0, y0, n=5, cell=90, filled=0):
    letters = "سامرنجملكتبحلوةقمردرسعلم"
    k = 0
    for r in range(n):
        for c in range(n):
            black = (r * 3 + c * 2) % 5 == 0
            x, y = x0 + c * cell, y0 + r * cell
            cv.rect(x, y, x + cell, y + cell, fill=(40, 40, 46) if black else (250, 248, 240), w=4)
            if not black:
                if k < filled:
                    text(cv, x + cell / 2, y + cell / 2 + 4, letters[k % len(letters)], 48, color=(40, 60, 140))
                k += 1


# ---------- scenes ----------
def song_bg(cv):
    purple_room(cv, 3)
    window(cv, 720, 300, 1000, 660, night=False)


def song_act(cv, t, d):
    wall_clock(cv, 230, 400, r=90, pendulum=True)
    a = t * 2.2   # the hours fly by
    cv.line([(230, 400), (230 + 60 * math.sin(a), 400 - 60 * math.cos(a))], w=7, c=(200, 40, 40))
    swirl_notes(cv, 540, 860, t, n=4 + int(4 * clamp(t / d)), rad=300, speed=1.1)
    o, head, r = sami(cv, 540, 1800 + breathe(t), 940, 0, t, arms=((100, 95), (80, 85)), rest="flat",
                      brows="worried", look=(math.sin(t * 2) * 0.6, -0.4))
    headphones(cv, head, r)
    if t < 1.6:   # hook: the first notes pop in fast
        s = pop(t, 0.1)
        if s:
            note(cv, 330, 640, 1.4 * s, (255, 220, 90), double=True)


def worm_bg(cv):
    purple_room(cv, 4)
    cv.glow(540, 700, 500, (160, 230, 120), 70)


def worm_act(cv, t, d):
    worm(cv, 470, 700, t, s=1.9)
    swirl_notes(cv, 760, 520, t, n=3, rad=220, s=0.6, speed=2)
    t9 = 0.45 * d
    if t > t9:
        for k in range(10):   # 9 of every 10 people
            x = 140 + k * 89
            hit = k < 9
            u = pop(t, t9 + 0.08 * k)
            if not u:
                continue
            c = (255, 220, 90) if hit else (160, 160, 170)
            cv.circle(x, 1010 - 30 * u, 30 * u, fill=c, w=4)
            cv.rrect(x - 30 * u, 1050 - 30 * u, x + 30 * u, 1140, 20 * u, fill=c, w=4)
        text(cv, 540, 1220, "٩ من كل ١٠", 96 * pop(t, t9 + 0.9), color=(255, 220, 90), stroke=6, stroke_color=(35, 25, 22))


def loop_bg(cv):
    cv.vgrad((0, 0, W, H), (40, 30, 70), (20, 16, 36))


def loop_act(cv, t, d):
    brain(cv, 540, 820, s=1.6)
    for k in range(3):   # the loop arrows spinning round the brain
        a0 = math.degrees(t * 2.4) + k * 120
        cv.arc(540, 820, 330, a0, a0 + 80, w=18, c=(255, 220, 90))
        a = math.radians(a0 + 80)
        tx, ty = 540 + 330 * math.cos(a), 820 + 330 * math.sin(a)
        cv.circle(tx, ty, 20, fill=(255, 220, 90), out=None)
    k_done = 4 if (t % 1.6) < 1.2 else int(1 + 3 * ((t % 1.6) - 1.2) / 0.4)
    staff_bar(cv, 120, 1480, 840, k_done)
    text(cv, 880, 1430, "؟", 120, color=(255, 120, 120), stroke=5, stroke_color=(35, 25, 22))
    s = pop(t, 0.5)
    if s:
        text(cv, 540, 1720, "يعيدها ليُكملها", 70 * s, color=(255, 255, 255), stroke=5, stroke_color=(35, 25, 22))


def push_bg(cv):
    purple_room(cv, 6)


def push_act(cv, t, d):
    ph = (t % 1.6) / 1.6
    out = ph < 0.5
    r = 200 + 500 * (ph if out else 1 - ph)
    sz = 0.8 + (0.0 if out else 0.6 * (1 - abs(ph - 0.75) * 4))
    for k in range(5):
        a = k * 1.25 + 0.4
        note(cv, 600 + r * math.cos(a), 820 + r * 0.6 * math.sin(a) - 100, sz, (255, 140, 170) if k % 2 else (255, 220, 90), double=(k == 2))
    o, head, r2 = sami(cv, 540, 1820, 900, 0, t, arms=((-20, -10), (-20, -10)) if out else ((100, 95), (80, 85)),
                       rest="o", brows="angry" if out else "worried", sweat=not out)
    if not out:
        motion_lines(cv, 860, 700, n=3, dx=-60)
        text(cv, 540, 470, "أقوى", 110 * (0.9 + 0.1 * math.sin(t * 9)), color=(255, 120, 120), stroke=6, stroke_color=(35, 25, 22))


def gum_bg(cv):
    purple_room(cv, 7)
    cv.glow(540, 700, 600, (120, 220, 240), 60)


def gum_act(cv, t, d):
    tip_badge(cv, 160, 420, "١", r=80)
    gum_pack(cv, 820, 1120, s=1.3)
    chew = (t * 3.2) % 1 < 0.5
    o, head, r = sami(cv, 460, 1820 + breathe(t), 940, 1, t, arms=((-60, -110), (80, 85)),
                      mouth="o" if chew else "flat", brows="raised")
    fade_k = clamp((t - 1.5) / 3)
    swirl_notes(cv, 460, 760, t, n=5, rad=280, s=0.6, alpha=1 - 0.9 * fade_k)
    if t > 1.5:
        cv.rrect(560, 300, 1010, 500, 30, fill=(250, 248, 240), w=5)
        text(cv, 785, 360, "جامعة ريدينغ", 44, color=(40, 60, 140))
        text(cv, 785, 440, "أغنية عالقة أقل", 46, color=(40, 140, 70))


def jaw_bg(cv):
    cv.vgrad((0, 0, W, H), (50, 40, 80), (24, 18, 40))


def jaw_act(cv, t, d):
    chew = (t * 3.2) % 1 < 0.5
    o, head, r = sami(cv, 540, 2600, 1900, 0, t, arms=((100, 95), (80, 85)), mouth="o" if chew else "flat", brows="raised")
    hx, hy = head
    for k in (-1, 1):   # jaw moving
        cv.arc(hx + k * r * 0.9, hy + r * 0.6, r * 0.25, 0, 360, w=6, c=(255, 255, 255, 140 if chew else 60))
    brain(cv, 540, 360, s=0.9, glow=(120, 220, 240))
    s = pop(t, 0.8)
    if s:
        note(cv, 840, 360, 0.9 * s, (255, 220, 90))
        big_x(cv, 860, 330, 90 * s)
        text(cv, 250, 360, "مشغول", 64 * s, color=(120, 220, 240), stroke=5, stroke_color=(35, 25, 22))


def finish_bg(cv):
    purple_room(cv, 8)


def finish_act(cv, t, d):
    tip_badge(cv, 160, 420, "٢", r=80)
    u = ease(clamp((t - 0.4) / (d - 1.6)))
    cv.rrect(140, 560, 940, 640, 40, fill=(40, 30, 60), w=5)
    cv.rrect(146, 566, 146 + 788 * u, 634, 36, fill=(120, 220, 140), out=None)
    text(cv, 540, 520, f"{int(100 * u)}٪", 50, color=(255, 255, 255))
    staff_bar(cv, 140, 720, 800, 1 + int(7 * u))
    done = u >= 1
    o, head, r = sami(cv, 540, 1840 + breathe(t), 880, 0, t, arms=((100, 95), (80, 85)) if not done else ((-150, -160), (-150, -160)),
                      rest="smile" if not done else "grin", brows="raised", wink=1.0 if done and (t % 1.5) < 0.3 else None)
    headphones(cv, head, r)
    if done:
        s = pop(t, 0.4 + (d - 1.6))
        text(cv, 540, 400, "ارتاح الدماغ", 74 * s, color=(120, 220, 140), stroke=5, stroke_color=(35, 25, 22))


def puzzle_bg(cv):
    purple_room(cv, 9)
    table(cv, 80, 1000, 1250, FLOOR)


def puzzle_act(cv, t, d):
    tip_badge(cv, 160, 420, "٣", r=80)
    crossword(cv, 315, 360, n=5, cell=90, filled=int(clamp(t / (d - 0.8)) * 18))
    swirl_notes(cv, 540, 600, t, n=4, rad=420, s=0.5, alpha=max(0, 1 - t / 2.5))
    o, head, r = sami(cv, 540, 1860, 780, 0, t, arms=((40, 20), (-40, -20)), rest="smile", brows="raised", look=(0, -1))
    pencil(cv, 640 + 20 * math.sin(t * 8), 1140, 720 + 20 * math.sin(t * 8), 1040)


def comment_bg(cv):
    purple_room(cv, 10)


def comment_act(cv, t, d):
    def song_icon(cv, x, y):
        note(cv, x - 10, y + 40, 0.5, (240, 80, 110))
        text(cv, x + 50, y, "؟", 60, color=(240, 80, 110))
    bubbles(cv, t, y=560, last=song_icon)
    sami(cv, 540, 1820, 1000, 0, t, talk=True, arms=((-60, -100), (80, 85)), rest="smile", brows="raised")
    swirl_notes(cv, 540, 1100, t, n=3, rad=380, s=0.5, alpha=0.6)


SCENES = {
    "song": (song_bg, song_act), "worm": (worm_bg, worm_act), "loop": (loop_bg, loop_act), "push": (push_bg, push_act),
    "gum": (gum_bg, gum_act), "jaw": (jaw_bg, jaw_act), "finish": (finish_bg, finish_act), "puzzle": (puzzle_bg, puzzle_act),
    "comment": (comment_bg, comment_act), "follow": (follow_scene_bg, follow_scene_act),
}
VIG = {"loop": 0.5, "jaw": 0.5, "follow": 0.35, "comment": 0.35}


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
