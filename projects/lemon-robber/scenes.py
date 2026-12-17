"""مشاهد ريلز «لصّ عصير الليمون» (عمودي): الخطّاف s00 والمشاهد ١–١٠."""
from lib import *  # noqa

WHEELER = dict(ROBBER, coat=(90, 80, 70), mustache=True)


def shiny(cv, head, r):
    hx, hy = head
    for dx, dy, rr in ((-0.5, -0.45, 0.16), (0.45, 0.35, 0.1), (-0.2, 0.5, 0.08)):
        cv.circle(hx + dx * r, hy + dy * r, rr * r, fill=(255, 250, 180, 170), out=None)


def street(cv, seed=1):
    day_sky(cv, ground=FLOOR, sun=(900, 260))


def s00():  # الخطّاف
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (60, 50, 30), (20, 16, 10))
    rays(cv, 540, 900, color=(255, 230, 120, 24), n=22)
    o, head, r = character(cv, 540, 2500, h=1900, face=0, arms=((100, 95), (80, 85)), brows="raised", mouth="grin", wink=True, **WHEELER)
    shiny(cv, head, r)
    cctv(cv, 170, 360, s=1.4, face=1)
    lemon(cv, 860, 1500, s=1.3)
    cv.save("scene_00.png", vig=0.5)


def s01():  # يدخل البنك نهارًا
    cv = Canvas()
    street(cv)
    bank(cv, 200, 880, 520, FLOOR + 40)
    character(cv, 820, 1840, h=900, face=-1, arms=((60, 90), (110, 85)), legs=((60, 100), (100, 80)), mouth="smile", **WHEELER)
    cv.save("scene_01.png")


def s02():  # بلا قناع يلوّح للكاميرا
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=2, wall0=(170, 160, 140), wall1=(220, 210, 190))
    cctv(cv, 160, 420, s=1.3, face=1)
    o, head, r = character(cv, 600, 1780, h=1000, face=0, arms=((-150, -110), (80, 85)), mouth="grin", **WHEELER)
    shiny(cv, head, r)
    money_bag(cv, 820, 1420, s=1.1)
    cv.save("scene_02.png")


def s03():  # نشرة الأخبار والشرطي
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=3, wall0=(50, 56, 80), wall1=(90, 96, 120))
    cv.rrect(140, 380, 940, 900, 24, fill=(30, 30, 36), w=8)
    cv.rect(180, 420, 900, 860, fill=(120, 170, 220), w=4)
    character(cv, 540, 1120, h=700, face=0, arms=((100, 95), (80, 85)), mouth="grin", **WHEELER)
    cv.rect(180, 780, 900, 860, fill=(200, 40, 50), out=None)
    text(cv, 540, 822, "NEWS", 54, color=(255, 255, 255))
    police(cv, 300, 1800, h=860, face=1, arms=((-20, 20), (100, 85)))
    character(cv, 760, 1800, h=860, face=0, arms=((100, 95), (80, 85)), mouth="o", brows="worried", **WHEELER)
    cv.save("scene_03.png")


def s04():  # لكني دهنت العصير
    cv = Canvas()
    dark_bg(cv, (40, 40, 56), (20, 20, 28))
    cv.rrect(560, 420, 1020, 780, 20, fill=(30, 30, 36), w=6)
    cv.rect(590, 450, 990, 750, fill=(160, 170, 180), w=4)
    mini_person(cv, 790, 740, s=2.4, color=(90, 80, 70))
    o, head, r = character(cv, 380, 1800, h=1100, face=0, arms=((-160, -40), (-20, -150)), brows="worried", mouth="o", sweat=True, **WHEELER)
    cv.save("scene_04.png", vig=0.5)


