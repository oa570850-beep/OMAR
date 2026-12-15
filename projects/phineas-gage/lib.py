"""مكتبة رسم فيديو «قضيبٌ حديديٌّ اخترق رأسه» (أفقي 1920x1080).
تعيد استعمال مكتبة فيديو النوم كلها، وتضيف شخصيات القصة وعناصرها.
"""
import importlib.util
import math
import os
import random

DIR = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("sleeplib", os.path.join(DIR, "..", "sleep-story", "lib.py"))
_L = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_L)
globals().update({k: v for k, v in vars(_L).items() if not k.startswith("__")})
DIR = os.path.dirname(os.path.abspath(__file__))
E.IMG_OUT = os.path.join(DIR, "images")
P.E.IMG_OUT = E.IMG_OUT

# الشخصيات
GAGE = dict(glasses=False, scarf=False, coat=(168, 74, 56))
HARLOW = dict(glasses=True, scarf=False, coat=(56, 60, 84), long_coat=True, mustache=True)
WILLIAMS = dict(glasses=False, scarf=False, coat=(96, 70, 56), long_coat=True, tophat=True, mustache=True)
DAMASIO = dict(glasses=True, scarf=False, coat=(232, 232, 226), long_coat=True)
WORKER = dict(glasses=False, scarf=False, coat=(110, 104, 88))
WORKER2 = dict(glasses=False, scarf=False, coat=(70, 90, 120), mustache=True)
IRON = (120, 124, 132)
FRONT = (255, 200, 80)  # لون إبراز الفص الجبهي


def rod(cv, x0, y0, x1, y1, w=18):
    """القضيب الحديدي: أسطوانة رمادية بطرف مدبّب عند (x1, y1)."""
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    tip = 0.22 * L
    bx, by = x1 - ux * tip, y1 - uy * tip
    nx, ny = -uy * w / 2, ux * w / 2
    cv.poly([(x0 + nx, y0 + ny), (bx + nx, by + ny), (x1, y1), (bx - nx, by - ny), (x0 - nx, y0 - ny)], fill=IRON, w=4)
    cv.line([(x0 + nx * 0.4, y0 + ny * 0.4), (bx + nx * 0.4, by + ny * 0.4)], w=max(2, w * 0.18), c=(190, 194, 200))


def cap(cv, head, r, face=1, color=(90, 70, 50)):
    """قبعة عمل ذات حافة."""
    hx, hy = head
    cv.ell(hx, hy - 0.62 * r, 1.25 * r, 0.22 * r, fill=color, w=4)
    cv.chord([hx - 0.85 * r, hy - 1.45 * r, hx + 0.85 * r, hy - 0.2 * r], 180, 360, fill=color, w=4)
    cv.line([(hx - 0.8 * r, hy - 0.86 * r), (hx + 0.8 * r, hy - 0.86 * r)], w=6, c=(60, 40, 30))


def bandage(cv, head, r, eye_patch=False, face=1):
    hx, hy = head
    cv.chord([hx - 1.02 * r, hy - 1.2 * r, hx + 1.02 * r, hy + 0.2 * r], 190, 350, fill=(246, 244, 238), w=4)
    cv.line([(hx - 0.95 * r, hy - 0.42 * r), (hx + 0.95 * r, hy - 0.42 * r)], w=3, c=(200, 196, 188))
    cv.circle(hx - 0.15 * r, hy - 0.86 * r, 0.1 * r, fill=(200, 90, 80), out=None)
    if eye_patch:
        ex = hx - 0.34 * r if face == 0 else hx + face * 0.05 * r
        cv.ell(ex, hy, 0.2 * r, 0.17 * r, fill=(40, 34, 32), w=3)
        cv.line([(ex - 0.2 * r, hy - 0.05 * r), (hx + 0.95 * r, hy - 0.45 * r)], w=4, c=(40, 34, 32))


def closed_eye(cv, head, r, side=-1):
    """يغطي العين اليسرى (من جهة المشاهد اليمنى عند الوجه الأمامي) بجفن مغلق."""
    hx, hy = head
    ex = hx - side * 0.34 * r
    cv.circle(ex, hy, 0.2 * r, fill=SKIN, out=None)
    cv.arc(ex, hy - 0.02 * r, 0.13 * r, 20, 160, w=4)


