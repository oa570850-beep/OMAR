"""مشاهد «كهف اللصوص»: الافتتاح s00 ثم ٦٨ مشهدًا. أعلى الشاشة (١٧٠ بكسل) للعناوين."""
import os
import random

from PIL import Image

from lib import *  # noqa

SC = []


def scene(f):
    SC.append(f)
    return f


def team(cv, t, x0, n, dx=170, gy=970, h=420, face=1, **kw):
    for i in range(n):
        kid(cv, x0 + i * dx, t, gy=gy - (i % 2) * 24, h=h - (i % 3) * 14, face=face, **kw)


def versus(cv, mouth="flat", brows="worried", **kw):
    team(cv, "r", 170, 4, face=1, mouth=mouth, brows=brows, **kw)
    team(cv, "e", 1240, 4, face=-1, mouth=mouth, brows=brows, **kw)


def camp(cv, seed=2, night=False):
    mountain_bg(cv, night=night, seed=seed)
    pines(cv, night=night)


# ---------- الافتتاح ----------
@scene
def s00(cv):
    mountain_bg(cv, night=True, seed=9)
    fire(cv, 960, 980, 2.2)
    kid(cv, 450, "r", gy=1060, h=800, face=1, mouth="o", brows="worried", arms=((-30, -60), (100, 85)))
    kid(cv, 1470, "e", gy=1060, h=800, face=-1, mouth="o", brows="worried", arms=((-30, -60), (100, 85)))


# ---------- المقدمة ----------
@scene
def s01(cv):
    camp(cv, 3)
    bus(cv, 960, 980, s=0.95, faces=(RAT, EAG, RAT, EAG, RAT))

@scene
def s02(cv):
    camp(cv, 4)
    for i, x in enumerate((330, 700, 1070, 1440)):
        kid(cv, x, None, h=500, face=1 if i % 2 == 0 else -1, mouth="smile")

@scene
def s03(cv):
    camp(cv, 5, night=True)
    flag(cv, 790, 980, "r", s=1.25, burning=True)
    team(cv, "e", 250, 2, mouth="grin")
    team(cv, "r", 1430, 2, face=-1, mouth="o", brows="worried")

@scene
def s04(cv):
    camp(cv, 6)
    man(cv, 1420, SHERIF, face=-1, arms=((30, 60), (70, 40)), mouth="flat")
    cv.line([(1250, 560), (1140, 990)], w=14, c=(130, 96, 60))
    cv.poly([(1090, 940), (1190, 960), (1170, 1010), (1060, 990)], fill=(210, 180, 90), w=4)
    team(cv, None, 250, 3, mouth="grin")
    qmark(cv, 1700, 330, 150)

@scene
def s05(cv):
    dark_bg(cv, (20, 24, 40), (48, 40, 58))
    folder(cv, 720, 380, 1200, 800, label="1953")
    qmark(cv, 420, 560, 320)
    qmark(cv, 1500, 560, 320)


# ---------- الفصل الأول ----------
@scene
def s06(cv):
    room(cv, floor_y=FY, seed=6)
    for k in range(4):
        cv.rect(1350, 250 + k * 130, 1830, 360 + k * 130, fill=(130, 96, 64), w=5)
        for j in range(9):
            cv.rect(1370 + j * 50, 268 + k * 130, 1408 + j * 50, 360 + k * 130, fill=[RAT, EAG, (110, 140, 90), GOLD][(j + k) % 4], w=3)
    man(cv, 900, SHERIF, h=760, face=0, mouth="smile", arms=((100, 95), (80, 85)))
    table_desk(cv, 250, 560, 860, 1010)
    cv.circle(405, 760, 90, fill=(120, 180, 230), w=6)

