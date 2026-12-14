"""مكتبة رسم فيديو يوتيوب «طالب لم ينم ١١ يومًا» (أفقي 1920x1080).
تعيد استعمال محرّك الرسم والشخصية من مشروع منحنى النسيان، وعناصر مشروع التسويف.
"""
import importlib.util
import math
import os
import random

from PIL import ImageFont

DIR = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


E = _load("engine", os.path.join(DIR, "..", "forgetting-curve", "draw_scenes.py"))
E.W, E.H = 1920, 1080
E.IMG_OUT = os.path.join(DIR, "images")
P = _load("proc", os.path.join(DIR, "..", "procrastination", "draw_scenes.py"))
P.E.W, P.E.H, P.E.IMG_OUT = E.W, E.H, E.IMG_OUT  # المحرّك نفسه محمَّل مرتين

Canvas, character, pt = E.Canvas, E.character, E.pt
W, H = E.W, E.H
OUT, PAPER, BLUE, RED, GREEN = E.OUT, E.PAPER, E.BLUE, E.RED, E.GREEN
WOOD, WOOD_D, BRASS, CHALK = E.WOOD, E.WOOD_D, E.BRASS, E.CHALK
SKIN = E.SKIN
GOLD = (240, 196, 90)
NIGHT0, NIGHT1 = (10, 14, 34), (34, 44, 84)

# أزياء الشخصيات
RANDY = dict(glasses=False, scarf=True, coat=(70, 120, 92))
BRUCE = dict(glasses=True, scarf=False, coat=(150, 108, 76))
DEMENT = dict(glasses=True, scarf=False, coat=(232, 232, 226), long_coat=True, mustache=True)
VIEWER = dict(glasses=True, scarf=True)

FONT = "/usr/share/fonts/truetype/noto/NotoKufiArabic-Bold.ttf"
FONT_LAT = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def text(cv, x, y, s, size, color=OUT, anchor="mm", stroke=0, stroke_color=OUT):
    latin = not any(0x600 <= ord(ch) <= 0x6FF for ch in s)
    f = ImageFont.truetype(FONT_LAT if latin else FONT, int(size * E.S))
    cv.d.text((x * E.S, y * E.S), s, font=f, fill=color, anchor=anchor,
              stroke_width=int(stroke * E.S), stroke_fill=stroke_color)


# ---------- غرف وخلفيات ----------
def room(cv, floor_y=760, seed=1, wall0=(96, 70, 52), wall1=(150, 116, 88), floor0=(136, 112, 94), floor1=(78, 60, 50)):
    cv.vgrad((0, 0, W, floor_y), wall0, wall1)
    rnd = random.Random(seed)
    for y in range(60, floor_y - 20, 96):
        k1, k2, k3 = rnd.randint(-10, 18), rnd.randint(-10, 18), rnd.randint(-10, 18)
        cv.line([(-10, y), (500, y + k1), (1200, y + k2), (W + 10, y + k3)], w=3, c=(70, 50, 38, 150))
    cv.vgrad((0, floor_y, W, H), floor0, floor1)
    for i in range(-6, 7):
        x = W / 2 + i * 220
        cv.line([(W / 2 + (x - W / 2) * 0.55, floor_y), (x + (x - W / 2) * 0.9, H)], w=2.5, c=(60, 45, 38, 70))
    cv.line([(0, floor_y), (W, floor_y)], w=8, c=(66, 48, 38))


def night_room(cv, seed=1, floor_y=760):
    room(cv, floor_y, seed, wall0=(40, 34, 48), wall1=(72, 60, 70), floor0=(76, 64, 62), floor1=(40, 32, 34))


def dark_bg(cv, c0=(22, 26, 40), c1=(50, 40, 56)):
    cv.vgrad((0, 0, W, H), c0, c1)