def skull_side(cv, cx, cy, s=1.0, rod_path=True, glow_front=False):
    """رأس من الجانب (ينظر يسارًا) فيه دماغ، ومسار القضيب من تحت العين إلى أعلى الرأس."""
    R = 260 * s
    cv.ell(cx, cy, R, R * 0.92, fill=SKIN, w=6)
    cv.poly([(cx - R * 0.9, cy + R * 0.15), (cx - R * 1.12, cy + R * 0.45), (cx - R * 0.86, cy + R * 0.52)], fill=SKIN, w=5)  # الأنف
    cv.poly([(cx - R * 0.6, cy + R * 0.7), (cx + R * 0.15, cy + R * 0.85), (cx + R * 0.2, cy + R * 1.4),
             (cx - R * 0.35, cy + R * 1.4), (cx - R * 0.75, cy + R * 0.85)], fill=SKIN, w=5)  # الفك والرقبة
    cv.ell(cx - R * 0.15, cy + R * 0.78, R * 0.5, R * 0.18, fill=SKIN, out=None)
    cv.ell(cx + R * 0.05, cy - R * 0.05, R * 0.78, R * 0.66, fill=(236, 170, 178), w=4)  # الدماغ
    if glow_front:
        cv.chord([cx - R * 0.73, cy - R * 0.71, cx + R * 0.83, cy + R * 0.61], 150, 250, fill=(255, 200, 80, 200), out=None)
    rnd = random.Random(9)
    for _ in range(8):
        x, y = cx + rnd.uniform(-0.5, 0.6) * R, cy + rnd.uniform(-0.45, 0.35) * R
        cv.arc(x, y, rnd.uniform(0.07, 0.12) * R, rnd.randint(0, 180), rnd.randint(200, 330), w=3, c=(190, 120, 130))
    cv.ell(cx - R * 0.68, cy + R * 0.1, R * 0.09, R * 0.07, fill=(255, 255, 255), w=4)  # العين
    cv.circle(cx - R * 0.72, cy + R * 0.1, R * 0.035, fill=OUT, out=None)
    if rod_path:
        x0, y0 = cx - R * 0.55, cy + R * 0.55
        x1, y1 = cx - R * 0.15, cy - R * 0.95
        dx, dy = x1 - x0, y1 - y0
        cv.line([(x0 - dx * 0.55, y0 - dy * 0.55), (x1 + dx * 0.45, y1 + dy * 0.45)], w=9, c=(220, 40, 40, 230))
        cv.arrow(x1 + dx * 0.3, y1 + dy * 0.3, x1 + dx * 0.5, y1 + dy * 0.5, c=(220, 40, 40), w=9, head=30)
        cv.circle(x0, y0, 14, fill=(150, 30, 30), out=None)
        cv.circle(x1, y1, 16, fill=(150, 30, 30), out=None)


def rock(cv, x0, x1, top, gy, seed=1, color=(132, 124, 116)):
    rnd = random.Random(seed)
    pts = [(x0, gy)]
    n = 7
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        bump = math.sin(math.pi * i / n)
        pts.append((x, gy - (gy - top) * (0.35 + 0.65 * bump) + rnd.uniform(-18, 18)))
    pts.append((x1, gy))
    cv.poly(pts, fill=color, w=6)
    for _ in range(4):
        x, y = rnd.uniform(x0 + 40, x1 - 40), rnd.uniform(top + 50, gy - 20)
        cv.line([(x, y), (x + rnd.uniform(-40, 40), y + rnd.uniform(15, 40))], w=3, c=(90, 84, 80))


def mountains(cv, ground, color=(110, 100, 120), seed=2, peaks=5):
    rnd = random.Random(seed)
    pts = [(0, ground)]
    for i in range(peaks * 2 + 1):
        x = i * W / (peaks * 2)
        y = ground - (rnd.uniform(260, 420) if i % 2 else rnd.uniform(80, 180))
        pts.append((x, y))
    pts.append((W, ground))
    cv.poly(pts, fill=color, out=None)


