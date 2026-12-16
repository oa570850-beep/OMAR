"""مكتبة رسم فيديو «تجربة روزنهان» (أفقي 1920x1080).
تعيد استعمال مكتبة فيديو ميلغرام (وفيها عناصر خاتمة القناة)، وتضيف عناصر المستشفى.
"""
import importlib.util
import math
import os
import random

DIR = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("milgramlib", os.path.join(DIR, "..", "milgram", "lib.py"))
_M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_M)
globals().update({k: v for k, v in vars(_M).items() if not k.startswith("__") and k not in ("DIR", "IMG")})
IMG = os.path.join(DIR, "images")
for _m in (_M._G.E, _M._G.P.E):
    _m.IMG_OUT = IMG

# الشخصيات
ROSEN = dict(glasses=True, scarf=False, coat=(120, 96, 72))
GOWN = (176, 204, 222)
PSEUDO = dict(glasses=False, scarf=False, coat=GOWN, long_coat=True)
PATIENT = dict(glasses=False, scarf=False, coat=(200, 200, 186), long_coat=True)
PSY = dict(glasses=True, scarf=False, coat=(236, 236, 230), long_coat=True, mustache=True)
NURSE = dict(glasses=False, scarf=False, coat=(240, 240, 236), long_coat=True)
CAHALAN = dict(glasses=False, scarf=False, coat=(150, 70, 96), long_coat=True)
LANDO = dict(glasses=False, scarf=False, coat=(80, 120, 170))
HOSP0, HOSP1 = (120, 150, 130), (170, 196, 176)


def nurse(cv, x, gy, h=600, face=1, **kw):
    o, head, r = character(cv, x, gy, h=h, face=face, **dict(NURSE, **kw))
    long_hair(cv, head, r, color=(110, 70, 40))
    hx, hy = head
    cv.poly([(hx - 0.6 * r, hy - 0.95 * r), (hx + 0.6 * r, hy - 0.95 * r), (hx + 0.45 * r, hy - 1.4 * r), (hx - 0.45 * r, hy - 1.4 * r)], fill=(250, 250, 250), w=4)
    cv.line([(hx - 0.12 * r, hy - 1.18 * r), (hx + 0.12 * r, hy - 1.18 * r)], w=5, c=(220, 50, 50))
    cv.line([(hx, hy - 1.3 * r), (hx, hy - 1.06 * r)], w=5, c=(220, 50, 50))
    return o, head, r


def woman(cv, x, gy, look_kw, hair=(70, 46, 34), **kw):
    o, head, r = character(cv, x, gy, **dict(look_kw, **kw))
    long_hair(cv, head, r, color=hair)
    return o, head, r


def hospital_hall(cv, floor_y=780, seed=1, dark=False, doors=True):
    if dark:
        room(cv, floor_y, seed, wall0=(50, 64, 58), wall1=(80, 100, 90), floor0=(70, 76, 72), floor1=(34, 38, 36))
    else:
        room(cv, floor_y, seed, wall0=HOSP0, wall1=HOSP1, floor0=(190, 190, 178), floor1=(120, 120, 112))
    cv.rect(0, floor_y - 260, W, floor_y, fill=(110, 140, 120) if not dark else (44, 56, 50), out=None)
    cv.line([(0, floor_y - 260), (W, floor_y - 260)], w=5, c=(70, 90, 80))
    if doors:
        for x in (220, 900, 1580):
            cv.rect(x, floor_y - 470, x + 190, floor_y, fill=(150, 160, 156) if not dark else (60, 66, 64), w=5)
            cv.rect(x + 60, floor_y - 420, x + 130, floor_y - 340, fill=(200, 220, 230), w=4)
            cv.circle(x + 160, floor_y - 230, 9, fill=BRASS, w=3)


