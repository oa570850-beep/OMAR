"""مكتبة رسم فيديو «كهف اللصوص» (أفقي 1920x1080): تعيد استعمال مكتبة فيديو ميلغرام وتضيف المخيّم."""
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

RAT, EAG = (196, 62, 54), (52, 104, 184)
KID_R = dict(glasses=False, scarf=False, coat=RAT)
KID_E = dict(glasses=False, scarf=False, coat=EAG)
KID_N = dict(glasses=False, scarf=False, coat=(210, 170, 90))
SHERIF = dict(glasses=True, scarf=False, mustache=True, coat=(120, 110, 80))
STAFF = dict(glasses=False, scarf=False, coat=(90, 130, 90))
PERRYW = dict(glasses=True, scarf=False, coat=(70, 110, 150), long_coat=True)
FY = 800


def kid(cv, x, team=None, gy=960, h=430, face=1, **kw):
    look = {"r": KID_R, "e": KID_E}.get(team, KID_N)
    return character(cv, x, gy, h=h, face=face, **dict(look, **kw))


def man(cv, x, look, gy=990, h=640, face=1, **kw):
    return character(cv, x, gy, h=h, face=face, **dict(look, **kw))


UP = dict(arms=((-150, -110), (-30, -70)))


def mountain_bg(cv, night=False, seed=2, ground=FY):
    if night:
        night_sky(cv, ground=ground, moon=(1660, 190), seed=seed)
    else:
        day_sky(cv, ground=ground, sun=(1700, 180))
    rnd = random.Random(seed)
    col = (38, 46, 70) if night else (128, 150, 140)
    x = -200
    while x < W:
        w = rnd.randint(500, 800)
        cv.poly([(x, ground), (x + w / 2, ground - rnd.randint(220, 380)), (x + w, ground)], fill=col, out=None)
        x += w * 0.6
    cv.vgrad((0, ground, W, H), (44, 56, 44) if night else (132, 160, 92), (22, 28, 24) if night else (90, 112, 64))


def pine(cv, x, gy, s=1.0, night=False):
    c = (30, 56, 46) if night else (60, 120, 76)
    cv.rect(x - 12 * s, gy - 60 * s, x + 12 * s, gy, fill=(110, 76, 50), w=3)
    for k in range(3):
        y = gy - 40 * s - k * 80 * s
        cv.poly([(x - (110 - 25 * k) * s, y), (x, y - 140 * s), (x + (110 - 25 * k) * s, y)], fill=c, w=4)


def pines(cv, gy=FY, night=False, xs=(80, 230, 1700, 1850)):
    for i, x in enumerate(xs):
        pine(cv, x, gy + 20, s=1.0 + 0.2 * (i % 2), night=night)


def cabin(cv, x, gy, s=1.0, color=(160, 112, 76), lit=False, label=None):
    cv.rect(x - 230 * s, gy - 250 * s, x + 230 * s, gy, fill=color, w=6)
    for k in range(1, 5):
        cv.line([(x - 230 * s, gy - 50 * k * s), (x + 230 * s, gy - 50 * k * s)], w=3, c=(100, 68, 46))
    cv.poly([(x - 270 * s, gy - 250 * s), (x, gy - 400 * s), (x + 270 * s, gy - 250 * s)], fill=(96, 60, 48), w=6)
    cv.rect(x - 50 * s, gy - 160 * s, x + 50 * s, gy, fill=(100, 70, 46), w=5)
    for dx in (-150, 150):
        cv.rect(x + (dx - 45) * s, gy - 180 * s, x + (dx + 45) * s, gy - 100 * s,
                fill=(255, 224, 140) if lit else (170, 200, 220), w=4)
    if label:
        text(cv, x, gy - 290 * s, label, 46 * s, color=(255, 240, 210), stroke=3)


def snake(cv, x, y, s=1.0, c=(120, 170, 70)):
    pts = [(x - 90 * s + i * 20 * s, y + 24 * s * math.sin(i * 0.9)) for i in range(10)]
    cv.oline(pts, w=18 * s, c=c, ow=3)
    cv.circle(pts[-1][0] + 8 * s, pts[-1][1], 16 * s, fill=c, w=3)