def dusk_sky(cv, ground=760, sun=(1500, 560)):
    cv.vgrad((0, 0, W, ground), (70, 60, 110), (250, 170, 110))
    if sun:
        cv.glow(*sun, 360, (255, 190, 110), 150)
        cv.circle(*sun, 80, fill=(255, 210, 140), out=None)


def ground(cv, gy, c0=(150, 120, 90), c1=(96, 74, 56)):
    cv.vgrad((0, gy, W, H), c0, c1)
    cv.line([(0, gy), (W, gy)], w=6, c=(80, 60, 46))


def rails(cv, gy, y0=None):
    y0 = y0 or gy + 120
    for k in range(9):
        x = 80 + k * 230
        cv.rect(x, y0 - 14, x + 150, y0 + 14, fill=WOOD_D, w=3)
    cv.line([(0, y0 - 6), (W, y0 - 6)], w=10, c=(90, 92, 100))


def explosion(cv, cx, cy, r, seed=3):
    rnd = random.Random(seed)
    cv.glow(cx, cy, r * 2.2, (255, 170, 60), 170)
    for rr, col in ((1.0, (240, 120, 40)), (0.72, (255, 190, 60)), (0.42, (255, 245, 190))):
        pts = []
        for i in range(28):
            a = math.radians(i * 360 / 28)
            k = rr * r * (1.0 if i % 2 == 0 else 0.62 + 0.15 * rnd.random())
            pts.append((cx + k * math.cos(a), cy + k * math.sin(a)))
        cv.poly(pts, fill=col, w=5 if rr == 1.0 else 0, out=OUT if rr == 1.0 else None)
    for _ in range(14):
        a = rnd.uniform(0, 360)
        d = rnd.uniform(1.1, 1.7) * r
        x, y = pt(cx, cy, a, d)
        cv.rot_rect(x, y, rnd.uniform(18, 36), rnd.uniform(14, 28), rnd.uniform(0, 90), fill=(120, 112, 104), lw=3)


def ox_cart(cv, x, gy, s=1.0):
    # الثور
    ox = x + 420 * s
    cv.ell(ox, gy - 170 * s, 150 * s, 80 * s, fill=(150, 100, 70), w=5)
    cv.ell(ox + 150 * s, gy - 200 * s, 55 * s, 45 * s, fill=(150, 100, 70), w=5)
    for hx in (-30, 30):
        cv.arc(ox + 150 * s + hx * s, gy - 250 * s, 26 * s, 180 if hx < 0 else 270, 270 if hx < 0 else 360, w=7, c=(240, 230, 200))
    cv.circle(ox + 170 * s, gy - 205 * s, 6 * s, fill=OUT, out=None)
    for lx in (-100, -60, 70, 110):
        cv.line([(ox + lx * s, gy - 110 * s), (ox + lx * s, gy - 10 * s)], w=12 * s, c=(130, 86, 60))
    cv.line([(x + 160 * s, gy - 160 * s), (ox - 100 * s, gy - 170 * s)], w=10, c=WOOD_D)
    # العربة
    cv.rect(x - 200 * s, gy - 230 * s, x + 170 * s, gy - 130 * s, fill=WOOD, w=5)
    for k in range(4):
        cv.line([(x - 200 * s + k * 92 * s, gy - 230 * s), (x - 200 * s + k * 92 * s, gy - 130 * s)], w=3, c=WOOD_D)
    cv.circle(x - 10 * s, gy - 95 * s, 90 * s, fill=None, out=WOOD_D, w=12)
    for a in range(0, 180, 30):
        cv.line([pt(x - 10 * s, gy - 95 * s, a, 90 * s), pt(x - 10 * s, gy - 95 * s, a + 180, 90 * s)], w=5, c=WOOD_D)


