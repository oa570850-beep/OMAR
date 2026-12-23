"""مشاهد ريلز «طائرة كولديتز الشراعية» (عمودي، بلا مقدمة): المشاهد ١–١٠.
رقم الشخصية في dialogue.json هو ترتيب رسمها في المشهد (يتحرّك فمها حين تتكلّم)."""
from lib import *  # noqa

BILL = dict(glasses=False, scarf=False, coat=(150, 140, 100))
JACK = dict(glasses=False, scarf=False, mustache=True, coat=(130, 120, 86))
LOOK = dict(glasses=True, scarf=False, coat=(120, 110, 80))
GUARD = dict(glasses=False, scarf=False, mustache=True, coat=(100, 110, 100))
WOOD = (150, 110, 70)


def attic(cv, seed=1, dark=False):
    c0, c1 = ((60, 46, 36), (100, 76, 56)) if dark else ((110, 84, 60), (160, 124, 90))
    cv.vgrad((0, 0, W, H), c0, c1)
    for x in range(-200, W + 200, 260):
        cv.line([(540, 120), (x, FLOOR - 400)], w=18, c=(80, 58, 40))
    cv.line([(0, 700), (W, 700)], w=22, c=(80, 58, 40))
    cv.rect(0, FLOOR, W, H, fill=(120, 90, 64), out=None)
    for k in range(8):
        cv.line([(0, FLOOR + k * 40), (W, FLOOR + k * 40)], w=3, c=(90, 66, 46))


def castle(cv, cx, top, w=900, night=False):
    cv.rect(cx - w / 2, top + 200, cx + w / 2, FLOOR, fill=(200, 190, 170), w=6)
    for k in range(5):
        x = cx - w / 2 + 60 + k * (w - 120) / 4
        cv.rect(x - 40, top + 300, x + 40, top + 420, fill=(255, 230, 150) if night and k % 2 else (60, 64, 76), w=4)
    cv.poly([(cx - w / 2 - 30, top + 200), (cx - w / 4, top), (cx, top + 200)], fill=(120, 70, 60), w=6)
    cv.poly([(cx, top + 200), (cx + w / 4, top + 40), (cx + w / 2 + 30, top + 200)], fill=(120, 70, 60), w=6)
    cv.rect(cx + w / 2 - 140, top - 160, cx + w / 2 - 40, top + 200, fill=(210, 200, 180), w=5)
    cv.poly([(cx + w / 2 - 160, top - 160), (cx + w / 2 - 90, top - 300), (cx + w / 2 - 20, top - 160)], fill=(120, 70, 60), w=5)


def glider(cv, x, y, s=1.0, ang=0):
    """طائرة شراعية من الجانب: جسم وقمرة وذيل وجناح طويل."""
    cv.poly([(x - 470 * s, y - 14 * s), (x + 470 * s, y - 30 * s), (x + 470 * s, y - 10 * s), (x - 470 * s, y + 8 * s)], fill=(225, 214, 180), w=5)
    cv.ell(x, y + 10 * s, 260 * s, 60 * s, fill=(210, 196, 160), w=5)
    cv.poly([(x + 200 * s, y), (x + 330 * s, y + 20 * s), (x + 330 * s, y + 40 * s), (x + 180 * s, y + 50 * s)], fill=(210, 196, 160), w=5)
    cv.poly([(x + 290 * s, y + 20 * s), (x + 360 * s, y - 110 * s), (x + 380 * s, y - 110 * s), (x + 340 * s, y + 30 * s)], fill=(190, 60, 60), w=5)
    cv.ell(x - 150 * s, y - 20 * s, 70 * s, 36 * s, fill=(150, 200, 230), w=4)
    for k in range(-4, 5):
        if k:
            cv.line([(x + k * 100 * s, y - 20 * s - k * 2 * s), (x + k * 100 * s, y - 2 * s - k * 2 * s)], w=3, c=(160, 150, 120))


def bathtub(cv, x, y, s=1.0):
    cv.rrect(x - 160 * s, y - 70 * s, x + 160 * s, y + 70 * s, 50 * s, fill=(240, 240, 244), w=6 * s)
    cv.rect(x - 140 * s, y - 60 * s, x + 140 * s, y - 20 * s, fill=(150, 150, 156), out=None)


def s01():  # ساحة القلعة: الحل في السماء
    cv = Canvas()
    day_sky(cv, ground=FLOOR, sun=(860, 240))
    castle(cv, 540, 480, w=1000)
    character(cv, 300, 1820, h=860, face=1, arms=((-150, -170), (100, 85)), mouth="grin", brows="raised", **BILL)
    character(cv, 780, 1820, h=860, face=-1, mouth="o", brows="raised", **JACK)
    cv.save("scene_01.png")


def s02():  # في العلّية
    cv = Canvas()
    attic(cv, 2)
    character(cv, 300, 1820, h=860, face=1, arms=((-150, -170), (100, 85)), mouth="grin", **JACK)
    character(cv, 780, 1820, h=860, face=-1, arms=((-150, -120), (-30, -60)), mouth="o", brows="raised", **BILL)
    cv.save("scene_02.png", vig=0.55)


