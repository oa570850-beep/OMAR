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
    "BRUCE": dict(glasses=True, scarf=False, hair=True, coat=(60, 64, 80), long_coat=True),
    "BUSTER": dict(glasses=False, scarf=True, hair=False, coat=(110, 90, 70)),
    "ROGER": dict(glasses=False, scarf=False, hair=True, coat=(70, 90, 70)),
    "DRIVER": dict(glasses=False, scarf=False, hair=False, coat=(40, 50, 90), mustache=True),
    "DETECTIVE": dict(glasses=False, scarf=False, hair=False, coat=(150, 130, 100), long_coat=True),
}


def flat_cap(cv, head, r, color=(110, 100, 86)):
    hx, hy = head
    cv.chord([hx - 1.0 * r, hy - 1.3 * r, hx + 1.0 * r, hy - 0.2 * r], 180, 360, fill=color, w=4)
    cv.poly([(hx, hy - 0.75 * r), (hx + 1.4 * r, hy - 0.62 * r), (hx + 0.9 * r, hy - 0.5 * r)], fill=color, w=3)


def trilby(cv, head, r, color=(80, 70, 60)):
    hx, hy = head
    cv.rrect(hx - 1.4 * r, hy - 0.85 * r, hx + 1.4 * r, hy - 0.68 * r, 0.08 * r, fill=color, w=4)
    cv.poly([(hx - 0.85 * r, hy - 0.8 * r), (hx - 0.75 * r, hy - 1.6 * r), (hx, hy - 1.45 * r), (hx + 0.75 * r, hy - 1.6 * r),
             (hx + 0.85 * r, hy - 0.8 * r)], fill=color, w=4)
    cv.rect(hx - 0.85 * r, hy - 1.0 * r, hx + 0.85 * r, hy - 0.82 * r, fill=(40, 34, 30), out=None)


def gang(cv, who, x, gy, h, face, t, mask=False, **kw):
    o, head, r = person(cv, who, x, gy, h, face, t, **dict(LOOK[who], **kw))
    if mask:
        beanie(cv, head, r, (30, 30, 36))
    elif who == "BUSTER":
        flat_cap(cv, head, r)
    elif who == "DRIVER":
        flat_cap(cv, head, r, (30, 36, 70))
    elif who == "DETECTIVE":
        trilby(cv, head, r)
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


def loco(cv, x, gy, s=1.0, light=True, face=-1):
    """A 1960s British diesel locomotive seen from the side, cab towards face."""
    g = (40, 100, 70)
    cv.rect(x - 420 * s, gy - 420 * s, x + 420 * s, gy - 100 * s, fill=g, w=6)
    cv.rect(x - 420 * s, gy - 160 * s, x + 420 * s, gy - 130 * s, fill=(230, 210, 120), out=None)
    cx = x + face * 340 * s
    cv.rect(cx - 50 * s, gy - 380 * s, cx + 50 * s, gy - 260 * s, fill=(160, 200, 230), w=4)
    for k in range(4):
        cv.rect(x - 260 * s + k * 130 * s, gy - 360 * s, x - 190 * s + k * 130 * s, gy - 280 * s, fill=(30, 60, 44), w=3)
    for wx in (-320, -200, 200, 320):
        cv.circle(x + wx * s, gy - 60 * s, 55 * s, fill=(30, 30, 34), w=5)
        cv.circle(x + wx * s, gy - 60 * s, 18 * s, fill=(150, 150, 156), out=None)
    hx = x + face * 420 * s
    if light:
        cv.glow(hx, gy - 220 * s, 200 * s, (255, 240, 170), 140)
    cv.circle(hx, gy - 220 * s, 22 * s, fill=(255, 244, 190) if light else (120, 120, 110), w=4)


