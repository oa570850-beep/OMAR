"""Frame-by-frame animation of the scenes (characters walk, wave, talk, blink; objects move).
Each scene = a static background drawn once + actors drawn on every frame at time t.
python3 anim.py N DUR OUT [--fade-in] [--fade-out]   (used by build.py)"""
import math
import os
import random
import subprocess
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)

from PIL import Image, ImageDraw  # noqa: E402

import draw_all  # noqa: E402,F401  (English label on the follow button)
import scenes as SC  # noqa: E402
from lib import *  # noqa: E402,F401,F403
import lib as LIBM  # noqa: E402

sys.path.insert(0, os.path.join(DIR, "..", "en-common"))
import en  # noqa: E402

en.use(LIBM)

FPS = 30
L, P, D = SC.LUSTIG, SC.POISSON, SC.DEALER


# ---------- motion helpers ----------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def walk(t, rate=1.6, amp=26, arm=22):
    """Walk/run cycle: legs and arms swing in opposite phase; returns legs, arms, bob."""
    ph = t * 2 * math.pi * rate
    s = math.sin(ph)
    l1, l2 = 90 - amp * s, 90 + amp * s
    legs = ((l1, l1 + max(0, 30 * math.sin(ph + 1.2))), (l2, l2 + max(0, 30 * math.sin(ph + math.pi + 1.2))))
    arms = ((90 + arm * s, 80 + arm * s), (90 - arm * s, 80 - arm * s))
    return legs, arms, -10 * abs(math.cos(ph))


def talk(t, on=True):
    return ["grin", "o", "smile", "o", "grin", "smile"][int(t * 8) % 6] if on else "smile"


def blink(t, period=2.3, off=0.0):
    return ((t + off) % period) < 0.12


def wave_arm(t, rise_t=0.0):
    r = ease((t - rise_t) / 0.35)
    w = -100 + 28 * math.sin((t - rise_t) * 2 * math.pi * 2.0)
    return (90 + (-150 - 90) * r, 85 + (w - 85) * r)


def breathe(t, k=0.0):
    return 4 * math.sin(t * 2.2 + k)


def pop(t, t0, d=0.25):
    """Scale 0 -> 1.15 -> 1 starting at t0."""
    u = (t - t0) / d
    if u <= 0:
        return 0.0
    return 1.0 if u >= 1.6 else (1.15 * ease(u) if u < 1 else 1.15 - 0.15 * ease((u - 1) / 0.6))


# ---------- scenes: (background, actors) ----------
def follow_bg(cv, seed):
    room(cv, floor_y=FLOOR, seed=seed, wall0=(70, 56, 80), wall1=(120, 96, 120))
    cv.glow(540, 520, 600, (255, 200, 150), 110)


def follow_act(cv, t, d):
    character(cv, 540, 1780 + breathe(t), h=1000, face=0, arms=(wave_arm(t, 0.2), (80, 85)), mouth=talk(t, t < d - 1.0),
              brows="raised", wink=blink(t), **SAMI)
    s = 1 + 0.05 * math.sin(t * 2 * math.pi * 1.2)
    cv.rrect(540 - 300 * s, 410 - 80 * s, 540 + 300 * s, 410 + 80 * s, 80 * s, fill=(240, 40, 80), w=6)
    text(cv, 540, 412, "FOLLOW", 72 * s, color=(255, 255, 255))
    click = (t % 1.2) < 0.15
    cursor_hand(cv, 760 + (0 if click else 14), 430 + (0 if click else 18), s=0.8)
    for (x, y, f), k in zip(((230, 690, (250, 248, 240)), (850, 760, (220, 240, 255))), (0, 1)):
        comment_bubble(cv, x, y, w=300, h=120, fill=f)
        for j in range(3):
            up = 10 * max(0, math.sin(t * 6 - j * 0.9 - k))
            cv.circle(x - 60 + j * 60, y - up, 14, fill=(120, 120, 130), out=None)


def bg02(cv):
    day_sky(cv, ground=FLOOR, sun=(860, 300))
    SC.eiffel(cv, 540, FLOOR + 30, 1080, rust=True, seed=3)


def act02(cv, t, d):
    rnd = random.Random(5)
    for k in range(9):  # coins keep falling off the tower
        x0 = rnd.uniform(380, 700)
        off = rnd.uniform(0, 1.6)
        u = ((t + off) % 1.6) / 1.6
        side = -1 if x0 < 540 else 1
        x = x0 + side * 260 * u
        y = 900 + rnd.uniform(-200, 200) + 900 * u * u
        SC.coin(cv, x, y, 30)


def bg03(cv):
    room(cv, floor_y=FLOOR, seed=4, wall0=(70, 66, 84), wall1=(120, 112, 130))