def eagle(cv, x, y, s=1.0, c=(250, 248, 240)):
    cv.poly([(x, y), (x - 110 * s, y - 50 * s), (x - 60 * s, y), (x - 20 * s, y + 8 * s)], fill=c, w=3)
    cv.poly([(x, y), (x + 110 * s, y - 50 * s), (x + 60 * s, y), (x + 20 * s, y + 8 * s)], fill=c, w=3)
    cv.ell(x, y + 6 * s, 22 * s, 34 * s, fill=(110, 78, 50), w=3)
    cv.circle(x, y - 28 * s, 17 * s, fill=c, w=3)
    cv.poly([(x + 10 * s, y - 30 * s), (x + 34 * s, y - 24 * s), (x + 12 * s, y - 18 * s)], fill=(250, 190, 60), w=2)


def flag(cv, x, gy, team, s=1.0, burning=False, burnt=False):
    cv.line([(x, gy), (x, gy - 520 * s)], w=12 * s, c=(110, 80, 56))
    col = RAT if team == "r" else EAG
    if burnt:
        col = (60, 54, 52)
    pts = [(x, gy - 520 * s), (x + 260 * s, gy - 500 * s), (x + 230 * s, gy - 420 * s), (x + 262 * s, gy - 340 * s), (x, gy - 350 * s)]
    cv.poly(pts, fill=col, w=5)
    if not burnt:
        (snake if team == "r" else eagle)(cv, x + 122 * s, gy - 428 * s, 0.9 * s)
    if burning:
        fire(cv, x + 150 * s, gy - 340 * s, 1.3 * s)


def fire(cv, x, y, s=1.0):
    cv.glow(x, y - 60 * s, 240 * s, (255, 150, 60), 150)
    for dx, h, c in ((-60, 130, (240, 100, 40)), (40, 170, (240, 100, 40)), (-10, 210, (250, 160, 50)), (10, 110, (255, 224, 110))):
        cv.poly([(x + (dx - 45) * s, y), (x + dx * s, y - h * s), (x + (dx + 45) * s, y)], fill=c, w=3)


def cup(cv, x, y, s=1.0):
    cv.rect(x - 60 * s, y - 30 * s, x + 60 * s, y, fill=(90, 70, 50), w=4)
    cv.rect(x - 14 * s, y - 90 * s, x + 14 * s, y - 30 * s, fill=GOLD, w=4)
    cv.poly([(x - 90 * s, y - 220 * s), (x + 90 * s, y - 220 * s), (x + 40 * s, y - 90 * s), (x - 40 * s, y - 90 * s)], fill=GOLD, w=5)
    for d in (-1, 1):
        cv.oline([(x + d * 85 * s, y - 200 * s), (x + d * 130 * s, y - 180 * s), (x + d * 60 * s, y - 130 * s)], w=10 * s, c=GOLD, ow=3)


def medal(cv, x, y, s=1.0):
    cv.poly([(x - 34 * s, y - 100 * s), (x, y - 20 * s), (x + 34 * s, y - 100 * s)], fill=RAT, w=4)
    cv.circle(x, y, 40 * s, fill=GOLD, w=5)


def knife(cv, x, y, s=1.0, ang=-20):
    cv.rot_rect(x, y, 160 * s, 46 * s, ang, (150, 60, 50), OUT, 5)
    cv.poly([pt(x, y, ang, 75 * s), pt(x, y, ang - 12, 210 * s), pt(x, y, ang + 6, 90 * s)], fill=(210, 214, 224), w=4)


def rope(cv, x0, y0, x1, y1):
    cv.line([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 + 14), (x1, y1)], w=14, c=(196, 160, 104))


