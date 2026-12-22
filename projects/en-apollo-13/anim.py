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
SUIT = dict(glasses=False, scarf=False, coat=(232, 232, 236))
LOOK = {
    "LOVELL": dict(SUIT), "SWIGERT": dict(SUIT), "HAISE": dict(SUIT),
    "KRANZ": dict(glasses=False, scarf=False, coat=(244, 244, 240)),
    "ENGINEER": dict(glasses=True, scarf=False, coat=(170, 200, 230)),
    "HOUSTON": dict(glasses=True, scarf=False, coat=(200, 200, 190)),
}


def astro(cv, who, x, gy, h, face, t, float_=True, **kw):
    bob = 10 * math.sin(t * 1.6 + hash(who) % 5) if float_ else 0
    o, head, r = person(cv, who, x, gy + bob, h, face, t, **dict(LOOK[who], **kw))
    hx, hy = head
    cv.circle(hx, hy, 1.45 * r, fill=(200, 230, 255, 50), w=5, out=(220, 230, 240))   # fishbowl helmet
    cv.arc(hx, hy, 1.25 * r, 200, 250, w=6, c=(255, 255, 255, 200))
    cv.rect(hx - 0.25 * r, hy + 1.6 * r, hx + 0.25 * r, hy + 1.9 * r, fill=(40, 70, 160), w=2)   # NASA patch
    cv.circle(hx, hy + 1.75 * r, 0.1 * r, fill=(255, 255, 255), out=None)
    return o, head, r


def staff(cv, who, x, gy, h, face, t, **kw):
    o, head, r = person(cv, who, x, gy, h, face, t, **dict(LOOK[who], **kw))
    hx, hy = head
    if who == "KRANZ":   # flat-top haircut
        cv.rect(hx - 0.8 * r, hy - 1.15 * r, hx + 0.8 * r, hy - 0.75 * r, fill=(50, 40, 34), w=3)
    else:   # headset with a little microphone
        cv.arc(hx, hy, 1.05 * r, 200, 340, w=6, c=(40, 40, 46))
        cv.line([(hx + 1.0 * r, hy), (hx + 0.5 * r, hy + 0.6 * r)], w=5, c=(40, 40, 46))
    cv.poly([(hx - 0.1 * r, hy + 1.05 * r), (hx + 0.1 * r, hy + 1.05 * r), (hx + 0.06 * r, hy + 1.9 * r), (hx - 0.06 * r, hy + 1.9 * r)],
            fill=(40, 50, 110), w=2)   # tie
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


def space(cv, seed=1):
    cv.vgrad((0, 0, W, H), (6, 8, 20), (18, 20, 44))
    rnd = random.Random(seed)
    for _ in range(140):
        cv.circle(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.5, 4), fill=(255, 255, 255, rnd.randint(120, 255)), out=None)


def earth(cv, x, y, r):
    cv.glow(x, y, r * 1.3, (120, 180, 255), 90)
    cv.circle(x, y, r, fill=(50, 110, 200), w=4)
    for dx, dy, s in ((-0.3, -0.2, 0.35), (0.25, 0.25, 0.3), (0.1, -0.45, 0.2)):
        cv.ell(x + dx * r, y + dy * r, s * r, s * 0.7 * r, fill=(70, 160, 90), out=None)
    cv.ell(x - 0.1 * r, y + 0.5 * r, 0.5 * r, 0.12 * r, fill=(255, 255, 255, 200), out=None)


def moon(cv, x, y, r):
    cv.circle(x, y, r, fill=(200, 200, 196), w=4)
    rnd = random.Random(7)
    for _ in range(12):
        a, d = rnd.uniform(0, 6.28), rnd.uniform(0, 0.8)
        cv.circle(x + d * r * math.cos(a), y + d * r * math.sin(a), rnd.uniform(0.05, 0.14) * r, fill=(170, 170, 166), w=2)


