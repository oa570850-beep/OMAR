"""مشاهد ريلز «النعاس بعد الغداء» (عمودي): الخطّاف s00 والمشاهد ١–١٠."""
from lib import *  # noqa


def plate(cv, x, y, r, full=True, healthy=False):
    cv.ell(x, y, r, r * 0.42, fill=(250, 250, 246), w=6)
    cv.ell(x, y, r * 0.72, r * 0.3, fill=(236, 236, 230), w=3)
    if full:  # كومة أرز وخبز
        cv.ell(x - r * 0.15, y - r * 0.12, r * 0.6, r * 0.32, fill=(250, 236, 190), w=5)
        cv.ell(x + r * 0.35, y - r * 0.2, r * 0.32, r * 0.2, fill=(210, 150, 80), w=5)
        cv.ell(x - r * 0.1, y - r * 0.38, r * 0.4, r * 0.2, fill=(250, 240, 210), w=5)
    if healthy:
        for dx in (-0.35, -0.15, 0.05):
            cv.circle(x + dx * r, y - r * 0.08, r * 0.14, fill=(110, 190, 90), w=4)
        cv.ell(x + r * 0.35, y - r * 0.06, r * 0.22, r * 0.12, fill=(200, 120, 80), w=4)


def heavy_eyes(cv, head, r):
    hx, hy = head
    for sx in (-1, 1):
        cv.rect(hx + sx * 0.34 * r - 0.2 * r, hy - 0.25 * r, hx + sx * 0.34 * r + 0.2 * r, hy - 0.02 * r, fill=SKIN, out=None)
        cv.line([(hx + sx * 0.34 * r - 0.2 * r, hy - 0.02 * r), (hx + sx * 0.34 * r + 0.2 * r, hy - 0.02 * r)], w=6)


def curve(cv, pts, c, w=12):
    cv.line(pts, w=w, c=c)


def office(cv, seed=1):
    room(cv, floor_y=FLOOR, seed=seed, wall0=(170, 160, 130), wall1=(220, 210, 180))


def s00():  # الخطّاف: رأس مائل أمام صحن فارغ
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (250, 200, 120), (190, 120, 70))
    rays(cv, 540, 1000, color=(255, 240, 200, 30), n=22)
    o, head, r = character(cv, 540, 2500, h=1900, face=0, arms=((100, 95), (80, 85)), brows="worried", mouth="wavy", **SAMI)
    heavy_eyes(cv, head, r)
    zzz(cv, 800, 420, s=1.8)
    cv.rect(0, 1560, W, H, fill=WOOD, w=6)
    plate(cv, 540, 1700, 300, full=False)
    cv.save("scene_00.png", vig=0.5)


def s01():  # يتثاءب على المكتب
    cv = Canvas()
    office(cv, 1)
    desk(cv, 80, 1000, 1300, 1760)
    stool(cv, 540, 1720 - 0.194 * 900, 1720)
    o, head, r = character(cv, 540, 1720, h=900, face=0, sit=True, arms=((100, 95), (-150, -170)), mouth="o", brows="worried", **SAMI)
    heavy_eyes(cv, head, r)
    plate(cv, 250, 1270, 130, full=False)
    zzz(cv, 760, 560, s=1.2)
    cv.save("scene_01.png")


def s02():  # الساعة الداخلية ومنحنى النشاط
    cv = Canvas()
    dark_bg(cv, (30, 40, 70), (60, 60, 90))
    clock_face(cv, 540, 560, 220, hour=2, minute=0)
    cv.rrect(60, 960, 1020, 1520, 30, fill=(20, 24, 50), w=6)
    pts = []
    for i in range(201):
        t = i / 200
        y = 1300 - 220 * math.sin(math.pi * t) + 180 * math.exp(-((t - 0.55) / 0.08) ** 2)
        pts.append((110 + 860 * t, y))
    curve(cv, pts, (140, 220, 160))
    cv.circle(110 + 860 * 0.55, 1300 - 220 * math.sin(math.pi * 0.55) + 180, 22, fill=RED, w=4)
    text(cv, 110 + 860 * 0.55, 1470, "بعد الظهر", 46, color=(255, 255, 255))
    cv.save("scene_02.png", vig=0.55)


