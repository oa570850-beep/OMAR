"""مشاهد ريلز «اختبار المارشميلو» (عمودي): الخطّاف s00 والمشاهد ١–١٤."""
from lib import *  # noqa

KID = dict(glasses=False, scarf=False, coat=(230, 150, 60))
KID2 = dict(glasses=False, scarf=False, coat=(90, 160, 200))
KID3 = dict(glasses=False, scarf=False, coat=(150, 200, 110))
MISCHEL = dict(glasses=True, scarf=False, coat=(90, 80, 70), long_coat=True, mustache=True)
FLOOR = 1450


def mallow(cv, x, y, s=1.0, glow=False):
    if glow:
        cv.glow(x, y, 160 * s, (255, 240, 200), 150)
    cv.rrect(x - 50 * s, y - 40 * s, x + 50 * s, y + 40 * s, 30 * s, fill=(252, 250, 244), w=5)
    cv.ell(x, y - 34 * s, 46 * s, 14 * s, fill=(255, 255, 255), w=4)


def plate(cv, x, y, s=1.0, n=1):
    cv.ell(x, y, 150 * s, 40 * s, fill=(236, 240, 244), w=5)
    cv.ell(x, y - 4 * s, 110 * s, 26 * s, fill=(250, 252, 255), out=None)
    for k in range(n):
        mallow(cv, x + (k - (n - 1) / 2) * 110 * s, y - 40 * s, s=s)


def kid_table(cv, cx=540, top=1300, gy=1720):
    table(cv, cx - 360, cx + 360, top, gy, color=(200, 140, 90))


def school_door(cv, x, gy):
    cv.rect(x - 260, gy - 700, x + 260, gy, fill=(250, 220, 150), w=6)
    cv.poly([(x - 300, gy - 700), (x + 300, gy - 700), (x, gy - 900)], fill=(220, 80, 70), w=6)
    cv.rect(x - 100, gy - 360, x + 100, gy, fill=(90, 150, 200), w=5)
    for k, c in enumerate(((220, 70, 70), (250, 190, 60), (90, 170, 90), (80, 130, 210))):
        cv.circle(x - 150 + k * 100, gy - 520, 36, fill=c, w=4)


def s00():  # الخطّاف
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (40, 30, 70), (12, 10, 24))
    rays(cv, 540, 1450, color=(255, 230, 180, 26), n=22)
    o, head, r = character(cv, 540, 2100, h=1500, face=0, arms=((100, 95), (80, 85)), brows="raised", mouth="o", **KID)
    plate(cv, 540, 1560, s=2.0)
    mallow(cv, 540, 1480, s=2.0, glow=True)
    cv.save("scene_00.png", vig=0.6)


def s01():  # ميشيل أمام الروضة
    cv = Canvas()
    day_sky(cv, ground=FLOOR, sun=(880, 300))
    cv.rect(0, FLOOR, W, H, fill=(120, 170, 100), out=None)
    school_door(cv, 660, FLOOR + 40)
    character(cv, 250, 1740, h=900, face=1, arms=((60, 100), (-20, -40)), hands=("open", "point"), mouth="smile", **MISCHEL)
    cv.save("scene_01.png", vig=0.45)


def s02():  # طفل وحده أمام صحن
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=2, wall0=(200, 190, 230), wall1=(236, 226, 246))
    E.stool(cv, 540, 1600, 1760)
    character(cv, 540, 1760, h=820, face=0, sit=True, arms=((100, 95), (80, 85)), brows="raised", mouth="o", **KID)
    kid_table(cv, top=1380, gy=1760)
    plate(cv, 540, 1360, s=1.0)
    cv.save("scene_02.png", vig=0.5)


def s03():  # واحدة الآن أو اثنتان لاحقًا
    cv = Canvas()
    dark_bg(cv, (40, 50, 80), (80, 90, 130))
    plate(cv, 540, 600, s=1.4)
    text(cv, 540, 860, "١", 120, color=GOLD, stroke=5)
    clock_face(cv, 540, 1080, 110, hour=0, minute=15)
    plate(cv, 540, 1460, s=1.4, n=2)
    text(cv, 540, 1700, "٢", 120, color=GOLD, stroke=5)
    cv.save("scene_03.png", vig=0.5)