def tank(cv, x, gy, s=1.0, plug=False, water=False):
    for dx in (-110, 110):
        cv.line([(x + dx * s, gy), (x + dx * 0.7 * s, gy - 200 * s)], w=16 * s, c=(100, 80, 60))
    cv.rrect(x - 160 * s, gy - 520 * s, x + 160 * s, gy - 200 * s, 30 * s, fill=(150, 170, 190), w=7)
    for k in (-460, -270):
        cv.line([(x - 160 * s, gy + k * s), (x + 160 * s, gy + k * s)], w=8, c=(100, 116, 134))
    cv.line([(x + 150 * s, gy - 250 * s), (x + 280 * s, gy - 250 * s), (x + 280 * s, gy - 190 * s)], w=26 * s, c=(110, 116, 130))
    if plug:
        cv.ell(x + 280 * s, gy - 180 * s, 34 * s, 26 * s, fill=(176, 140, 90), w=5)
    if water:
        cv.line([(x + 280 * s, gy - 185 * s), (x + 290 * s, gy)], w=18 * s, c=(110, 180, 240))
        for k in range(7):
            cv.circle(x + 250 * s + k * 14 * s, gy - 10 - (k % 3) * 22, 9 * s, fill=(150, 210, 250), out=None)


def truck(cv, x, gy, s=1.0, color=(110, 130, 80)):
    cv.rrect(x - 330 * s, gy - 320 * s, x + 110 * s, gy - 90 * s, 20 * s, fill=(196, 180, 140), w=7)
    cv.rrect(x + 110 * s, gy - 260 * s, x + 340 * s, gy - 90 * s, 36 * s, fill=color, w=7)
    cv.rect(x + 160 * s, gy - 230 * s, x + 290 * s, gy - 160 * s, fill=(190, 220, 240), w=4)
    text(cv, x - 110 * s, gy - 205 * s, "FOOD", 70 * s, color=(90, 70, 50))
    for dx in (-230, 0, 240):
        cv.circle(x + dx * s, gy - 70 * s, 70 * s, fill=(40, 40, 46), w=6)
        cv.circle(x + dx * s, gy - 70 * s, 28 * s, fill=(170, 170, 176), w=4)


def bus(cv, x, gy, s=1.0, faces=()):
    cv.rrect(x - 520 * s, gy - 440 * s, x + 520 * s, gy - 80 * s, 60 * s, fill=(236, 178, 50), w=7)
    for k in range(5):
        x0 = x - 470 * s + k * 190 * s
        cv.rect(x0, gy - 390 * s, x0 + 150 * s, gy - 250 * s, fill=(190, 220, 240), w=5)
        if k < len(faces):
            cv.circle(x0 + 75 * s, gy - 312 * s, 46 * s, fill=SKIN, w=5)
            for dx in (-16, 16):
                cv.circle(x0 + (75 + dx) * s, gy - 322 * s, 6 * s, fill=OUT, out=None)
            cv.line([(x0 + 55 * s, gy - 295 * s), (x0 + 75 * s, gy - 282 * s), (x0 + 95 * s, gy - 295 * s)], w=5, c=OUT)
            cv.rect(x0 + 35 * s, gy - 266 * s, x0 + 115 * s, gy - 252 * s, fill=faces[k], w=3)
    for dx in (-330, 330):
        cv.circle(x + dx * s, gy - 70 * s, 72 * s, fill=(40, 40, 46), w=6)
        cv.circle(x + dx * s, gy - 70 * s, 28 * s, fill=(170, 170, 176), w=4)


def hall(cv, seed=1):
    room(cv, floor_y=FY, seed=seed, wall0=(140, 110, 80), wall1=(186, 156, 116))
    for x in (180, 760, 1340):
        cv.rect(x, 230, x + 340, 440, fill=(170, 210, 236), w=7)
        cv.line([(x + 170, 230), (x + 170, 440)], w=6)


def long_table(cv, x0, x1, top=840):
    table_desk(cv, x0, x1, top, 1010)


def food(cv, x, y, s=1.0, k=0):
    if k % 3 == 0:
        cv.circle(x, y, 26 * s, fill=(214, 60, 50), w=4)
    elif k % 3 == 1:
        cv.rrect(x - 34 * s, y - 22 * s, x + 34 * s, y + 22 * s, 16 * s, fill=(214, 160, 90), w=4)
    else:
        cv.poly([(x - 30 * s, y - 18 * s), (x + 26 * s, y - 30 * s), (x + 34 * s, y + 22 * s), (x - 20 * s, y + 30 * s)], fill=(250, 248, 240), w=4)


