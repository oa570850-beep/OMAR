"""مشاهد ريلز «سرقة الموناليزا» (عمودي): الخطّاف s00 والمشاهد ١–١٠."""
from lib import *  # noqa

PERUGIA = dict(glasses=False, scarf=False, mustache=True, coat=(240, 240, 236))
GUARD = dict(glasses=False, scarf=False, coat=(60, 60, 70))
MUSEUM = dict(wall0=(150, 60, 60), wall1=(200, 110, 100), floor0=(170, 140, 100), floor1=(110, 86, 60))


def museum(cv, seed=1, night=False):
    if night:
        room(cv, floor_y=FLOOR, seed=seed, wall0=(50, 30, 40), wall1=(80, 50, 60), floor0=(70, 56, 50), floor1=(36, 28, 26))
    else:
        room(cv, floor_y=FLOOR, seed=seed, **MUSEUM)


def s00():  # الخطّاف: الجدار الفارغ
    cv = Canvas()
    museum(cv, 11, night=True)
    spotlight(cv, 540, FLOOR, top=0, w=420)
    empty_wall(cv, 540, 760, 340, 480)
    question(cv, 540, 760, 260, c=GOLD)
    painting(cv, 160, 700, 160, 220, lisa=False)
    painting(cv, 920, 700, 160, 220, lisa=False)
    cv.save("scene_00.png", vig=0.6)


def s01():  # يختبئ في خزانة ليلًا
    cv = Canvas()
    museum(cv, 1, night=True)
    cv.rect(260, 560, 820, FLOOR, fill=(110, 80, 60), w=6)
    cv.rect(300, 600, 780, FLOOR - 20, fill=(20, 16, 20), w=4)
    character(cv, 540, FLOOR + 40, h=780, face=0, arms=((40, 70), (-40, -70)), mouth="flat", brows="worried", look=(0.6, 0), **PERUGIA)
    cv.poly([(780, 600), (1000, 640), (1000, FLOOR + 30), (780, FLOOR - 20)], fill=(130, 96, 70), w=6)
    cv.save("scene_01.png", vig=0.6)


def s02():  # بيروجيا العامل
    cv = Canvas()
    museum(cv, 2)
    painting(cv, 820, 700, 220, 300)
    character(cv, 420, 1780, h=1000, face=0, arms=((100, 95), (80, 85)), mouth="smile", **PERUGIA)
    cv.save("scene_02.png")


def s03():  # ينزع اللوحة
    cv = Canvas()
    museum(cv, 3)
    empty_wall(cv, 300, 640, 220, 300)
    character(cv, 400, 1800, h=1000, face=1, arms=((-30, -10), (-50, -20)), mouth="o", brows="raised", **PERUGIA)
    painting(cv, 720, 1080, 220, 300)
    cv.save("scene_03.png")


def s04():  # يخرج من الباب
    cv = Canvas()
    day_sky(cv, ground=FLOOR, sun=(900, 260))
    bank(cv, 120, 960, 420, FLOOR + 40, label="LOUVRE")
    cv.rect(420, 1000, 660, FLOOR, fill=(60, 40, 30), w=6)
    character(cv, 540, 1840, h=900, face=1, arms=((10, 30), (110, 85)), legs=((60, 100), (100, 80)), mouth="smile", **PERUGIA)
    cv.rect(560, 1300, 640, 1420, fill=(200, 180, 140), w=4)
    motion_lines(cv, 300, 1400, n=3, dx=-40)
    cv.save("scene_04.png")


def s05():  # الحارس يتثاءب
    cv = Canvas()
    museum(cv, 5)
    empty_wall(cv, 540, 640, 280, 380)
    o, head, r = character(cv, 540, 1800, h=1000, face=0, arms=((100, 95), (-150, -170)), mouth="o", **GUARD)
    cap(cv, head, r, face=0, color=(40, 40, 50))
    zzz(cv, 820, 1000, s=1.2, c=(255, 255, 255))
    cv.save("scene_05.png")


def s06():  # الصحف
    cv = Canvas()
    dark_bg(cv, (60, 50, 40), (30, 24, 20))
    for k, (x0, y0, a) in enumerate(((80, 360, -8), (480, 420, 6), (140, 980, 4), (520, 1080, -5))):
        newspaper(cv, x0, y0, x0 + 480, y0 + 560, ang=a, seed=k)
    cv.circle(560, 1000, 150, fill=(200, 230, 255, 60), w=14)
    cv.line([(670, 1110), (840, 1300)], w=30, c=WOOD_D)
    cv.save("scene_06.png", vig=0.55)


def s07():  # طابور للجدار الفارغ
    cv = Canvas()
    museum(cv, 7)
    empty_wall(cv, 300, 620, 220, 300)
    for k in range(7):
        x = 260 + k * 125
        mini_person(cv, x, 1560 + k * 40, s=3.4, color=[(90, 120, 170), (160, 90, 90), (90, 150, 110), (150, 120, 80)][k % 4])
    cv.save("scene_07.png")


def s08():  # صندوق تحت السرير والقبض عليه
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=8, wall0=(90, 90, 110), wall1=(140, 140, 160))
    bed(cv, 60, 620, 1240, 1600, blanket=(150, 70, 70))
    cv.rect(160, 1480, 520, 1600, fill=WOOD, w=5)
    painting(cv, 340, 1540, 120, 80, lisa=True)
    character(cv, 560, 1800, h=860, face=0, arms=((100, 95), (80, 85)), mouth="o", brows="worried", **PERUGIA)
    police(cv, 900, 1800, h=880, face=-1, arms=((-20, 20), (100, 85)))
    text(cv, 540, 460, "١٩١٣", 110, color=(255, 255, 255), stroke=6)
    cv.save("scene_08.png")


def s09():  # أشهر لوحة في العالم
    cv = Canvas()
    museum(cv, 9)
    cv.glow(540, 640, 500, (255, 240, 200), 160)
    painting(cv, 540, 640, 280, 380)
    for k in range(9):
        x = 100 + k * 110
        mini_person(cv, x, 1700 - (k % 2) * 60, s=2.6, color=[(90, 120, 170), (160, 90, 90), (90, 150, 110)][k % 3])
    for x, y in ((180, 1100), (880, 1080), (520, 1180)):
        cv.glow(x, y, 80, (255, 255, 255), 220)
    cv.save("scene_09.png")


def s10():  # تابعني
    cv = Canvas()
    follow_end(cv, seed=10)
    cv.save("scene_10.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10]