def mail_van(cv, x, gy, s=1.0, door=0.0):
    c = (130, 30, 40)   # Royal Mail red carriage
    cv.rect(x - 450 * s, gy - 420 * s, x + 450 * s, gy - 100 * s, fill=c, w=6)
    text(cv, x - 200 * s, gy - 330 * s, "ROYAL MAIL", 44 * s, color=(240, 200, 90))
    cv.rect(x + 60 * s, gy - 380 * s, x + 260 * s, gy - 120 * s, fill=(30, 20, 20), w=5)
    if door < 1:
        cv.rect(x + 60 * s + 200 * s * door, gy - 380 * s, x + 260 * s, gy - 120 * s, fill=(110, 24, 34), w=5)
    for wx in (-360, -240, 240, 360):
        cv.circle(x + wx * s, gy - 60 * s, 55 * s, fill=(30, 30, 34), w=5)


def money_bag(cv, x, y, s=1.0):
    cv.poly([(x - 50 * s, y), (x + 50 * s, y), (x + 40 * s, y - 90 * s), (x + 12 * s, y - 110 * s), (x - 12 * s, y - 110 * s),
             (x - 40 * s, y - 90 * s)], fill=(200, 180, 140), w=4)
    cv.line([(x - 16 * s, y - 104 * s), (x + 16 * s, y - 104 * s)], w=6)
    text(cv, x, y - 45 * s, "£", 54 * s, color=(60, 90, 50))


def banknote(cv, x, y, ang=0.0, s=1.0):
    a = math.radians(ang)

    def P(px, py):
        return (x + (px * math.cos(a) - py * math.sin(a)) * s, y + (px * math.sin(a) + py * math.cos(a)) * s)
    cv.poly([P(-60, -30), P(60, -30), P(60, 30), P(-60, 30)], fill=(150, 190, 140), w=3)
    cv.circle(*P(0, 0), 16 * s, fill=(110, 150, 100), out=None)


def monopoly(cv, x0, y0, x1, y1, dusty=False):
    cv.rect(x0, y0, x1, y1, fill=(220, 236, 214), w=5)
    n = 8
    sx, sy = (x1 - x0) / n, (y1 - y0) / n
    cols = [(150, 80, 40), (130, 200, 240), (220, 60, 160), (240, 140, 40), (220, 40, 40), (250, 220, 40), (40, 160, 70), (40, 60, 160)]
    for k in range(n):
        cv.rect(x0 + k * sx, y0, x0 + (k + 1) * sx, y0 + sy, fill=None, w=2)
        cv.rect(x0 + k * sx, y0 + sy * 0.75, x0 + (k + 1) * sx, y0 + sy, fill=cols[k], out=None)
        cv.rect(x0 + k * sx, y1 - sy, x0 + (k + 1) * sx, y1, fill=None, w=2)
    cv.rect(x0 + sx, y0 + sy, x1 - sx, y1 - sy, fill=(200, 226, 196), w=3)
    text(cv, (x0 + x1) / 2, (y0 + y1) / 2, "MONOPOLY", int(sx * 0.7), color=(200, 30, 30))
    if dusty:
        cv.rect(x0, y0, x1, y1, fill=(200, 190, 170, 70), out=None)


def ketchup(cv, x, y, s=1.0):
    cv.rrect(x - 30 * s, y - 130 * s, x + 30 * s, y, 14 * s, fill=(200, 30, 30), w=4)
    cv.rect(x - 14 * s, y - 170 * s, x + 14 * s, y - 128 * s, fill=(240, 240, 240), w=3)
    cv.rect(x - 22 * s, y - 90 * s, x + 22 * s, y - 50 * s, fill=(250, 250, 240), out=None)


def fingerprint(cv, x, y, s, alpha=255):
    for k in range(5):
        cv.ell(x, y, (10 + 9 * k) * s, (14 + 12 * k) * s, fill=None, w=3, out=(40, 80, 200, alpha))


def night(cv, ground=1500, seed=3):
    cv.vgrad((0, 0, W, ground), (8, 12, 30), (30, 36, 64))
    rnd = random.Random(seed)
    for _ in range(70):
        cv.circle(rnd.uniform(0, W), rnd.uniform(0, ground * 0.7), rnd.uniform(1.5, 3.5), fill=(255, 255, 255, rnd.randint(120, 240)), out=None)
    cv.circle(880, 220, 60, fill=(250, 246, 220), w=3)