def rays(cv, cx, cy, color=(255, 200, 120, 22), n=20):
    for k in range(n):
        a0, a1 = math.radians(k * 360 / n), math.radians(k * 360 / n + 360 / n / 2)
        cv.poly([(cx, cy), (cx + 3000 * math.cos(a0), cy + 3000 * math.sin(a0)),
                 (cx + 3000 * math.cos(a1), cy + 3000 * math.sin(a1))], fill=color, out=None)


def night_sky(cv, ground=820, moon=(1600, 200), seed=3):
    cv.vgrad((0, 0, W, ground), NIGHT0, NIGHT1)
    rnd = random.Random(seed)
    for _ in range(70):
        x, y = rnd.uniform(0, W), rnd.uniform(0, ground * 0.7)
        cv.circle(x, y, rnd.uniform(1.5, 3.5), fill=(255, 255, 230, rnd.randint(120, 230)), out=None)
    if moon:
        cv.glow(*moon, 240, (200, 210, 255), 90)
        cv.circle(*moon, 60, fill=(240, 236, 210), out=None)
    cv.vgrad((0, ground, W, H), (50, 50, 58), (24, 24, 30))


def day_sky(cv, ground=760, sun=(1650, 170)):
    cv.vgrad((0, 0, W, ground), (120, 180, 230), (236, 222, 190))
    if sun:
        cv.glow(*sun, 260, (255, 230, 150), 150)
        cv.circle(*sun, 70, fill=(255, 226, 120), out=None)
    cv.vgrad((0, ground, W, H), (170, 150, 120), (120, 100, 80))


def palm(cv, x, base, h=420):
    top = (x + 30, base - h)
    cv.line([(x, base), (x + 10, base - h * 0.5), top], w=22, c=(120, 90, 60))
    for a in (-160, -125, -90, -55, -20):
        tip = pt(*top, a, 170)
        mid = pt(*top, a, 90)
        cv.oline([top, (mid[0], mid[1] - 20), tip], w=16, c=(70, 130, 70), ow=3)


def street_lamp(cv, x, gy, h=520):
    cv.line([(x, gy), (x, gy - h)], w=14, c=(50, 54, 62))
    cv.line([(x, gy - h), (x + 80, gy - h + 10)], w=10, c=(50, 54, 62))
    cv.glow(x + 80, gy - h + 40, 260, (255, 210, 130), 120)
    cv.poly([(x + 50, gy - h + 10), (x + 110, gy - h + 10), (x + 100, gy - h + 40), (x + 60, gy - h + 40)], fill=(255, 226, 150), w=4)


# ---------- أدمغة ورموز ----------
BRAIN = (232, 160, 170)


def brain(cv, cx, cy, s=1.0, color=BRAIN, glow=None, folds=True):
    if glow:
        cv.glow(cx, cy, 420 * s, glow, 120)
    dark = tuple(max(0, c - 45) for c in color)
    rnd = random.Random(4)
    for k in range(9):
        a = math.radians(180 + k * 22.5)
        cv.ell(cx + 230 * s * math.cos(a), cy + 40 * s + 150 * s * math.sin(a), 95 * s, 85 * s, fill=color, w=5)
    cv.ell(cx, cy + 40 * s, 260 * s, 150 * s, fill=color, w=5)
    cv.ell(cx + 150 * s, cy + 170 * s, 80 * s, 45 * s, fill=dark, w=5)  # المخيخ
    cv.line([(cx + 60 * s, cy + 170 * s), (cx + 80 * s, cy + 260 * s)], w=26 * s, c=dark)
    if folds:
        cv.line([(cx, cy - 110 * s), (cx - 10 * s, cy + 120 * s)], w=5, c=dark)
        for _ in range(9):
            x, y = cx + rnd.uniform(-200, 200) * s, cy + rnd.uniform(-110, 110) * s
            cv.arc(x, y, rnd.uniform(25, 45) * s, rnd.randint(0, 180), rnd.randint(200, 330), w=4, c=dark)


