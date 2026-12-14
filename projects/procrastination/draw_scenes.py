"""رسم مشاهد فيديو «لماذا نؤجّل مهامّنا؟» محليًا بالأسلوب الدافئ نفسه (عمودي 9:16).
يعيد استعمال محرّك الرسم والشخصية من مشروع منحنى النسيان.
الإخراج: images/scene_00.png (المقدمة) ... images/scene_11.png
"""
import importlib.util
import math
import os
import random
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "engine", os.path.join(DIR, "..", "forgetting-curve", "draw_scenes.py"))
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)
E.IMG_OUT = os.path.join(DIR, "images")

Canvas, character, pt = E.Canvas, E.character, E.pt
W, H = E.W, E.H
OUT, PAPER, BLUE, RED, GREEN = E.OUT, E.PAPER, E.BLUE, E.RED, E.GREEN
WOOD, WOOD_D, BRASS = E.WOOD, E.WOOD_D, E.BRASS
CLOUD = (92, 96, 108)
CLOUD_D = (64, 68, 80)
SCREEN = (150, 205, 255)


# ---------- عناصر خاصة بهذا الفيديو ----------
def phone(cv, cx, cy, ang=0, w=80, h=140, glow=True):
    if glow:
        cv.glow(cx, cy, 170, (120, 175, 255), 110)
    cv.rot_rect(cx, cy, w, h, ang, fill=(30, 32, 40), lw=4)
    cv.rot_rect(cx, cy, w - 16, h - 26, ang, fill=SCREEN, out=None)


def gray_cloud(cv, cx, cy, rw, rh, seed=1, color=CLOUD):
    rnd = random.Random(seed)
    blobs = []
    for k in range(11):
        a = 2 * math.pi * k / 11
        blobs.append((cx + rw * 0.72 * math.cos(a), cy + rh * 0.62 * math.sin(a),
                      rw * rnd.uniform(0.3, 0.4), rh * rnd.uniform(0.38, 0.5)))
    for x, y, a, b in blobs:
        cv.ell(x, y, a, b, fill=color, out=OUT, w=6)
    cv.ell(cx, cy, rw * 0.8, rh * 0.72, fill=color, out=None)
    for x, y, a, b in blobs[:4]:
        cv.ell(x - a * 0.2, y - b * 0.25, a * 0.5, b * 0.35, fill=(255, 255, 255, 18), out=None)


def falling_papers(cv, area, n=9, seed=4):
    x0, y0, x1, y1 = area
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        cv.rot_rect(x, y, 70, 92, rnd.uniform(-35, 35), fill=PAPER, lw=4)
        cv.line([(x - 20, y - 18), (x + 18, y - 22)], w=2.5, c=(150, 140, 125))
        cv.line([(x - 18, y + 2), (x + 20, y - 2)], w=2.5, c=(150, 140, 125))
        cv.line([(x - 8, y - 70), (x - 8, y - 110)], w=3, c=(255, 255, 255, 70))


def sofa(cv, x0, x1, seat_y, gy, color=(150, 72, 62)):
    dark = tuple(c - 35 for c in color)
    cv.rrect(x0 + 30, seat_y - 300, x1 - 30, seat_y + 30, 50, fill=color, w=5)
    cv.rrect(x0 + 40, seat_y, x1 - 40, seat_y + 100, 26, fill=dark, w=5)
    for ax in (x0, x1 - 90):
        cv.rrect(ax, seat_y - 120, ax + 90, seat_y + 110, 34, fill=color, w=5)
    for lx in (x0 + 40, x1 - 40):
        cv.rect(lx - 10, seat_y + 110, lx + 10, gy, fill=WOOD_D, w=4)


def task_paper(cv, cx, cy, ang=-6, glow=True, w=120, h=150):
    if glow:
        cv.glow(cx, cy, 160, (255, 220, 140), 120)
    cv.rot_rect(cx, cy, w, h, ang, fill=PAPER, lw=4)
    for i in range(4):
        y = cy - h * 0.3 + i * h * 0.17
        cv.line([(cx - w * 0.32, y), (cx + w * 0.3, y - 4)], w=3, c=(150, 140, 125))


