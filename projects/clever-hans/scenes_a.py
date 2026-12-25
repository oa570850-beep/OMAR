"""مشاهد «هانز الذكي»: الافتتاح s00 ثم المشاهد بترتيب make_script.SC. أعلى ١٧٠ بكسل للعناوين."""
from lib import *  # noqa

SC = []


def scene(f):
    SC.append(f)
    return f


def man(cv, x, look, gy=990, h=600, face=1, **kw):
    return character(cv, x, gy, h=h, face=face, **dict(look, **kw))


def kid(cv, x, gy=990, h=420, face=1, **kw):
    return character(cv, x, gy, h=h, face=face, **dict(BOYK, **kw))


def lady(cv, x, **kw):
    o, head, r = man(cv, x, LADY, **kw)
    long_hair(cv, head, r, color=(110, 60, 40))


def crowd(cv, xs=(120, 250, 380, 1540, 1670, 1800), y=900):
    for k, x in enumerate(xs):
        mini_person(cv, x, y + (k % 2) * 30, s=1.7, color=[(90, 100, 140), (140, 90, 80), (90, 120, 90)][k % 3])


def qm(cv, x, y, s=220):
    question(cv, x, y, s, c=GOLD)


def cross(cv, x, y, r=90):
    cv.line([(x - r, y - r), (x + r, y + r)], w=30, c=RED2)
    cv.line([(x + r, y - r), (x - r, y + r)], w=30, c=RED2)


def check(cv, x, y, r=90):
    cv.line([(x - r, y), (x - r * 0.3, y + r * 0.7), (x + r, y - r * 0.6)], w=30, c=GREEN2)


def papers(cv, x, y, a=-8):
    cv.rot_rect(x, y, 420, 540, a, (240, 236, 224), OUT, 6)
    text(cv, x, y - 200, "THE TIMES", 56, color=(30, 30, 34))
    for k in range(9):
        cv.line([(x - 160, y - 130 + k * 42), (x + 160, y - 130 + k * 42 - 6)], w=8, c=(150, 146, 136))


def rat(cv, x, y, s=1.0, c=(190, 190, 200), face=1):
    t = CLOCK["t"]
    cv.line([(x - face * 60 * s, y), (x - face * 120 * s, y - 20 * s + 10 * math.sin(t * 5)), (x - face * 160 * s, y + 4)], w=8 * s, c=(220, 150, 150))
    cv.ell(x, y, 75 * s, 42 * s, fill=c, w=5)
    cv.circle(x + face * 70 * s, y - 14 * s, 30 * s, fill=c, w=5)
    cv.circle(x + face * 62 * s, y - 46 * s, 16 * s, fill=(230, 170, 170), w=4)
    cv.circle(x + face * 82 * s, y - 20 * s, 5 * s, fill=OUT, out=None)


def maze(cv, x, y):
    cv.rect(x - 330, y - 170, x + 330, y + 170, fill=(214, 186, 140), w=10)
    for a, b in (((-230, -170), (-230, 60)), ((-90, -60), (-90, 170)), ((60, -170), (60, 40)), ((200, -40), (200, 170)), ((-90, -60), (20, -60))):
        cv.line([(x + a[0], y + a[1]), (x + b[0], y + b[1])], w=14, c=(120, 90, 60))


def eye_line(cv, a, b):
    for k in range(0, 10, 2):
        cv.line([(a[0] + (b[0] - a[0]) * k / 10, a[1] + (b[1] - a[1]) * k / 10),
                 (a[0] + (b[0] - a[0]) * (k + 1) / 10, a[1] + (b[1] - a[1]) * (k + 1) / 10)], w=10, c=GOLD)


UP = dict(arms=((-150, -110), (-30, -70)))


@scene
def s00(cv):
    courtyard(cv)
    horse(cv, 760, 1070, s=1.5, tap=True)
    man(cv, 1580, VON, gy=1090, h=780, face=-1, mouth="o", brows="raised")
    qm(cv, 330, 420, 260)


