"""مشاهد ريلز «هروب التركيز» (عمودي): الخطّاف s00 والمشاهد ١–١٠."""
from lib import *  # noqa


def study_room(cv, seed=1):
    room(cv, floor_y=FLOOR, seed=seed, wall0=(80, 100, 120), wall1=(140, 160, 180))


def open_book(cv, x, y, s=1.0):
    for sx in (-1, 1):
        cv.poly([(x, y), (x + sx * 200 * s, y - 30 * s), (x + sx * 200 * s, y + 110 * s), (x, y + 130 * s)], fill=(250, 248, 240), w=5)
        for k in range(4):
            yy = y + (10 + k * 26) * s
            cv.line([(x + sx * 30 * s, yy), (x + sx * 170 * s, yy - 20 * s)], w=3, c=(150, 150, 160))


def badge(cv, x, y, n, r=34):
    cv.circle(x, y, r, fill=(230, 50, 60), w=4)
    text(cv, x, y + 2, n, r * 1.1, color=(255, 255, 255))


def buzz(cv, x, y, s=1.0):
    for sx in (-1, 1):
        for k in (1, 2):
            cv.arc(x, y, (70 + k * 40) * s, 90 - 30 if sx > 0 else 210 - 60, 90 + 30 if sx > 0 else 210 + 60, w=6, c=(255, 230, 120))


def s00():  # الخطّاف: الأفكار تطير من رأسه
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (40, 60, 90), (12, 20, 34))
    o, head, r = character(cv, 540, 2500, h=1900, face=0, arms=((100, 95), (80, 85)), brows="worried", mouth="wavy", look=(0.5, -0.3), **SAMI)
    phone(cv, 180, 460, ang=-15, w=120, h=210)
    badge(cv, 240, 360, "٣")
    bell(cv, 880, 420, s=1.2)
    mug(cv, 860, 860, s=1.1)
    question(cv, 170, 900, 170)
    for (x, y) in ((260, 600), (800, 600), (300, 1000), (790, 1020)):
        cv.arrow(540 + (x - 540) * 0.3, 1000 + (y - 1000) * 0.2, x, y, c=(255, 255, 255, 160), w=6, head=20)
    cv.rect(0, 1600, W, H, fill=WOOD, w=6)
    open_book(cv, 540, 1680, s=1.6)
    cv.save("scene_00.png", vig=0.5)


def s01():  # على المكتب والهاتف يهتز
    cv = Canvas()
    study_room(cv, 1)
    desk(cv, 420, 1060, 1300, 1760)
    stool(cv, 250, 1720 - 0.194 * 900, 1720)
    o, head, r = character(cv, 250, 1720, h=900, face=1, sit=True, arms=((30, 50), (10, 40)), mouth="flat", brows="worried", **SAMI)
    open_book(cv, 610, 1200, s=0.6)
    phone(cv, 830, 1240, ang=0, w=80, h=140)
    buzz(cv, 830, 1240, s=0.8)
    badge(cv, 870, 1160, "٥", r=28)
    cv.save("scene_01.png")


def s02():  # هاتف كبير بالإشعارات
    cv = Canvas()
    dark_bg(cv, (40, 30, 60), (20, 16, 30))
    box = phone_v(cv, 540, 1000, w=520, h=940)
    x0, y0, x1, y1 = box
    for k in range(4):
        y = y0 + 80 + k * 170
        cv.rrect(x0 + 30, y, x1 - 30, y + 130, 24, fill=(240, 240, 246), w=4)
        cv.circle(x0 + 100, y + 65, 38, fill=[(230, 80, 90), (80, 150, 230), (250, 190, 60), (110, 200, 120)][k], out=None)
        cv.rect(x0 + 160, y + 40, x1 - 80, y + 56, fill=(180, 180, 190), out=None)
        cv.rect(x0 + 160, y + 76, x1 - 160, y + 90, fill=(200, 200, 210), out=None)
    bell(cv, 540, 360, s=1.6)
    badge(cv, 640, 300, "٩", r=44)
    cv.save("scene_02.png", vig=0.55)


def s03():  # ٢٣ دقيقة
    cv = Canvas()
    dark_bg(cv, (24, 50, 60), (20, 30, 40))
    stopwatch(cv, 540, 900, r=330, sweep=138)
    text(cv, 540, 1400, "٢٣ دقيقة", 120, color=(255, 255, 255))
    text(cv, 540, 1560, "Gloria Mark", 56, color=(200, 220, 230))
    cv.save("scene_03.png", vig=0.5)


