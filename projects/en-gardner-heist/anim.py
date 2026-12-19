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


# ---------- people ----------
GUARD_L = dict(glasses=False, scarf=False, coat=(70, 76, 90))
GUARD2_L = dict(glasses=True, scarf=False, coat=(70, 76, 90))
DIRECTOR_L = dict(glasses=True, scarf=False, hair=False, coat=(120, 60, 90), long_coat=True)


def person(cv, who, x, gy, h, face, t, arms=((80, 95), (100, 85)), rest="smile", **kw):
    """character() whose mouth follows this speaker's voice and who nods a little on loud syllables."""
    kw.setdefault("wink", blink(t, 2.3, (hash(str(who)) % 7) * 0.3))
    m = kw.pop("mouth", rest)
    if who and Dg.speaking(who, t):
        m = Dg.mouth(who, t, m)
        gy += Dg.nod(who, t)
    return character(cv, x, gy, h=h, face=face, arms=arms, mouth=m, **kw)


def cop(cv, who, x, gy, h, face, t, rest="flat", **kw):
    """A fake policeman: police uniform and cap; COP1 wears a (fake) mustache."""
    kw.setdefault("wink", blink(t, 2.1, 0.7 if who == "COP2" else 0))
    m = kw.pop("mouth", rest)
    if Dg.speaking(who, t):
        m = Dg.mouth(who, t, m)
        gy += Dg.nod(who, t)
    return police(cv, x, gy, h=h, face=face, mouth=m, mustache=(who == "COP1"), **kw)


def guard(cv, x, gy, h, face, t, who="GUARD", **kw):
    look = GUARD_L if who == "GUARD" else GUARD2_L
    o, head, r = person(cv, who, x, gy, h, face, t, **dict(look, **kw))
    hx, hy = head
    cv.rect(hx - 0.15 * r, hy + 1.6 * r, hx + 0.15 * r, hy + 1.85 * r, fill=GOLD, w=2)   # badge
    return o, head, r


def director(cv, x, gy, h, face, t, **kw):
    o, head, r = person(cv, "DIRECTOR", x, gy, h, face, t, **dict(DIRECTOR_L, **kw))
    long_hair(cv, head, r, color=(170, 130, 90))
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


def palazzo(cv, gy, top=380):
    """The museum's front: a Venetian-style palace of red-brown brick with arched windows."""
    cv.rect(0, top, W, gy, fill=(170, 96, 70), w=6)
    for y in range(int(top) + 60, int(gy), 60):
        cv.line([(0, y), (W, y)], w=2, c=(130, 70, 50, 120))
    for row, y in enumerate((top + 160, top + 480)):
        for k in range(4):
            x = 150 + k * 260
            cv.rrect(x - 60, y - 110, x + 60, y + 110, 60, fill=(250, 220, 140) if (k + row) % 3 == 0 else (50, 56, 80), w=5)
    cv.rect(400, gy - 340, 680, gy, fill=(70, 46, 34), w=6)     # door
    cv.line([(540, gy - 340), (540, gy)], w=5)
    cv.rect(700, gy - 210, 740, gy - 160, fill=(200, 200, 200), w=3)   # buzzer
    cv.circle(720, gy - 185, 8, fill=(220, 40, 40), out=None)


def monitor(cv, x0, y0, x1, y1, t, show_cops=True):
    cv.rrect(x0, y0, x1, y1, 18, fill=(36, 40, 46), w=5)
    cv.rect(x0 + 16, y0 + 16, x1 - 16, y1 - 16, fill=(30, 50, 46), out=None)
    if show_cops:
        for k in range(2):   # two tiny cops on the camera picture
            cx = x0 + (x1 - x0) * (0.35 + 0.3 * k)
            gy = y1 - 30
            cv.line([(cx, gy), (cx, gy - 60)], w=4, c=(150, 220, 170))
            cv.circle(cx, gy - 80, 18, fill=None, out=(150, 220, 170), w=4)
            cv.rect(cx - 20, gy - 104, cx + 20, gy - 94, fill=(150, 220, 170), out=None)
    for k in range(int((y1 - y0) / 14)):   # scan lines
        cv.line([(x0 + 16, y0 + 16 + k * 14), (x1 - 16, y0 + 16 + k * 14)], w=1, c=(255, 255, 255, 18))
    text(cv, x0 + 70, y0 + 40, "CAM 1", 26, color=(150, 220, 170))
    if (t % 1.0) < 0.5:
        cv.circle(x1 - 40, y0 + 40, 9, fill=(240, 50, 50), out=None)