# 0 المقدمة
@scene
def s01(cv):
    courtyard(cv); crowd(cv); horse(cv, 930, 990)

@scene
def s02(cv):
    courtyard(cv); horse(cv, 1100, 990, face=-1, tap=5); man(cv, 420, VON, mouth="smile"); counter(cv, 900, 300, 5)

@scene
def s03(cv):
    courtyard(cv); horse(cv, 960, 970, s=0.85)
    lady(cv, 320, mouth="o", brows="raised"); man(cv, 1680, GENT, face=-1, mouth="o"); kid(cv, 1430, face=-1, mouth="grin")

@scene
def s04(cv):
    courtyard(cv); horse(cv, 960, 1000, s=1.1); crowd(cv); qm(cv, 1420, 380)

# 1
@scene
def s05(cv):
    study(cv, 2); man(cv, 700, VON, h=740, face=0, mouth="smile"); horse(cv, 1180, 990, s=0.55)

@scene
def s06(cv):
    study(cv, 3); board(cv, 820, 480, "١"); man(cv, 300, VON, arms=((-10, -30), (100, 85))); horse(cv, 1330, 990, s=0.85, face=-1)

@scene
def s07(cv):
    study(cv, 4); man(cv, 480, VON, arms=((20, -10), (100, 85)), mouth="grin")
    cv.poly([(700, 600), (850, 570), (720, 640)], fill=(240, 140, 40), w=5); horse(cv, 1150, 990, s=0.9, face=-1)

@scene
def s08(cv):
    courtyard(cv); horse(cv, 960, 990, s=1.1, tap=7); counter(cv, 620, 360, 7); check(cv, 1500, 400)

@scene
def s09(cv):
    courtyard(cv); man(cv, 380, VON); horse(cv, 1150, 990, face=-1, tap=True)
    cv.circle(960, 330, 120, fill=(250, 248, 240), w=10); cv.line([(960, 330), (960, 250)], w=10); cv.line([(960, 330), (1025, 350)], w=12)

@scene
def s10(cv):
    courtyard(cv); man(cv, 500, VON, h=660, arms=((-20, -50), (100, 85))); man(cv, 1450, GENT, h=620, face=-1, brows="raised")
    card_(cv, 960, 480, "٠", 260, 260); cross(cv, 960, 480, 110)

# 2
@scene
def s11(cv):
    courtyard(cv); crowd(cv, (700, 830, 960, 1090, 1220), 820)
    lady(cv, 420, mouth="smile"); man(cv, 1500, GENT, face=-1)

@scene
def s12(cv):
    dark_bg(cv, (30, 36, 56), (70, 64, 86)); papers(cv, 620, 640, -10); papers(cv, 1300, 660, 8)

@scene
def s13(cv):
    courtyard(cv); man(cv, 480, GENT, arms=((-30, -60), (100, 85))); lady(cv, 1450, face=-1, mouth="grin"); horse(cv, 930, 920, s=0.6)

@scene
def s14(cv):
    courtyard(cv); horse(cv, 1050, 990, face=-1, tap=True); kid(cv, 420, h=520, mouth="smile"); crowd(cv, (1600, 1730, 1840), 900); counter(cv, 800, 320, 2, 1.2)

@scene
def s15(cv):
    courtyard(cv); man(cv, 560, GENT, brows="worried", mouth="flat"); lady(cv, 1360, face=-1); horse(cv, 960, 900, s=0.55)

@scene
def s16(cv):
    courtyard(cv); horse(cv, 960, 970, s=0.8); crowd(cv); qm(cv, 560, 420); check(cv, 1420, 420)

# 3
@scene
def s17(cv):
    lab(cv, 5); man(cv, 960, STU, h=720, face=0)
    for x in (380, 560, 1360, 1540): mini_person(cv, x, 930, s=2.4, color=(100, 100, 130))

@scene
def s18(cv):
    courtyard(cv); man(cv, 420, STU); man(cv, 1500, CIRC, face=-1, mouth="grin"); horse(cv, 960, 930, s=0.65)