def cave(cv, x, gy, s=1.0):
    cv.poly([(x - 420 * s, gy), (x - 300 * s, gy - 330 * s), (x - 40 * s, gy - 440 * s), (x + 250 * s, gy - 340 * s), (x + 430 * s, gy)], fill=(130, 116, 104), w=7)
    cv.chord([x - 170 * s, gy - 260 * s, x + 170 * s, gy + 230 * s], 180, 360, fill=(30, 26, 28), w=6)


def money(cv, x, y, s=1.0):
    cv.rot_rect(x, y, 150 * s, 76 * s, -8, (130, 190, 120), OUT, 5)
    text(cv, x, y + 2, "$", 54 * s, color=(30, 80, 40))


def milk(cv, x, y, s=1.0):
    cv.poly([(x - 36 * s, y - 120 * s), (x + 36 * s, y - 120 * s), (x + 28 * s, y), (x - 28 * s, y)], fill=(245, 236, 214), w=5)
    cv.line([(x + 6 * s, y - 100 * s), (x + 34 * s, y - 178 * s)], w=9 * s, c=RAT)


def archive(cv, seed=1):
    room(cv, floor_y=FY, seed=seed, wall0=(60, 50, 46), wall1=(100, 84, 70))
    for x in (80, 1500):
        for r in range(4):
            y = 240 + r * 140
            cv.rect(x, y, x + 340, y + 120, fill=(130, 100, 70), w=5)
            for k in range(6):
                cv.rect(x + 16 + k * 52, y + 16, x + 58 + k * 52, y + 110, fill=[(196, 170, 120), (150, 110, 90), (110, 130, 140)][(k + r) % 3], w=3)


def qmark(cv, x, y, s=200):
    question(cv, x, y, s, c=GOLD)


def cross(cv, x, y, r=90, w=30, c=RED2):
    cv.line([(x - r, y - r), (x + r, y + r)], w=w, c=c)
    cv.line([(x + r, y - r), (x - r, y + r)], w=w, c=c)


def check(cv, x, y, r=90, w=30, c=GREEN2):
    cv.line([(x - r, y), (x - r * 0.3, y + r * 0.7), (x + r, y - r * 0.6)], w=w, c=c)


# ---------- هانز ----------
CLOCK = {"t": 0.0}
HORSE, MANE = (156, 100, 62), (60, 40, 32)
VON = dict(glasses=False, scarf=False, mustache=True, coat=(84, 70, 60), long_coat=True)
PFU = dict(glasses=True, scarf=False, coat=(52, 104, 184))
STU = dict(glasses=True, scarf=False, mustache=True, coat=(70, 90, 70), long_coat=True)
LADY = dict(glasses=False, scarf=True, coat=(160, 70, 130), long_coat=True)
GENT = dict(glasses=False, scarf=False, tophat=True, coat=(60, 60, 76))
BOYK = dict(glasses=False, scarf=False, coat=(210, 150, 60))
CIRC = dict(glasses=False, scarf=False, tophat=True, mustache=True, coat=(180, 60, 50))