def alarm_button(cv, x, y, s=1.0, glow=False):
    if glow:
        cv.glow(x, y, 120, (255, 60, 60), 150)
    cv.rrect(x - 60 * s, y - 34 * s, x + 60 * s, y + 34 * s, 10 * s, fill=(60, 60, 66), w=4)
    cv.circle(x, y, 24 * s, fill=(230, 40, 40), w=3)


def handcuffs(cv, x, y, s=1.0):
    for dx in (-30, 30):
        cv.circle(x + dx * s, y, 22 * s, fill=None, out=(180, 184, 196), w=7 * s)
    cv.line([(x - 8 * s, y), (x + 8 * s, y)], w=6 * s, c=(180, 184, 196))


def gold_frame(cv, cx, cy, w, h, empty=False, kind="sea", t=0.0, cut=0.0):
    cv.rect(cx - w / 2 - 28, cy - h / 2 - 28, cx + w / 2 + 28, cy + h / 2 + 28, fill=GOLD, w=6)
    cv.rect(cx - w / 2 - 12, cy - h / 2 - 12, cx + w / 2 + 12, cy + h / 2 + 12, fill=(190, 150, 70), w=3)
    if empty:
        cv.rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, fill=(150, 60, 56), w=3)
        return
    if kind == "sea":   # a dark stormy seascape with a small boat
        cv.vgrad((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), (70, 80, 70), (30, 40, 44))
        cv.glow(cx - w * 0.2, cy - h * 0.3, w * 0.4, (240, 220, 160), 120)
        for k in range(3):
            pts = [(cx - w / 2 + w * j / 12, cy + h * (0.1 + 0.12 * k) + 18 * math.sin(j + k + t * 2)) for j in range(13)]
            cv.line(pts, w=6, c=(170, 190, 180))
        bx, by = cx + w * 0.05, cy + h * 0.05 + 10 * math.sin(t * 2)
        cv.poly([(bx - 90, by), (bx + 90, by - 20), (bx + 60, by + 40), (bx - 70, by + 40)], fill=(90, 60, 40), w=4)
        cv.line([(bx, by - 5), (bx + 10, by - 170)], w=6)
        cv.poly([(bx + 12, by - 165), (bx + 90, by - 60), (bx + 14, by - 40)], fill=(220, 210, 180), w=3)
    else:   # a calm interior: two women at a piano
        cv.vgrad((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), (110, 100, 80), (60, 54, 44))
        cv.rect(cx - w * 0.35, cy + h * 0.05, cx + w * 0.1, cy + h * 0.3, fill=(60, 40, 30), w=3)
        for k, c in enumerate(((220, 200, 150), (140, 90, 70))):
            px = cx + w * (0.15 + 0.15 * k)
            cv.ell(px, cy + h * 0.15, w * 0.08, h * 0.2, fill=c, w=3)
            cv.circle(px, cy - h * 0.12, w * 0.05, fill=(230, 210, 180), w=3)
    if cut:   # a knife line running around the canvas
        n = int(40 * cut)
        per = [(cx - w / 2 + 6, cy - h / 2 + 6), (cx + w / 2 - 6, cy - h / 2 + 6), (cx + w / 2 - 6, cy + h / 2 - 6),
               (cx - w / 2 + 6, cy + h / 2 - 6), (cx - w / 2 + 6, cy - h / 2 + 6)]
        pts = []
        for j in range(n + 1):
            u = j / 40 * 4
            a, b = per[int(min(u, 3.999))], per[int(min(u, 3.999)) + 1]
            f = u - int(min(u, 3.999))
            pts.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
        if len(pts) > 1:
            cv.line(pts, w=6, c=(255, 255, 255))