@scene
def s19(cv):
    courtyard(cv); man(cv, 360, STU, arms=((-10, -30), (100, 85))); man(cv, 1580, VON, face=-1, mouth="smile"); horse(cv, 900, 970, s=0.85, tap=True)

@scene
def s20(cv):
    courtyard(cv); man(cv, 340, STU); man(cv, 700, CIRC); horse(cv, 1340, 990, face=-1, tap=True); counter(cv, 1050, 320, 4)

@scene
def s21(cv):
    courtyard(cv); man(cv, 420, STU); man(cv, 1520, VON, face=-1, mouth="grin", arms=((-160, -130), (-20, -50))); horse(cv, 930, 930, s=0.65)

@scene
def s22(cv):
    lab(cv, 6); man(cv, 640, STU, h=700, mouth="flat", brows="worried", arms=((40, -70), (100, 85))); man(cv, 1350, PFU, h=600, face=-1)

# 4
@scene
def s23(cv):
    lab(cv, 7); man(cv, 620, PFU, h=660); man(cv, 1350, STU, h=700, face=-1, brows="raised")

@scene
def s24(cv):
    study(cv, 8); man(cv, 620, PFU, h=680, arms=((-20, -60), (100, 85)), brows="raised"); qm(cv, 1100, 450, 300)

@scene
def s25(cv):
    courtyard(cv); man(cv, 420, PFU, arms=((-10, -20), (100, 85))); man(cv, 1620, VON, face=-1); horse(cv, 1080, 990, s=0.85, face=-1); card_(cv, 660, 560)

@scene
def s26(cv):
    courtyard(cv); man(cv, 420, VON, mouth="o", brows="worried"); horse(cv, 1180, 990, face=-1, tap=True); counter(cv, 850, 320, 9, 2.6); cross(cv, 1700, 400)

@scene
def s27(cv):
    courtyard(cv); man(cv, 420, PFU, arms=((-10, -20), (100, 85))); horse(cv, 1180, 990, face=-1, tap=4); card_(cv, 660, 560, "٤"); counter(cv, 880, 310, 4); check(cv, 1700, 400)

@scene
def s28(cv):
    lab(cv, 9); man(cv, 600, PFU, h=640, arms=((-20, -50), (100, 85))); man(cv, 1350, STU, h=680, face=-1, mouth="o", brows="raised")

# 5
@scene
def s29(cv):
    courtyard(cv); man(cv, 420, PFU, arms=((-10, -10), (100, 85))); man(cv, 1640, VON, face=-1, brows="worried"); horse(cv, 1050, 990, face=-1, blind=True)

@scene
def s30(cv):
    courtyard(cv); horse(cv, 860, 990, s=1.25, blind=True, head=-0.8); man(cv, 1560, PFU, face=-1, mouth="o", brows="worried")

@scene
def s31(cv):
    courtyard(cv); man(cv, 420, PFU); man(cv, 1620, VON, face=-1, mouth="flat"); horse(cv, 1030, 990, face=-1, blind=True, tap=True); cross(cv, 960, 310)

@scene
def s32(cv):
    study(cv, 10); man(cv, 560, PFU, h=620, sit=False, arms=((30, 0), (60, 20)))
    for k in range(5): cv.rot_rect(960 + k * 28, 800 - k * 46, 340, 80, (-1) ** k * 5, (245, 241, 230), OUT, 5)

@scene
def s33(cv):
    lab(cv, 11); man(cv, 520, PFU, h=640, arms=((-10, -40), (100, 85))); man(cv, 1420, STU, h=680, face=-1); qm(cv, 960, 420, 240)

# 6
@scene
def s34(cv):
    courtyard(cv); man(cv, 330, PFU, brows="raised"); man(cv, 1560, VON, face=-1); horse(cv, 960, 990, s=0.8, tap=True); eye_line(cv, (400, 500), (1500, 470))

@scene
def s35(cv):
    lab(cv, 12); man(cv, 560, PFU, h=640, arms=((-10, -20), (100, 85))); man(cv, 1320, VON, h=680, face=-1, mouth="o", brows="raised")