def act03(cv, t, d):
    lit = t > 0.45 * d
    if lit:
        cv.glow(540, 330, 260 * (0.9 + 0.1 * math.sin(t * 20)), (255, 236, 150), 120)
        SC.bulb(cv, 540, 330, s=pop(t, 0.45 * d, 0.2) or 1.0)
    else:
        cv.circle(540, 330, 70, fill=(150, 150, 150), w=5)
        cv.rect(508, 390, 572, 440, fill=(170, 170, 176), w=4)
    y = 1840 + breathe(t)
    character(cv, 540, y, h=1050, face=0, arms=((140, 60), (40, 120)), brows="raised" if lit else "neutral",
              mouth="grin" if lit else "flat", wink=blink(t), look=(0, -1) if lit else (0, 1), **L)
    dy = 0 if lit else 6 * math.sin(t * 3)
    newspaper(cv, 330, 1080 + dy, 750, 1380 + dy, ang=-4, seed=2)
    SC.eiffel(cv, 450, 1330 + dy, 200, color=(80, 80, 86))


def bg04(cv):
    room(cv, floor_y=FLOOR, seed=5, wall0=(90, 80, 64), wall1=(140, 126, 100))
    oil_lamp(cv, 170, 1180)


def act04(cv, t, d):
    hit = (t % 1.0)
    lift = 0 if hit > 0.6 else -60 * math.sin(math.pi * hit / 0.6)
    character(cv, 540, 1800 + breathe(t), h=950, face=0, arms=((150, 60), (30 + lift * 0.5, 110 + lift)),
              mouth="grin" if hit > 0.6 else "smile", wink=blink(t), **L)
    table_desk(cv, 100, 980, 1300, 1700)
    cv.rot_rect(400, 1230, 300, 150, -4, fill=SC.PAPER2, lw=5)
    cv.rot_rect(700, 1235, 300, 150, 3, fill=SC.PAPER2, lw=5)
    s1, s2 = pop(t, 0.6), pop(t, 1.6)
    if s1:
        stamp(cv, 400, 1230, "OFFICIAL", 34 * s1, color=SC.RED_, ang=-8)
    if s2:
        stamp(cv, 700, 1235, "PARIS", 40 * s2, color=(40, 80, 170), ang=6)


def bg05(cv):
    SC.hotel_room(cv, seed=6)


def act05(cv, t, d):
    lean = 10 * ease(t / 1.0)
    for k, (x, c) in enumerate(((150, (96, 104, 92)), (930, (110, 90, 110)))):
        f = 1 if x < 540 else -1
        character(cv, x + f * lean, 1700 + breathe(t, k), h=760, face=f, arms=((100, 95), (80, 85)), mouth="o",
                  brows="raised", wink=blink(t, 2.0, k * 0.7), **dict(D, coat=c))
    hand = -40 + 15 * math.sin(t * 4)
    character(cv, 540, 1720 + breathe(t, 2), h=900, face=0, arms=((-140, hand), (80, 85)), mouth=talk(t),
              brows="raised", wink=blink(t, 2.6, 1.1), **L)
    table_desk(cv, 180, 900, 1420, 1720, color=(110, 70, 50))
    folder(cv, 330, 1260, 750, 1420, label="TOP SECRET")


def bg06(cv):
    SC.hotel_room(cv, seed=7)


def act06(cv, t, d):
    u = ease((t - 0.25 * d) / (0.3 * d))
    character(cv, 300, 1800 + breathe(t), h=950, face=1, arms=((-10 + 80 * u, -10 + 95 * u), (110, 85)),
              mouth="smile", brows="raised", wink=blink(t), **P)
    happy = u > 0.95
    character(cv, 800, 1800 + breathe(t, 1), h=1000, face=-1, arms=((190 - 110 * (1 - u), 190 - 105 * (1 - u)), (70, 85)),
              mouth="grin" if happy else "smile", wink=happy and (t % 1.4) < 0.5, **L)
    x = 470 + 220 * u
    y = 1190 - 60 * math.sin(math.pi * u)
    money_bag(cv, x, y, s=1.1)
    if happy:
        for k in range(3):
            v = ((t - 0.55 * d) * 1.3 + k * 0.33) % 1
            cv.circle(x + 120 + 40 * k, y - 140 - 120 * v, 10, fill=(255, 230, 120, int(255 * (1 - v))), out=None)


def bg07(cv):
    night_sky(cv, ground=FLOOR, moon=(840, 260), seed=7)
    SC.eiffel(cv, 220, FLOOR, 520, color=(60, 60, 76))


def act07(cv, t, d):
    x = 260 + 1100 * (t / d) ** 1.8  # starts in view, then speeds off
    for k in range(6):
        cv.line([(x - 520 + k * 40, 1560 + k * 22), (x - 320 + k * 40, 1560 + k * 22)], w=6, c=(200, 200, 210, 120))
    bump = 6 * math.sin(t * 25)
    car(cv, x, 1700 + bump * 0.3, s=1.3, color=(40, 40, 46), face=1)
    money_bag(cv, x - 80, 1340 + bump, s=0.7)
    money_bag(cv, x + 60, 1350 - bump, s=0.6)