def rails(cv, y):
    cv.rect(0, y, W, y + 18, fill=(130, 130, 136), w=3)
    for k in range(0, W + 80, 80):
        cv.rect(k, y + 18, k + 40, y + 40, fill=(90, 70, 50), out=None)


def farm_room(cv):
    room(cv, floor_y=FLOOR, seed=9, wall0=(170, 150, 110), wall1=(210, 190, 150), floor0=(140, 110, 80), floor1=(90, 70, 50))
    window(cv, 700, 260, 1000, 620, night=True)
    cv.rect(80, 1180, 1000, 1230, fill=(130, 90, 60), w=6)   # kitchen table
    for x in (110, 940):
        cv.rect(x, 1230, x + 30, FLOOR, fill=(110, 76, 50), w=4)


# ---------- scenes ----------
def plan_bg(cv):
    room(cv, floor_y=FLOOR, seed=5, wall0=(90, 70, 60), wall1=(130, 100, 80), floor0=(110, 80, 60), floor1=(70, 50, 40))
    cv.rect(140, 240, 940, 760, fill=(236, 226, 196), w=6)   # the railway map
    cv.line([(200, 680), (380, 560), (560, 520), (740, 380), (880, 300)], w=10, c=(40, 40, 40))
    for k in range(10):
        x = 200 + 68 * k
        cv.line([(x, 0), (x, 0)], w=1)
    text(cv, 880, 270, "LONDON", 30, color=(60, 40, 30))
    text(cv, 220, 720, "GLASGOW", 30, color=(60, 40, 30))
    cv.circle(560, 520, 26, fill=None, w=6, out=(220, 40, 40))
    text(cv, 560, 460, "BRIDGE", 28, color=(220, 40, 40))


def plan_act(cv, t, d):
    s = pop(t, 0.8)
    if s:
        text(cv, 540, 880, "£2,600,000", 90 * s, color=(255, 220, 80), stroke=6, stroke_color=(30, 20, 10))
    gang(cv, "BRUCE", 300, 1860 + breathe(t), 840, 1, t, arms=((-150, -160) if Dg.speaking("BRUCE", t) else (100, 95), (80, 85)),
         rest="smile", brows="raised")
    q = t > Dg.at("BUSTER", 0) - 0.2
    gang(cv, "BUSTER", 790, 1860 + breathe(t, 1), 800, -1, t, arms=((-30, 20), (80, 85)) if q else ((100, 95), (80, 85)),
         rest="o" if q else "smile", brows="raised")
    if q:
        text(cv, 900, 1020, "?", 110, color=(255, 255, 255), stroke=5, stroke_color=(30, 30, 30))


def signal_bg(cv):
    night(cv, ground=1500)
    cv.vgrad((0, 1500, W, H), (50, 50, 44), (30, 30, 26))
    rails(cv, 1500)


