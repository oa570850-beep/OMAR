"""مشاهد ريلز «فرانك الطيّار المزيّف» (عمودي، بلا مقدمة): المشاهد ١–١٠.
رقم الشخصية في dialogue.json هو ترتيب رسمها في المشهد (يتحرّك فمها حين تتكلّم)."""
from lib import *  # noqa

FRANK = dict(glasses=False, scarf=False, coat=(170, 60, 60))
PILOT = dict(glasses=False, scarf=False, coat=(30, 40, 70))
CLERK = dict(glasses=True, scarf=False, mustache=True, coat=(90, 110, 90))
CARL = dict(glasses=False, scarf=False, coat=(70, 72, 80))
NAVY = (30, 40, 70)


def pilot_cap(cv, head, r):
    hx, hy = head
    cv.rrect(hx - r * 1.05, hy - r * 1.35, hx + r * 1.05, hy - r * 0.6, r * 0.3, fill=NAVY, w=5)
    cv.rect(hx - r * 1.05, hy - r * 0.8, hx + r * 1.05, hy - r * 0.62, fill=GOLD, w=3)
    cv.rect(hx - r * 1.25, hy - r * 0.66, hx + r * 1.25, hy - r * 0.5, fill=(20, 20, 26), w=4)
    cv.circle(hx, hy - r * 1.0, r * 0.16, fill=GOLD, w=3)


def frank(cv, x, gy, h=820, face=0, pilot=False, **kw):
    o, head, r = character(cv, x, gy, h=h, face=face, **dict(PILOT if pilot else FRANK, **kw))
    if pilot:
        pilot_cap(cv, head, r)
    return o, head, r


def captain(cv, x, gy, h=860, face=0, **kw):
    o, head, r = character(cv, x, gy, h=h, face=face, mustache=True, **dict(PILOT, **kw))
    pilot_cap(cv, head, r)
    return o, head, r


def carl(cv, x, gy, h=860, face=0, **kw):
    o, head, r = character(cv, x, gy, h=h, face=face, **dict(CARL, **kw))
    hx, hy = head
    cv.rrect(hx - r * 1.3, hy - r * 0.85, hx + r * 1.3, hy - r * 0.65, 10, fill=(40, 40, 46), w=5)
    cv.rrect(hx - r * 0.8, hy - r * 1.5, hx + r * 0.8, hy - r * 0.75, 18, fill=(40, 40, 46), w=5)
    return o, head, r


def plane(cv, x, y, s=1.0, face=1):
    f = face
    cv.rrect(x - 260 * s, y - 40 * s, x + 260 * s, y + 40 * s, 40 * s, fill=(240, 242, 246), w=6 * s)
    cv.poly([(x - 220 * s * f, y - 30 * s), (x - 280 * s * f, y - 140 * s), (x - 200 * s * f, y - 140 * s), (x - 140 * s * f, y - 30 * s)], fill=(200, 60, 60), w=5 * s)
    cv.poly([(x - 40 * s * f, y + 10 * s), (x - 140 * s * f, y + 120 * s), (x - 60 * s * f, y + 120 * s), (x + 60 * s * f, y + 10 * s)], fill=(210, 214, 222), w=5 * s)
    for k in range(6):
        cv.circle(x - 120 * s * f + k * 50 * s * f, y - 8 * s, 11 * s, fill=(90, 140, 200), w=3 * s)
    cv.circle(x + 220 * s * f, y - 10 * s, 18 * s, fill=(90, 140, 200), w=3 * s)


def counter(cv, x0, x1, top, color=(150, 110, 76)):
    cv.rect(x0, top, x1, FLOOR + 40, fill=color, w=6)
    cv.rect(x0 - 20, top - 30, x1 + 20, top, fill=(180, 140, 100), w=6)


def phone(cv, head, r, face=1):
    hx, hy = head
    cv.rot_rect(hx + face * r * 1.05, hy + r * 0.1, r * 0.35, r * 1.3, 0, (30, 30, 34), OUT, 4)


def cheque(cv, x, y, s=1.0):
    cv.rect(x - 110 * s, y - 50 * s, x + 110 * s, y + 50 * s, fill=(220, 240, 220), w=4 * s)
    cv.line([(x - 80 * s, y + 20 * s), (x + 80 * s, y + 20 * s)], w=3 * s, c=(90, 120, 90))
    text(cv, x + 60 * s, y - 15 * s, "$", 50 * s, color=(60, 110, 60))


def s01():  # فرانك وفكرته المجنونة
    cv = Canvas()
    day_sky(cv, ground=FLOOR, sun=(880, 260))
    plane(cv, 560, 520, s=1.1)
    o, head, r = frank(cv, 540, 1800, h=900, face=0, arms=((-150, -170), (80, 85)), mouth="grin", brows="raised")
    cv.save("scene_01.png")


def s02():  # محل الأزياء: زيّ طيّار جديد
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=2, wall0=(170, 150, 130), wall1=(220, 200, 180))
    for k in range(3):
        x = 640 + k * 150
        cv.rrect(x - 60, 420, x + 60, 760, 20, fill=NAVY, w=5)
        cv.rect(x - 60, 700, x + 60, 720, fill=GOLD, out=None)
    frank(cv, 280, 1800, h=860, face=1, arms=((10, 20), (100, 85)), mouth="smile")
    character(cv, 800, 1800, h=840, face=-1, arms=((150, 160), (80, 85)), mouth="smile", **CLERK)
    counter(cv, 600, 1060, 1300)
    cv.save("scene_02.png")


