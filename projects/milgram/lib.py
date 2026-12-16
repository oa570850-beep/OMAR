"""مكتبة رسم فيديو «تجربة ميلغرام» (أفقي 1920x1080).
تعيد استعمال مكتبة فيديو غيج (ومن ورائها مكتبة النوم والمحرّك)، وتضيف عناصر التجربة
وعناصر خاتمة القناة (زر الاشتراك والجرس والإعجاب) التي يستعملها فيديو روزنهان أيضًا.
"""
import importlib.util
import math
import os
import random

DIR = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("gagelib", os.path.join(DIR, "..", "phineas-gage", "lib.py"))
_G = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_G)
globals().update({k: v for k, v in vars(_G).items() if not k.startswith("__") and k != "DIR"})
IMG = os.path.join(DIR, "images")
for _m in (_G.E, _G.P.E):
    _m.IMG_OUT = IMG

# الشخصيات
MILGRAM = dict(glasses=False, scarf=False, coat=(62, 66, 84), mustache=True)
EXP = dict(glasses=True, scarf=False, coat=(150, 154, 160), long_coat=True)
TEACHER = dict(glasses=False, scarf=False, coat=(176, 112, 70))
WALLACE = dict(glasses=True, scarf=False, coat=(96, 122, 92), mustache=True)
PERRY = dict(glasses=True, scarf=False, coat=(70, 110, 150), long_coat=True)
DOCW = dict(glasses=True, scarf=False, coat=(232, 232, 226), long_coat=True)
LAB0, LAB1 = (150, 168, 160), (200, 212, 200)
RED2 = (210, 50, 50)
GREEN2 = (80, 170, 90)


def heart(cv, x, y, s=1.0, color=(220, 60, 70), broken=False):
    cv.circle(x - 50 * s, y - 30 * s, 60 * s, fill=color, w=5)
    cv.circle(x + 50 * s, y - 30 * s, 60 * s, fill=color, w=5)
    cv.poly([(x - 106 * s, y - 6 * s), (x + 106 * s, y - 6 * s), (x, y + 120 * s)], fill=color, w=5)
    cv.ell(x, y - 20 * s, 90 * s, 40 * s, fill=color, out=None)
    if broken:
        cv.line([(x, y - 70 * s), (x - 25 * s, y - 20 * s), (x + 20 * s, y + 20 * s), (x - 10 * s, y + 70 * s)], w=10 * s, c=OUT)


def long_hair(cv, head, r, color=(90, 60, 40)):
    """خصلتان طويلتان على جانبي الرأس (للشخصيات النسائية)."""
    hx, hy = head
    for sx in (-1, 1):
        cv.ell(hx + sx * 0.92 * r, hy + 0.35 * r, 0.3 * r, 0.95 * r, fill=color, w=4)
    cv.chord([hx - 1.05 * r, hy - 1.08 * r, hx + 1.05 * r, hy + 0.5 * r], 180, 360, fill=color, w=4)


# ---------- المختبر والآلة ----------
def lab_room(cv, floor_y=800, seed=1, dark=False):
    if dark:
        room(cv, floor_y, seed, wall0=(50, 58, 60), wall1=(84, 96, 92), floor0=(70, 70, 66), floor1=(36, 36, 34))
    else:
        room(cv, floor_y, seed, wall0=LAB0, wall1=LAB1, floor0=(150, 140, 128), floor1=(96, 88, 80))
    cv.rect(0, floor_y - 40, W, floor_y, fill=(110, 116, 110), w=3)


def partition(cv, x0, x1, top, gy, shake=False, dark=False):
    """جدار فاصل رمادي بين المعلّم والمتعلّم."""
    c0, c1 = ((70, 72, 78), (46, 48, 54)) if dark else ((170, 172, 176), (130, 132, 138))
    cv.vgrad((x0, top, x1, gy), c0, c1)
    cv.rect(x0, top, x1, gy, w=6)
    for y in range(int(top) + 90, int(gy), 90):
        cv.line([(x0, y), (x1, y)], w=3, c=(0, 0, 0, 60))
    if shake:
        for k in range(3):
            cv.line([(x0 - 30 - k * 24, top + 120 + k * 40), (x0 - 30 - k * 24, top + 260 + k * 40)], w=6, c=(255, 255, 255, 170))
            cv.line([(x1 + 30 + k * 24, top + 120 + k * 40), (x1 + 30 + k * 24, top + 260 + k * 40)], w=6, c=(255, 255, 255, 170))