def signal_act(cv, t, d):
    t_stop = Dg.at("BUSTER", 0) - 0.4
    u = ease(clamp(t / max(0.1, t_stop)))
    loco(cv, 1500 - 700 * u, 1500, s=0.9, light=True, face=-1)
    x = 260   # the signal post
    cv.rect(x - 12, 700, x + 12, 1500, fill=(60, 60, 66), w=4)
    cv.rrect(x - 60, 520, x + 60, 820, 30, fill=(30, 30, 34), w=5)
    glove = t > 0.6
    cv.circle(x, 600, 38, fill=(40, 70, 50) if glove else (80, 255, 120), w=4)   # green: covered by the glove
    if glove:
        gx, gy = x + 10, 600
        cv.rrect(gx - 46, gy - 50, gx + 46, gy + 46, 20, fill=(190, 140, 90), w=4)
        for k in range(4):
            cv.rrect(gx - 44 + k * 23, gy - 90, gx - 26 + k * 23, gy - 40, 8, fill=(190, 140, 90), w=3)
    red = t > 1.6
    if red:
        cv.glow(x, 740, 160, (255, 60, 60), 160)
    cv.circle(x, 740, 38, fill=(255, 60, 60) if red else (80, 30, 30), w=4)
    if t > 1.2:   # battery and wires
        cv.rect(x + 110, 1380, x + 220, 1480, fill=(40, 40, 46), w=4)
        cv.rect(x + 130, 1360, x + 150, 1380, fill=(200, 60, 60), out=None)
        cv.line([(x + 140, 1360), (x + 60, 1100), (x + 40, 760)], w=4, c=(220, 60, 60))
    gang(cv, "ROGER", 140, 1880, 600, 1, t, mask=True, arms=((-150, -170) if Dg.speaking("ROGER", t) else (100, 95), (80, 85)), rest="smile")
    if t > t_stop:
        gang(cv, "BUSTER", 520, 1880, 600, 1, t, mask=True, arms=((-120, -150), (-60, -30)), rest="grin", brows="raised")
        text(cv, 760, 1000, "SCREECH!", 70 * pop(t, t_stop), color=(255, 220, 80), stroke=5, stroke_color=(30, 20, 10))


def driver_bg(cv):
    cv.vgrad((0, 0, W, H), (50, 60, 56), (24, 30, 28))
    cv.rect(80, 260, 1000, 760, fill=(14, 18, 34), w=10)   # the cab windscreen at night
    rails_pts = [(540, 520), (200, 760)], [(540, 520), (880, 760)]
    for p in rails_pts:
        cv.line(p, w=6, c=(120, 120, 126))
    cv.rect(80, 1200, 1000, 1320, fill=(60, 70, 66), w=6)   # control desk
    for k in range(5):
        cv.circle(200 + 170 * k, 1160, 40, fill=(230, 230, 220), w=4)
        cv.line([(200 + 170 * k, 1160), (200 + 170 * k + 26, 1140)], w=4)


def driver_act(cv, t, d):
    cv.line([(700, 1200), (720, 1060)], w=12, c=(60, 60, 66))   # the throttle lever
    cv.circle(720, 1060, 24, fill=(200, 40, 40), w=4)
    gang(cv, "DRIVER", 760, 1880 + (3 * math.sin(t * 30) if t < Dg.at("BRUCE", 0) else 0), 820, -1, t,
         arms=((-120, -150), (-60, -30)) if Dg.speaking("DRIVER", t) else ((40, 20), (80, 85)), rest="o", brows="worried", sweat=True)
    k = ease(clamp(t / 0.8))
    gang(cv, "BRUCE", -150 + 420 * k, 1880, 860, 1, t, mask=True, arms=((-170, -170) if Dg.speaking("BRUCE", t) else (100, 95), (80, 85)),
         rest="flat", brows="angry")


def bags_bg(cv):
    night(cv, ground=1500, seed=6)
    cv.vgrad((0, 1500, W, H), (50, 50, 44), (30, 30, 26))
    cv.poly([(0, 1500), (0, 1240), (W, 1240), (W, 1500)], fill=(70, 66, 60), w=4)   # the bridge
    for x in range(0, W, 90):
        cv.line([(x, 1240), (x, 1180)], w=5, c=(90, 86, 80))
    cv.line([(0, 1180), (W, 1180)], w=6, c=(90, 86, 80))
    rails(cv, 1220)
    mail_van(cv, 360, 1220, s=0.9, door=1)


