"""Frame-by-frame animation of the diamond-heist scenes (same engine as ../en-eiffel-tower/anim.py).
Each scene = a static background drawn once + actors drawn on every frame at time t.
python3 anim.py N DUR OUT [--fade-in] [--fade-out]   (used by build.py; N = position in the video)"""
import math
import os
import random
import subprocess
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)

from PIL import Image, ImageDraw  # noqa: E402

import draw_all  # noqa: E402  (patches ../diamond-heist with English labels and the channel's follow scene)
import scenes as SC  # noqa: E402
from lib import *  # noqa: E402,F401,F403
import lib as LIBM  # noqa: E402

en = draw_all.en
en.use(LIBM)

FPS = 30
LEO, THIEF = SC.LEO, SC.THIEF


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


def talk(t, on=True):
    return ["grin", "o", "smile", "o", "grin", "smile"][int(t * 8) % 6] if on else "smile"


def blink(t, period=2.3, off=0.0):
    return ((t + off) % period) < 0.12


def breathe(t, k=0.0):
    return 4 * math.sin(t * 2.2 + k)


def pop(t, t0, d=0.25):
    u = (t - t0) / d
    if u <= 0:
        return 0.0
    return 1.0 if u >= 1.6 else (1.15 * ease(u) if u < 1 else 1.15 - 0.15 * ease((u - 1) / 0.6))


def vault(cv, x, y, r, ang=0.0):
    """The round vault door with its wheel turned by ang degrees."""
    cv.circle(x, y, r + 30, fill=(90, 94, 104), w=8)
    cv.circle(x, y, r, fill=(170, 176, 186), w=8)
    cv.circle(x, y, r * 0.55, fill=(140, 146, 156), w=6)
    for k in range(6):
        a = math.radians(k * 60 + ang)
        cv.line([(x, y), (x + r * 0.5 * math.cos(a), y + r * 0.5 * math.sin(a))], w=14, c=(80, 84, 94))
    cv.circle(x, y, r * 0.14, fill=GOLD, w=5)


def sparkle(cv, x, y, s, a=255):
    if s <= 0:
        return
    c = (255, 255, 255, a)
    cv.poly([(x, y - 30 * s), (x + 7 * s, y - 7 * s), (x + 30 * s, y), (x + 7 * s, y + 7 * s),
             (x, y + 30 * s), (x - 7 * s, y + 7 * s), (x - 30 * s, y), (x - 7 * s, y - 7 * s)], fill=c, out=None)


def twinkle(t, k):
    return max(0.0, math.sin(t * 3.0 + k * 1.7)) ** 3


def briefcase(cv, hand, s=1.0):
    hx, hy = hand
    cv.arc(hx, hy + 18 * s, 26 * s, 180, 360, w=8 * s, c=OUT)
    cv.rrect(hx - 90 * s, hy + 18 * s, hx + 90 * s, hy + 140 * s, 14 * s, fill=(90, 60, 40), w=5 * s)
    cv.rect(hx - 12 * s, hy + 50 * s, hx + 12 * s, hy + 66 * s, fill=GOLD, w=3 * s)


def beam(cv, hand, face, ang, length=330, a=70):
    hx, hy = hand
    a0, a1 = math.radians(ang - 14), math.radians(ang + 14)
    cv.poly([(hx, hy), (hx + face * length * math.cos(a0), hy + length * math.sin(a0)),
             (hx + face * length * math.cos(a1), hy + length * math.sin(a1))], fill=(255, 240, 170, a), out=None)


# ---------- scenes: (background, actors) ----------
def bg02(cv):  # the building, the vault below
    day_sky(cv, ground=900, sun=(880, 220))
    bank(cv, 160, 920, 300, 900, label="DIAMOND")
    cv.rect(0, 900, W, H, fill=(90, 74, 60), out=None)
    cv.rect(140, 1180, 940, 1800, fill=(50, 54, 64), w=6)


def act02(cv, t, d):
    vault(cv, 540, 1490, 220, ang=40 * t)
    bob = 22 * math.sin(t * 2 * math.pi * 1.1)
    cv.arrow(540, 930 + bob, 540, 1140 + bob, c=GOLD, w=12, head=34)
    for k, (x, y) in enumerate(((300, 1300), (780, 1320), (330, 1680), (760, 1690))):
        SC.diamond(cv, x, y, s=0.6)
        sparkle(cv, x + 20, y - 30, twinkle(t, k))