def question_mark(cv, x, y, s, c=OUT, w=9):
    cv.arc(x, y - s * 0.35, s * 0.35, 180, 400, w=w, c=c)
    cv.line([pt(x, y - s * 0.35, 40, s * 0.35), (x, y + s * 0.15)], w=w, c=c)
    cv.dot(x, y + s * 0.42, w * 0.75, c=c) if hasattr(cv, "dot") else cv.circle(x, y + s * 0.42, w * 0.75, fill=c, out=None)


def snail(cv, x, y, s=1.0):
    cv.ell(x + 10 * s, y + 52 * s, 150 * s, 32 * s, fill=(170, 190, 120), w=5)
    cv.circle(x - 20 * s, y - 10 * s, 85 * s, fill=(200, 140, 80), w=5)
    for rr in (60, 38, 18):
        cv.arc(x - 20 * s + (85 - rr) * 0.15 * s, y - 10 * s, rr * s, 0, 300, w=5)
    hx, hy = x + 130 * s, y + 20 * s
    cv.line([(hx - 10 * s, hy), (hx + 5 * s, hy - 60 * s)], w=4)
    cv.line([(hx + 10 * s, hy), (hx + 35 * s, hy - 55 * s)], w=4)
    cv.arc(hx + 12 * s, hy + 8 * s, 10 * s, 20, 160, w=4)
    # زززز: خطوط متعرجة للنوم
    for i, (zx, zy, zs) in enumerate(((hx + 70 * s, hy - 70 * s, 16), (hx + 100 * s, hy - 110 * s, 22), (hx + 140 * s, hy - 160 * s, 28))):
        zs *= s
        cv.line([(zx - zs, zy - zs), (zx + zs, zy - zs), (zx - zs, zy + zs), (zx + zs, zy + zs)], w=4, c=(240, 240, 255))


def big_x(cv, cx, cy, s, c=RED, w=26):
    cv.oline([(cx - s, cy - s), (cx + s, cy + s)], w=w, c=c, ow=4)
    cv.oline([(cx + s, cy - s), (cx - s, cy + s)], w=w, c=c, ow=4)


def yawn_face(cv, x, y, r):
    cv.circle(x, y, r, fill=(235, 220, 150), w=5)
    cv.arc(x - r * 0.35, y - r * 0.15, r * 0.18, 200, 340, w=5)
    cv.arc(x + r * 0.35, y - r * 0.15, r * 0.18, 200, 340, w=5)
    cv.ell(x, y + r * 0.4, r * 0.22, r * 0.3, fill=(60, 30, 30), out=None)


def zigzag(cv, x, y, s, c=(240, 200, 90), w=9):
    pts = [(x - s + i * s / 3, y + (-1) ** i * s * 0.35) for i in range(7)]
    cv.line(pts, w=w, c=c)


def bed(cv, x0, x1, top, gy, blanket=(70, 110, 160)):
    cv.rrect(x0 - 20, top - 330, x0 + 40, gy, 16, fill=WOOD_D, w=5)
    cv.rect(x0, top, x1, top + 90, fill=(235, 230, 220), w=5)
    cv.rect(x0, top + 90, x1, top + 150, fill=WOOD, w=5)
    for lx in (x0 + 30, x1 - 30):
        cv.rect(lx - 12, top + 150, lx + 12, gy, fill=WOOD_D, w=4)
    cv.rrect(x1 - 40, top - 140, x1 + 20, gy, 16, fill=WOOD_D, w=5)


def dumbbell(cv, cx, cy, s=1.0):
    cv.rect(cx - 150 * s, cy - 14 * s, cx + 150 * s, cy + 14 * s, fill=(120, 120, 128), w=4)
    for dx in (-150, 150):
        for k, (ww, hh) in enumerate(((44, 150), (36, 120))):
            off = dx + (k * 40 if dx > 0 else -k * 40)
            cv.rrect(cx + off * s - ww * s / 2, cy - hh * s / 2, cx + off * s + ww * s / 2, cy + hh * s / 2, 8, fill=(60, 60, 68), w=4)