def spacecraft(cv, x, y, s=1.0, ang=0.0, leak=0.0, t=0.0):
    """Command module (cone) + service module (cylinder) + lunar module (gold) docked, pointing right."""
    a = math.radians(ang)

    def P(px, py):
        return (x + (px * math.cos(a) - py * math.sin(a)) * s, y + (px * math.sin(a) + py * math.cos(a)) * s)
    cv.poly([P(-260, -60), P(-110, -60), P(-110, 60), P(-260, 60)], fill=(220, 200, 90), w=4)    # lunar module (gold foil)
    for lx in (-250, -120):
        cv.line([P(lx, 60), P(lx - 30 * (1 if lx < -200 else -1), 110)], w=5 * s)
    cv.poly([P(-110, -70), P(150, -70), P(150, 70), P(-110, 70)], fill=(220, 222, 228), w=4)       # service module
    for k in range(4):
        cv.line([P(-80 + 60 * k, -70), P(-80 + 60 * k, 70)], w=3, c=(150, 150, 160))
    cv.poly([P(150, -70), P(290, -20), P(290, 20), P(150, 70)], fill=(200, 200, 206), w=4)         # command module
    cv.circle(*P(210, 0), 14 * s, fill=(60, 80, 120), w=3)
    if leak:   # the oxygen leaking out as a white cloud
        rnd = random.Random(int(t * 12))
        for k in range(14):
            u = rnd.random()
            px, py = P(20 + 60 * rnd.uniform(-1, 1), 70 + 260 * u * leak)
            cv.circle(px + rnd.uniform(-60, 60), py, 20 + 40 * u, fill=(240, 244, 255, int(180 * (1 - u))), out=None)


def cabin(cv, warm=True, red=False):
    base = (70, 76, 86) if warm else (50, 60, 80)
    cv.vgrad((0, 0, W, H), base, tuple(c - 30 for c in base))
    for k in range(3):   # control panels
        x0 = 60 + k * 340
        cv.rrect(x0, 260, x0 + 300, 620, 20, fill=(40, 44, 50), w=5)
        for i in range(4):
            for j in range(3):
                c = (240, 60, 60) if red and (i + j + k) % 3 == 0 else (90, 200, 120) if (i + j) % 2 else (240, 200, 80)
                cv.circle(x0 + 50 + i * 66, 320 + j * 100, 14, fill=c, w=2)
    cv.circle(540, 900, 140, fill=(10, 12, 30), w=14)   # window
    cv.circle(560, 880, 6, fill=(255, 255, 255), out=None)
    cv.circle(500, 940, 4, fill=(255, 255, 255), out=None)


def frost(cv, k=1.0):
    for x0, y0 in ((0, 0), (W, 0), (0, H), (W, H)):
        cv.glow(x0, y0, 420 * k, (220, 240, 255), 140)


# ---------- scenes: (background, actors) ----------
def launch_bg(cv):
    cv.vgrad((0, 0, W, H), (90, 150, 220), (220, 236, 250))
    cv.vgrad((0, 1650, W, H), (150, 140, 110), (100, 94, 76))


def launch_act(cv, t, d):
    up = ease((t - 1.0) / (d - 1.0)) * 900
    x, base = 300, 1550 - up
    for k in range(10):   # smoke clouds
        u = ((t * 0.6 + k / 10) % 1)
        cv.circle(x + (k - 5) * 60 * (0.5 + u), 1650 - 40 * u, 60 + 80 * u, fill=(240, 240, 240, int(230 * (1 - u * 0.6))), out=None)
    cv.poly([(x - 40, base + 10), (x + 40, base + 10), (x + 10 * math.sin(t * 30), base + 220 + 30 * math.sin(t * 20))], fill=(255, 160, 40), out=None)
    cv.poly([(x - 20, base + 10), (x + 20, base + 10), (x, base + 140)], fill=(255, 240, 150), out=None)
    cv.rect(x - 50, base - 700, x + 50, base, fill=(245, 245, 245), w=5)        # Saturn V
    for yy in (base - 500, base - 250):
        cv.rect(x - 50, yy, x + 50, yy + 40, fill=(30, 30, 34), out=None)
    cv.poly([(x - 50, base - 700), (x + 50, base - 700), (x, base - 820)], fill=(240, 240, 240), w=5)
    cv.line([(x, base - 820), (x, base - 880)], w=6)
    text(cv, x, base - 380, "USA", 34, color=(40, 40, 46))
    for k, (who, xx) in enumerate((("LOVELL", 680), ("HAISE", 880))):   # inset: the crew in the capsule
        cv.circle(xx, 900, 130, fill=(60, 66, 76), w=8)
        astro(cv, who, xx, 1120, 340, 0, t, float_=False, arms=((-150, -170) if Dg.speaking(who, t) else (100, 95), (80, 85)),
              rest="grin", brows="raised")
    s = pop(t, 1.0)
    if s:
        text(cv, 780, 680, "APOLLO 13", 60 * s, color=(255, 255, 255), stroke=5, stroke_color=(20, 30, 60))