@scene
def s07(cv):
    day_sky(cv, ground=FY, sun=None)
    for x, c in ((420, (190, 130, 100)), (1500, (150, 160, 130))):
        cabin(cv, x, FY + 40, s=1.1, color=c)
    fire(cv, 960, 830, 0.9)
    man(cv, 700, dict(glasses=False, scarf=False, coat=(120, 90, 70)), h=520, face=1, mouth="o", brows="worried", arms=((-10, -30), (100, 85)))
    man(cv, 1220, dict(glasses=False, scarf=False, coat=(70, 110, 90)), h=520, face=-1, mouth="o", brows="worried", arms=((-10, -30), (100, 85)))

@scene
def s08(cv):
    dark_bg(cv, (26, 30, 46), (58, 50, 66))
    cv.circle(960, 600, 360, fill=(90, 140, 200), w=8)
    for dx, dy, rx, ry in ((-160, -110, 130, 80), (60, 60, 90, 150), (180, -130, 110, 70), (-140, 170, 70, 60)):
        cv.ell(960 + dx, 600 + dy, rx, ry, fill=(110, 160, 100), w=4)
    cv.line([(980, 230), (900, 420), (1020, 560), (890, 760), (960, 960)], w=20, c=RED2)

@scene
def s09(cv):
    room(cv, floor_y=FY, seed=9, wall0=(60, 70, 90), wall1=(104, 110, 130))
    man(cv, 520, SHERIF, h=700, face=1, arms=((-10, -40), (100, 85)), mouth="o", brows="raised")
    qmark(cv, 960, 420, 260)
    team(cv, "r", 1150, 2, dx=150, mouth="flat")
    team(cv, "e", 1520, 2, dx=150, face=-1, mouth="flat")

@scene
def s10(cv):
    dark_bg(cv, (30, 36, 50), (64, 70, 90))
    balance(cv, 960, 260, s=1.5, tilt=1)
    man(cv, 340, dict(glasses=False, scarf=False, coat=(150, 150, 160)), h=460, face=1, mouth="flat")
    cabin(cv, 1580, 990, s=0.7)

@scene
def s11(cv):
    camp(cv, 11)
    magnifying = (960, 520)
    cabin(cv, 960, 860, s=1.0)
    cv.circle(magnifying[0], magnifying[1] + 80, 320, fill=(200, 230, 255, 50), w=20)
    cv.line([(1190, 830), (1400, 1040)], w=40, c=(90, 64, 48))


# ---------- الفصل الثاني ----------
@scene
def s12(cv):
    day_sky(cv, ground=FY, sun=(200, 180))
    cave(cv, 1180, FY + 80, s=1.2)
    pines(cv, xs=(100, 260, 1800))
    man(cv, 470, SHERIF, h=540, face=1, arms=((-20, -30), (100, 85)), mouth="smile")

@scene
def s13(cv):
    camp(cv, 13)
    for r in range(2):
        for i in range(11):
            kid(cv, 310 + i * 130, None, gy=720 + r * 290, h=250, face=1, mouth="smile")

@scene
def s14(cv):
    camp(cv, 14)
    for i, x in enumerate((420, 960, 1500)):
        kid(cv, x, None, h=500, mouth="smile", face=1)
        check(cv, x, 340, r=60, w=24)

@scene
def s15(cv):
    room(cv, floor_y=FY, seed=15, wall0=(90, 100, 130), wall1=(140, 150, 176))
    man(cv, 500, SHERIF, h=680, face=1, arms=((-40, -80), (100, 85)), mouth="grin")
    kid(cv, 1200, None, h=460, face=-1, mouth="flat")
    kid(cv, 1460, None, h=460, face=-1, mouth="flat")
    cross(cv, 1330, 340, r=70)

@scene
def s16(cv):
    day_sky(cv, ground=FY, sun=(1700, 170))
    cabin(cv, 1420, FY + 80, s=1.2, label="CAMP")
    man(cv, 480, dict(glasses=False, scarf=False, coat=(150, 90, 120), long_coat=True), h=620, mouth="smile")
    man(cv, 760, dict(glasses=False, scarf=False, coat=(90, 90, 120), mustache=True), h=660, mouth="smile")
    kid(cv, 980, None, h=400, mouth="grin")
    qmark(cv, 950, 330, 140)