SW_COLS = [(110, 190, 110), (150, 200, 100), (200, 210, 90), (240, 200, 80),
           (245, 160, 70), (240, 110, 60), (220, 60, 50), (150, 30, 30)]


def shock_machine(cv, x0, y0, x1, y1, lit=None, labels=True, n=30):
    """لوحة الصدمات: ثلاثون مفتاحًا ومصابيحها وشريط ألوان من الأخضر إلى الأحمر الداكن."""
    cv.rrect(x0, y0, x1, y1, 16, fill=(84, 86, 94), w=6)
    cv.rect(x0 + 24, y0 + 20, x1 - 24, y0 + 64, fill=(40, 42, 48), w=3)
    text(cv, (x0 + x1) / 2, y0 + 43, "SHOCK GENERATOR", max(18, (y1 - y0) * 0.09), color=(220, 220, 200))
    step = (x1 - x0 - 60) / n
    top = y0 + (y1 - y0) * 0.36
    if labels:
        for g in range(8):
            gx0 = x0 + 30 + g * 4 * step
            gx1 = min(x1 - 30, gx0 + (4 if g < 7 else 2) * step)
            cv.rect(gx0 + 2, top - 34, gx1 - 2, top - 8, fill=SW_COLS[g], w=2)
        cv.rect(x0 + 30 + 28 * step + 2, top - 34, x1 - 32, top - 8, fill=(30, 20, 20), w=2)
        text(cv, x0 + 30 + 29 * step, top - 21, "XXX", max(14, step * 0.42), color=(255, 80, 60))
    for i in range(n):
        cx = x0 + 30 + (i + 0.5) * step
        on = lit is not None and i <= lit
        cv.circle(cx, top + 18, step * 0.22, fill=(255, 70, 50) if on else (120, 40, 40), w=2)
        if on and i == lit:
            cv.glow(cx, top + 18, step * 1.4, (255, 90, 60), 150)
        cv.rrect(cx - step * 0.3, top + 44, cx + step * 0.3, top + 44 + step * 1.0, 4,
                 fill=(60, 60, 66) if not on else (30, 30, 34), w=2)
        ty = top + 44 + step * (0.75 if on else 0.2)
        cv.rect(cx - step * 0.12, ty - step * 0.15, cx + step * 0.12, ty + step * 0.15, fill=(230, 230, 230), w=2)
    cv.line([(x0 + 40, y1 - 30), (x1 - 40, y1 - 30)], w=4, c=(60, 60, 66))


def table_desk(cv, x0, x1, top, gy, color=(120, 100, 84)):
    cv.rect(x0, top, x1, top + 30, fill=color, w=5)
    for x in (x0 + 30, x1 - 50):
        cv.rect(x, top + 30, x + 20, gy, fill=tuple(c - 30 for c in color), w=4)


def bubble(cv, x, y, w, h, s, size=48, fill=(250, 248, 240), tail=(-1, 1), color=OUT):
    """فقاعة كلام بذيل باتجاه tail."""
    cv.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, min(h / 2, 40), fill=fill, w=5)
    tx, ty = tail
    bx = x + tx * w * 0.25
    by = y + ty * h / 2
    cv.poly([(bx - 22, by - ty * 4), (bx + tx * 60, by + ty * 60), (bx + 22, by - ty * 4)], fill=fill, w=5)
    cv.line([(bx - 19, by - ty * 4), (bx + 19, by - ty * 4)], w=9, c=fill)
    if s:
        text(cv, x, y + 4, s, size, color=color)


def shout(cv, x, y, r, s="", size=60, fill=(255, 240, 230), color=RED2, seed=1, spikes=18):
    """فقاعة صراخ متعرّجة."""
    rnd = random.Random(seed)
    pts = []
    for i in range(spikes * 2):
        a = math.radians(i * 180 / spikes)
        k = r * (1.0 if i % 2 == 0 else 0.74 + 0.08 * rnd.random())
        pts.append((x + 1.5 * k * math.cos(a), y + k * math.sin(a)))
    cv.poly(pts, fill=fill, w=6)
    if s:
        text(cv, x, y + 4, s, size, color=color)