def question(cv, x, y, s, c=GOLD):
    text(cv, x, y, "؟", s, color=c, stroke=6)


def zzz(cv, x, y, s=1.0, c=(235, 235, 255)):
    for i, (dx, dy, z) in enumerate(((0, 0, 40), (50, -60, 56), (115, -140, 74))):
        text(cv, x + dx * s, y + dy * s, "Z", z * s, color=c, stroke=4)


def no_sign(cv, x, y, r, w=18):
    cv.circle(x, y, r, fill=None, out=RED, w=w)
    cv.line([pt(x, y, -135, r * 0.95), pt(x, y, 45, r * 0.95)], w=w, c=RED)


# ---------- أشياء ----------
def bed(cv, x0, x1, top, gy, blanket=(70, 110, 160)):
    cv.rrect(x0 - 30, top - 260, x0 + 30, gy, 14, fill=WOOD_D, w=5)
    cv.rrect(x1 - 30, top - 120, x1 + 30, gy, 14, fill=WOOD_D, w=5)
    cv.rect(x0, top, x1, top + 60, fill=(235, 230, 220), w=5)
    cv.rect(x0, top + 60, x1, top + 110, fill=WOOD, w=5)
    cv.rrect(x0 + 10, top - 60, x0 + 170, top + 10, 26, fill=(245, 242, 235), w=5)


def blanket(cv, x0, x1, top, color=(70, 110, 160)):
    cv.poly([(x0, top - 50), (x1, top - 30), (x1 + 10, top + 80), (x0 - 10, top + 80)], fill=color, w=5)


def sleeper(cv, x0, x1, top, mouth="smile", color=(70, 110, 160), **kw):
    """شخص نائم في السرير: الرأس على الوسادة والبطانية فوقه."""
    bed(cv, x0, x1, top, top + 260)
    hx, hy = x0 + 100, top - 70
    r = 70
    cv.circle(hx, hy, r, fill=SKIN, w=5)
    for ex in (hx - 18, hx + 26):
        cv.arc(ex, hy - 4, 12, 20, 160, w=4)
    if mouth == "smile":
        cv.arc(hx + 6, hy + 14, 16, 30, 150, w=4)
    pts = []
    for i in range(10):
        a = math.radians(200 + 140 * i / 9)
        rr = r * (0.95 if i % 2 == 0 else 1.25)
        pts.append((hx + rr * math.cos(a), hy + rr * math.sin(a)))
    cv.poly(pts + [(hx + 0.9 * r, hy - 0.25 * r), (hx - 0.9 * r, hy - 0.25 * r)], fill=E.HAIR, w=3)
    blanket(cv, x0 + 150, x1, top, color)


def alarm(cv, x, y, s=1.0, ring=False):
    if ring:
        for k in (1, 2):
            cv.arc(x, y, 80 * s + k * 22, 200, 250, w=5, c=(255, 240, 200))
            cv.arc(x, y, 80 * s + k * 22, 290, 340, w=5, c=(255, 240, 200))
    for sgn in (-1, 1):
        cv.circle(x + sgn * 40 * s, y - 52 * s, 18 * s, fill=RED, w=4)
        cv.line([(x + sgn * 30 * s, y + 48 * s), (x + sgn * 44 * s, y + 68 * s)], w=6)
    cv.circle(x, y, 60 * s, fill=RED, w=5)
    cv.circle(x, y, 44 * s, fill=PAPER, w=4)
    cv.line([(x, y), (x, y - 32 * s)], w=5)
    cv.line([(x, y), (x + 24 * s, y + 8 * s)], w=5)


def clock_face(cv, x, y, r, hour=3, minute=0, fill=PAPER):
    cv.circle(x, y, r, fill=fill, w=6)
    for a in range(0, 360, 30):
        cv.line([pt(x, y, a, r * 0.78), pt(x, y, a, r * 0.9)], w=3)
    cv.line([(x, y), pt(x, y, -90 + hour * 30 + minute * 0.5, r * 0.45)], w=7)
    cv.line([(x, y), pt(x, y, -90 + minute * 6, r * 0.7)], w=5)
    cv.circle(x, y, 7, fill=OUT, out=None)