def key(cv, x, y, s=1.0, ang=-30):
    cv.glow(x, y, 160, (140, 255, 160), 120)
    bx, by = pt(x, y, ang + 180, 40 * s)
    cv.circle(bx, by, 38 * s, fill=GREEN, w=5)
    cv.circle(bx, by, 15 * s, fill=(40, 60, 40), w=3)
    tip = pt(x, y, ang, 90 * s)
    cv.oline([(x, y), tip], w=16 * s, c=GREEN, ow=4)
    for d in (55, 80):
        p = pt(x, y, ang, d * s)
        cv.oline([p, pt(*p, ang + 90, 30 * s)], w=12 * s, c=GREEN, ow=3)
    for a in range(0, 360, 45):
        cv.line([pt(bx, by, a, 70 * s), pt(bx, by, a, 95 * s)], w=5, c=(220, 255, 220))


def checklist(cv, x0, y0, x1, y1, checks=1):
    cv.rect(x0 + 12, y0 + 14, x1 + 12, y1 + 14, fill=(0, 0, 0, 60), out=None)
    cv.rect(x0, y0, x1, y1, fill=PAPER, w=5)
    cv.circle((x0 + x1) / 2, y0 + 18, 14, fill=RED, w=3)
    rows = 5
    gap = (y1 - y0 - 90) / rows
    for i in range(rows):
        y = y0 + 80 + i * gap
        cv.rect(x0 + 40, y - 26, x0 + 92, y + 26, fill=(255, 255, 255), w=4)
        cv.line([(x0 + 120, y), (x1 - 50 - (i % 3) * 40, y)], w=6, c=(160, 150, 130))
        if i < checks:
            cv.check(x0 + 68, y - 4, 70, w=11)


def drawer_desk(cv, x0, x1, top, gy, open_px=120):
    E.desk(cv, x0, x1, top, gy)
    dx0, dx1 = x0 + 120, x1 - 120
    cv.rect(dx0, top + 26, dx1, top + 140, fill=(98, 66, 48), w=4)
    # الدرج مفتوح جزئيًا نحو المشاهد
    cv.poly([(dx0 - 20, top + 60), (dx1 + 20, top + 60), (dx1 + 30, top + 60 + open_px * 0.9), (dx0 - 30, top + 60 + open_px * 0.9)], fill=(120, 82, 58), w=4)
    cv.rect(dx0 - 30, top + 60 + open_px * 0.9, dx1 + 30, top + 140 + open_px * 0.9, fill=(110, 74, 52), w=4)
    cv.rrect((dx0 + dx1) / 2 - 40, top + 90 + open_px * 0.9, (dx0 + dx1) / 2 + 40, top + 108 + open_px * 0.9, 8, fill=BRASS, w=3)


def door_light(cv, x0, y0, x1, gy):
    cv.glow((x0 + x1) / 2, (y0 + gy) / 2, 520, (255, 210, 140), 150)
    cv.vgrad((x0, y0, x1, gy), (255, 236, 190), (255, 205, 130))
    cv.rect(x0 - 22, y0 - 22, x1 + 22, gy, fill=None, out=WOOD_D, w=22)
    # الباب مفتوح للداخل
    cv.poly([(x0, y0), (x0 + 110, y0 + 40), (x0 + 110, gy - 30), (x0, gy)], fill=WOOD, w=5)
    cv.circle(x0 + 92, (y0 + gy) / 2 + 40, 10, fill=BRASS, w=3)
    # أشعة على الأرض
    cv.poly([(x0, gy), (x1, gy), (x1 + 240, H), (x0 - 240, H)], fill=(255, 220, 150, 60), out=None)