def bang_bg(cv):
    cabin(cv, red=True)


def bang_act(cv, t, d):
    shake = 14 * math.sin(t * 50) * max(0, 1 - t / 1.2)
    if t < 0.8:
        cv.glow(540, 900, 700, (255, 120, 60), int(200 * (1 - t / 0.8)))
        text(cv, 540 + shake, 760, "BANG!", 150, color=(255, 90, 60), stroke=8, stroke_color=(255, 255, 255))
    if (t % 0.6) < 0.3:
        cv.glow(540, 300, 600, (255, 40, 40), 110)
        text(cv, 540, 200, "MASTER ALARM", 56, color=(255, 80, 80), stroke=4, stroke_color=(30, 10, 10))
    astro(cv, "SWIGERT", 220 + shake, 1840, 760, 1, t, arms=((-60, -100) if Dg.speaking("SWIGERT", t) else (100, 95), (80, 85)),
          rest="o", brows="worried")
    astro(cv, "LOVELL", 560 - shake, 1860, 800, 1, t, arms=((-60, -100) if Dg.speaking("LOVELL", t) else (-120, -150), (80, 85)),
          rest="flat", brows="worried")
    astro(cv, "HAISE", 880 + shake, 1840, 740, -1, t, arms=((-120, -150), (-60, -30)), rest="o", brows="worried", sweat=True)
    if Dg.speaking("HOUSTON", t):
        cv.rrect(60, 720, 400, 840, 20, fill=(20, 24, 30, 220), w=4)
        text(cv, 230, 780, "HOUSTON  ((•))", 40, color=(140, 220, 160))


def control_bg(cv):
    cv.vgrad((0, 0, W, H), (40, 46, 56), (20, 22, 28))
    cv.rect(60, 160, 1020, 700, fill=(16, 24, 36), w=8)   # big screen
    for y in (1240, 1560):
        cv.rect(0, y, W, y + 80, fill=(120, 120, 110), w=5)   # rows of consoles
        for k in range(5):
            cv.rect(40 + k * 210, y - 90, 200 + k * 210, y, fill=(60, 70, 80), w=4)
            cv.rect(60 + k * 210, y - 74, 180 + k * 210, y - 16, fill=(40, 90, 70), out=None)


def control_act(cv, t, d):
    earth(cv, 230, 450, 110)
    moon(cv, 860, 330, 70)
    u = ease(t / d)
    pts = [(230 + 630 * v, 450 - 120 * math.sin(math.pi * v)) for v in (i / 20 for i in range(21))]
    cv.line(pts, w=5, c=(255, 255, 255, 90))
    back = [(860 - 630 * v, 330 + 230 * math.sin(math.pi * v) + 120 * v) for v in (i / 20 for i in range(int(21 * u) + 1))]
    if len(back) > 1:
        cv.line(back, w=8, c=(255, 200, 60))
    text(cv, 540, 640, "OXYGEN: LOW", 54, color=(255, 80, 80) if (t % 0.8) < 0.4 else (160, 40, 40))
    for who, x in (("HOUSTON", 140), ("ENGINEER", 920)):
        staff(cv, who, x, 1250, 520, 1 if x < 540 else -1, t, rest="o", brows="worried")
    staff(cv, "KRANZ", 620, 1880 + breathe(t), 860, 0, t, arms=((-150, -170) if Dg.speaking("KRANZ", t) else (100, 95), (80, 85)),
          rest="flat", brows="angry")


def lifeboat_bg(cv):
    space(cv, 3)
    earth(cv, 860, 300, 120)