@scene
def s17(cv):
    camp(cv, 17)
    man(cv, 330, STAFF, h=560, arms=((30, 0), (60, 20)), mouth="flat")
    cv.rect(430, 560, 540, 700, fill=(250, 248, 236), w=5)
    for k in range(4):
        cv.line([(445, 590 + k * 26), (525, 590 + k * 26)], w=4)
    man(cv, 1500, SHERIF, h=620, face=-1, arms=((30, 60), (70, 40)), mouth="smile")
    cv.line([(1360, 560), (1270, 990)], w=14, c=(130, 96, 60))
    cv.poly([(1220, 940), (1320, 960), (1300, 1010), (1190, 990)], fill=(210, 180, 90), w=4)
    team(cv, None, 760, 3, dx=170, mouth="grin")


# ---------- الفصل الثالث ----------
@scene
def s18(cv):
    camp(cv, 18)
    bus(cv, 520, 800, s=0.62, faces=(RAT, RAT, RAT, RAT, RAT))
    bus(cv, 1420, 1040, s=0.62, faces=(EAG, EAG, EAG, EAG, EAG))

@scene
def s19(cv):
    camp(cv, 19)
    pines(cv, xs=(860, 960, 1060, 920, 1000))
    cabin(cv, 400, 900, s=0.9, color=(170, 100, 80))
    cabin(cv, 1520, 900, s=0.9, color=(100, 120, 170))
    kid(cv, 660, "r", h=340, mouth="smile")
    kid(cv, 1270, "e", h=340, face=-1, mouth="smile")
    cross(cv, 960, 330, r=80)

@scene
def s20(cv):
    mountain_bg(cv, seed=20)
    cv.ell(560, 930, 520, 120, fill=(90, 170, 220), w=6)
    for x in (330, 600, 830):
        cv.circle(x, 870, 44, fill=SKIN, w=5)
        cv.line([(x - 70, 920), (x + 70, 920)], w=10, c=(220, 240, 250))
    fire(cv, 1420, 990, 0.9)
    kid(cv, 1200, "r", h=380, mouth="grin")
    kid(cv, 1660, "r", h=380, face=-1, mouth="grin")

@scene
def s21(cv):
    camp(cv, 21)
    flag(cv, 640, 990, "r", s=1.3)
    team(cv, "r", 1100, 4, dx=190, face=-1, mouth="grin", **UP)

@scene
def s22(cv):
    camp(cv, 22)
    flag(cv, 1180, 990, "e", s=1.3)
    team(cv, "e", 220, 4, dx=190, mouth="grin", **UP)

@scene
def s23(cv):
    camp(cv, 23)
    flag(cv, 260, 990, "r", s=1.1)
    flag(cv, 1500, 990, "e", s=1.1)
    cv.line([(960, 320), (960, 1060)], w=12, c=(250, 248, 236))
    kid(cv, 700, "r", h=420, mouth="smile")
    kid(cv, 1220, "e", h=420, face=-1, mouth="smile")

@scene
def s24(cv):
    camp(cv, 24)
    cv.ell(1440, 940, 420, 100, fill=(196, 170, 120), w=5)
    team(cv, "e", 1250, 3, dx=180, face=-1, mouth="grin")
    team(cv, "r", 200, 3, dx=170, mouth="o", brows="worried")
    bubble(cv, 700, 330, 460, 140, "دخلاء", 70, tail=(-1, 1))


# ---------- الفصل الرابع ----------
@scene
def s25(cv):
    camp(cv, 25)
    rope(cv, 360, 760, 1560, 760)
    team(cv, "r", 250, 3, dx=190, face=1, mouth="flat", brows="worried", arms=((20, 0), (10, -10)))
    team(cv, "e", 1290, 3, dx=190, face=-1, mouth="flat", brows="worried", arms=((170, 190), (160, 180)))
    cv.line([(960, 690), (960, 850)], w=16, c=GOLD)