# ---------- المشاهد ----------
def scene_00():
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (46, 18, 16), (20, 10, 12))
    cx, cy = 540, 1060
    for k in range(18):
        a0, a1 = math.radians(k * 20), math.radians(k * 20 + 9)
        cv.poly([(cx, cy), (cx + 2000 * math.cos(a0), cy + 2000 * math.sin(a0)),
                 (cx + 2000 * math.cos(a1), cy + 2000 * math.sin(a1))], fill=(255, 140, 90, 22), out=None)
    cv.glow(cx, cy, 520, (255, 120, 70), 110)
    gray_cloud(cv, 540, 860, 470, 200, seed=2)
    falling_papers(cv, (60, 1000, 1020, 1500), n=10, seed=7)
    character(cv, 540, 2050, h=1250, face=0, arms=((150, -15), (30, 195)),
              brows="worried", mouth="wavy", sweat=True, look=(-1, 0))
    phone(cv, 540, 1300, ang=-8, w=96, h=160)
    cv.save("scene_00.png", vig=0.75)


def scene_01():
    cv = Canvas()
    gy = 1620
    E.wood_room(cv, floor_y=1200, seed=21)
    E.arched_window(cv, (90, 280, 440, 960), (6, 10, 28), (28, 42, 88), moon=(200, 460))
    E.wall_clock(cv, 820, 420, r=72, pendulum=False)
    E.desk(cv, 620, 1030, 1360, gy)
    task_paper(cv, 830, 1290, ang=-8)
    h = 680
    seat = gy - 0.194 * h
    sofa(cv, 60, 640, seat, gy)
    character(cv, 330, gy, h=h, face=1, sit=True, arms=((20, -80), (75, 95)),
              brows="neutral", mouth="flat", look=(1, 0))
    phone(cv, 448, 1238, ang=-10)
    cv.save("scene_01.png")


def scene_02():
    cv = Canvas()
    gy = 1620
    E.wood_room(cv, floor_y=1200, seed=22)
    # لوحة على حامل
    cv.line([(620, 1000), (560, gy)], w=14, c=WOOD_D)
    cv.line([(900, 1000), (960, gy)], w=14, c=WOOD_D)
    cv.rect(440, 420, 1030, 1030, fill=(232, 222, 200), w=7)
    cv.rect(440, 420, 1030, 1030, fill=None, out=WOOD, w=20)
    snail(cv, 690, 760, s=1.25)
    big_x(cv, 735, 720, 230)
    character(cv, 250, gy, h=720, face=1, arms=((70, -120), (100, 85)),
              brows="raised", mouth="flat", look=(1, -1))
    cv.save("scene_02.png")


def scene_03():
    cv = Canvas()
    gy = 1620
    E.wood_room(cv, floor_y=1200, seed=23)
    E.desk(cv, 620, 1030, 1380, gy)
    task_paper(cv, 830, 1310, glow=False)
    # دخان يصعد من الورقة إلى السحابة
    for k in range(3):
        cv.line([(800 + k * 30, 1240), (760 + k * 40, 1100), (820 + k * 30, 960)], w=16, c=(92, 96, 108, 150))
    gray_cloud(cv, 640, 640, 430, 300, seed=5)
    yawn_face(cv, 470, 620, 70)
    zigzag(cv, 650, 640, 80)
    big_x(cv, 820, 630, 52, w=18)
    character(cv, 230, gy, h=700, face=1, arms=((-50, -80), (-20, -60)),
              legs=((105, 90), (70, 95)), brows="worried", mouth="o", sweat=True)
    cv.save("scene_03.png")


def scene_04():
    cv = Canvas()
    gy = 1640
    E.wood_room(cv, floor_y=1220, seed=24)
    gray_cloud(cv, 540, 470, 470, 260, seed=8, color=CLOUD_D)
    falling_papers(cv, (90, 760, 990, 1150), n=12, seed=3)
    for i, (x, ang) in enumerate(((330, 12), (420, -20), (720, 8), (800, -14), (650, 30))):
        cv.rot_rect(x, gy - 10 - (i % 2) * 14, 92, 70, ang, fill=PAPER, lw=4)
    outs, head, r = character(cv, 540, gy, h=720, face=0, arms=((-80, -95), (120, 70)),
                              brows="worried", mouth="wavy", look=(0, -1))
    hx, hy = outs[0]
    phone(cv, hx, hy - 20, ang=90, w=80, h=150)
    cv.save("scene_04.png")