def stopwatch(cv, x, y, r=90, sweep=40):
    cv.rect(x - 16, y - r - 34, x + 16, y - r, fill=(180, 180, 186), w=4)
    cv.circle(x, y, r, fill=(240, 240, 236), w=6)
    cv.chord([x - r * 0.8, y - r * 0.8, x + r * 0.8, y + r * 0.8], -90, -90 + sweep, fill=(255, 180, 160), out=None)
    cv.line([(x, y), pt(x, y, -90 + sweep, r * 0.75)], w=6, c=RED)
    cv.circle(x, y, 8, fill=OUT, out=None)


def basketball(cv, x, y, r=40):
    cv.circle(x, y, r, fill=(226, 120, 50), w=4)
    cv.line([(x - r, y), (x + r, y)], w=3)
    cv.line([(x, y - r), (x, y + r)], w=3)
    cv.arc(x - r * 1.1, y, r * 0.9, -60, 60, w=3)
    cv.arc(x + r * 1.1, y, r * 0.9, 120, 240, w=3)


def hoop(cv, x, gy):
    cv.line([(x, gy), (x, gy - 560)], w=14, c=(60, 60, 66))
    cv.rect(x - 130, gy - 640, x + 30, gy - 520, fill=(245, 245, 240), w=5)
    cv.rect(x - 90, gy - 600, x - 20, gy - 550, fill=None, out=RED, w=4)
    cv.ell(x - 70, gy - 525, 55, 12, fill=None, out=RED, w=6)
    for k in range(-2, 3):
        cv.line([(x - 70 + k * 22, gy - 522), (x - 70 + k * 14, gy - 450)], w=2.5, c=(240, 240, 240))


def car(cv, x, gy, s=1.0, color=(190, 70, 60), face=1, headlight=True):
    f = face
    body = [(x - 230 * s * f, gy - 60 * s), (x - 230 * s * f, gy - 120 * s), (x - 120 * s * f, gy - 130 * s),
            (x - 60 * s * f, gy - 210 * s), (x + 90 * s * f, gy - 210 * s), (x + 150 * s * f, gy - 130 * s),
            (x + 240 * s * f, gy - 115 * s), (x + 240 * s * f, gy - 60 * s)]
    cv.poly(body, fill=color, w=5)
    cv.poly([(x - 45 * s * f, gy - 195 * s), (x + 80 * s * f, gy - 195 * s), (x + 125 * s * f, gy - 135 * s), (x - 95 * s * f, gy - 135 * s)],
            fill=(150, 190, 220), w=4)
    cv.line([(x + 20 * s * f, gy - 195 * s), (x + 20 * s * f, gy - 135 * s)], w=5)
    if headlight:
        cv.glow(x + 300 * s * f, gy - 90 * s, 200 * s, (255, 236, 170), 110)
        cv.ell(x + 236 * s * f, gy - 95 * s, 12 * s, 16 * s, fill=(255, 240, 180), w=3)
    for wx in (-140, 140):
        cv.circle(x + wx * s, gy - 50 * s, 48 * s, fill=(36, 34, 38), w=5)
        cv.circle(x + wx * s, gy - 50 * s, 20 * s, fill=(170, 170, 176), w=3)


def notebook(cv, x, y, w=150, h=190, ang=-6):
    cv.rot_rect(x, y, w, h, ang, fill=PAPER, lw=4)
    a = math.radians(ang)
    for i in range(5):
        yy = -h * 0.3 + i * h * 0.15
        p0 = (x + (-w * 0.32) * math.cos(a) - yy * math.sin(a), y + (-w * 0.32) * math.sin(a) + yy * math.cos(a))
        p1 = (x + (w * 0.32) * math.cos(a) - yy * math.sin(a), y + (w * 0.32) * math.sin(a) + yy * math.cos(a))
        cv.line([p0, p1], w=3, c=(150, 140, 125))