def bags_act(cv, t, d):
    n = 1 + int(119 * clamp(t / (d - 0.4)))
    cv.rrect(700, 240, 1020, 380, 24, fill=(20, 20, 24, 220), w=4)
    text(cv, 860, 280, "BAGS", 34, color=(220, 220, 220))
    text(cv, 860, 335, str(n), 64, color=(255, 220, 80))
    for k in range(4):   # the human chain passing bags
        u = (t * 1.3 + k / 4) % 1
        money_bag(cv, 520 + 520 * u, 1080 - 120 * math.sin(math.pi * u), s=0.8)
    gang(cv, "BUSTER", 640, 1880, 760, -1, t, mask=True, arms=((-150, -170), (-150, -170)), rest="grin", brows="raised")
    o, head, r = gang(cv, "BRUCE", 920, 1880 + breathe(t), 800, -1, t, mask=True,
                      arms=((-60, -100) if Dg.speaking("BRUCE", t) else (40, 20), (80, 85)), rest="flat")
    if t > Dg.at("BRUCE", 0) - 0.2:
        cv.circle(820, 1060, 50, fill=(250, 250, 240), w=5)   # his watch: thirty minutes
        cv.line([(820, 1060), (820, 1022)], w=5)
        cv.line([(820, 1060), (820 + 30 * math.sin(t), 1060 - 30 * math.cos(t))], w=4, c=(200, 40, 40))


def follow_bg(cv):
    en.follow_bg(cv)


def follow_act(cv, t, d):
    follow_char(cv, t, lambda cv, t: gang(cv, "BUSTER", 540, 1820, 980, 0, t,
                                          arms=((-120 + 10 * math.sin(t * 3), -150), (40, 90)), brows="raised", rest="grin"))


def farm_bg(cv):
    farm_room(cv)


def farm_act(cv, t, d):
    monopoly(cv, 360, 1030, 720, 1180)
    rnd = random.Random(3)
    for k in range(10):
        banknote(cv, rnd.uniform(250, 340), rnd.uniform(1080, 1170), rnd.uniform(-30, 30), 0.8)
    if t > Dg.at("BUSTER", 0) - 0.2:
        u = ease(clamp((t - Dg.at("BUSTER", 0)) / 0.8))
        for k in range(4):
            banknote(cv, 700 - 200 * u + 30 * k, 980 + 40 * u, 20 * k, 0.9)
        text(cv, 540, 820, "MAYFAIR", 70 * pop(t, Dg.at("BUSTER", 0) + 0.6), color=(40, 60, 160), stroke=5, stroke_color=(255, 255, 255))
    gang(cv, "BUSTER", 920, 1880 + breathe(t), 780, -1, t, arms=((-150, -170) if Dg.speaking("BUSTER", t) else (40, 20), (80, 85)),
         rest="grin", brows="raised")
    gang(cv, "BRUCE", 130, 1880 + breathe(t, 1), 780, 1, t, arms=((40, 20), (80, 85)), rest="smile")


def leave_bg(cv):
    night(cv, ground=1450, seed=11)
    cv.vgrad((0, 1450, W, H), (60, 70, 50), (30, 36, 26))
    cv.rect(560, 760, 1040, 1450, fill=(200, 190, 170), w=6)   # the farmhouse
    cv.poly([(520, 780), (800, 520), (1080, 780)], fill=(110, 60, 50), w=6)
    cv.rect(640, 900, 760, 1040, fill=(255, 220, 140), w=4)
    cv.rect(840, 1180, 960, 1450, fill=(110, 76, 50), w=4)


def leave_act(cv, t, d):
    cv.rect(40, 1200, 460, 1460, fill=(60, 80, 60), w=6)   # the getaway truck
    cv.rect(300, 1080, 460, 1220, fill=(60, 80, 60), w=6)
    for wx in (120, 380):
        cv.circle(wx, 1460, 60, fill=(26, 26, 30), w=5)
    for k in range(3):
        money_bag(cv, 120 + 70 * k, 1200, s=0.7)
    gang(cv, "BRUCE", 260, 1900, 780, 1, t, arms=((-150, -170) if Dg.speaking("BRUCE", t) else (100, 95), (80, 85)),
         rest="flat", brows="worried")
    relax = t > Dg.at("BUSTER", 0) - 0.2
    gang(cv, "BUSTER", 760, 1900 + breathe(t), 760, -1, t, arms=((-20, 10), (100, 95)) if relax else ((100, 95), (80, 85)),
         rest="grin" if relax else "flat")
    if relax:
        cv.rrect(560, 560, 1000, 700, 30, fill=(250, 250, 240), w=5)   # thought: a friend burns it all
        text(cv, 780, 630, "BURN IT ALL!", 44, color=(200, 60, 30))