def s04():  # الباب يُغلق والطفل يعرق
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=4, wall0=(200, 190, 230), wall1=(236, 226, 246))
    cv.rect(780, 600, 1040, 1450, fill=WOOD, w=6)
    cv.circle(810, 1050, 14, fill=BRASS, w=3)
    E.stool(cv, 400, 1600, 1760)
    character(cv, 400, 1760, h=820, face=1, sit=True, arms=((100, 95), (80, 85)), brows="worried", mouth="wavy", sweat=True, **KID)
    kid_table(cv, cx=400, top=1380, gy=1760)
    plate(cv, 480, 1360, s=1.0)
    clock_face(cv, 300, 500, 90, hour=3, minute=5)
    cv.save("scene_04.png", vig=0.55)


def s05():  # ثلاثة أطفال: يأكل، يغطي عينيه، يدير ظهره
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=5, wall0=(200, 190, 230), wall1=(236, 226, 246))
    o, head, r = character(cv, 190, 1760, h=820, face=0, arms=((100, 95), (-60, -150)), mouth="grin", **KID2)
    mallow(cv, head[0] + 0.15 * r, head[1] + 0.5 * r, s=0.6)
    o, head, r = character(cv, 540, 1760, h=820, face=0, arms=((-110, -40), (-70, -140)), mouth="flat", **KID)
    hx, hy = head
    cv.rrect(hx - 0.85 * r, hy - 0.3 * r, hx + 0.85 * r, hy + 0.2 * r, 0.2 * r, fill=SKIN, w=4)
    character(cv, 890, 1760, h=820, face=1, arms=((100, 95), (80, 85)), mouth="wavy", **KID3)
    table(cv, 40, 1040, 1560, 1760, color=(200, 140, 90))
    plate(cv, 190, 1550, s=0.55, n=0)
    plate(cv, 540, 1550, s=0.55)
    plate(cv, 890, 1550, s=0.55)
    cv.save("scene_05.png", vig=0.5)


def s06():  # صار مراهقًا
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=6)
    character(cv, 300, 1720, h=520, face=1, arms=((100, 95), (80, 85)), mouth="smile", **KID)
    cv.arrow(440, 1300, 560, 1300, c=GOLD, w=12, head=36)
    character(cv, 780, 1720, h=1100, face=-1, arms=((100, 95), (80, 85)), mouth="smile", **KID)
    cv.save("scene_06.png", vig=0.5)


def grad_cap(cv, x, y, s=1.0):
    cv.poly([(x - 160 * s, y), (x, y - 70 * s), (x + 160 * s, y), (x, y + 70 * s)], fill=(30, 30, 40), w=5)
    cv.rect(x - 90 * s, y + 20 * s, x + 90 * s, y + 90 * s, fill=(30, 30, 40), w=5)
    cv.line([(x, y), (x + 120 * s, y + 40 * s), (x + 120 * s, y + 140 * s)], w=5, c=GOLD)


def s07():  # ورقة اختبار وقبعة تخرّج
    cv = Canvas()
    dark_bg(cv, (30, 40, 60), (70, 80, 110))
    rays(cv, 540, 900, color=(255, 230, 160, 20))
    cv.rot_rect(540, 1000, 560, 720, -4, fill=PAPER, lw=6)
    for k in range(6):
        cv.line([(330, 760 + k * 80), (700, 740 + k * 80)], w=5, c=(170, 160, 140))
        cv.check(760, 750 + k * 80, 30)
    text(cv, 560, 1300, "A+", 150, color=GREEN, stroke=4, stroke_color=OUT)
    grad_cap(cv, 540, 470, s=1.3)
    cv.save("scene_07.png", vig=0.5)


def s08():  # كتب ومجلات عن المارشميلو
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=8)
    for k, (x, y, a, c) in enumerate(((330, 600, -8, (200, 80, 70)), (760, 680, 6, (80, 130, 200)),
                                       (300, 1100, 5, (90, 160, 100)), (770, 1180, -6, (230, 180, 60)))):
        cv.rot_rect(x, y, 380, 480, a, fill=c, lw=6)
        cv.rot_rect(x, y - 140, 300, 60, a, fill=PAPER, lw=4)
        mallow(cv, x, y + 60, s=1.1)
    cv.save("scene_08.png", vig=0.5)


def s09():  # أطفال كثيرون أمام صحون
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=9, wall0=(200, 190, 230), wall1=(236, 226, 246))
    kids = (KID, KID2, KID3)
    rnd = random.Random(9)
    for row, (y, s) in enumerate(((900, 0.75), (1350, 0.9), (1820, 1.05))):
        for k in range(3):
            x = 190 + k * 350
            coat = tuple(max(0, min(255, c + rnd.randint(-40, 40))) for c in kids[(k + row) % 3]["coat"])
            character(cv, x, y, h=420 * s, face=0, arms=((100, 95), (80, 85)), mouth="smile", glasses=False, scarf=False, coat=coat)
            plate(cv, x, y - 40 * s, s=0.45 * s)
    text(cv, 540, 300, "٢٠١٨", 140, color=GOLD, stroke=6)
    cv.save("scene_09.png", vig=0.5)