def horse(cv, x, gy, s=1.0, color=(120, 80, 56), face=1):
    f = face
    cv.ell(x, gy - 190 * s, 140 * s, 70 * s, fill=color, w=5)
    cv.poly([(x + 100 * s * f, gy - 220 * s), (x + 170 * s * f, gy - 330 * s), (x + 210 * s * f, gy - 320 * s),
             (x + 150 * s * f, gy - 190 * s)], fill=color, w=5)
    cv.ell(x + 220 * s * f, gy - 315 * s, 55 * s, 28 * s, fill=color, w=5)
    cv.poly([(x + 175 * s * f, gy - 345 * s), (x + 185 * s * f, gy - 380 * s), (x + 198 * s * f, gy - 340 * s)], fill=color, w=4)
    cv.circle(x + 215 * s * f, gy - 325 * s, 6 * s, fill=OUT, out=None)
    cv.poly([(x + 110 * s * f, gy - 240 * s), (x + 165 * s * f, gy - 340 * s), (x + 140 * s * f, gy - 330 * s), (x + 90 * s * f, gy - 240 * s)],
            fill=(50, 34, 28), out=None)
    for lx in (-100, -70, 80, 110):
        cv.line([(x + lx * s * f, gy - 140 * s), (x + (lx + 6) * s * f, gy - 8 * s)], w=13 * s, c=color)
        cv.line([(x + (lx + 6) * s * f - 8, gy - 6 * s), (x + (lx + 6) * s * f + 8, gy - 6 * s)], w=10 * s, c=OUT)
    cv.line([(x - 135 * s * f, gy - 200 * s), (x - 175 * s * f, gy - 110 * s)], w=14 * s, c=(50, 34, 28))


def stagecoach(cv, x, gy, s=1.0, color=(150, 40, 40)):
    cv.rrect(x - 180 * s, gy - 360 * s, x + 180 * s, gy - 150 * s, 30 * s, fill=color, w=6)
    cv.rect(x - 120 * s, gy - 320 * s, x - 20 * s, gy - 230 * s, fill=(240, 220, 170), w=4)
    cv.rect(x + 20 * s, gy - 320 * s, x + 120 * s, gy - 230 * s, fill=(240, 220, 170), w=4)
    cv.rect(x - 160 * s, gy - 390 * s, x + 160 * s, gy - 360 * s, fill=WOOD_D, w=4)
    for wx in (-120, 120):
        cv.circle(x + wx * s, gy - 70 * s, 70 * s, fill=None, out=WOOD_D, w=10)
        for a in range(0, 180, 36):
            cv.line([pt(x + wx * s, gy - 70 * s, a, 70 * s), pt(x + wx * s, gy - 70 * s, a + 180, 70 * s)], w=4, c=WOOD_D)


def coffin(cv, cx, cy, s=1.0):
    pts = [(-60, -200), (60, -200), (95, -110), (70, 200), (-70, 200), (-95, -110)]
    cv.poly([(cx + a * s, cy + b * s) for a, b in pts], fill=(110, 76, 52), w=6)
    cv.line([(cx, cy - 150 * s), (cx, cy - 30 * s)], w=8, c=(70, 48, 34))
    cv.line([(cx - 40 * s, cy - 110 * s), (cx + 40 * s, cy - 110 * s)], w=8, c=(70, 48, 34))


def candle(cv, x, y, s=1.0):
    cv.glow(x, y - 70 * s, 220 * s, (255, 200, 110), 110)
    cv.rect(x - 16 * s, y - 50 * s, x + 16 * s, y + 40 * s, fill=(246, 240, 220), w=4)
    cv.ell(x, y - 74 * s, 10 * s, 20 * s, fill=(255, 210, 90), out=None)


def oil_lamp(cv, x, y):
    cv.glow(x, y - 40, 300, (255, 200, 110), 110)
    cv.ell(x, y + 20, 50, 26, fill=BRASS, w=4)
    cv.ell(x, y - 40, 34, 50, fill=(255, 240, 200, 210), w=4)
    cv.ell(x, y - 40, 10, 22, fill=(255, 200, 80), out=None)


def neuron(cv, x, y, r=36, color=(250, 190, 120), seed=1, arms=6, glow=False):
    rnd = random.Random(seed)
    if glow:
        cv.glow(x, y, r * 5, color, 90)
    for k in range(arms):
        a = k * 360 / arms + rnd.uniform(-20, 20)
        p1 = pt(x, y, a, r * rnd.uniform(1.8, 2.6))
        cv.line([(x, y), p1], w=6, c=color)
        cv.line([p1, pt(*p1, a + 30, r)], w=4, c=color)
        cv.line([p1, pt(*p1, a - 30, r)], w=4, c=color)
    cv.circle(x, y, r, fill=color, w=4)
    cv.circle(x, y, r * 0.38, fill=tuple(max(0, c - 70) for c in color), out=None)