def spark(cv, x, y, s=1.0, c=(120, 200, 255), seed=2):
    rnd = random.Random(seed)
    cv.glow(x, y, 120 * s, c, 150)
    for _ in range(7):
        a = rnd.uniform(0, 360)
        p1 = pt(x, y, a, 30 * s)
        p2 = pt(x, y, a + rnd.uniform(-25, 25), 70 * s)
        p3 = pt(x, y, a, 110 * s)
        cv.line([(x, y), p1, p2, p3], w=6 * s, c=(240, 250, 255))
        cv.line([(x, y), p1, p2, p3], w=2.5 * s, c=c)


def card(cv, cx, cy, n, s, w=380, h=210, fill=(250, 246, 232), num_c=OUT, size=34, ang=0):
    if ang:
        cv.rot_rect(cx, cy, w, h, ang, fill=fill, lw=5)
    else:
        cv.rrect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 18, fill=fill, w=5)
    cv.circle(cx - w / 2 + 44, cy - h / 2 + 44, 30, fill=num_c, out=None)
    text(cv, cx - w / 2 + 44, cy - h / 2 + 46, n, 34, color=(255, 255, 255))
    if s:
        text(cv, cx + 10, cy + 20, s, size)


def mini_person(cv, x, gy, s=1.0, color=(120, 130, 150), head=SKIN, w=None):
    """شخص صغير للأيقونات والإحصاءات."""
    w = w or 4 * s
    cv.circle(x, gy - 92 * s, 18 * s, fill=head, w=w)
    cv.rrect(x - 20 * s, gy - 72 * s, x + 20 * s, gy - 22 * s, 10 * s, fill=color, w=w)
    cv.line([(x - 9 * s, gy - 24 * s), (x - 10 * s, gy)], w=w * 1.3)
    cv.line([(x + 9 * s, gy - 24 * s), (x + 10 * s, gy)], w=w * 1.3)


def pie(cv, cx, cy, r, frac, color=RED2, rest=(90, 96, 110)):
    cv.circle(cx, cy, r, fill=rest, w=6)
    cv.d.pieslice([(cx - r) * E.S, (cy - r) * E.S, (cx + r) * E.S, (cy + r) * E.S], -90, -90 + 360 * frac,
                  fill=color, outline=OUT, width=int(6 * E.S))


def newspaper(cv, x0, y0, x1, y1, ang=0, seed=1):
    cv.rect(x0, y0, x1, y1, fill=(238, 232, 214), w=5)
    rnd = random.Random(seed)
    cv.rect(x0 + 30, y0 + 24, x1 - 30, y0 + 80, fill=(60, 60, 60), out=None)
    for y in range(int(y0) + 110, int(y1) - 20, 26):
        for c in range(3):
            cx0 = x0 + 30 + c * (x1 - x0 - 60) / 3
            cv.line([(cx0 + 6, y), (cx0 + (x1 - x0 - 60) / 3 * rnd.uniform(0.55, 0.92), y)], w=6, c=(150, 146, 136))


def university(cv, x0, x1, gy, top, color=(176, 150, 120), glow=False):
    """مبنى جامعي حجري بأقواس وبرج."""
    if glow:
        cv.glow((x0 + x1) / 2, top + 100, 700, (255, 220, 150), 140)
    cv.rect(x0, top + 120, x1, gy, fill=color, w=6)
    mx = (x0 + x1) / 2
    cv.rect(mx - 110, top - 120, mx + 110, top + 120, fill=color, w=6)
    cv.poly([(mx - 130, top - 120), (mx, top - 260), (mx + 130, top - 120)], fill=(120, 80, 70), w=6)
    cv.circle(mx, top - 20, 50, fill=PAPER, w=5)
    cv.line([(mx, top - 20), (mx, top - 55)], w=5)
    cv.line([(mx, top - 20), (mx + 24, top - 10)], w=5)
    n = max(3, int((x1 - x0) / 170))
    for i in range(n):
        ax = x0 + (i + 0.5) * (x1 - x0) / n
        cv.chord([ax - 44, top + 190, ax + 44, top + 278], 180, 360, fill=(70, 60, 70) if not glow else (255, 220, 140), w=4)
        cv.rect(ax - 44, top + 234, ax + 44, gy - 20, fill=(70, 60, 70) if not glow else (255, 220, 140), w=4)
    for y in range(int(top) + 150, int(gy), 60):
        cv.line([(x0, y), (x1, y)], w=2, c=(0, 0, 0, 40))