@scene
def s26(cv):
    dark_bg(cv, (18, 20, 36), (40, 36, 60))
    spotlight(cv, 960, 980, w=420)
    cup(cv, 960, 940, s=2.0)
    medal(cv, 420, 640, s=1.6)
    medal(cv, 580, 760, s=1.4)
    knife(cv, 1420, 660, s=1.5)
    knife(cv, 1500, 820, s=1.3, ang=15)

@scene
def s27(cv):
    camp(cv, 27)
    kid(cv, 800, "r", h=520, face=1, mouth="smile", arms=((0, -10), (100, 85)))
    kid(cv, 1140, "e", h=520, face=-1, mouth="smile", arms=((0, -10), (100, 85)))
    team(cv, "r", 150, 2, mouth="flat")
    team(cv, "e", 1560, 2, face=-1, mouth="flat")

@scene
def s28(cv):
    camp(cv, 28)
    versus(cv, mouth="o", arms=((-10, -40), (100, 85)))
    bubble(cv, 620, 300, 420, 130, "غشّاشون", 60, tail=(-1, 1))
    bubble(cv, 1330, 380, 420, 130, "بل أنتم", 60, tail=(1, 1))

@scene
def s29(cv):
    camp(cv, 29, night=True)
    flag(cv, 1100, 990, "r", s=1.35, burning=True)
    team(cv, "e", 230, 3, dx=190, mouth="grin", brows="worried")

@scene
def s30(cv):
    camp(cv, 30)
    flag(cv, 1180, 990, "r", s=1.3, burnt=True)
    cv.ell(1200, 990, 190, 40, fill=(90, 84, 80), w=4)
    team(cv, "r", 260, 4, dx=180, mouth="o", brows="worried")

@scene
def s31(cv):
    camp(cv, 31, night=True)
    cabin(cv, 1320, 940, s=1.5, color=(100, 116, 160), lit=True)
    cv.rot_rect(900, 960, 300, 90, 18, (150, 110, 80), OUT, 6)
    cv.rot_rect(1680, 980, 280, 80, -25, (250, 248, 236), OUT, 6)
    team(cv, "r", 200, 3, dx=180, mouth="grin", brows="worried", arms=((-40, -60), (100, 85)))

@scene
def s32(cv):
    camp(cv, 32, night=True)
    cabin(cv, 360, 900, s=1.1, color=(170, 100, 80))
    for i, x in enumerate((900, 1160, 1420, 1680)):
        kid(cv, x, "e", h=440, face=-1, mouth="flat", brows="worried", arms=((100, 95), (200, 220)))
        cv.line([(x - 120, 640), (x - 40, 800)], w=16, c=(150, 112, 70))
    for k in range(6):
        cv.ell(820 + k * 60, 1020 - (k % 2) * 30, 34, 26, fill=(150, 146, 140), w=4)

@scene
def s33(cv):
    camp(cv, 33)
    man(cv, 960, STAFF, h=700, face=0, arms=((180, 180), (0, 0)), mouth="o", brows="worried")
    team(cv, "r", 180, 3, dx=170, mouth="o", brows="worried")
    team(cv, "e", 1380, 3, dx=170, face=-1, mouth="o", brows="worried")

@scene
def s34(cv):
    dark_bg(cv, (30, 34, 54), (60, 50, 70))
    cv.rrect(620, 260, 1300, 1020, 40, fill=(180, 210, 236), w=18)
    cv.line([(960, 270), (960, 1010)], w=14, c=(250, 250, 250))
    kid(cv, 790, "r", h=520, mouth="smile", brows="raised")
    kid(cv, 1130, "e", h=520, face=-1, mouth="flat", brows="worried")
    check(cv, 360, 560, r=110)
    cross(cv, 1580, 560, r=110)