def house_icon(cv, x, y, s=1.0):
    cv.rect(x - 80 * s, y - 60 * s, x + 80 * s, y + 70 * s, fill=(236, 226, 200), w=5)
    cv.poly([(x - 100 * s, y - 60 * s), (x + 100 * s, y - 60 * s), (x, y - 150 * s)], fill=(190, 70, 60), w=5)
    cv.rect(x - 25 * s, y, x + 25 * s, y + 70 * s, fill=WOOD, w=4)


def s10():  # ميزان: الانتظار مقابل الأسرة
    cv = Canvas()
    dark_bg(cv, (30, 30, 50), (70, 60, 90))
    cx, top = 540, 760
    cv.line([(cx, top), (cx, top + 700)], w=14, c=BRASS)
    cv.line([(cx - 380, top - 60), (cx + 380, top + 120)], w=14, c=BRASS)
    for x, y in ((cx - 380, top - 60), (cx + 380, top + 120)):
        cv.line([(x, y), (x - 110, y + 260)], w=3, c=BRASS)
        cv.line([(x, y), (x + 110, y + 260)], w=3, c=BRASS)
        cv.chord([x - 150, y + 200, x + 150, y + 330], 0, 180, fill=BRASS, w=5)
    mallow(cv, cx - 380, top + 160, s=0.8)
    house_icon(cv, cx + 380, top + 240, s=1.0)
    cv.rect(cx - 140, top + 700, cx + 140, top + 750, fill=BRASS, w=5)
    cv.save("scene_10.png", vig=0.5)


def crayons(cv, x, y, s=1.0):
    cv.rect(x - 90 * s, y - 60 * s, x + 90 * s, y + 80 * s, fill=(250, 200, 60), w=5)
    for k, c in enumerate(((220, 60, 60), (60, 130, 220), (60, 170, 90), (240, 150, 40), (150, 80, 180))):
        xx = x - 70 * s + k * 35 * s
        cv.rect(xx - 12 * s, y - 140 * s, xx + 12 * s, y - 60 * s, fill=c, w=3)


def s11():  # الباحث يفي بوعده
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=11, wall0=(200, 190, 230), wall1=(236, 226, 246))
    o, head, r = character(cv, 300, 1720, h=950, face=1, arms=((10, 0), (100, 85)), mouth="grin", **MISCHEL)
    crayons(cv, o[0][0] + 60, o[0][1] - 20, s=1.0)
    character(cv, 820, 1720, h=620, face=-1, arms=((-160, -120), (-20, -60)), mouth="grin", **KID)
    E.symbol(cv, "star", 820, 760, 70)
    cv.save("scene_11.png", vig=0.5)


def s12():  # يدان تتصافحان وقطعتان
    cv = Canvas()
    dark_bg(cv, (40, 40, 70), (90, 80, 120))
    cv.glow(540, 800, 400, (255, 220, 160), 140)
    cv.oline([(0, 860), (430, 820)], w=90, c=(90, 80, 70), ow=5)
    cv.oline([(W, 760), (660, 800)], w=60, c=(230, 150, 60), ow=5)
    cv.ell(500, 810, 110, 80, fill=SKIN, w=5)
    cv.ell(600, 800, 80, 60, fill=SKIN, w=5)
    plate(cv, 540, 1400, s=1.6, n=2)
    cv.save("scene_12.png", vig=0.5)


def s13():  # الهاتف في الدرج
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=13)
    P.drawer_desk(cv, 520, 1000, 1150, 1720, open_px=140)
    P.phone(cv, 840, 1170, ang=80, w=70, h=120)
    o, head, r = character(cv, 330, 1720, h=950, face=1, arms=((10, 20), (100, 85)), mouth="grin", **VIEWER)
    cv.save("scene_13.png", vig=0.5)


def s14():  # مارشميلو مضيئة وعلامة استفهام
    cv = Canvas()
    dark_bg(cv, (30, 20, 50), (70, 50, 80))
    rays(cv, 540, 1200, color=(255, 230, 180, 24), n=20)
    plate(cv, 540, 1320, s=2.0)
    mallow(cv, 540, 1240, s=2.0, glow=True)
    question(cv, 540, 600, 360)
    cv.save("scene_14.png", vig=0.5)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14]