def red_wall(cv):
    cv.vgrad((0, 0, W, FLOOR), (150, 64, 60), (110, 44, 42))
    for x in range(0, W, 120):
        cv.line([(x, 0), (x, FLOOR)], w=2, c=(90, 30, 30, 90))
    floor(cv, c0=(140, 104, 74), c1=(84, 62, 46))


def follow_char(cv, t, draw):
    """The subscribe button and bell, with a story character asking (draw(cv, t) draws him)."""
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


# ---------- scenes: (background, actors) ----------
def street_bg(cv):
    night_sky(cv, ground=1500, moon=(860, 200), seed=8)
    palazzo(cv, 1500)
    cv.vgrad((0, 1500, W, H), (70, 70, 80), (40, 40, 48))
    street_lamp(cv, 80, 1500, h=640)


def street_act(cv, t, d):
    for k in range(8):   # green confetti: it's Saint Patrick's night
        u = ((t * 0.3 + k / 8) % 1)
        cv.circle(100 + k * 130 + 30 * math.sin(t + k), 380 + 1100 * u, 9, fill=(60, 200, 90), out=None)
    press = Dg.speaking("COP1", t)
    cop(cv, "COP2", 260, 1860 + breathe(t, 1), 840, 1, t, arms=((100, 95), (80, 85)),
        brows="raised", look=(1, 0))
    cop(cv, "COP1", 820, 1860 + breathe(t), 860, -1, t, arms=((100, 95), (-150 if press else 100, -140 if press else 85)),
        brows="angry")
    if press and (t % 0.6) < 0.3:
        text(cv, 720, 1120, "BZZZ", 50, color=(255, 230, 120), stroke=4, stroke_color=(30, 30, 30))


def desk_bg(cv):
    room(cv, floor_y=FLOOR, seed=3, wall0=(60, 64, 76), wall1=(96, 100, 112))
    table_desk(cv, 80, 1000, 1240, 1700, color=(100, 84, 70))


def desk_act(cv, t, d):
    monitor(cv, 560, 520, 960, 860, t)
    alarm_button(cv, 870, 1200, s=1.0)
    press = t > Dg.at("GUARD", 1, 0.8)
    o, head, r = guard(cv, 360, 1700 + breathe(t), 800, 1, t, sit=True,
                       arms=((-30, -10) if press else (60, 40), (100, 85)), brows="worried", look=(1, -1))
    cv.rrect(540, 1190, 640, 1240, 10, fill=(70, 70, 76), w=4)           # door button
    cv.circle(590, 1212, 16, fill=(60, 200, 90) if press else (40, 90, 50), w=3)
    if press:
        s = pop(t, Dg.at("GUARD", 1, 0.8))
        text(cv, 590, 1060, "CLICK", 56 * s, color=(120, 240, 140), stroke=4, stroke_color=(20, 20, 20)) if s else None


def warrant_bg(cv):
    desk_bg(cv)


def warrant_act(cv, t, d):
    monitor(cv, 560, 520, 960, 860, t, show_cops=False)
    step = ease((t - Dg.at("COP2", 0, 0.3)) / 0.8)
    alarm_button(cv, 870, 1200, s=1.0, glow=step < 1 and t > Dg.at("COP1", 0, 0.5))
    if t > Dg.at("COP1", 0, 0.5) and step < 1:
        text(cv, 870, 1080, "ALARM", 44, color=(255, 120, 120), stroke=4, stroke_color=(20, 20, 20))
    shock = t > Dg.at("GUARD", 0) - 0.1
    guard(cv, 640 - 220 * step, 1860 + breathe(t), 820, -1, t, arms=((-100, -60), (-80, -120)) if shock else ((100, 95), (80, 85)),
          brows="worried" if shock else "neutral", rest="o" if shock else "smile", sweat=shock)
    cop(cv, "COP1", 160, 1860 + breathe(t), 860, 1, t, arms=((0, -10) if Dg.speaking("COP1", t) else (100, 95), (80, 85)),
        brows="angry")
    cop(cv, "COP2", 990, 1870 + breathe(t, 1), 820, -1, t, arms=((170, 200) if step else (100, 95), (80, 85)), brows="angry")