def bg03(cv):  # ten layers of security
    SC.basement(cv, 2)
    for x, y in ((150, 700), (930, 700), (150, 1350), (930, 1350)):
        cv.circle(x, y, 80, fill=(250, 248, 240), w=5)
    text(cv, 150, 705, "°C", 60, color=RED)
    cv.rrect(895, 1340, 965, 1400, 10, fill=GOLD, w=4)
    cv.arc(930, 1340, 26, 180, 360, w=8, c=OUT)


def act03(cv, t, d):
    vault(cv, 540, 1000, 300, ang=-25 * t)
    face = 1 if math.sin(t * 1.3) > 0 else -1  # the camera sweeps
    cctv(cv, 120 if face > 0 else 260, 380, s=1.2, face=face)
    for k, rr in enumerate((25, 45, 65)):  # radar waves
        on = ((t * 2 - k * 0.3) % 1) < 0.6
        if on:
            cv.arc(930, 730, rr, 225, 315, w=5, c=(60, 120, 200))
    cv.circle(150, 1350, 30, fill=RED if (t % 0.8) < 0.4 else (120, 30, 30), w=4)
    s = pop(t, 0.6, 0.3) or 0
    if s:
        cv.rrect(540 - 240 * s, 1590 - 90 * s, 540 + 240 * s, 1590 + 90 * s, 40 * s, fill=GOLD, w=6)
        text(cv, 540, 1590, "10 LAYERS", 72 * s)


def bg04(cv):  # the fake dealer
    room(cv, floor_y=FLOOR, seed=3, wall0=(150, 140, 120), wall1=(210, 200, 180))


def act04(cv, t, d):
    we = 0.45 * d
    if t < we:
        legs, arms, bob = walk(t)
        x = -160 + 540 * t / we
        o, head, r = character(cv, x, 1780 + bob, h=1000, face=1, arms=(arms[0], (80, 85)), legs=legs, mouth="smile", **LEO)
    else:
        u = t - we
        tip = 20 * max(0.0, math.sin(u * 2 * math.pi * 0.6))
        o, head, r = character(cv, 380, 1780 + breathe(t), h=1000, face=1, arms=((60 - tip, 90 - 2 * tip), (80, 85)),
                               mouth=talk(u, u < 2.4), wink=blink(u), **LEO)
    briefcase(cv, o[1])
    greet = t > we + 0.3
    o2, head2, r2 = character(cv, 860, 1780 + breathe(t, 1), h=900, face=-1,
                              arms=((100, 95), (-30 + 15 * math.sin(t * 5), -60) if greet else (80, 85)),
                              mouth="grin" if greet else "smile", wink=blink(t, 2.6, 0.8), glasses=False, scarf=False,
                              coat=(60, 60, 70))
    cap(cv, head2, r2, face=0, color=(40, 40, 50))


def bg05(cv):  # studying the floor plan
    room(cv, floor_y=FLOOR, seed=4, wall0=(60, 64, 80), wall1=(100, 104, 120))
    cv.rect(120, 340, 960, 980, fill=(240, 236, 220), w=6)
    cv.rect(200, 420, 600, 760, w=5, out=(60, 90, 160))
    cv.rect(600, 420, 880, 600, w=5, out=(60, 90, 160))
    cv.rect(600, 600, 880, 900, w=5, out=(60, 90, 160))


def act05(cv, t, d):
    pts = ((260, 860), (480, 880), (880, 380), (740, 760))
    k = min(3, int(t / (d / 4)))
    for j, (x, y) in enumerate(pts[:3]):
        if j <= k:
            cv.circle(x, y, 14 * (pop(t, j * d / 4, 0.2) or 1), fill=RED, w=3)
    rr = 70 * (1 + 0.08 * math.sin(t * 6))
    if t > 0.6 * d:
        cv.circle(740, 760, rr, w=8, out=RED)
    tx, ty = pts[k]
    ang = math.degrees(math.atan2(ty - 1100, tx - 540))  # arm points at the current pin
    character(cv, 540, 1800 + breathe(t), h=860, face=0, arms=((100, 95), (ang, ang - 10)), mouth="smile",
              brows="raised", wink=blink(t), look=((tx - 540) / 400, -1), **LEO)