# ---------- الفصل الخامس ----------
@scene
def s35(cv):
    camp(cv, 35, night=True)
    man(cv, 960, SHERIF, h=680, face=0, arms=((-60, -100), (80, 85)), mouth="flat", brows="worried")
    fire(cv, 500, 960, 1.3)
    qmark(cv, 1400, 480, 260)

@scene
def s36(cv):
    hall(cv, 36)
    team(cv, "r", 330, 3, dx=190, h=440, mouth="smile")
    team(cv, "e", 1180, 3, dx=190, h=440, face=-1, mouth="smile")
    long_table(cv, 220, 1700)

@scene
def s37(cv):
    hall(cv, 37)
    team(cv, "r", 330, 3, dx=190, h=440, mouth="o", brows="worried", arms=((-30, -60), (100, 85)))
    team(cv, "e", 1180, 3, dx=190, h=440, face=-1, mouth="o", brows="worried", arms=((-30, -60), (100, 85)))
    long_table(cv, 220, 1700)
    rnd = random.Random(5)
    for k in range(18):
        food(cv, rnd.uniform(560, 1360), rnd.uniform(200, 660), s=1.2, k=k)

@scene
def s38(cv):
    mountain_bg(cv, night=True, seed=38)
    for x, y, c in ((420, 260, GOLD), (960, 190, RAT), (1480, 300, EAG)):
        cv.glow(x, y, 200, c, 120)
        for a in range(0, 360, 30):
            cv.line([pt(x, y, a, 40), pt(x, y, a, 150)], w=8, c=c)
    versus(cv, mouth="flat")

@scene
def s39(cv):
    hall(cv, 39)
    long_table(cv, 1000, 1740)
    for k in range(4):
        food(cv, 1100 + k * 170, 820, s=1.3, k=k)
    kid(cv, 560, "e", h=600, face=-1, mouth="flat", brows="worried", arms=((60, 140), (120, 40)))
    cross(cv, 1370, 570, r=100)

@scene
def s40(cv):
    dark_bg(cv, (24, 28, 44), (56, 48, 66))
    cv.rrect(420, 260, 1500, 1020, 30, fill=(130, 110, 90), w=10)
    kid(cv, 650, "r", gy=990, h=520, mouth="flat", brows="worried", face=-1)
    kid(cv, 1270, "e", gy=990, h=520, mouth="flat", brows="worried", face=1)
    cross(cv, 960, 600, r=110)


# ---------- الفصل السادس ----------
@scene
def s41(cv):
    camp(cv, 41)
    cv.ell(1100, 920, 200, 130, fill=(140, 130, 120), w=8)
    kid(cv, 700, "r", h=420, mouth="flat", arms=((20, 0), (10, -20)))
    kid(cv, 850, "e", h=420, mouth="flat", arms=((20, 0), (10, -20)))
    man(cv, 300, SHERIF, h=520, mouth="smile", arms=((-30, -60), (100, 85)))

@scene
def s42(cv):
    day_sky(cv, ground=FY, sun=(960, 260))
    cv.glow(960, 260, 500, (255, 190, 80), 130)
    cv.line([(520, 560), (840, 560), (840, 680)], w=60, c=(130, 136, 150))
    cv.rect(640, 470, 720, 540, fill=(200, 60, 60), w=6)
    cv.ell(840, 730, 16, 24, fill=(110, 180, 240), w=4)
    kid(cv, 1350, "r", h=520, face=-1, mouth="o", brows="worried")
    kid(cv, 1600, "e", h=520, face=-1, mouth="o", brows="worried")

@scene
def s43(cv):
    camp(cv, 43, night=True)
    tank(cv, 1150, 990, s=1.15, plug=True)
    man(cv, 1680, STAFF, h=560, face=-1, arms=((10, 20), (100, 85)), mouth="grin")
    qmark(cv, 450, 430, 200)
    bubble(cv, 500, 700, 420, 130, "مخرّبون؟", 56, tail=(1, 1))