def lifeboat_act(cv, t, d):
    spacecraft(cv, 540, 650, s=1.2, ang=-8 + 2 * math.sin(t), leak=0.6, t=t)
    cv.line([(-30, 1180), (W + 30, 1180)], w=6, c=(80, 80, 90))
    cv.rect(0, 1180, W, H, fill=(64, 60, 70), out=None)   # inside the lunar module
    frost(cv, 0.5 + 0.5 * ease(t / d))
    move = ease(t / (0.6 * d))
    astro(cv, "LOVELL", 600 - 300 * move, 1860, 780, -1, t, arms=((-150, -170) if Dg.speaking("LOVELL", t) else (180, 200), (80, 85)),
          rest="flat", brows="raised")
    cold = Dg.speaking("HAISE", t) or t > Dg.at("HAISE", 0)
    astro(cv, "HAISE", 960 - 180 * move, 1860 + (3 * math.sin(t * 40) if cold else 0), 740, -1, t,
          arms=((120, 60), (60, 120)) if cold else ((100, 95), (80, 85)), rest="o" if cold else "flat", brows="worried")
    astro(cv, "SWIGERT", 160, 1860, 740, 1, t, arms=((120, 60), (60, 120)), rest="flat", brows="worried")
    text(cv, 180, 300, "3°C", 70, color=(170, 220, 255), stroke=4, stroke_color=(20, 30, 50))


def follow_bg(cv):
    en.follow_bg(cv)


def follow_act(cv, t, d):
    follow_char(cv, t, lambda cv, t: astro(cv, "HAISE", 540, 1820, 980, 0, t,
                                           arms=((-120 + 10 * math.sin(t * 3), -150), (40, 90)), brows="raised", rest="grin"))


def air_bg(cv):
    cabin(cv, warm=False, red=True)


def air_act(cv, t, d):
    co2 = 4 + 11 * ease(t / d)
    cv.rrect(640, 1050, 1020, 1230, 20, fill=(20, 24, 30), w=5)
    text(cv, 830, 1110, "CO₂", 44, color=(255, 255, 255))
    text(cv, 830, 1180, f"{co2:.1f}%", 60, color=(255, 80, 80) if co2 > 9 else (240, 200, 80))
    astro(cv, "SWIGERT", 300, 1860, 800, 1, t, arms=((-100, -60), (100, 85)) if Dg.speaking("SWIGERT", t) else ((120, 60), (60, 120)),
          rest="flat", brows="worried", sweat=co2 > 9)
    if t > Dg.at("ENGINEER", 0) - 0.2:   # inset: square filter vs round hole
        cv.rrect(560, 1280, 1040, 1660, 30, fill=(240, 236, 224), w=6)
        cv.rect(620, 1360, 760, 1500, fill=(200, 200, 210), w=6)
        cv.circle(920, 1430, 70, fill=(80, 80, 90), w=6)
        cv.circle(920, 1430, 40, fill=(30, 30, 34), out=None)
        text(cv, 840, 1590, "≠", 90, color=(220, 40, 40))
        text(cv, 690, 1590, "SQUARE", 30, color=(40, 40, 46))
        text(cv, 920, 1590, "ROUND", 30, color=(40, 40, 46))


def fix_bg(cv):
    control_bg(cv)


def fix_act(cv, t, d):
    cv.rect(260, 1100, 820, 1180, fill=(140, 100, 70), w=5)   # table
    u = ease(t / (0.7 * d))
    cv.rect(420, 980, 560, 1100, fill=(200, 200, 210), w=6)    # square filter
    cv.poly([(560, 1000), (560 + 120 * u, 980), (560 + 120 * u, 1100), (560, 1100)], fill=(220, 220, 230, 180), w=4)   # plastic bag
    for k in range(int(5 * u)):
        cv.rect(440 + k * 40, 970 + k * 20, 520 + k * 40, 990 + k * 20, fill=(170, 170, 176), w=2)   # strips of duct tape
    cv.circle(560 + 150 * u, 1040, 40, fill=(80, 80, 90), w=5)
    if u >= 1:
        text(cv, 540, 860, "IT FITS!", 90, color=(90, 220, 120), stroke=6, stroke_color=(20, 20, 20))
    staff(cv, "ENGINEER", 200, 1860 + breathe(t), 820, 1, t, arms=((-20, 10), (20, 40)), rest="grin", brows="raised")
    staff(cv, "HOUSTON", 880, 1860 + breathe(t, 1), 800, -1, t, arms=((-150, -170) if Dg.speaking("HOUSTON", t) else (100, 95), (80, 85)),
          rest="grin")
    text(cv, 540, 430, "MAKE IT FIT!", 64, color=(140, 220, 160))
    o = (740, 1060)
    cv.rrect(o[0] - 70, o[1] - 50, o[0] + 70, o[1] + 50, 14, fill=(170, 170, 176), w=4)   # a roll of duct tape
    cv.circle(o[0], o[1], 26, fill=(60, 60, 66), out=None)