def cuffs_bg(cv):
    stone_wall(cv, 0, FLOOR, c0=(90, 90, 96), c1=(60, 60, 66), seed=9)
    floor(cv, c0=(80, 80, 86), c1=(40, 40, 46))
    cv.line([(540, 0), (540, 300)], w=4)
    cv.glow(540, 330, 300, (255, 230, 160), 120)
    cv.circle(540, 320, 30, fill=(255, 240, 180), w=3)


def cuffs_act(cv, t, d):
    shock = t > Dg.at("GUARD2", 0) - 0.1
    for k, (x, who) in enumerate(((210, "GUARD"), (870, "GUARD2"))):
        o, head, r = guard(cv, x, 1720 + (3 * math.sin(t * 30) if shock else 0), 700, 0, t, who=who, sit=True,
                           arms=((120, 60), (60, 120)), brows="worried", rest="o" if shock else "flat")
        handcuffs(cv, x, head[1] + 2.2 * r, s=1.0)
        cv.rect(x - 0.9 * r, head[1] + 1.5 * r, x + 0.9 * r, head[1] + 1.8 * r, fill=(170, 170, 176), w=3)   # tape
    cop(cv, "COP1", 540, 1880 + breathe(t), 880, 0, t, arms=((60, 95), (120, 85)), brows="angry",
        rest="grin" if t > Dg.at("COP1", 0, 1.0) else "flat")
    if t > Dg.at("COP1", 0, 0.6):
        s = pop(t, Dg.at("COP1", 0, 0.6))
        text(cv, 540, 560, "ROBBERY!", 110 * s, color=(255, 80, 80), stroke=6, stroke_color=(255, 255, 255)) if s else None


def follow_bg(cv):
    en.follow_bg(cv)


def follow_act(cv, t, d):
    follow_char(cv, t, lambda cv, t: cop(cv, "COP2", 540, 1820 + breathe(t), 1000, 0, t,
                                         arms=((-120 + 10 * math.sin(t * 3), -150), (40, 90)), brows="raised", rest="grin",
                                         wink=blink(t) or (1.0 < t % 4 < 1.4)))


def gallery_bg(cv):
    red_wall(cv)


def gallery_act(cv, t, d):
    cut = ease(t / (0.55 * d))
    lifted = ease((t - 0.6 * d) / 0.4)
    gold_frame(cv, 330, 620, 360, 440, empty=lifted > 0, t=t, cut=cut if not lifted else 0)
    gold_frame(cv, 830, 560, 280, 300, kind="piano", t=t, empty=t > 0.85 * d)
    o, head, r = cop(cv, "COP2", 380 + 40 * lifted, 1860 + breathe(t), 860, -1, t,
                     arms=((-150 + 40 * math.sin(t * 9) * (1 - lifted), -120), (-130, -100)) if not lifted else ((130, 40), (50, 0)),
                     brows="angry", rest="grin")
    if lifted:
        cv.rot_rect(o[0][0] - 60, o[0][1] + 20, 300, 220, 8, fill=(60, 70, 66), lw=4)   # rolled-up canvas under his arm
        for k in range(3):
            cv.line([(o[0][0] - 190 + k * 100, o[0][1] - 80), (o[0][0] - 170 + k * 100, o[0][1] + 120)], w=4, c=(160, 180, 170))
    cop(cv, "COP1", 860, 1860 + breathe(t, 1), 860, -1, t, arms=((-160, -120) if Dg.speaking("COP1", t) else (100, 95), (80, 85)),
        brows="raised", rest="grin")