def stop_hand(cv, x, y, s=1.0, c=(230, 70, 60)):
    cv.circle(x, y, 120 * s, fill=c, w=6)
    cv.rrect(x - 55 * s, y - 40 * s, x + 50 * s, y + 70 * s, 26 * s, fill=PAPER, w=5)
    for i, hgt in enumerate((70, 90, 84, 64)):
        fx = x - 48 * s + i * 30 * s
        cv.rrect(fx, y - 40 * s - hgt * s, fx + 24 * s, y - 20 * s, 12 * s, fill=PAPER, w=4)
    cv.rrect(x + 40 * s, y - 10 * s, x + 90 * s, y + 20 * s, 14 * s, fill=PAPER, w=4)


def anger_bubble(cv, x, y, w=300, h=150):
    pts = []
    for i in range(20):
        a = math.radians(i * 18)
        k = 1.0 if i % 2 == 0 else 0.8
        pts.append((x + w / 2 * k * math.cos(a), y + h / 2 * k * math.sin(a)))
    cv.poly(pts, fill=(255, 236, 120), w=5)
    for i, s in enumerate(("#", "@", "!", "%")):
        text(cv, x - 100 + i * 66, y + 4, s, 64, color=RED)


def taxi(cv, x, gy, s=1.0):
    """سيارة أجرة لندنية سوداء."""
    body = [(x - 230 * s, gy - 60 * s), (x - 230 * s, gy - 150 * s), (x - 160 * s, gy - 170 * s), (x - 130 * s, gy - 290 * s),
            (x + 130 * s, gy - 290 * s), (x + 160 * s, gy - 170 * s), (x + 235 * s, gy - 150 * s), (x + 235 * s, gy - 60 * s)]
    cv.poly(body, fill=(34, 34, 40), w=5)
    cv.rect(x - 110 * s, gy - 270 * s, x - 10 * s, gy - 185 * s, fill=(150, 190, 220), w=4)
    cv.rect(x + 10 * s, gy - 270 * s, x + 110 * s, gy - 185 * s, fill=(150, 190, 220), w=4)
    cv.rect(x - 40 * s, gy - 320 * s, x + 40 * s, gy - 290 * s, fill=(255, 200, 60), w=4)
    for wx in (-140, 140):
        cv.circle(x + wx * s, gy - 50 * s, 48 * s, fill=(20, 20, 24), w=5)
        cv.circle(x + wx * s, gy - 50 * s, 20 * s, fill=(170, 170, 176), w=3)


def display_case(cv, x0, y0, x1, y1):
    cv.rect(x0 - 30, y1, x1 + 30, y1 + 200, fill=WOOD_D, w=6)
    cv.rect(x0, y0, x1, y1, fill=(200, 230, 240, 60), w=6)
    cv.line([(x0 + 40, y0 + 30), (x0 + 140, y0 + 130)], w=6, c=(255, 255, 255, 120))


def skull(cv, x, y, s=1.0):
    cv.ell(x, y, 110 * s, 100 * s, fill=(236, 228, 206), w=5)
    cv.rrect(x - 60 * s, y + 50 * s, x + 60 * s, y + 130 * s, 20 * s, fill=(236, 228, 206), w=5)
    for ex in (-42, 42):
        cv.ell(x + ex * s, y + 20 * s, 28 * s, 24 * s, fill=(60, 50, 44), out=None)
    cv.poly([(x, y + 50 * s), (x - 12 * s, y + 76 * s), (x + 12 * s, y + 76 * s)], fill=(60, 50, 44), out=None)
    for k in range(-2, 3):
        cv.line([(x + k * 20 * s, y + 100 * s), (x + k * 20 * s, y + 128 * s)], w=3)
    cv.circle(x - 20 * s, y - 75 * s, 16 * s, fill=(60, 50, 44), out=None)  # ثقب الخروج