def s05():  # عصير الليمون والحبر السري
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=5, wall0=(200, 190, 120), wall1=(240, 230, 170))
    o, head, r = character(cv, 380, 1800, h=1000, face=0, arms=((-140, -170), (80, 85)), mouth="smile", brows="raised", **WHEELER)
    shiny(cv, head, r)
    lemon(cv, 380, 360, s=0.9)
    for k in range(4):
        cv.circle(370 + k * 12, 470 + k * 50, 10, fill=(250, 230, 80), out=None)
    cv.rot_rect(830, 1000, 300, 380, 6, fill=(250, 246, 232), lw=5)
    for k in range(5):
        cv.line([(720, 880 + k * 55), (940 - (k % 2) * 50, 900 + k * 55)], w=6, c=(200, 190, 160, 120 - k * 20))
    cv.save("scene_05.png")


def s06():  # الصورة الفورية الفارغة
    cv = Canvas()
    dark_bg(cv, (50, 40, 40), (24, 20, 20))
    cv.rrect(300, 360, 780, 700, 30, fill=(70, 70, 76), w=6)
    cv.circle(540, 530, 110, fill=(30, 30, 36), w=6)
    cv.circle(540, 530, 60, fill=(80, 110, 160), w=4)
    cv.rect(380, 700, 700, 1180, fill=(250, 250, 246), w=6)
    cv.rect(410, 730, 670, 1020, fill=(200, 196, 186), w=3)
    cv.line([(410, 830), (670, 800)], w=5, c=(150, 146, 136))
    question(cv, 540, 900, 150, c=(120, 110, 100))
    o, head, r = character(cv, 540, 2750, h=1300, face=0, arms=((100, 95), (80, 85)), brows="raised", mouth="o", **WHEELER)
    cv.save("scene_06.png", vig=0.5)


def s07():  # دانينغ وكروغر
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=7, wall0=(90, 110, 100), wall1=(150, 170, 160))
    cv.rrect(140, 380, 940, 900, 16, fill=(40, 70, 56), w=8)
    pts = [(200 + 680 * t, 840 - 380 * math.exp(-((t - 0.15) / 0.09) ** 2) - 300 * max(0, t - 0.45)) for t in [i / 100 for i in range(101)]]
    cv.line(pts, w=8, c=(240, 240, 230))
    character(cv, 330, 1780, h=900, face=1, arms=((-20, -60), (100, 85)), mouth="smile", **EXP)
    character(cv, 760, 1780, h=860, face=0, arms=((100, 95), (80, 85)), mouth="smile", glasses=True, scarf=False, coat=(120, 90, 70))
    cv.save("scene_07.png")


def s08():  # منحنى الثقة
    cv = Canvas()
    dark_bg(cv, (26, 34, 56), (14, 18, 30))
    cv.line([(140, 1500), (140, 500)], w=8, c=(255, 255, 255))
    cv.line([(140, 1500), (980, 1500)], w=8, c=(255, 255, 255))
    text(cv, 200, 450, "الثقة", 50, color=(255, 255, 255))
    text(cv, 860, 1570, "المعرفة", 50, color=(255, 255, 255))
    pts = []
    for i in range(201):
        t = i / 200
        y = 1460 - 860 * math.exp(-((t - 0.13) / 0.08) ** 2) - 520 * max(0, (t - 0.38)) / 0.62 * (1 if t > 0.38 else 0)
        pts.append((160 + 800 * t, y))
    cv.line(pts, w=12, c=GOLD)
    lemon(cv, 270, 520, s=0.6)
    cv.save("scene_08.png", vig=0.5)


def s09():  # تذكّر الليمون
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=9, wall0=(200, 190, 120), wall1=(240, 230, 170))
    character(cv, 460, 1780, h=1000, face=0, arms=((100, 95), (-120, -170)), mouth="grin", brows="raised", wink=True, **SAMI)
    lemon(cv, 770, 640, s=1.0)
    cv.save("scene_09.png")


def s10():  # تابعني
    cv = Canvas()
    follow_end(cv, seed=10)
    cv.save("scene_10.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10]