def s03():  # سكر يصعد ثم يهبط
    cv = Canvas()
    dark_bg(cv, (60, 30, 40), (30, 20, 30))
    plate(cv, 540, 560, 280, full=True)
    cv.rrect(60, 860, 1020, 1560, 30, fill=(30, 20, 34), w=6)
    pts = []
    for i in range(201):
        t = i / 200
        y = 1400 - 420 * math.exp(-((t - 0.35) / 0.12) ** 2) + (110 if t > 0.55 else 110 * max(0, (t - 0.4) / 0.15))
        pts.append((110 + 860 * t, y))
    curve(cv, pts, (255, 140, 120), w=14)
    cv.arrow(330, 1100, 400, 990, c=(255, 255, 255), w=8, head=26)
    cv.arrow(640, 1100, 720, 1440, c=(255, 255, 255), w=8, head=26)
    cv.save("scene_03.png", vig=0.55)


def s04():  # غارق في الكرسي
    cv = Canvas()
    office(cv, 4)
    armchair(cv, 220, 860, 1420, 1760)
    o, head, r = character(cv, 540, 1700, h=880, face=0, sit=True, arms=((40, 70), (-40, -70)), mouth="flat", **SAMI)
    heavy_eyes(cv, head, r)
    zzz(cv, 780, 600, s=1.4)
    cv.save("scene_04.png")


def s05():  # طبق أصغر
    cv = Canvas()
    office(cv, 5)
    tip_badge(cv, 540, 470, "١")
    plate(cv, 290, 900, 230, full=True)
    big_x(cv, 290, 880, 200)
    cv.arrow(470, 1180, 620, 1260, c=GOLD, w=14, head=40)
    plate(cv, 760, 1380, 200, full=False, healthy=True)
    cv.save("scene_05.png")


def s06():  # يمشي ١٠ دقائق
    cv = Canvas()
    day_sky(cv, ground=FLOOR, sun=(880, 360))
    tip_badge(cv, 160, 300, "٢")
    character(cv, 420, 1780, h=960, face=1, arms=((50, 10), (-30, -10)), legs=((50, 100), (110, 80)), mouth="grin", **SAMI)
    motion_lines(cv, 150, 1300, n=3, dx=-40)
    stopwatch(cv, 830, 900, r=150, sweep=60)
    text(cv, 830, 1120, "١٠ دقائق", 60)
    cv.save("scene_06.png")


def s07():  # قيلولة ٢٠ دقيقة
    cv = Canvas()
    office(cv, 7)
    tip_badge(cv, 540, 420, "٣")
    armchair(cv, 80, 700, 1420, 1760)
    o, head, r = character(cv, 390, 1700, h=880, face=0, sit=True, arms=((40, 70), (-40, -70)), mouth="smile", **SAMI)
    closed_eye(cv, head, r, -1)
    closed_eye(cv, head, r, 1)
    zzz(cv, 560, 720, s=1.2)
    cv.circle(860, 1000, 150, fill=(250, 248, 240), w=6)
    pie(cv, 860, 1000, 130, 20 / 60, color=(120, 200, 140), rest=(250, 248, 240))
    text(cv, 860, 1220, "٢٠ دقيقة", 56)
    cv.save("scene_07.png")


def s08():  # حيلة القهوة
    cv = Canvas()
    dark_bg(cv, (70, 46, 30), (40, 26, 20))
    cv.glow(540, 500, 400, (255, 200, 140), 130)
    mug(cv, 260, 620, s=2.0, color=(240, 236, 226))
    cv.arrow(440, 620, 620, 620, c=GOLD, w=14, head=40)
    clock_face(cv, 820, 620, 150, hour=12, minute=20)
    text(cv, 820, 840, "٢٠ دقيقة", 56, color=(255, 255, 255))
    cv.arrow(820, 900, 700, 1040, c=GOLD, w=14, head=40)
    o, head, r = character(cv, 540, 1840, h=820, face=0, arms=((-150, -100), (-30, -80)), mouth="grin", brows="raised", **SAMI)
    cv.save("scene_08.png", vig=0.5)


def s09():  # ماء وضوء
    cv = Canvas()
    office(cv, 9)
    cv.glow(760, 700, 500, (255, 236, 170), 170)
    window(cv, 520, 420, 1000, 980, night=False, open_=True)
    tip_badge(cv, 200, 420, "٤")
    table(cv, 600, 1040, 1260, 1760)
    cv.rect(780, 1080, 880, 1260, fill=(190, 225, 255), w=5)
    cv.rect(786, 1130, 874, 1254, fill=(120, 180, 240), out=None)
    character(cv, 330, 1780, h=960, face=0, arms=((-150, -100), (80, 85)), mouth="grin", brows="raised", **SAMI)
    cv.save("scene_09.png")


def s10():  # تابعني
    cv = Canvas()
    follow_end(cv, seed=10)
    cv.save("scene_10.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10]