def leave_bg(cv):
    night_sky(cv, ground=1500, moon=(200, 240), seed=10)
    palazzo(cv, 1500, top=600)
    cv.vgrad((0, 1500, W, H), (70, 70, 80), (40, 40, 48))


def leave_act(cv, t, d):
    x = 300 + 1100 * (t / d) ** 1.8
    for k in range(5):
        cv.line([(x - 520 + k * 40, 1580 + k * 22), (x - 320 + k * 40, 1580 + k * 22)], w=6, c=(200, 200, 210, 120))
    car(cv, x, 1760 + 3 * math.sin(t * 25), s=1.3, color=(150, 30, 40), face=1)
    cv.rect(x - 160, 1500, x + 40, 1540, fill=(60, 70, 66), w=3)     # paintings on the roof
    m = 81 * min(1, t / (0.8 * d))
    h_, mm = 1 + int((24 + m) // 60), int((24 + m) % 60)
    cv.rrect(330, 340, 750, 480, 30, fill=(20, 20, 26), out=GOLD, w=8)
    text(cv, 540, 414, f"{h_}:{mm:02d} AM", 84, color=(255, 210, 90))


def morning_bg(cv):
    red_wall(cv)
    cv.glow(540, 300, 600, (255, 240, 200), 90)


def morning_act(cv, t, d):
    gold_frame(cv, 330, 620, 360, 440, empty=True)
    gold_frame(cv, 830, 560, 280, 300, empty=True)
    director(cv, 620, 1860 + (3 * math.sin(t * 25) if t < Dg.at("DIRECTOR", 0, 1.0) else breathe(t)), 860, -1, t,
             arms=((-100, -60), (-80, -120)), brows="worried", rest="o")
    sad = Dg.speaking("GUARD", t)
    guard(cv, 180, 1860 + breathe(t), 800, 1, t, arms=((120, 100), (60, 80)), brows="worried", rest="flat", sweat=sad)
    if t > Dg.at("DIRECTOR", 1, 0.0):
        old_phone(cv, 880, 1300, s=1.0)
        if (t % 0.5) < 0.25:
            text(cv, 880, 1160, "RING!", 50, color=(255, 230, 120), stroke=4, stroke_color=(30, 30, 30))


def frames_bg(cv):
    red_wall(cv)
    spotlight(cv, 540, FLOOR, top=0, w=300)


def frames_act(cv, t, d):
    gold_frame(cv, 540, 640, 420, 520, empty=True)
    s = pop(t, Dg.at("NARRATOR", 0, 0.6))
    if s:
        cv.rot_rect(540, 1200, 600 * s, 260 * s, -5, fill=(244, 236, 210), lw=6)
        text(cv, 540, 1150, "REWARD", 70 * s, color=(180, 30, 40))
        text(cv, 540, 1240, "$10,000,000", 84 * s, color=(30, 30, 30))
    for k in range(6):
        a = t * 1.4 + k
        cv.circle(540 + 330 * math.cos(a), 640 + 360 * math.sin(a), 7, fill=(255, 240, 180), out=None)


def end_bg(cv):
    en.follow_bg(cv)


def end_act(cv, t, d):
    follow_char(cv, t, lambda cv, t: director(cv, 540, 1820 + breathe(t), 1000, 0, t,
                                              arms=((-120 + 10 * math.sin(t * 3), -150), (40, 90)), brows="raised", rest="grin"))
    comments(cv, t)


SCENES = {
    "street": (street_bg, street_act), "desk": (desk_bg, desk_act), "warrant": (warrant_bg, warrant_act),
    "cuffs": (cuffs_bg, cuffs_act), "follow": (follow_bg, follow_act), "gallery": (gallery_bg, gallery_act),
    "leave": (leave_bg, leave_act), "morning": (morning_bg, morning_act), "frames": (frames_bg, frames_act),
    "end": (end_bg, end_act),
}
VIG = {"follow": 0.4, "end": 0.4, "street": 0.55, "leave": 0.55, "cuffs": 0.6}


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