def s03():  # المواد: ألواح الأسرّة وأكياس النوم
    cv = Canvas()
    attic(cv, 3)
    cv.rect(560, 760, 1080, FLOOR, fill=(130, 100, 70), w=6)
    for k in range(6):
        cv.line([(560, 800 + k * 120), (1080, 800 + k * 120)], w=4, c=(100, 76, 54))
    table(cv, 140, 940, 1460, 1820)
    for k in range(4):
        cv.rect(200 + k * 60, 1360, 230 + k * 60, 1460, fill=WOOD, w=3)
    cv.rrect(560, 1370, 860, 1450, 30, fill=(90, 110, 140), w=4)
    character(cv, 300, 1820, h=820, face=1, arms=((-40, -60), (100, 85)), mouth="smile", **BILL)
    character(cv, 860, 1820, h=820, face=-1, arms=((150, 160), (80, 85)), mouth="smile", **JACK)
    cv.save("scene_03.png", vig=0.55)


def s04():  # المراقب عند الفتحة: الحارس يصعد
    cv = Canvas()
    attic(cv, 4, dark=True)
    cv.rect(560, 1300, 960, 1500, fill=(30, 24, 20), w=6)
    cv.glow(760, 1400, 160, (255, 230, 150), 140)
    character(cv, 760, 1820, h=620, face=0, arms=((-150, -150), (-30, -30)), mouth="o", brows="raised", **LOOK)
    character(cv, 260, 1820, h=860, face=1, arms=((-150, -170), (100, 85)), mouth="o", brows="worried", sweat=True, **BILL)
    cv.save("scene_04.png", vig=0.6)


def s05():  # الحارس على الدرج متحيّر
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=5, wall0=(90, 90, 96), wall1=(130, 130, 136))
    stairs_down(cv, 600, 700, n=6, dx=80, dy=150, c0=(110, 100, 90))
    o, head, r = character(cv, 400, 1820, h=860, face=1, arms=((-20, -40), (100, 85)), mouth="flat", brows="raised", **GUARD)
    hx, hy = head
    cv.rrect(hx - r * 1.05, hy - r * 1.3, hx + r * 1.05, hy - r * 0.6, r * 0.3, fill=(90, 100, 90), w=5)
    cv.rect(hx - r * 1.2, hy - r * 0.7, hx + r * 1.2, hy - r * 0.52, fill=(40, 44, 40), w=4)
    cv.poly([(620, 1200), (1080, 900), (1080, 1300)], fill=(255, 240, 170, 80), out=None)
    question(cv, 820, 600, 180, c=GOLD)
    cv.save("scene_05.png", vig=0.55)


def s06():  # خطّة الإقلاع على الورق
    cv = Canvas()
    attic(cv, 6)
    cv.rect(140, 300, 940, 1000, fill=(230, 236, 250), w=6)
    cv.poly([(220, 900), (480, 600), (740, 900)], w=5, out=(60, 90, 160))
    cv.line([(480, 600), (880, 560)], w=5, c=(60, 90, 160))
    glider(cv, 760, 500, s=0.25)
    bathtub(cv, 320, 820, s=0.4)
    cv.arrow(320, 860, 320, 960, c=RED, w=8, head=24)
    character(cv, 280, 1820, h=820, face=1, arms=((-40, -60), (100, 85)), mouth="grin", **JACK)
    character(cv, 800, 1820, h=820, face=-1, arms=((150, 160), (80, 85)), mouth="smile", **BILL)
    cv.save("scene_06.png", vig=0.55)


def s07():  # الطائرة اكتملت
    cv = Canvas()
    attic(cv, 7)
    glider(cv, 540, 900, s=1.0)
    character(cv, 260, 1820, h=780, face=1, arms=((-150, -120), (-30, -60)), mouth="grin", brows="raised", **BILL)
    character(cv, 820, 1820, h=780, face=-1, arms=((-150, -120), (-30, -60)), mouth="grin", **JACK)
    cv.save("scene_07.png", vig=0.5)


def s08():  # نهاية الحرب: الجنود عند البوابة
    cv = Canvas()
    day_sky(cv, ground=FLOOR, sun=(860, 240))
    castle(cv, 540, 460, w=1000)
    cv.rrect(420, 1100, 660, FLOOR, 100, fill=(60, 50, 40), w=6)
    for k in range(4):
        mini_person(cv, 450 + k * 50, FLOOR - 10, s=0.7, color=(90, 100, 70))
    character(cv, 200, 1820, h=820, face=1, arms=((-150, -120), (-30, -60)), mouth="grin", brows="raised", **LOOK)
    character(cv, 860, 1820, h=840, face=-1, arms=((-150, -170), (80, 85)), mouth="grin", **BILL)
    cv.save("scene_08.png")


def s09():  # الطائرة تطير فوق القلعة، وسؤال وتعليقات
    cv = Canvas()
    day_sky(cv, ground=1100, sun=(880, 220))
    castle(cv, 540, 700, w=800)
    cv.rect(0, 1100, W, H, fill=(110, 140, 90), out=None)
    glider(cv, 540, 420, s=0.7, ang=-6)
    question(cv, 880, 640, 160, c=GOLD)
    for x, y, f in ((230, 1400, (250, 248, 240)), (820, 1520, (220, 240, 255)), (380, 1700, (250, 240, 220))):
        comment_bubble(cv, x, y, w=320, h=120, fill=f)
        for k in range(3):
            cv.circle(x - 60 + k * 60, y, 14, fill=(120, 120, 130), out=None)
    cv.save("scene_09.png", vig=0.5)


def s10():  # تابعونا في الختام
    cv = Canvas()
    follow_end(cv, seed=20)
    cv.save("scene_10.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10]
