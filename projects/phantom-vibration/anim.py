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


def buzz_lines(cv, x, y, t, r=110, c=(255, 220, 90)):
    for k in (0, 1):
        rr = r + k * 36 + 10 * math.sin(t * 40)
        cv.arc(x, y, rr, 150, 210, w=9, c=c)
        cv.arc(x, y, rr, -30, 30, w=9, c=c)


def big_title(cv, s, y, size, color=(255, 220, 90)):
    if size > 1:
        text(cv, 540, y, s, size, color=color, stroke=6, stroke_color=(35, 25, 22))


def bag(cv, x, y, s=1.0):
    cv.arc(x, y - 110 * s, 90 * s, 180, 360, w=18 * s, c=(90, 55, 40))
    cv.rrect(x - 150 * s, y - 110 * s, x + 150 * s, y + 130 * s, 40 * s, fill=(170, 100, 60), w=6)
    cv.rect(x - 150 * s, y - 50 * s, x + 150 * s, y - 20 * s, fill=(130, 75, 45), w=4)


# ---------- scenes ----------
def purple_bg(cv):
    purple_room(cv, 21)


def buzz_act(cv, t, d):
    took = t > d * 0.55
    o, head, r = sami(cv, 540, 1840 + breathe(t), 900, 0, t,
                      arms=((100, 95), (80, 85)) if not took else ((100, 95), (-30, -60)),
                      rest="o" if not took else "flat", brows="raised" if not took else "worried",
                      look=(0, 1) if not took else (0.8, -0.3))
    if not took:
        buzz_lines(cv, 600, 1560, t, r=60)
        big_title(cv, "بززز", 560, 130 * pop(t, 0.2))
    else:
        phone_v(cv, 790, 720, w=260, h=460, screen=(40, 44, 58), glow=False)
        text(cv, 790, 720, "لا إشعارات", 36, color=(220, 220, 230))
        if pop(t, d * 0.6) > 0.1:
            question(cv, 260, 600, 220 * pop(t, d * 0.6))


def crowd_act(cv, t, d):
    phone_v(cv, 540, 620, w=240, h=420)
    buzz_lines(cv, 540, 620, t, r=170)
    t0 = d * 0.45
    for k in range(10):
        u = pop(t, t0 + 0.07 * k)
        if u:
            mini_person(cv, 140 + k * 89, 1120, s=1.3 * u, color=(255, 220, 90) if k < 9 else (150, 150, 160))
    if t > t0 + 0.8:
        big_title(cv, "٩ من كل ١٠", 1220, 96 * pop(t, t0 + 0.8))


def radar_bg(cv):
    cv.vgrad((0, 0, W, H), (40, 30, 70), (20, 16, 36))


def radar_act(cv, t, d):
    cx, cy = 540, 760
    for k in (1, 2, 3):
        cv.circle(cx, cy, 140 * k, fill=None, w=5, out=(120, 220, 140, 130))
    a = t * 3
    cv.line([(cx, cy), (cx + 420 * math.cos(a), cy + 420 * math.sin(a))], w=14, c=(120, 220, 140))
    brain(cv, cx, cy, s=1.0, glow=(120, 220, 140))
    for k in range(3):
        u = (t * 0.6 + k / 3) % 1
        phone_v(cv, 160 + 380 * k, 1620 - 80 * math.sin(u * math.pi), w=110, h=190, glow=False)
    big_title(cv, "هل وصلت رسالة؟", 1180, 70 * pop(t, 0.8), color=(255, 255, 255))