def pencil(cv, x0, y0, x1, y1):
    cv.oline([(x0, y0), (x1, y1)], w=12, c=GOLD, ow=2)
    cv.line([(x1, y1), (x1 + (x1 - x0) * 0.12, y1 + (y1 - y0) * 0.12)], w=5)


def table(cv, x0, x1, top, gy, color=WOOD):
    E.desk(cv, x0, x1, top, gy, color)


def mug(cv, x, y, s=1.0, color=(220, 220, 214), steam=True):
    cv.rrect(x - 50 * s, y - 70 * s, x + 50 * s, y + 50 * s, 14 * s, fill=color, w=5)
    cv.arc(x + 50 * s, y - 10 * s, 28 * s, -80, 80, w=9 * s)
    cv.ell(x, y - 68 * s, 46 * s, 10 * s, fill=(90, 56, 40), out=None)
    if steam:
        for k in (-20, 10, 40):
            cv.line([(x + k * s - 10, y - 90 * s), (x + k * s + 8, y - 130 * s), (x + k * s - 6, y - 170 * s)], w=5, c=(255, 255, 255, 150))


def screen_tv(cv, x0, y0, x1, y1, wave=True, c=(90, 220, 140)):
    cv.rrect(x0, y0, x1, y1, 16, fill=(36, 40, 46), w=5)
    cv.rect(x0 + 16, y0 + 16, x1 - 16, y1 - 16, fill=(16, 30, 26), out=None)
    if wave:
        pts = []
        n = 40
        for i in range(n + 1):
            xx = x0 + 24 + (x1 - x0 - 48) * i / n
            pts.append((xx, (y0 + y1) / 2 + math.sin(i * 0.9) * (y1 - y0) * 0.22 * (0.4 + 0.6 * ((i % 7) / 6))))
        cv.line(pts, w=4, c=c)


def gear(cv, x, y, r, teeth=10, color=(200, 170, 90), ang=0):
    pts = []
    for i in range(teeth * 2):
        a = math.radians(ang + i * 180 / teeth)
        rr = r if i % 2 == 0 else r * 0.8
        pts.append(pt(x, y, math.degrees(a), rr))
    cv.poly(pts, fill=color, w=4)
    cv.circle(x, y, r * 0.3, fill=(120, 100, 60), w=4)


def trash_bag(cv, x, y, s=1.0, color=(60, 64, 70)):
    cv.ell(x, y, 50 * s, 44 * s, fill=color, w=4)
    cv.poly([(x - 14 * s, y - 40 * s), (x + 14 * s, y - 40 * s), (x, y - 62 * s)], fill=color, w=4)
    cv.line([(x - 18 * s, y - 64 * s), (x + 18 * s, y - 58 * s)], w=4, c=GOLD)


def cell(cv, x, y, r, color=(240, 190, 200)):
    cv.circle(x, y, r, fill=color, w=4)
    cv.circle(x + r * 0.15, y - r * 0.1, r * 0.3, fill=tuple(c - 50 for c in color), out=None)
    for a in (20, 150, 260):
        cv.line([pt(x, y, a, r), pt(x, y, a + 15, r * 1.6)], w=5, c=tuple(c - 30 for c in color))


def comment_bubble(cv, x, y, w=300, h=110, fill=(250, 248, 240)):
    cv.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 30, fill=fill, w=5)
    cv.poly([(x - w * 0.25, y + h / 2 - 4), (x - w * 0.3, y + h / 2 + 40), (x - w * 0.1, y + h / 2 - 4)], fill=fill, w=5)
    cv.line([(x - w * 0.27, y + h / 2 - 3), (x - w * 0.12, y + h / 2 - 3)], w=8, c=fill)