@scene
def s36(cv):
    courtyard(cv); man(cv, 430, PFU, arms=((-20, -50), (100, 85))); man(cv, 1550, VON, h=640, face=-1); horse(cv, 900, 990, s=0.8, tap=True);
    cv.arrow(1760, 620, 1760, 380, c=GOLD, w=18, head=50)

@scene
def s37(cv):
    courtyard(cv); man(cv, 1520, VON, h=760, face=-1); horse(cv, 720, 990, tap=False)
    cv.circle(1520, 380, 190, fill=None, out=GOLD, w=16)

@scene
def s38(cv):
    lab(cv, 13); man(cv, 560, PFU, h=640, mouth="grin", arms=((-20, -60), (100, 85))); man(cv, 1380, STU, h=680, face=-1, mouth="o", brows="raised"); horse(cv, 970, 800, s=0.4)

@scene
def s39(cv):
    courtyard(cv); man(cv, 460, VON, mouth="smile"); horse(cv, 1220, 990, face=-1); eye_line(cv, (860, 520), (560, 480))

# 7
@scene
def s40(cv):
    study(cv, 14); man(cv, 520, PFU, h=600, sit=True, gy=930, arms=((10, 0), (30, 10))); man(cv, 1400, GENT, h=600, sit=True, gy=930, face=-1)
    table_desk(cv, 640, 1280, 760, 1010)

@scene
def s41(cv):
    study(cv, 15); man(cv, 560, PFU, h=600, sit=True, gy=930, arms=((15 + 20 * abs(math.sin(CLOCK["t"] * 7)), 0), (30, 10)), brows="raised")
    man(cv, 1380, GENT, h=600, sit=True, gy=930, face=-1, mouth="flat"); table_desk(cv, 640, 1280, 760, 1010); counter(cv, 960, 420, 7, 1.7)

@scene
def s42(cv):
    study(cv, 16); man(cv, 560, PFU, h=640, mouth="grin", arms=((-10, -30), (100, 85))); man(cv, 1360, GENT, h=660, face=-1, mouth="o", brows="raised")
    card_(cv, 960, 420, "٧", 220, 260)

@scene
def s43(cv):
    lab(cv, 17); man(cv, 420, PFU, h=640)
    for x in (900, 1120, 1340, 1560): man(cv, x, GENT, h=500, face=-1, mouth="flat", brows="worried")

@scene
def s44(cv):
    lab(cv, 18); man(cv, 800, PFU, h=760, face=0, brows="worried", mouth="flat", arms=((140, 60), (40, 120))); qm(cv, 1400, 480, 260)

# 8
@scene
def s45(cv):
    courtyard(cv); man(cv, 560, VON, h=680, brows="worried", arms=((-30, -70), (100, 85)), mouth="o"); man(cv, 1360, PFU, h=620, face=-1, brows="worried", mouth="flat"); horse(cv, 970, 850, s=0.45)

@scene
def s46(cv):
    courtyard(cv); man(cv, 420, VON, h=640, **UP); horse(cv, 1040, 990, s=0.95, tap=True); crowd(cv, (1520, 1650, 1780), 900)

@scene
def s47(cv):
    night_sky(cv, ground=800, moon=(1500, 260), seed=4); horse(cv, 1050, 1000, head=1.6)
    cv.rrect(440, 700, 660, 990, 90, fill=(150, 150, 160), w=7); text(cv, 550, 830, "١٩٠٩", 70, color=(40, 40, 46))

@scene
def s48(cv):
    study(cv, 19); man(cv, 520, PFU, h=640, arms=((10, -30), (100, 85)), mouth="smile")
    cv.rrect(860, 420, 1260, 900, 20, fill=(130, 60, 50), w=10); text(cv, 1060, 580, "هانز", 110, color=(250, 226, 160)); text(cv, 1060, 760, "١٩٠٧", 80, color=(250, 226, 160))

@scene
def s49(cv):
    dark_bg(cv, (20, 28, 48), (60, 50, 70)); horse(cv, 900, 960, s=1.3); text(cv, 960, 250, "Clever Hans", 100, color=GOLD)