def s03():  # في المطار مع طيّار حقيقي
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=3, wall0=(180, 190, 200), wall1=(220, 228, 236))
    cv.rect(60, 300, 1020, 900, fill=(140, 190, 230), w=8)
    plane(cv, 540, 700, s=1.0)
    frank(cv, 300, 1800, h=860, face=1, pilot=True, mouth="grin")
    captain(cv, 780, 1800, h=880, face=-1, arms=((150, 160), (80, 85)), mouth="smile")
    cv.save("scene_03.png")


def s04():  # رحلات مجانية بين المدن
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (120, 180, 230), (230, 240, 250))
    for x, y in ((200, 1500), (850, 1250), (300, 900), (800, 520)):
        cv.circle(x, y, 28, fill=RED, w=5)
    pts = [(200, 1500), (850, 1250), (300, 900), (800, 520)]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        for k in range(1, 10):
            cv.circle(a + (c - a) * k / 10, b + (d - b) * k / 10, 7, fill=(255, 255, 255), out=None)
    plane(cv, 640, 340, s=0.7)
    cv.save("scene_04.png")


def s05():  # في البنك: الشيك
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=5, wall0=(150, 160, 150), wall1=(200, 210, 200))
    text(cv, 540, 300, "BANK", 90)
    frank(cv, 280, 1800, h=860, face=1, pilot=True, arms=((-10, 0), (100, 85)), mouth="smile")
    cheque(cv, 520, 1180, s=1.0)
    character(cv, 820, 1800, h=840, face=-1, arms=((150, 160), (80, 85)), mouth="smile", **CLERK)
    counter(cv, 640, 1060, 1320)
    cv.save("scene_05.png")


def s06():  # المحقق كارل ولوحة المطلوبين
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=6, wall0=(80, 84, 96), wall1=(120, 124, 136))
    cv.rect(120, 320, 960, 960, fill=(190, 160, 120), w=6)
    for k, nm in enumerate(range(6)):
        x, y = 260 + (k % 3) * 280, 480 + (k // 3) * 300
        cv.rect(x - 90, y - 110, x + 90, y + 110, fill=(250, 248, 240), w=4)
        cv.circle(x, y - 20, 50, fill=(200, 200, 206), w=4)
        question(cv, x, y - 20, 70, c=(60, 60, 70))
    carl(cv, 540, 1800, h=860, face=0, arms=((-150, -170), (80, 85)), mouth="flat", brows="worried")
    cv.save("scene_06.png")


def s07():  # المكالمة: فرانك في الأعلى وكارل في الأسفل
    cv = Canvas()
    cv.vgrad((0, 0, W, 960), (200, 120, 90), (240, 180, 130))
    cv.vgrad((0, 960, W, H), (60, 70, 100), (30, 34, 50))
    cv.rect(0, 950, W, 970, fill=(255, 255, 255), out=None)
    o, head, r = frank(cv, 400, 945, h=560, face=1, pilot=True, arms=((-120, -150), (100, 85)), mouth="grin")
    phone(cv, head, r, face=1)
    o, head, r = carl(cv, 680, 1880, h=700, face=-1, arms=((-60, -150), (100, 85)), mouth="flat", brows="worried")
    phone(cv, head, r, face=-1)
    cv.save("scene_07.png")


def s08():  # انتهت اللعبة
    cv = Canvas()
    day_sky(cv, ground=FLOOR, sun=None)
    for k in range(4):
        x = 60 + k * 280
        cv.rect(x, 500, x + 240, FLOOR, fill=(220, 200, 170), w=5)
        cv.rect(x + 60, 600, x + 180, 760, fill=(120, 160, 200), w=4)
    frank(cv, 330, 1800, h=840, face=1, pilot=True, arms=((100, 95), (80, 85)), mouth="smile", brows="worried")
    carl(cv, 760, 1800, h=880, face=-1, arms=((170, 180), (100, 85)), mouth="smile")
    cv.save("scene_08.png")


def s09():  # من محتال إلى خبير، وتعليقات
    cv = Canvas()
    dark_bg(cv, (40, 50, 70), (14, 16, 26))
    spotlight(cv, 540, 1250, top=0, w=420)
    character(cv, 540, 1250, h=720, face=0, arms=((100, 95), (80, 85)), mouth="smile", glasses=False, scarf=False, coat=(50, 54, 70))
    question(cv, 830, 360, 200, c=GOLD)
    for x, y, f in ((230, 1400, (250, 248, 240)), (820, 1520, (220, 240, 255)), (380, 1700, (250, 240, 220))):
        comment_bubble(cv, x, y, w=320, h=120, fill=f)
        for k in range(3):
            cv.circle(x - 60 + k * 60, y, 14, fill=(120, 120, 130), out=None)
    cv.save("scene_09.png", vig=0.5)


def s10():  # تابعونا في الختام
    cv = Canvas()
    follow_end(cv, seed=14)
    cv.save("scene_10.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10]