def curtains(cv, open_frac=0.0, color=(170, 30, 40)):
    """ستارة مسرح حمراء: open_frac من 0 (مغلقة) إلى 1."""
    half = W / 2 * (1 - 0.8 * open_frac)
    for side in (0, 1):
        x0, x1 = (0, half) if side == 0 else (W - half, W)
        cv.vgrad((x0, 0, x1, H), color, tuple(int(c * 0.55) for c in color))
        for k in range(1, 7):
            x = x0 + (x1 - x0) * k / 7
            cv.line([(x, 0), (x, H)], w=4, c=(0, 0, 0, 70))
    cv.vgrad((0, 0, W, 110), (120, 20, 30), (170, 40, 50))
    for k in range(12):
        cv.chord([k * 160, 60, k * 160 + 160, 160], 0, 180, fill=(150, 30, 40), w=3)


def theater_mask(cv, x, y, s=1.0, happy=True, color=(245, 220, 120)):
    cv.ell(x, y, 110 * s, 140 * s, fill=color, w=6)
    for sx in (-1, 1):
        cv.ell(x + sx * 42 * s, y - 30 * s, 24 * s, 16 * s, fill=OUT, out=None)
    if happy:
        cv.chord([x - 60 * s, y + 10 * s, x + 60 * s, y + 90 * s], 0, 180, fill=OUT, out=None)
    else:
        cv.chord([x - 60 * s, y + 50 * s, x + 60 * s, y + 130 * s], 180, 360, fill=OUT, out=None)


def spotlight(cv, x, gy, top=0, w=260):
    cv.poly([(x - 60, top), (x + 60, top), (x + w, gy + 30), (x - w, gy + 30)], fill=(255, 240, 200, 70), out=None)
    cv.ell(x, gy + 10, w, 46, fill=(255, 240, 200, 110), out=None)


def mic(cv, x, y, s=1.0):
    cv.line([(x, y), (x, y + 160 * s)], w=8 * s, c=(60, 60, 66))
    cv.ell(x, y + 170 * s, 60 * s, 14 * s, fill=(60, 60, 66), w=3)
    cv.rrect(x - 24 * s, y - 70 * s, x + 24 * s, y + 6 * s, 22 * s, fill=(90, 92, 100), w=4)
    for k in range(3):
        cv.line([(x - 18 * s, y - 50 * s + k * 16 * s), (x + 18 * s, y - 50 * s + k * 16 * s)], w=3, c=(150, 150, 160))


def old_phone(cv, x, y, s=1.0, color=(40, 40, 44)):
    cv.poly([(x - 110 * s, y + 70 * s), (x + 110 * s, y + 70 * s), (x + 80 * s, y - 20 * s), (x - 80 * s, y - 20 * s)], fill=color, w=5)
    cv.circle(x, y + 25 * s, 36 * s, fill=(220, 220, 210), w=4)
    cv.rrect(x - 130 * s, y - 70 * s, x + 130 * s, y - 30 * s, 20 * s, fill=color, w=5)
    cv.ell(x - 120 * s, y - 50 * s, 34 * s, 26 * s, fill=color, w=5)
    cv.ell(x + 120 * s, y - 50 * s, 34 * s, 26 * s, fill=color, w=5)