def iron_door(cv, x0, y0, x1, y1, bars=True, closed=True):
    cv.rect(x0, y0, x1, y1, fill=(90, 96, 104), w=7)
    for y in (y0 + 60, y1 - 60):
        cv.rect(x0, y - 14, x1, y + 14, fill=(70, 74, 82), w=4)
    for y in range(int(y0) + 40, int(y1), 70):
        cv.circle(x0 + 30, y, 7, fill=(60, 60, 66), out=None)
        cv.circle(x1 - 30, y, 7, fill=(60, 60, 66), out=None)
    if bars:
        wx0, wx1 = x0 + (x1 - x0) * 0.3, x1 - (x1 - x0) * 0.3
        cv.rect(wx0, y0 + 110, wx1, y0 + 260, fill=(30, 34, 40), w=5)
        for k in range(1, 4):
            x = wx0 + (wx1 - wx0) * k / 4
            cv.line([(x, y0 + 110), (x, y0 + 260)], w=7, c=(130, 136, 144))
    cv.rect(x1 - 90, (y0 + y1) / 2 - 20, x1 - 40, (y0 + y1) / 2 + 30, fill=BRASS, w=4)


def barred_window(cv, x0, y0, x1, y1, sky=((120, 180, 230), (230, 230, 200))):
    cv.vgrad((x0, y0, x1, y1), *sky)
    cv.circle(x1 - 70, y0 + 70, 40, fill=(255, 230, 140), out=None)
    cv.rect(x0, y0, x1, y1, w=8)
    for k in range(1, 6):
        x = x0 + (x1 - x0) * k / 6
        cv.line([(x, y0), (x, y1)], w=10, c=(70, 74, 80))


def pill(cv, x, y, s=1.0, color=(230, 90, 90), ang=0):
    cv.rot_rect(x, y, 40 * s, 20 * s, ang, fill=color, lw=3)


def pill_cup(cv, x, y, s=1.0, seed=1):
    rnd = random.Random(seed)
    cv.poly([(x - 40 * s, y - 50 * s), (x + 40 * s, y - 50 * s), (x + 30 * s, y + 30 * s), (x - 30 * s, y + 30 * s)], fill=(240, 240, 236), w=4)
    for k in range(3):
        cv.ell(x - 20 * s + k * 20 * s, y - 50 * s, 14 * s, 9 * s,
               fill=rnd.choice([(230, 90, 90), (90, 150, 230), (250, 210, 80), (130, 200, 120)]), w=2)


def toilet(cv, x, gy, s=1.0):
    cv.rrect(x - 60 * s, gy - 520 * s, x + 60 * s, gy - 300 * s, 16 * s, fill=(240, 240, 236), w=5)
    cv.ell(x, gy - 230 * s, 200 * s, 70 * s, fill=(240, 240, 236), w=5)
    cv.ell(x, gy - 230 * s, 150 * s, 46 * s, fill=(160, 200, 220), w=4)
    cv.poly([(x - 120 * s, gy - 220 * s), (x + 120 * s, gy - 220 * s), (x + 70 * s, gy), (x - 70 * s, gy)], fill=(240, 240, 236), w=5)


def eye(cv, x, y, s=1.0, look=(0, 0)):
    cv.ell(x, y, 70 * s, 40 * s, fill=(255, 255, 255), w=5)
    cv.circle(x + look[0] * 20 * s, y + look[1] * 10 * s, 22 * s, fill=(60, 90, 140), w=3)
    cv.circle(x + look[0] * 20 * s, y + look[1] * 10 * s, 10 * s, fill=OUT, out=None)


def tag(cv, x, y, s, size=46, color=(240, 236, 220), tc=RED2, ang=0, w=None):
    """ملصق تشخيص."""
    w = w or size * (len(s) * 0.62 + 1.5)
    h = size * 1.6
    cv.rot_rect(x, y, w, h, ang, fill=color, lw=5)
    cv.circle(x - w / 2 + 26, y, 10, fill=(80, 80, 80), out=None)
    text(cv, x + 10, y + 2, s, size, color=tc)


def us_map(cv, cx, cy, s=1.0, color=(150, 180, 140)):
    pts = [(-560, -200), (-300, -230), (0, -220), (260, -210), (380, -260), (470, -230), (520, -150), (460, -60),
           (400, 40), (340, 140), (380, 240), (300, 200), (200, 120), (80, 150), (-40, 210), (-120, 120),
           (-320, 110), (-460, 40), (-560, -60)]
    cv.poly([(cx + x * s, cy + y * s) for x, y in pts], fill=color, w=6)