def bg06(cv):  # down to the basement
    SC.basement(cv, 5)
    stairs_down(cv, 0, 500, n=8, dx=130, dy=110, c0=(90, 90, 100))


def act06(cv, t, d):
    for k in range(3):
        p = min(6.4, 0.6 + k * 1.9 + 2.6 * t / d)  # step index along the stairs (staggered)
        x, gy = p * 130 + 80 + 65, 500 + p * 110
        legs, arms, bob = walk(t + k * 0.3, rate=1.4)
        o, head, r = character(cv, x, gy + bob, h=560, face=1, arms=((-20, -40), arms[1]), legs=legs, mouth="flat",
                               wink=blink(t, 2.0, k), **THIEF)
        beam(cv, o[0], 1, 25 + 12 * math.sin(t * 2.5 + k), a=80)


def bg07(cv):  # open boxes and the loot
    SC.basement(cv, 6)
    for k in range(20):
        x, y = 110 + (k % 5) * 215, 380 + (k // 5) * 200
        cv.rect(x - 95, y - 85, x + 95, y + 85, fill=(170, 176, 186), w=5)
        cv.circle(x + 60, y, 10, fill=(110, 110, 120), w=3)
    cv.rrect(240, 1300, 840, 1700, 40, fill=(40, 40, 46), w=6)


def act07(cv, t, d):
    for k in range(20):  # the boxes open one after another
        if k % 3 == 1:
            continue
        x, y = 110 + (k % 5) * 215, 380 + (k // 5) * 200
        t0 = 0.12 * k * (d / 5) / 2
        if t > t0:
            cv.rect(x - 75, y - 65, x + 75, y + 65, fill=(30, 30, 36), w=4)
            SC.diamond(cv, x, y, s=0.5 * (pop(t, t0, 0.2) or 1))
            sparkle(cv, x + 30, y - 30, 0.6 * twinkle(t, k))
    for j, (x, y) in enumerate(((340, 1290), (480, 1270), (640, 1290), (760, 1280), (560, 1240))):
        s = pop(t, 0.3 + 0.25 * j, 0.25)
        if s:
            SC.diamond(cv, x, y - 30 * (1 - min(1, s)), s=s)
            sparkle(cv, x + 25, y - 35, twinkle(t, j + 3))
    s = pop(t, 0.45 * d, 0.3)
    if s:
        text(cv, 540, 1540, "$100M", 120 * s, color=GOLD, stroke=5)


def bg08(cv):  # the trash bag in the forest
    cv.vgrad((0, 0, W, H), (14, 18, 40), (30, 40, 60))
    cv.circle(860, 260, 60, fill=(240, 236, 210), out=None)
    for k in range(7):
        x = 60 + k * 170
        cv.rect(x - 14, 700, x + 14, 1300, fill=(50, 36, 30), out=None)
        cv.poly([(x - 120, 900), (x, 560 + (k % 2) * 60), (x + 120, 900)], fill=(30, 70, 50), w=4)
    cv.rect(0, 1300, W, H, fill=(40, 36, 34), out=None)


def act08(cv, t, d):
    stop0, stop1 = 0.3 * d, 0.6 * d
    if t < stop0:
        x = 1400 - 700 * ease(t / stop0)
    elif t < stop1:
        x = 700
    else:
        x = 700 - 1200 * ((t - stop1) / (d - stop1)) ** 1.6
    bump = 5 * math.sin(t * 25) if (t < stop0 or t > stop1) else 0
    car(cv, x, 1600 + bump * 0.3, s=1.6, color=(60, 60, 70), face=-1)
    th = stop0 + 0.1 * d
    if t > th:  # the bag flies out of the window and lands between the trees
        u = ease((t - th) / (0.18 * d))
        bx = 640 + (300 - 640) * u
        by = 1380 + (1440 - 1380) * u - 260 * math.sin(math.pi * u)
        trash_bag(cv, bx, by, s=1.4)
        if u < 1:
            motion_lines(cv, bx + 160, by - 20, n=3, dx=60)
    if stop1 < t:
        for k in range(4):
            v = ((t - stop1) * 2 + k * 0.25) % 1
            cv.circle(x + 240 + 80 * v, 1640 - 20 * v, 20 + 30 * v, fill=(160, 160, 170, int(120 * (1 - v))), out=None)


def bg09(cv):  # the landowner finds the bag
    day_sky(cv, ground=FLOOR, sun=(900, 240))
    for k in range(4):
        x = 100 + k * 300
        cv.rect(x - 14, 600, x + 14, FLOOR, fill=(90, 64, 44), out=None)
        cv.poly([(x - 140, 820), (x, 420), (x + 140, 820)], fill=(70, 150, 90), w=4)


def act09(cv, t, d):
    we = 0.3 * d
    found = t > 0.45 * d
    man = dict(glasses=True, scarf=False, mustache=True, coat=(110, 130, 80))
    if t < we:
        legs, arms, bob = walk(t)
        character(cv, -150 + 450 * t / we, 1800 + bob, h=900, face=1, arms=arms, legs=legs, mouth="smile", **man)
    else:
        sx = 4 * math.sin(t * 30) if found and t < 0.55 * d else 0
        character(cv, 300 + sx, 1800 + breathe(t), h=900, face=1,
                  arms=((-20, -40), (100, 85)) if found else ((40, 70), (60, 80)),
                  mouth="o" if found else "flat", brows="raised" if found else "neutral", wink=blink(t), **man)
    trash_bag(cv, 620, 1600, s=1.4)
    s = pop(t, 0.45 * d, 0.3)
    if s:
        lift = 30 * math.sin(t * 2.4)
        cv.glow(760, 1200 + lift, 200 * s, (255, 240, 170), 200)
        folder(cv, 620, 1300 + lift * 0.5, 760, 1400 + lift * 0.5, label=None)
        SC.sandwich(cv, 760, 1200 + lift, s=0.9 * s)
        sparkle(cv, 900, 1130 + lift, twinkle(t, 1))


def bg10(cv):  # prison; the diamonds still missing
    dark_bg(cv, (40, 40, 46), (20, 20, 24))


def act10(cv, t, d):
    fl = 14 * math.sin(t * 2.0)
    cv.glow(540, 460 + fl, 220, (170, 230, 255), 90)
    SC.diamond(cv, 540, 460 + fl, s=2.2)
    sparkle(cv, 640, 380 + fl, twinkle(t, 2))
    s = pop(t, 0.4, 0.3)
    if s:
        question(cv, 760, 360 - fl, 200 * s, c=GOLD)
    hold = -150 + 8 * math.sin(t * 4)
    character(cv, 540, 1800 + breathe(t), h=1000, face=0, arms=((hold, -170), (-30, -10 + 6 * math.sin(t * 3))),
              mouth="wavy", brows="worried", wink=blink(t, 2.0), look=(0, -1), **LEO)
    bars(cv, 100, 760, 980, 1840, n=7)


SCENES = {
    1: (en.follow_bg, en.follow_act),
    2: (bg02, act02), 3: (bg03, act03), 4: (bg04, act04), 5: (bg05, act05), 6: (bg06, act06),
    7: (bg07, act07), 8: (bg08, act08), 9: (bg09, act09), 10: (bg10, act10),
    11: (en.follow_bg, en.follow_act),
}
VIG = {1: 0.4, 3: 0.5, 6: 0.65, 7: 0.55, 8: 0.6, 10: 0.55, 11: 0.4}

# video position -> scene id: the follow scene (1) sits mid-reel, right after the $100M reveal (7)
ORDER = [2, 3, 4, 5, 6, 7, 1, 8, 9, 10, 11]


def render(n, dur, out, fade_in=False, fade_out=False):
    n = ORDER[n - 1]
    bgf, act = SCENES[n]
    cv = Canvas()
    bgf(cv)
    cv.vignette(VIG.get(n, 0.5))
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


def still(n, t, dur, out):
    """One frame of video position n at time t (for checking)."""
    n = ORDER[n - 1]
    bgf, act = SCENES[n]
    cv = Canvas()
    bgf(cv)
    cv.vignette(VIG.get(n, 0.5))
    cv.d = ImageDraw.Draw(cv.img, "RGBA")
    act(cv, t, dur)
    cv.img.convert("RGB").resize((W // 3, H // 3)).save(out)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "still":
        still(int(a[1]), float(a[2]), float(a[3]), a[4])
    else:
        render(int(a[0]), float(a[1]), a[2], "--fade-in" in a, "--fade-out" in a)