@scene
def s44(cv):
    camp(cv, 44)
    cv.line([(200, 900), (700, 960), (1200, 900), (1750, 950)], w=34, c=(110, 116, 130))
    team(cv, "r", 250, 3, dx=170, h=380, gy=880, face=-1, mouth="flat", brows="worried")
    team(cv, "e", 1330, 3, dx=170, h=380, gy=880, mouth="flat", brows="worried")

@scene
def s45(cv):
    camp(cv, 45)
    tank(cv, 900, 990, s=1.1, plug=True)
    kid(cv, 1310, "r", h=420, face=-1, mouth="smile", arms=((10, -20), (100, 85)))
    kid(cv, 1490, "e", h=420, face=-1, mouth="smile", arms=((10, -20), (100, 85)))
    kid(cv, 420, "r", h=420, mouth="smile")
    kid(cv, 250, "e", h=420, mouth="smile")

@scene
def s46(cv):
    camp(cv, 46)
    tank(cv, 820, 990, s=1.1, water=True)
    team(cv, "r", 1220, 2, dx=170, face=-1, mouth="grin", **UP)
    team(cv, "e", 1560, 2, dx=170, face=-1, mouth="grin", **UP)
    team(cv, "e", 200, 2, dx=180, mouth="grin", **UP)

@scene
def s47(cv):
    camp(cv, 47, night=True)
    versus(cv, mouth="o", arms=((-10, -40), (100, 85)))
    cv.rrect(760, 320, 1160, 440, 30, fill=(250, 248, 240), w=6)
    for k in range(3):
        cv.rect(800 + k * 120, 345, 890 + k * 120, 415, fill=GREEN2 if k == 0 else (200, 200, 200), w=4)


# ---------- الفصل السابع ----------
@scene
def s48(cv):
    room(cv, floor_y=FY, seed=48, wall0=(40, 40, 58), wall1=(76, 70, 90))
    cv.rect(560, 220, 1360, 680, fill=(236, 236, 226), w=12)
    cv.rect(580, 560, 1340, 660, fill=(80, 150, 200), out=None)
    cv.ell(960, 560, 210, 50, fill=(216, 180, 110), w=5)
    cv.line([(900, 540), (880, 400)], w=18, c=(110, 80, 50))
    for a in (-150, -90, -30):
        cv.oline([(880, 400), pt(880, 400, a, 110)], w=20, c=(70, 140, 80), ow=3)
    cv.line([(1040, 500), (1090, 560)], w=18, c=RED2)
    cv.line([(1090, 500), (1040, 560)], w=18, c=RED2)
    man(cv, 300, STAFF, h=600, arms=((-20, -40), (100, 85)), mouth="grin")
    money(cv, 1620, 480, 1.3)
    money(cv, 1660, 580, 1.3)

@scene
def s49(cv):
    camp(cv, 49)
    cv.rot_rect(960, 820, 220, 150, 0, (120, 90, 60), OUT, 6)
    text(cv, 960, 820, "$", 90, color=GOLD)
    kid(cv, 620, "r", h=500, mouth="smile", arms=((0, 10), (100, 85)))
    kid(cv, 1300, "e", h=500, face=-1, mouth="smile", arms=((0, 10), (100, 85)))
    money(cv, 790, 620)
    money(cv, 1130, 620)

@scene
def s50(cv):
    mountain_bg(cv, seed=50)
    truck(cv, 1000, 990, s=1.25)
    for k in range(3):
        cv.circle(1500 + k * 60, 540 - k * 70, 40 + k * 14, fill=(180, 180, 186, 190), out=None)
    kid(cv, 250, "r", h=440, mouth="o", brows="worried")
    kid(cv, 1730, "e", h=440, face=-1, mouth="o", brows="worried")