def pin(cv, x, y, s=1.0, color=RED2):
    cv.line([(x, y), (x, y - 50 * s)], w=5, c=(80, 80, 80))
    cv.circle(x, y - 60 * s, 20 * s, fill=color, w=4)


def magnifier(cv, x, y, s=1.0, ang=40):
    cv.circle(x, y, 70 * s, fill=(200, 230, 255, 90), w=10 * s)
    cv.line([pt(x, y, ang, 70 * s), pt(x, y, ang, 190 * s)], w=22 * s, c=(80, 60, 50))


def ghost(cv, x, gy, s=1.0, alpha=70):
    c = (255, 255, 255, alpha)
    cv.circle(x, gy - 92 * s, 18 * s, fill=c, out=(255, 255, 255, alpha + 40), w=3)
    cv.rrect(x - 20 * s, gy - 72 * s, x + 20 * s, gy - 22 * s, 10 * s, fill=c, out=(255, 255, 255, alpha + 40), w=3)
    cv.line([(x - 9 * s, gy - 24 * s), (x - 10 * s, gy)], w=4 * s, c=(255, 255, 255, alpha + 40))
    cv.line([(x + 9 * s, gy - 24 * s), (x + 10 * s, gy)], w=4 * s, c=(255, 255, 255, alpha + 40))


def journal(cv, x0, y0, x1, y1, title="Science", color=(240, 236, 226)):
    cv.rect(x0, y0, x1, y1, fill=color, w=6)
    cv.rect(x0, y0, x1, y0 + 130, fill=(180, 40, 40), w=5)
    text(cv, (x0 + x1) / 2, y0 + 66, title, 80, color=(255, 255, 255))


def calendar_x(cv, x0, y0, cols, rows, cell, n):
    cv.rect(x0, y0 - 70, x0 + cols * cell, y0 + rows * cell, fill=(250, 248, 240), w=6)
    cv.rect(x0, y0 - 70, x0 + cols * cell, y0, fill=(200, 60, 60), w=6)
    for k in range(cols * rows):
        cx, cy = x0 + (k % cols) * cell, y0 + (k // cols) * cell
        cv.rect(cx, cy, cx + cell, cy + cell, w=2)
        if k < n:
            cv.line([(cx + 12, cy + 12), (cx + cell - 12, cy + cell - 12)], w=5, c=RED2)
            cv.line([(cx + cell - 12, cy + 12), (cx + 12, cy + cell - 12)], w=5, c=RED2)


def tally(cv, x, y, n, h=110, c=(60, 60, 60)):
    k = 0
    while k < n:
        g = min(5, n - k)
        gx = x + (k // 5) * 150
        for j in range(min(4, g)):
            cv.line([(gx + j * 26, y), (gx + j * 26 + 4, y + h)], w=6, c=c)
        if g == 5:
            cv.line([(gx - 14, y + h * 0.7), (gx + 96, y + h * 0.25)], w=6, c=c)
        k += g


def envelope(cv, x, y, s=1.0, open_=True):
    w, h = 360 * s, 230 * s
    cv.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, fill=(240, 226, 190), w=5)
    if open_:
        cv.poly([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x, y - h / 2 - 140 * s)], fill=(226, 210, 170), w=5)
    cv.line([(x - w / 2, y + h / 2), (x, y), (x + w / 2, y + h / 2)], w=4)


def frame_pic(cv, x, y, w, h, kind=0):
    cv.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, fill=WOOD, w=5)
    cv.rect(x - w / 2 + 16, y - h / 2 + 16, x + w / 2 - 16, y + h / 2 - 16, fill=(220, 236, 244), w=3)
    if kind == 0:  # طفل
        mini_person(cv, x, y + h / 2 - 26, s=h / 200, color=(230, 150, 60))
    elif kind == 1:  # زوجان
        mini_person(cv, x - w * 0.15, y + h / 2 - 26, s=h / 180, color=(70, 90, 140))
        mini_person(cv, x + w * 0.15, y + h / 2 - 26, s=h / 200, color=(200, 110, 140))
    else:  # عمل
        cv.rect(x - w * 0.3, y, x + w * 0.3, y + h / 2 - 26, fill=(150, 120, 90), w=3)
        mini_person(cv, x, y + h / 2 - 40, s=h / 220, color=(110, 104, 88))
key = P.key