def moon_bg(cv):
    space(cv, 5)
    moon(cv, 540, 1250, 640)


def moon_act(cv, t, d):
    u = t / d
    a = math.pi * (1.1 - 1.2 * u)
    x, y = 540 + 640 * math.cos(a), 1250 - 760 * math.sin(a) * 0.9
    spacecraft(cv, x, y, s=0.6, ang=-math.degrees(a) + 90)
    if u > 0.6:
        earth(cv, 880, 250, 60 + 20 * (u - 0.6))
    if Dg.speaking("HAISE", t) or t > Dg.at("HAISE", 0):
        cv.circle(220, 330, 150, fill=(60, 66, 76), w=8)
        astro(cv, "HAISE", 220, 560, 380, 1, t, float_=False, rest="smile", brows="raised", look=(1, 1))


def splash_bg(cv):
    cv.vgrad((0, 0, W, 1250), (110, 170, 230), (220, 236, 250))
    cv.vgrad((0, 1250, W, H), (40, 110, 160), (20, 60, 100))


def splash_act(cv, t, d):
    t_ok = Dg.at("SWIGERT", 0) - 0.2
    if t < t_ok:   # radio silence, the capsule glowing through the atmosphere
        cv.glow(540, 500, 300, (255, 140, 60), 200)
        cv.poly([(470, 420), (610, 420), (540, 560)], fill=(120, 110, 110), w=4)
        text(cv, 540, 900, "• • •", 80, color=(255, 255, 255))
        cv.rrect(200, 1400, 880, 1520, 20, fill=(20, 24, 30, 220), w=4)
        text(cv, 540, 1460, "NO SIGNAL", 50, color=(255, 120, 120))
    else:
        u = ease((t - t_ok) / (0.5 * (d - t_ok)))
        cy = 300 + 900 * u
        for k, dx in enumerate((-160, 0, 160)):
            cv.chord([540 + dx - 140, cy - 520, 540 + dx + 140, cy - 260], 180, 360, fill=(230, 60, 60) if k % 2 else (250, 250, 250), w=4)
            cv.line([(540 + dx - 130, cy - 390), (540, cy - 40)], w=3)
            cv.line([(540 + dx + 130, cy - 390), (540, cy - 40)], w=3)
        cv.poly([(470, cy - 40), (610, cy - 40), (640, cy + 40), (440, cy + 40)], fill=(150, 140, 136), w=5)
        if u >= 1:
            for k in range(6):
                cv.circle(540 + 140 * math.cos(k + t * 3), 1270 + 20 * math.sin(k + t * 3), 20, fill=(255, 255, 255, 180), out=None)
        if t > Dg.at("KRANZ", 0) - 0.2:
            cheer = 20 * abs(math.sin(t * 6))
            staff(cv, "KRANZ", 820, 1880 - cheer, 720, -1, t, arms=((-150, -170), (-30, -10)), rest="grin", brows="raised")
            staff(cv, "ENGINEER", 240, 1880 - cheer, 680, 1, t, arms=((-150, -170), (-30, -10)), rest="grin", brows="raised")
    cv.rect(0, 1250, W, 1290, fill=(40, 110, 160, 200), out=None)


def end_bg(cv):
    en.follow_bg(cv)


def end_act(cv, t, d):
    follow_char(cv, t, lambda cv, t: astro(cv, "LOVELL", 540, 1820, 1000, 0, t,
                                           arms=((-120 + 10 * math.sin(t * 3), -150), (40, 90)), brows="raised", rest="grin"))
    comments(cv, t)


SCENES = {
    "launch": (launch_bg, launch_act), "bang": (bang_bg, bang_act), "control": (control_bg, control_act),
    "lifeboat": (lifeboat_bg, lifeboat_act), "follow": (follow_bg, follow_act), "air": (air_bg, air_act),
    "fix": (fix_bg, fix_act), "moon": (moon_bg, moon_act), "splash": (splash_bg, splash_act), "end": (end_bg, end_act),
}
VIG = {"follow": 0.4, "end": 0.4, "bang": 0.6, "air": 0.6, "lifeboat": 0.55, "moon": 0.5}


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