def bg08(cv):
    dark_bg(cv, (70, 40, 50), (30, 20, 26))
    police(cv, 900, 1500, h=420, face=-1)
    no_sign(cv, 900, 1220, 120)


def act08(cv, t, d):
    sx = 5 * math.sin(t * 40)
    o, head, r = character(cv, 540 + sx, 1840, h=1150, face=0, arms=((-120, -60), (-60, -120)), brows="worried",
                           mouth="flat", wink=blink(t, 1.5), look=(-1, 0.5), **P)
    hx, hy = head
    a = int(130 + 90 * (0.5 + 0.5 * math.sin(t * 3)))
    for side in (-1, 1):
        cv.ell(hx + side * 0.5 * r, hy + 0.35 * r, 0.28 * r, 0.16 * r, fill=(240, 90, 90, a), out=None)
    for k in range(3):  # sweat drops
        v = (t * 0.9 + k / 3) % 1
        x = hx + (0.9 if k % 2 else -0.9) * r + (k - 1) * 10
        y = hy - 0.4 * r + 0.9 * r * v
        cv.ell(x, y, 10, 16, fill=(150, 200, 255, int(255 * (1 - v))), w=2)


def bg09(cv):
    day_sky(cv, ground=FLOOR, sun=(200, 260))
    SC.eiffel(cv, 700, FLOOR + 20, 980)


def act09(cv, t, d):
    we = 0.4 * d
    if t < we:
        legs, arms, bob = walk(t)
        character(cv, -150 + 480 * t / we, 1820 + bob, h=1000, face=1, arms=arms, legs=legs, mouth="smile", **L)
    else:
        u = t - we
        character(cv, 330, 1820 + breathe(t), h=1000, face=0, arms=(wave_arm(u), (80, 85)), mouth=talk(u, u < 1.6),
                  brows="raised", wink=blink(u), **L)
    s = pop(t, 0.55 * d)
    if s:
        cv.circle(820, 1580, 120 * s, fill=SC.RED_, w=6)
        text(cv, 820, 1585, "2X", 110 * s, color=(255, 255, 255))


def bg10(cv):
    SC.paris_night(cv, seed=9)
    SC.eiffel(cv, 820, FLOOR, 640, color=(70, 70, 86))


def act10(cv, t, d):
    legs, arms, bob = walk(t, rate=2.6, amp=38, arm=40)
    lx = 230 - 520 * ease(t / (0.75 * d))
    character(cv, lx, 1800 + bob, h=880, face=-1, arms=arms, legs=legs, mouth="grin", **L)
    stop = t > 0.7 * d
    if stop:
        police(cv, 420, 1800 + breathe(t), h=880, face=-1, arms=((100, 95), (80, 85)), mouth="o", brows="worried",
               wink=blink(t))
        s = pop(t, 0.72 * d)
        question(cv, 420, 760, 130 * s if s else 1)
    else:
        legs2, arms2, bob2 = walk(t + 0.2, rate=2.6, amp=38, arm=40)
        px = 900 - 480 * (t / (0.7 * d))
        police(cv, px, 1800 + bob2, h=880, face=-1, arms=arms2, legs=legs2, mouth="o", brows="angry")


SCENES = {
    1: (en.follow_bg, en.follow_act),
    2: (bg02, act02), 3: (bg03, act03), 4: (bg04, act04), 5: (bg05, act05), 6: (bg06, act06),
    7: (bg07, act07), 8: (bg08, act08), 9: (bg09, act09), 10: (bg10, act10),
    11: (en.follow_bg, en.follow_act),
}
VIG = {7: 0.5, 8: 0.5, 10: 0.5, 1: 0.4, 11: 0.4}


# video position -> scene id: the follow scene (1) sits mid-reel, right after the deal (6)
ORDER = [2, 3, 4, 5, 6, 1, 7, 8, 9, 10, 11]


def render(n, dur, out, fade_in=False, fade_out=False):
    n = ORDER[n - 1]
    bgf, act = SCENES[n]
    cv = Canvas()
    bgf(cv)
    cv.vignette(VIG.get(n, 0.55))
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
        cv.img = base.copy()
        cv.d = ImageDraw.Draw(cv.img, "RGBA")
        act(cv, i / FPS, dur)
        ff.stdin.write(cv.img.convert("RGB").resize((W, H), Image.LANCZOS).tobytes())
    ff.stdin.close()
    ff.wait()


if __name__ == "__main__":
    a = sys.argv[1:]
    render(int(a[0]), float(a[1]), a[2], "--fade-in" in a, "--fade-out" in a)