def balance(cv, cx, top, s=1.0, tilt=0):
    cv.poly([(cx - 90 * s, top + 520 * s), (cx + 90 * s, top + 520 * s), (cx, top + 460 * s)], fill=BRASS, w=5)
    cv.line([(cx, top + 470 * s), (cx, top)], w=14 * s, c=(150, 120, 60))
    dx, dy = 360 * s, tilt * s
    cv.line([(cx - dx, top + dy), (cx + dx, top - dy)], w=12 * s, c=(150, 120, 60))
    cv.circle(cx, top, 18 * s, fill=BRASS, w=4)
    pans = []
    for sx, yy in ((-1, top + dy), (1, top - dy)):
        px = cx + sx * dx
        cv.line([(px, yy), (px - 90 * s, yy + 190 * s)], w=3)
        cv.line([(px, yy), (px + 90 * s, yy + 190 * s)], w=3)
        cv.chord([px - 130 * s, yy + 150 * s, px + 130 * s, yy + 230 * s], 0, 180, fill=BRASS, w=5)
        pans.append((px, yy + 170 * s))
    return pans


def stamp(cv, cx, cy, s, size=60, color=RED2, ang=-8, w=None):
    w = w or size * (len(s) * 0.62 + 1.4)
    _stamp_border(cv, cx, cy, w, size * 1.7, ang, color)
    text(cv, cx, cy + 4, s, size, color=color)


def _stamp_border(cv, cx, cy, w, h, ang, color):
    a = math.radians(ang)
    pts = []
    for dx, dy in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2), (-w / 2, -h / 2)):
        pts.append((cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)))
    cv.poly(pts[:4], fill=(*color, 35), out=None)
    cv.line(pts, w=9, c=color)


def folder(cv, x0, y0, x1, y1, color=(220, 190, 120), label=None):
    cv.poly([(x0, y0 + 30), (x0 + 120, y0 + 30), (x0 + 150, y0), (x0 + 330, y0), (x0 + 360, y0 + 30), (x1, y0 + 30), (x1, y1), (x0, y1)],
            fill=tuple(c - 25 for c in color), w=5)
    cv.rect(x0, y0 + 60, x1, y1, fill=color, w=5)
    if label:
        text(cv, (x0 + x1) / 2, (y0 + y1) / 2 + 30, label, 56)


def tape_reel(cv, x, y, r=70, color=(70, 70, 76)):
    cv.circle(x, y, r, fill=color, w=5)
    cv.circle(x, y, r * 0.62, fill=(120, 80, 50), out=None)
    cv.circle(x, y, r * 0.2, fill=(220, 220, 220), w=3)
    for a in (0, 120, 240):
        cv.circle(*pt(x, y, a, r * 0.42), r * 0.12, fill=(220, 220, 220), w=2)


def headphones(cv, head, r):
    hx, hy = head
    cv.arc(hx, hy - 0.1 * r, 1.12 * r, 190, 350, w=10, c=(40, 40, 44))
    for sx in (-1, 1):
        cv.rrect(hx + sx * 1.05 * r - 0.22 * r, hy - 0.2 * r, hx + sx * 1.05 * r + 0.22 * r, hy + 0.35 * r, 10, fill=(60, 60, 66), w=4)


def strings(cv, pts, top_y, hand_x):
    for p in pts:
        cv.line([(hand_x + (p[0] - hand_x) * 0.25, top_y), p], w=3, c=(240, 240, 230))


def big_hand_top(cv, x, y, s=1.0):
    """يد كبيرة من أعلى الإطار تمسك الخيوط."""
    cv.rrect(x - 160 * s, y - 120 * s, x + 160 * s, y + 40 * s, 60 * s, fill=SKIN, w=6)
    for k in range(4):
        fx = x - 120 * s + k * 80 * s
        cv.rrect(fx - 30 * s, y + 10 * s, fx + 30 * s, y + 110 * s, 28 * s, fill=SKIN, w=6)
    cv.rect(x - 140 * s, y - 300 * s, x + 140 * s, y - 100 * s, fill=(62, 66, 84), w=6)


def stairs_down(cv, x0, y0, n=7, dx=200, dy=90, c0=(200, 196, 186)):
    for k in range(n):
        f = k / max(1, n - 1)
        col = tuple(int(c * (1 - 0.75 * f)) for c in c0)
        cv.rect(x0 + k * dx, y0 + k * dy, x0 + k * dx + dx + 40, y0 + k * dy + 36, fill=col, w=5)