@scene
def s51(cv):
    camp(cv, 51)
    rope(cv, 300, 800, 1650, 800)
    kid(cv, 760, "r", h=500, mouth="o", brows="raised", arms=((10, -20), (100, 85)))
    kid(cv, 1160, "e", h=500, face=-1, mouth="o", brows="raised", arms=((10, -20), (100, 85)))
    cv.glow(960, 800, 260, (255, 230, 140), 130)

@scene
def s52(cv):
    mountain_bg(cv, seed=52)
    truck(cv, 1450, 990, s=0.9)
    rope(cv, 120, 790, 1140, 830)
    for i, x in enumerate((200, 380, 560, 740, 920)):
        kid(cv, x, "r" if i % 2 == 0 else "e", h=420, face=1, mouth="grin", arms=((30, 10), (20, 0)), legs=((60, 80), (120, 100)))

@scene
def s53(cv):
    camp(cv, 53)
    for i, x in enumerate((250, 480, 720, 960, 1200, 1440, 1680)):
        kid(cv, x, "r" if i % 2 == 0 else "e", h=440, face=1 if i % 2 == 0 else -1, mouth="grin")
    cv.circle(960, 320, 60, fill=(250, 250, 250), w=6)

@scene
def s54(cv):
    camp(cv, 54)
    bus(cv, 960, 990, s=1.15, faces=(RAT, EAG, RAT, EAG, RAT))

@scene
def s55(cv):
    hall(cv, 55)
    for i, x in enumerate((420, 660, 900, 1140, 1380, 1620)):
        kid(cv, x, "r" if i % 2 == 0 else "e", h=460, mouth="grin", face=1)
    long_table(cv, 300, 1760)
    for x in (430, 670, 910, 1150, 1390, 1630):
        milk(cv, x + 90, 840, 0.9)
    money(cv, 200, 640, 1.3)


# ---------- الفصل الثامن ----------
@scene
def s56(cv):
    room(cv, floor_y=FY, seed=56, wall0=(80, 90, 80), wall1=(130, 140, 120))
    for k, c in enumerate((RAT, EAG, GOLD, (110, 140, 90))):
        cv.rect(690, 880 - k * 90, 1230, 970 - k * 90, fill=c, w=6)
    text(cv, 960, 655, "PSYCHOLOGY", 56, color=(40, 34, 30))
    qmark(cv, 1500, 450, 220)

@scene
def s57(cv):
    archive(cv, 57)
    o, head, r = man(cv, 960, PERRYW, h=700, face=1, arms=((10, -30), (30, 0)), mouth="o", brows="raised")
    long_hair(cv, head, r, color=(110, 70, 40))
    folder(cv, 1100, 560, 1400, 760, label="SHERIF")

@scene
def s58(cv):
    day_sky(cv, ground=FY, sun=(250, 180))
    cabin(cv, 560, 880, s=1.1, color=(140, 130, 90))
    cabin(cv, 1360, 880, s=1.1, color=(140, 130, 90))
    pines(cv, xs=(100, 960, 1820))
    stamp(cv, 960, 360, "1953", size=110)

@scene
def s59(cv):
    camp(cv, 59)
    fire(cv, 960, 980, 0.9)
    for i, x in enumerate((420, 650, 1270, 1500)):
        kid(cv, x, None, h=450, face=1 if x < 960 else -1, mouth="grin")
    heart(cv, 960, 420, s=1.2)

@scene
def s60(cv):
    camp(cv, 60, night=True)
    cv.poly([(1000, 940), (1240, 780), (1560, 900), (1620, 990), (980, 1000)], fill=(190, 160, 110), w=7)
    cv.line([(1100, 760), (1400, 1000)], w=14, c=(110, 80, 50))
    man(cv, 1760, STAFF, h=540, face=-1, arms=((200, 190), (100, 85)), mouth="flat", brows="worried")
    team(cv, None, 230, 4, dx=180, mouth="o", brows="worried")