def horse(cv, x, gy, s=1.0, face=1, tap=False, blind=False, head=0.0):
    t = CLOCK["t"]
    p = lambda dx, dy: (x + face * dx * s, gy + dy * s)
    if tap and tap is not True and t * 2.07 >= tap:  # يتوقف عند العدد المطلوب
        tap = False
    lift = abs(math.sin(t * 6.5)) if tap else 0.0
    cv.line([p(-190, -280), p(-260, -250 + 14 * math.sin(t * 2.3)), p(-275, -130 + 10 * math.sin(t * 2.3 + 1))], w=30 * s, c=MANE)
    for k, lx in enumerate((-150, -95, 95, 150)):
        foot = (lx + (60 * lift if k == 3 else 0), -(95 * lift if k == 3 else 0))
        knee = (lx + (45 * lift if k == 3 else 6), -105 - (40 * lift if k == 3 else 0))
        cv.oline([p(lx, -230), p(*knee), p(foot[0], foot[1] - 18)], w=24 * s, c=HORSE, ow=4)
        cv.rrect(p(*foot)[0] - 22 * s, p(*foot)[1] - 26 * s, p(*foot)[0] + 22 * s, p(*foot)[1], 6 * s, fill=MANE, w=3)
    cv.ell(x, gy - 265 * s, 210 * s, 108 * s, fill=HORSE, w=6)
    hy = head * 60 + 6 * math.sin(t * 1.8) + 14 * lift
    cv.poly([p(95, -320), p(205, -475 + hy), p(285, -430 + hy), p(195, -235)], fill=HORSE, w=6)
    cv.line([p(105, -335), p(150, -420 + hy / 2), p(215, -488 + hy)], w=34 * s, c=MANE)
    for ex in (205, 250):
        cv.poly([p(ex, -500 + hy), p(ex + 8, -568 + hy), p(ex + 40, -498 + hy)], fill=HORSE, w=5)
    cv.poly([p(195, -505 + hy), p(285, -515 + hy), p(375, -395 + hy), p(345, -355 + hy), p(235, -405 + hy)], fill=HORSE, w=6)
    cv.circle(*p(355, -385 + hy), 6 * s, fill=OUT, out=None)
    ex, ey = p(268, -460 + hy)
    if blind:
        cv.poly([p(215, -485 + hy), p(315, -468 + hy), p(300, -425 + hy), p(208, -445 + hy)], fill=(40, 40, 48), w=4)
    elif (t % 3.3) < 0.14:
        cv.line([(ex - 14 * s, ey), (ex + 14 * s, ey)], w=6 * s)
    else:
        cv.circle(ex, ey, 14 * s, fill=(20, 16, 16), out=None)
        cv.circle(ex - 4 * s, ey - 5 * s, 4 * s, fill=(255, 255, 255), out=None)


def counter(cv, x, y, stop=5, rate=2.07):
    """عدّاد النقرات فوق الحصان."""
    n = min(stop, int(CLOCK["t"] * rate))
    if n:
        cv.circle(x, y, 70, fill=(250, 248, 240), w=6)
        text(cv, x, y + 4, "٠١٢٣٤٥٦٧٨٩"[n % 10], 80, color=(40, 30, 30))


def courtyard(cv, night=False):
    day_sky(cv, ground=780, sun=None)
    cv.rect(0, 260, 1920, 800, fill=(178, 112, 90), w=0)
    for y in range(300, 800, 46):
        cv.line([(0, y), (1920, y)], w=3, c=(150, 92, 74))
    for x in (160, 520, 1280, 1640):
        cv.rect(x, 340, x + 150, 540, fill=(180, 214, 232), w=8)
        cv.line([(x + 75, 340), (x + 75, 540)], w=6)
    cv.poly([(-20, 270), (960, 150), (1940, 270)], fill=(110, 70, 60), w=6)
    cv.vgrad((0, 800, 1920, 1080), (168, 150, 130), (108, 94, 82))


def study(cv, seed=1):
    room(cv, floor_y=800, seed=seed, wall0=(96, 74, 60), wall1=(148, 118, 92))
    for k in range(4):
        cv.rect(1420, 250 + k * 130, 1850, 360 + k * 130, fill=(120, 88, 58), w=5)
        for j in range(8):
            cv.rect(1440 + j * 50, 268 + k * 130, 1478 + j * 50, 360 + k * 130,
                    fill=[(170, 70, 60), (70, 110, 150), (110, 140, 90), (210, 170, 90)][(j + k) % 4], w=3)


def lab(cv, seed=1):
    room(cv, floor_y=800, seed=seed, wall0=(70, 90, 104), wall1=(124, 144, 156))
    cv.rect(150, 300, 560, 620, fill=(170, 206, 232), w=8)
    cv.line([(355, 300), (355, 620)], w=6)


def board(cv, x, y, s, big=190):
    cv.rect(x - 230, y - 170, x + 230, y + 170, fill=(40, 80, 60), out=(130, 96, 64), w=18)
    text(cv, x, y, s, big, color=(240, 244, 236))


def card_(cv, x, y, s="", w=150, h=200):
    cv.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 16, fill=(250, 248, 240), w=6)
    if s:
        text(cv, x, y, s, h * 0.55, color=(40, 34, 30))
