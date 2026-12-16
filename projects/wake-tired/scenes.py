"""مشاهد ريلز «لماذا تستيقظ متعبًا؟» (عمودي): الخطّاف s00 والمشاهد ١–١٠."""
from lib import *  # noqa


def s00():  # الخطّاف: جالس على حافة السرير منهك
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (40, 44, 80), (14, 16, 30))
    rays(cv, 540, 1000, color=(160, 170, 255, 20), n=22)
    o, head, r = character(cv, 540, 2500, h=1900, face=0, arms=((100, 95), (80, 85)), brows="worried", mouth="wavy", **SAMI)
    hx, hy = head
    for sx in (-1, 1):  # جفون ثقيلة
        cv.rect(hx + sx * 0.34 * r - 0.2 * r, hy - 0.25 * r, hx + sx * 0.34 * r + 0.2 * r, hy - 0.02 * r, fill=SKIN, out=None)
        cv.line([(hx + sx * 0.34 * r - 0.2 * r, hy - 0.02 * r), (hx + sx * 0.34 * r + 0.2 * r, hy - 0.02 * r)], w=6)
        cv.arc(hx + sx * 0.34 * r, hy + 0.25 * r, 0.14 * r, 20, 160, w=4, c=(120, 110, 160))
    cloud_head(cv, (hx, hy - 0.2 * r), r * 0.9)
    alarm(cv, 880, 1500, s=1.6, ring=True)
    zzz(cv, 200, 1250, s=1.4)
    cv.save("scene_00.png", vig=0.6)


def s01():  # في السرير والمنبّه يرنّ
    cv = Canvas()
    bedroom(cv, seed=1)
    window(cv, 560, 520, 960, 960, night=False, open_=False)
    in_bed(cv, eyes="tired", mouth="wavy")
    cv.rect(820, 1120, 1040, 1150, fill=WOOD, w=4)
    alarm(cv, 920, 1040, s=1.2, ring=True)
    cv.save("scene_01.png")


def s02():  # دورات النوم
    cv = Canvas()
    bedroom(cv, seed=2, night=True)
    cv.rrect(60, 520, 1020, 1100, 30, fill=(20, 24, 50), w=6)
    pts = []
    for i in range(301):
        t = i / 300
        x = 100 + 880 * t
        y = 640 + 330 * (0.5 - 0.5 * math.cos(2 * math.pi * 5 * t)) * (1 - 0.5 * t)
        pts.append((x, y))
    cv.line(pts, w=10, c=(140, 180, 255))
    for k in range(6):
        x = 100 + 880 * k / 5
        cv.line([(x, 600), (x, 1060)], w=3, c=(255, 255, 255, 60))
    text(cv, 160, 1060, "٩٠ د", 36, color=(200, 210, 255))
    in_bed(cv, top=1400, eyes="closed", mouth="smile")
    cv.save("scene_02.png", vig=0.6)


def s03():  # جسد مستيقظ ودماغ نائم
    cv = Canvas()
    bedroom(cv, seed=3)
    o, head, r = character(cv, 540, 1780, h=1000, face=0, arms=((100, 95), (80, 85)), brows="worried", mouth="wavy", **SAMI)
    brain(cv, 540, 560, s=0.75, color=(200, 170, 200))
    zzz(cv, 820, 420, s=1.4)
    for sx in (-1, 1):
        cv.arc(540 + sx * 90, 560, 40, 20, 160, w=6)
    cv.save("scene_03.png")


def s04():  # خمول النوم: غيمة فوق رأسه
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=4, wall0=(150, 150, 160), wall1=(190, 190, 196))
    o, head, r = character(cv, 540, 1780, h=1000, face=1, arms=((100, 95), (80, 85)), legs=((80, 100), (100, 80)), brows="worried", mouth="flat", **SAMI)
    cloud_head(cv, head, r)
    cv.rect(0, 0, W, H, fill=(200, 200, 210, 60), out=None)
    motion_lines(cv, 260, 1200, n=3, dx=-40)
    cv.save("scene_04.png")


def s05():  # زر الغفوة
    cv = Canvas()
    dark_bg(cv, (40, 30, 50), (80, 50, 60))
    cv.glow(540, 950, 500, (255, 120, 100), 120)
    alarm(cv, 540, 950, s=3.4, ring=True)
    cv.rrect(380, 560, 700, 640, 20, fill=(240, 200, 80), w=6)
    text(cv, 540, 602, "SNOOZE", 46)
    cv.rrect(500, 260, 580, 560, 38, fill=SKIN, w=6)
    cv.rrect(440, 140, 680, 340, 70, fill=SKIN, w=6)
    for k, x in enumerate((240, 540, 840)):
        cv.rrect(x - 110, 1480, x + 110, 1600, 24, fill=(250, 248, 240), w=5)
        text(cv, x, 1542, "+5", 64, color=RED)
    cv.save("scene_05.png")


def s06():  # احسب الدورات
    cv = Canvas()
    bedroom(cv, seed=6, night=True)
    tip_badge(cv, 540, 560, "١")
    for k in range(5):
        x = 150 + k * 195
        cv.circle(x, 900, 80, fill=(120, 160, 255), w=6)
        text(cv, x, 904, "٩٠", 50, color=(20, 24, 50))
        if k < 4:
            cv.arrow(x + 82, 900, x + 112, 900, c=(200, 210, 255), w=6, head=16)
    cv.rrect(240, 1100, 840, 1300, 40, fill=GOLD, w=6)
    text(cv, 540, 1200, "٧٫٥ ساعات", 90)
    cv.save("scene_06.png", vig=0.55)


def s07():  # موعد ثابت كل يوم
    cv = Canvas()
    bedroom(cv, seed=7)
    tip_badge(cv, 540, 560, "٢")
    for k in range(7):
        x, y = 170 + (k % 4) * 245, 820 + (k // 4) * 330
        cv.rrect(x - 105, y - 130, x + 105, y + 130, 20, fill=(250, 248, 240), w=5)
        cv.rect(x - 105, y - 130, x + 105, y - 80, fill=RED, w=5)
        clock_face(cv, x, y + 20, 70, hour=7, minute=0)
    cv.save("scene_07.png")


def s08():  # يفتح الستارة والشمس
    cv = Canvas()
    bedroom(cv, seed=8)
    cv.glow(540, 760, 700, (255, 230, 150), 170)
    window(cv, 200, 420, 880, 1160, night=False, open_=True)
    cv.poly([(200, 1160), (880, 1160), (1080, 1920), (0, 1920)], fill=(255, 230, 150, 70), out=None)
    tip_badge(cv, 900, 1260, "٣")
    character(cv, 540, 1800, h=1000, face=0, arms=((-150, -100), (-30, -80)), mouth="grin", brows="raised", **SAMI)
    cv.save("scene_08.png", vig=0.45)


def s09():  # المنبّه بعيدًا
    cv = Canvas()
    bedroom(cv, seed=9)
    tip_badge(cv, 540, 560, "٤")
    cv.rect(700, 900, 1040, 940, fill=WOOD, w=5)
    alarm(cv, 870, 820, s=1.3, ring=True)
    bed(cv, 40, 520, 1400, 1760, blanket=BLANKET)
    character(cv, 560, 1800, h=860, face=1, arms=((-30, -50), (100, 85)), legs=((70, 100), (110, 80)), mouth="smile", **SAMI)
    cv.arrow(640, 1300, 820, 1000, c=GOLD, w=12, head=34)
    cv.save("scene_09.png")


def s10():  # تابعني
    cv = Canvas()
    follow_end(cv, seed=10)
    cv.save("scene_10.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10]