def s04():  # دماغ وتروس متشابكة
    cv = Canvas()
    dark_bg(cv, (50, 30, 40), (24, 16, 24))
    brain(cv, 540, 900, s=1.3)
    for k, (x, y, rr) in enumerate(((200, 500, 110), (880, 540, 90), (180, 1320, 90), (900, 1300, 120), (540, 1520, 80))):
        gear(cv, x, y, rr, color=(200, 170, 90), ang=k * 12)
        cv.line([(x, y), (540, 900)], w=4, c=(255, 255, 255, 60))
    for dx in (-200, 230):
        cv.poly([(540 + dx, 640), (520 + dx, 700), (560 + dx, 700)], fill=(140, 200, 255), w=3)
    cv.save("scene_04.png", vig=0.55)


def s05():  # الهاتف في غرفة أخرى
    cv = Canvas()
    study_room(cv, 5)
    tip_badge(cv, 540, 420, "١")
    cv.rect(780, 640, 1080, FLOOR, fill=(60, 60, 80), w=6)
    cv.poly([(780, 640), (700, 690), (700, FLOOR - 20), (780, FLOOR)], fill=WOOD, w=5)
    cv.rect(840, 1100, 1060, 1130, fill=WOOD, w=4)
    phone(cv, 950, 1040, w=70, h=120, glow=True)
    desk(cv, 300, 680, 1300, 1760)
    stool(cv, 150, 1720 - 0.194 * 900, 1720)
    character(cv, 150, 1720, h=900, face=1, sit=True, arms=((30, 50), (10, 40)), mouth="smile", **SAMI)
    open_book(cv, 500, 1200, s=0.6)
    cv.save("scene_05.png")


def s06():  # ٢٥ ثم ٥
    cv = Canvas()
    study_room(cv, 6)
    tip_badge(cv, 540, 420, "٢")
    cv.circle(360, 1000, 230, fill=(250, 248, 240), w=6)
    pie(cv, 360, 1000, 210, 25 / 30, color=(230, 80, 80), rest=(250, 248, 240))
    text(cv, 360, 1300, "٢٥", 110)
    cv.arrow(610, 1000, 700, 1000, c=GOLD, w=14, head=40)
    cv.circle(850, 1000, 120, fill=(250, 248, 240), w=6)
    pie(cv, 850, 1000, 105, 5 / 30, color=(110, 200, 120), rest=(250, 248, 240))
    text(cv, 850, 1200, "٥", 90)
    cv.save("scene_06.png")


def s07():  # مهمة واحدة
    cv = Canvas()
    study_room(cv, 7)
    tip_badge(cv, 540, 420, "٣")
    cv.rrect(140, 620, 940, 1180, 24, fill=(40, 44, 56), w=6)
    cv.rrect(180, 660, 900, 1140, 14, fill=(250, 248, 240), w=4)
    cv.rect(180, 660, 900, 720, fill=(120, 160, 220), w=4)
    for k in range(5):
        cv.rect(230, 770 + k * 70, 850 - (k % 2) * 160, 790 + k * 70, fill=(180, 180, 190), out=None)
    cv.rect(500, 1180, 580, 1300, fill=(40, 44, 56), w=5)
    cv.rect(400, 1300, 680, 1330, fill=(40, 44, 56), w=5)
    cv.check(540, 1560, 200)
    cv.save("scene_07.png")


def s08():  # ورقة جانبية
    cv = Canvas()
    study_room(cv, 8)
    tip_badge(cv, 540, 420, "٤")
    desk(cv, 380, 1060, 1300, 1760)
    stool(cv, 220, 1720 - 0.194 * 900, 1720)
    character(cv, 220, 1720, h=900, face=1, sit=True, arms=((30, 50), (10, 40)), mouth="smile", **SAMI)
    open_book(cv, 580, 1200, s=0.55)
    notebook(cv, 900, 1230, w=200, h=120, ang=-6)
    pencil(cv, 860, 1250, 940, 1170)
    cv.save("scene_08.png")


def s09():  # التركيز عضلة
    cv = Canvas()
    dark_bg(cv, (30, 50, 40), (16, 26, 20))
    brain(cv, 540, 640, s=1.0)
    cv.rect(160, 360, 920, 390, fill=(160, 160, 170), w=5)
    for x in (160, 920):
        cv.rrect(x - 50, 290, x + 50, 460, 14, fill=(60, 60, 70), w=5)
    for sx in (-1, 1):
        cv.line([(540 + sx * 170, 620), (540 + sx * 300, 380)], w=14, c=OUT)
    for k, hgt in enumerate((140, 240, 360, 500)):
        x = 220 + k * 210
        cv.rect(x - 70, 1700 - hgt, x + 70, 1700, fill=(110, 200, 120), w=5)
    text(cv, 220, 1740 - 140 - 90, "١٠", 54, color=(255, 255, 255))
    text(cv, 850, 1740 - 500 - 90, "٢٥", 54, color=(255, 255, 255))
    cv.arrow(160, 1500, 900, 1080, c=GOLD, w=12, head=36)
    cv.save("scene_09.png", vig=0.5)


def s10():  # تابعني
    cv = Canvas()
    follow_end(cv, seed=10)
    cv.save("scene_10.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10]