@scene
def s61(cv):
    camp(cv, 61)
    man(cv, 1560, STAFF, h=640, face=-1, mouth="o", brows="worried", sweat=True)
    man(cv, 1780, SHERIF, h=640, face=-1, mouth="flat", brows="worried")
    team(cv, None, 260, 5, dx=190, h=440, mouth="flat", brows="raised", arms=((-10, -30), (100, 85)))

@scene
def s62(cv):
    camp(cv, 63)
    cv.rect(930, 300, 990, 1060, fill=(120, 116, 110), w=6)
    team(cv, "r", 250, 3, dx=190, mouth="smile")
    team(cv, "e", 1290, 3, dx=190, face=-1, mouth="smile")

@scene
def s63(cv):
    camp(cv, 64, night=True)
    man(cv, 960, STAFF, h=720, face=0, arms=((-160, -130), (-20, -50)), mouth="grin")
    strings(cv, [(360, 700), (560, 700), (1360, 700), (1560, 700)], 200, 960)
    kid(cv, 360, "r", h=420, mouth="o", brows="worried")
    kid(cv, 560, "r", h=420, mouth="o", brows="worried")
    kid(cv, 1360, "e", h=420, face=-1, mouth="o", brows="worried")
    kid(cv, 1560, "e", h=420, face=-1, mouth="o", brows="worried")


# ---------- الخاتمة ----------
@scene
def s64(cv):
    camp(cv, 65)
    flag(cv, 300, 990, "r", s=1.2)
    flag(cv, 1400, 990, "e", s=1.2)
    cup(cv, 960, 940, s=1.6)

@scene
def s65(cv):
    camp(cv, 66)
    rope(cv, 200, 820, 1720, 820)
    for i, x in enumerate((330, 560, 790, 1130, 1360, 1590)):
        kid(cv, x, "r" if i % 2 == 0 else "e", h=430, mouth="grin", face=1 if x < 960 else -1, arms=((10, -10), (20, 0)))
    heart(cv, 960, 420, s=1.1)

@scene
def s66(cv):
    camp(cv, 67, night=True)
    fire(cv, 960, 970, 1.1)
    kid(cv, 620, "r", h=520, mouth="smile", face=1, sit=False)
    kid(cv, 1300, "e", h=520, mouth="smile", face=-1)
    heart(cv, 960, 380, s=1.3)

@scene
def s67(cv):
    room(cv, floor_y=FY, seed=68, wall0=(70, 56, 80), wall1=(120, 96, 120))
    flag(cv, 1350, 990, "r", s=1.1)
    man(cv, 560, dict(glasses=True, scarf=True, coat=(150, 108, 76)), h=760, face=1, arms=((-30, -70), (100, 85)), mouth="o", brows="raised")
    qmark(cv, 1050, 420, 260)

@scene
def s68(cv):
    room(cv, floor_y=FY, seed=69, wall0=(70, 56, 80), wall1=(120, 96, 120))
    cv.glow(960, 500, 700, (255, 200, 150), 100)
    man(cv, 960, dict(glasses=True, scarf=True, coat=(150, 108, 76)), h=720, face=0, arms=((-140, -100), (80, 90)), mouth="grin", brows="raised")
    subscribe_button(cv, 390, 560, s=1.3)
    bell(cv, 1520, 560, s=1.6)
    like_icon(cv, 390, 800, s=0.6)


def render(n):
    cv = Canvas()
    f = SC[n]
    f(cv)
    cv.save(f"scene_{n:02d}.png")


def preview(nums, path="preview_scenes.png", cols=7):
    g = Image.new("RGB", (320 * cols, 180 * ((len(nums) + cols - 1) // cols)), "white")
    for k, n in enumerate(nums):
        g.paste(Image.open(f"images/scene_{n:02d}.png").resize((320, 180)), ((k % cols) * 320, (k // cols) * 180))
    g.save(path)