def scene_05():
    cv = Canvas()
    gy = 1640
    E.wood_room(cv, floor_y=1220, wall0=(52, 40, 50), wall1=(86, 70, 74), floor0=(90, 74, 70), floor1=(50, 40, 40), seed=25)
    E.arched_window(cv, (640, 240, 990, 880), (6, 10, 28), (28, 42, 88), moon=(790, 420))
    cv.glow(800, 450, 380, (150, 170, 230), 50)
    # طاولة جانبية ومنبّه
    cv.rect(60, 1380, 250, 1400, fill=WOOD, w=4)
    cv.rect(80, 1400, 230, gy, fill=WOOD_D, w=4)
    E.alarm_clock(cv, 155, 1300)
    top = 1380
    bed(cv, 300, 1020, top, gy)
    cv.rrect(310, top - 90, 470, top + 10, 30, fill=(240, 236, 228), w=5)
    h = 640
    outs, head, r = character(cv, 470, top + 0.194 * h, h=h, face=1, sit=True, arms=((60, 0), (80, 10)),
                              brows="worried", mouth="flat", look=(1, -1))
    # البطانية فوق الساقين
    cv.poly([(380, top - 40), (1010, top - 20), (1020, top + 100), (360, top + 100)], fill=(70, 110, 160), w=5)
    cv.line([(560, top - 20), (580, top + 90)], w=3, c=(50, 80, 120))
    cv.line([(760, top - 18), (790, top + 90)], w=3, c=(50, 80, 120))
    E.thought_bubble(cv, 640, 600, 300, 200, (head[0] + 60, head[1] - r - 10))
    task_paper(cv, 560, 610, ang=-8, glow=False)
    question_mark(cv, 760, 620, 130)
    cv.save("scene_05.png", vig=0.6)


def scene_06():
    cv = Canvas()
    gy = 1640
    E.wood_room(cv, floor_y=1220, seed=26)
    cv.glow(540, 600, 420, (255, 200, 130), 70)
    dumbbell(cv, 790, gy - 70, s=1.0)
    outs, head, r = character(cv, 380, gy, h=740, face=1, arms=((-15, -40), (100, 85)),
                              brows="raised", mouth="grin", look=(1, -1))
    key(cv, outs[0][0] + 40, outs[0][1] - 70, s=1.1, ang=-60)
    cv.save("scene_06.png")


def scene_07():
    cv = Canvas()
    gy = 1660
    E.bedroom_wall(cv, seed=27)
    checklist(cv, 430, 720, 990, 1290, checks=1)
    outs, head, r = character(cv, 230, gy, h=720, face=1, arms=((-30, -45), (75, 95)),
                              brows="neutral", mouth="smile", look=(1, -1))
    hx, hy = outs[0]
    tx, ty = 498, 796
    a = math.atan2(ty - hy, tx - hx)
    L = min(170, math.hypot(tx - hx, ty - hy) - 10)
    tip = (hx + L * math.cos(a), hy + L * math.sin(a))
    cv.oline([(hx - 20 * math.cos(a), hy - 20 * math.sin(a)), tip], w=22, c=GREEN, ow=3)
    E.hourglass(cv, 880, 1400, 1640)
    cv.save("scene_07.png")


def scene_08():
    cv = Canvas()
    gy = 1680
    E.wood_room(cv, floor_y=1160, seed=28)
    cv.glow(760, 900, 330, (255, 196, 120), 110)
    gray_cloud(cv, 900, 330, 170, 90, seed=9, color=(110, 114, 124))
    for k in range(3):
        cv.line([(780 - k * 40, 430 + k * 30), (730 - k * 40, 470 + k * 30)], w=4, c=(255, 255, 255, 90))
    h = 680
    seat = gy - 0.194 * h
    E.stool(cv, 300, seat, gy)
    E.desk(cv, 470, 1010, 1440, gy)
    E.open_book(cv, 650, 1405, w=200)
    E.kitchen_timer(cv, 900, 1350)
    E.desk_lamp(cv, 990, 1406)
    character(cv, 300, gy, h=h, face=1, sit=True, arms=((30, -12), (20, -5)),
              brows="neutral", mouth="smile", look=(1, 1))
    cv.save("scene_08.png")