# 9
@scene
def s50(cv):
    lab(cv, 20); man(cv, 760, STU, h=720, mouth="flat", brows="raised", arms=((40, -70), (100, 85))); qm(cv, 1330, 430, 280)

@scene
def s51(cv):
    lab(cv, 21); man(cv, 280, GENT, h=580, arms=((10, -10), (100, 85))); maze(cv, 1100, 640); rat(cv, 950, 700, 1.0); rat(cv, 1300, 560, 1.0, face=-1)
    card_(cv, 850, 330, "ذكي", 240, 130); card_(cv, 1380, 330, "غبي", 240, 130)

@scene
def s52(cv):
    lab(cv, 22); maze(cv, 560, 620); maze(cv, 1360, 620)
    u = (CLOCK["t"] * 0.22) % 1
    rat(cv, 300 + 520 * u, 620 + 40 * math.sin(u * 9)); rat(cv, 1100 + 250 * u, 640, c=(150, 140, 130)); check(cv, 560, 330)

@scene
def s53(cv):
    room(cv, floor_y=800, seed=23, wall0=(150, 170, 150), wall1=(196, 210, 186)); board(cv, 960, 460, "أ ب ت", 130)
    lady(cv, 360, mouth="smile"); kid(cv, 1520, h=480, face=-1, mouth="grin")

@scene
def s54(cv):
    room(cv, floor_y=800, seed=24, wall0=(150, 170, 150), wall1=(196, 210, 186)); lady(cv, 600, mouth="grin", arms=((-10, -30), (100, 85))); kid(cv, 1220, h=520, face=-1, mouth="smile")
    for x in (1560, 1680, 1800): mini_person(cv, x, 940, s=1.8, color=(90, 120, 160))
    cv.arrow(1000, 520, 1000, 300, c=GREEN2, w=20, head=55)

@scene
def s55(cv):
    lab(cv, 25); man(cv, 420, dict(STU, coat=(236, 238, 244)), h=640, arms=((-10, -20), (100, 85))); man(cv, 1520, BOYK, h=560, face=-1)
    for x, c in ((860, (230, 80, 80)), (1100, (230, 80, 80))):
        cv.ell(x, 600, 90, 45, fill=(250, 250, 250), w=6); cv.chord([x - 90, 555, x, 645], 90, 270, fill=c, w=6)
    qm(cv, 980, 360, 170)

# 10
@scene
def s56(cv):
    night_sky(cv, ground=800, moon=(300, 240), seed=8); horse(cv, 930, 990, s=1.15); heart(cv, 1500, 450, s=1.4)

@scene
def s57(cv):
    dark_bg(cv, (26, 32, 52), (64, 54, 78)); man(cv, 960, dict(STU, coat=(120, 90, 150)), h=800, gy=1060, face=0, brows="raised", mouth="smile")
    for x in (330, 1590): mini_person(cv, x, 900, s=3.0, color=(90, 110, 140))
    eye_line(cv, (420, 640), (800, 520)); eye_line(cv, (1500, 640), (1120, 520))

@scene
def s58(cv):
    courtyard(cv); man(cv, 640, PFU, h=660, arms=((-10, -30), (100, 85))); horse(cv, 1300, 990, s=0.8, face=-1)

@scene
def s59(cv):
    study(cv, 26); man(cv, 620, dict(STU, coat=(150, 108, 76), scarf=True), h=700, arms=((-30, -70), (100, 85)), brows="raised"); qm(cv, 1100, 430, 280)

@scene
def s60(cv):
    study(cv, 27); cv.glow(960, 500, 700, (255, 200, 150), 100)
    man(cv, 960, dict(STU, coat=(150, 108, 76), scarf=True), h=700, face=0, arms=((-140, -100), (80, 90)), mouth="grin", brows="raised")
    subscribe_button(cv, 390, 560, s=1.3); bell(cv, 1520, 560, s=1.6); like_icon(cv, 390, 800, s=0.6)