def clues_bg(cv):
    farm_room(cv)


def clues_act(cv, t, d):
    monopoly(cv, 420, 1030, 780, 1180, dusty=True)
    ketchup(cv, 900, 1180)
    gang(cv, "DETECTIVE", 180, 1880 + breathe(t), 820, 1, t, arms=((-60, -100) if Dg.speaking("DETECTIVE", t) else (40, 20), (80, 85)),
         rest="smile", brows="raised")
    mx, my = 600 + 80 * math.sin(t * 1.2), 1100
    if t > Dg.at("DETECTIVE", 0, 0.6) - 0.2:
        mx, my = 900, 1100
    cv.circle(mx, my, 70, fill=(200, 230, 255, 90), w=8)   # magnifying glass
    cv.line([(mx + 50, my + 50), (mx + 130, my + 140)], w=16, c=(90, 60, 40))
    s = pop(t, 1.0)
    if s:
        fingerprint(cv, 600, 1100, 1.2 * s)
    s2 = pop(t, Dg.at("DETECTIVE", 0, 0.6))
    if s2:
        fingerprint(cv, 900, 1110, 0.9 * s2)
    text(cv, 540, 600, "NOT BURNED!", 90 * pop(t, 0.3), color=(255, 220, 80), stroke=6, stroke_color=(30, 20, 10))


def arrest_bg(cv):
    cv.vgrad((0, 0, W, H), (80, 84, 90), (40, 42, 48))
    cv.vgrad((0, 1500, W, H), (90, 90, 96), (50, 50, 56))


def arrest_act(cv, t, d):
    gang(cv, "BUSTER", 260, 1860, 740, 1, t, arms=((40, 20), (40, 20)), rest="flat", brows="worried")
    gang(cv, "BRUCE", 520, 1860, 760, 1, t, arms=((40, 20), (40, 20)), rest="flat", brows="worried")
    for x in range(60, 720, 80):   # prison bars
        cv.rect(x, 300, x + 22, 1560, fill=(70, 70, 76), w=3)
    cv.rect(40, 300, 720, 340, fill=(70, 70, 76), w=3)
    cv.rect(40, 1000, 720, 1030, fill=(70, 70, 76), w=3)
    gang(cv, "DETECTIVE", 880, 1880 + breathe(t), 840, -1, t, arms=((-60, -100) if Dg.speaking("DETECTIVE", t) else (100, 95), (80, 85)),
         rest="smile", brows="raised")
    s = pop(t, 0.6)
    if s:
        text(cv, 380, 220, "30 YEARS", 100 * s, color=(255, 80, 80), stroke=6, stroke_color=(20, 10, 10))


def end_bg(cv):
    en.follow_bg(cv)


def end_act(cv, t, d):
    follow_char(cv, t, lambda cv, t: gang(cv, "BRUCE", 540, 1820, 1000, 0, t,
                                          arms=((-120 + 10 * math.sin(t * 3), -150), (40, 90)), brows="raised", rest="grin"))
    comments(cv, t)


SCENES = {
    "plan": (plan_bg, plan_act), "signal": (signal_bg, signal_act), "driver": (driver_bg, driver_act), "bags": (bags_bg, bags_act),
    "follow": (follow_bg, follow_act), "farm": (farm_bg, farm_act), "leave": (leave_bg, leave_act), "clues": (clues_bg, clues_act),
    "arrest": (arrest_bg, arrest_act), "end": (end_bg, end_act),
}
VIG = {"follow": 0.4, "end": 0.4, "plan": 0.55, "signal": 0.5, "driver": 0.55, "bags": 0.5, "leave": 0.5, "arrest": 0.6}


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