def scene_09():
    cv = Canvas()
    gy = 1660
    E.wood_room(cv, floor_y=1200, seed=29)
    E.bookshelf(cv, 560, 300, 1010, 900, rows=3, seed=4)
    drawer_desk(cv, 380, 1020, 1300, gy, open_px=110)
    phone(cv, 700, 1415, ang=82, w=60, h=110, glow=False)
    E.open_book(cv, 600, 1268, w=170)
    cv.oline([(820, 1258), (930, 1240)], w=8, c=(240, 190, 60), ow=2)
    character(cv, 220, gy, h=720, face=1, arms=((40, 10), (60, 20)),
              brows="raised", mouth="smile", look=(1, 1))
    cv.save("scene_09.png")


def scene_10():
    cv = Canvas()
    gy = 1680
    E.plain_room(cv, 1150, (220, 196, 160), (196, 168, 130), (176, 144, 112), (110, 86, 66))
    cv.vgrad((560, 220, 980, 820), (150, 205, 240), (230, 240, 240))
    cv.rect(560, 220, 980, 820, w=14, out=(240, 236, 226))
    cv.line([(770, 220), (770, 820)], w=10, c=(240, 236, 226))
    cv.glow(800, 380, 200, (255, 230, 150), 140)
    cv.poly([(560, 820), (980, 820), (1080, 1450), (420, 1450)], fill=(255, 250, 225, 40), out=None)
    E.wall_clock(cv, 280, 380, r=70, pendulum=False)
    h = 680
    seat = gy - 0.194 * h
    E.stool(cv, 300, seat, gy)
    E.desk(cv, 470, 1010, 1440, gy, color=(150, 110, 80))
    for i in range(6):
        cv.rot_rect(860 + (i % 2) * 8, 1395 - i * 14, 190, 120, -3 + i, fill=PAPER, lw=3)
    cv.check(860, 1310, 110, w=16)
    cv.rot_rect(650, 1420, 200, 18, -2, fill=PAPER, lw=3)
    outs, head, r = character(cv, 300, gy, h=h, face=1, sit=True, arms=((30, -12), (20, 0)),
                              brows="raised", mouth="grin", look=(1, 1))
    hx, hy = outs[1]
    cv.oline([(hx - 6, hy + 4), (hx + 40, hy - 44)], w=6, c=(240, 190, 60), ow=2)
    for s in range(3):
        cv.line([(hx + 70 + s * 22, hy - 10 - s * 6), (hx + 88 + s * 22, hy - 30 - s * 6)], w=3.5, c=(90, 70, 60))
    cv.save("scene_10.png", vig=0.45)


def scene_11():
    cv = Canvas()
    gy = 1640
    E.wood_room(cv, floor_y=1220, seed=31)
    door_light(cv, 300, 520, 780, 1500)
    E.hanging_plants(cv, (880, 950, 1020), 600)
    outs, head, r = character(cv, 540, gy, h=780, face=0, arms=((-25, -75), (125, 80)),
                              brows="raised", mouth="grin")
    hx, hy = outs[0]
    for i in range(3):
        cv.arc(hx, hy, 46 + i * 20, 200, 270, w=4, c=(255, 240, 200))
    cv.save("scene_11.png")


ALL = [scene_00, scene_01, scene_02, scene_03, scene_04, scene_05, scene_06,
       scene_07, scene_08, scene_09, scene_10, scene_11]

if __name__ == "__main__":
    if len(sys.argv) > 1:
        for name in sys.argv[1:]:
            ALL[int(name)]()
    else:
        for fn in ALL:
            fn()
    print("done")