# ---------- خاتمة القناة ----------
def subscribe_button(cv, x, y, s=1.0, pressed=False):
    w, h = 560 * s, 170 * s
    if not pressed:
        cv.glow(x, y, 420 * s, (255, 70, 60), 110)
    cv.rrect(x - w / 2 + 10 * s, y - h / 2 + 14 * s, x + w / 2 + 10 * s, y + h / 2 + 14 * s, h / 2, fill=(0, 0, 0, 90), out=None)
    cv.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, h / 2, fill=(110, 110, 116) if pressed else (230, 40, 40), w=6)
    text(cv, x + 40 * s, y + 6 * s, "مشترك" if pressed else "اشترك", 82 * s, color=(255, 255, 255))
    # أيقونة التشغيل
    px = x - w / 2 + 110 * s
    cv.rrect(px - 62 * s, y - 44 * s, px + 62 * s, y + 44 * s, 26 * s, fill=(255, 255, 255), out=None)
    cv.poly([(px - 18 * s, y - 24 * s), (px - 18 * s, y + 24 * s), (px + 26 * s, y)], fill=(230, 40, 40), out=None)


def bell(cv, x, y, s=1.0, ring=True, color=(250, 200, 70)):
    if ring:
        cv.glow(x, y, 330 * s, (255, 220, 120), 130)
        for sx in (-1, 1):
            for k in range(3):
                rr = (150 + k * 45) * s
                cv.arc(x, y, rr, (-40 if sx > 0 else 140), (40 if sx > 0 else 220), w=8 * s, c=(255, 240, 200))
    cv.circle(x, y - 150 * s, 22 * s, fill=color, w=5)
    cv.poly([(x - 60 * s, y - 120 * s), (x + 60 * s, y - 120 * s), (x + 90 * s, y + 40 * s), (x + 130 * s, y + 90 * s),
             (x - 130 * s, y + 90 * s), (x - 90 * s, y + 40 * s)], fill=color, w=6)
    cv.chord([x - 62 * s, y - 180 * s, x + 62 * s, y - 60 * s], 180, 360, fill=color, out=None)
    cv.arc(x, y - 120 * s, 61 * s, 180, 360, w=6)
    cv.circle(x, y + 112 * s, 30 * s, fill=color, w=5)
    cv.line([(x - 40 * s, y - 70 * s), (x - 58 * s, y + 30 * s)], w=10 * s, c=(255, 240, 200))


def like_icon(cv, x, y, s=1.0, color=(60, 130, 230)):
    cv.glow(x, y, 300 * s, (120, 180, 255), 110)
    cv.circle(x, y, 190 * s, fill=color, w=7)
    wc = (255, 255, 255)
    cv.rrect(x - 110 * s, y - 20 * s, x - 60 * s, y + 110 * s, 10 * s, fill=wc, out=None)  # الكم
    cv.rrect(x - 50 * s, y - 30 * s, x + 100 * s, y + 110 * s, 30 * s, fill=wc, out=None)  # الكف
    cv.poly([(x - 50 * s, y - 20 * s), (x - 10 * s, y - 130 * s), (x + 30 * s, y - 130 * s), (x + 30 * s, y - 20 * s)], fill=wc, out=None)  # الإبهام
    cv.circle(x + 10 * s, y - 128 * s, 22 * s, fill=wc, out=None)
    for k in range(3):
        cv.line([(x + 20 * s, y + 10 * s + k * 33 * s), (x + 96 * s, y + 10 * s + k * 33 * s)], w=5 * s, c=color)


def cursor_hand(cv, x, y, s=1.0):
    """مؤشر اليد للنقر."""
    cv.rrect(x - 28 * s, y, x + 28 * s, y + 130 * s, 26 * s, fill=(255, 255, 255), w=5)
    cv.rrect(x - 30 * s, y + 70 * s, x + 90 * s, y + 200 * s, 40 * s, fill=(255, 255, 255), w=5)
    for k in range(3):
        cv.arc(x, y - 30 * s, (40 + k * 26) * s, 200, 340, w=5, c=(255, 255, 255))


# من المحرّك مباشرة
stool, bookshelf, chalkboard, motion_lines = E.stool, E.bookshelf, E.chalkboard, E.motion_lines
desk, thought_bubble, wall_clock, book_stack = E.desk, E.thought_bubble, E.wall_clock, E.book_stack
big_x, door_light, phone = P.big_x, P.door_light, P.phone