def mistake_act(cv, t, d):
    o, head, r = sami(cv, 300, 1840, 820, 1, t, arms=((100, 95), (80, 85)), rest="o", brows="raised", look=(1, -0.4))
    jitter = 8 * math.sin(t * 45) if (t % 1.4) < 0.5 else 0
    cv.circle(330 + jitter, 1560, 70, fill=None, w=8, out=(255, 220, 90))
    cv.arrow(420, 1500, 740, 800, c=(255, 220, 90), w=14, head=44)
    brain(cv, 780, 620, s=0.8)
    u = pop(t, d * 0.55)
    if u:
        cv.rrect(780 - 190 * u, 320 - 60 * u, 780 + 190 * u, 320 + 60 * u, 30, fill=(230, 60, 80), w=5)
        text(cv, 780, 322, "إشعار", 64 * u, color=(255, 255, 255))


def bag_act(cv, t, d):
    tip_badge(cv, 160, 420, "١", r=80)
    bag(cv, 780, 1000, s=1.2)
    u = ease(clamp((t - 0.8) / 1.6))
    px, py = 420 + 360 * u, 900 - 300 * math.sin(u * math.pi) + 40 * u
    if u < 0.98:
        phone_v(cv, px, py, w=130, h=230, glow=False)
    o, head, r = sami(cv, 320, 1850 + breathe(t), 880, 1, t,
                      arms=((100, 95), (-20, -30)) if u < 0.98 else ((100, 95), (80, 85)),
                      rest="smile" if u > 0.9 else "flat", brows="raised")
    if t > 2.6:
        big_title(cv, "في الحقيبة", 560, 80 * pop(t, 2.6), color=(120, 220, 140))


def off_act(cv, t, d):
    tip_badge(cv, 160, 420, "٢", r=80)
    off = t > 1.4
    phone_v(cv, 540, 780, w=360, h=640, screen=(40, 44, 58), glow=not off)
    text(cv, 540, 640, "الاهتزاز", 56, color=(255, 255, 255))
    kx = 620 - 160 * ease(clamp((t - 1.4) / 0.4))
    cv.rrect(410, 750, 670, 850, 50, fill=(150, 150, 160) if off else (120, 220, 140), w=5)
    cv.circle(kx, 800, 44, fill=(255, 255, 255), w=5)
    if not off:
        buzz_lines(cv, 540, 780, t, r=220)
    cursor_hand(cv, kx + 30, 830, s=1.0)
    sami(cv, 200, 1860, 660, 1, t, arms=((100, 95), (80, 85)), rest="smile", brows="raised")


def times_act(cv, t, d):
    tip_badge(cv, 160, 420, "٣", r=80)
    for k, hh in enumerate(("الساعة ١٠ صباحًا", "الساعة ٢ ظهرًا", "الساعة ٨ مساءً")):
        u = pop(t, 0.4 + 0.6 * k)
        if u:
            y = 560 + 200 * k
            cv.rrect(540 - 280 * u, y - 70 * u, 540 + 280 * u, y + 70 * u, 36, fill=(250, 248, 240), w=5)
            text(cv, 590, y + 4, hh, 48 * u, color=(40, 60, 140))
            if t > 1.2 + 0.6 * k:
                cv.line([(330, y), (355, y + 26), (400, y - 28)], w=16, c=(60, 170, 90))
    sami(cv, 880, 1860, 660, -1, t, arms=((-60, -100), (80, 85)), rest="grin", brows="raised")


def comment_act(cv, t, d):
    def buzz_icon(cv, x, y):
        text(cv, x, y, "؟", 70, color=(240, 80, 110))
    bubbles(cv, t, y=560, last=buzz_icon)
    sami(cv, 540, 1820, 1000, 0, t, talk=True, arms=((-60, -100), (80, 85)), rest="smile", brows="raised")


SCENES = {
    "buzz": (purple_bg, buzz_act), "crowd": (purple_bg, crowd_act), "radar": (radar_bg, radar_act),
    "mistake": (purple_bg, mistake_act), "bag": (purple_bg, bag_act), "off": (purple_bg, off_act),
    "times": (purple_bg, times_act), "comment": (purple_bg, comment_act), "follow": (follow_scene_bg, follow_scene_act),
}
VIG = {"radar": 0.5, "follow": 0.35, "comment": 0.35}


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
