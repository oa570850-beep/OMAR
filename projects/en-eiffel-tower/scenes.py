"""Scenes of the English Short "He Sold the Eiffel Tower" (vertical): hook s00 and scenes 1-11."""
from lib import *  # noqa

LUSTIG = dict(glasses=False, scarf=False, mustache=True, tophat=True, coat=(46, 44, 56), long_coat=True)
POISSON = dict(glasses=True, scarf=False, coat=(130, 96, 70))
DEALER = dict(glasses=False, scarf=False, coat=(96, 104, 92))
IRON = (120, 96, 80)
RUST = (176, 92, 48)
PAPER2 = (250, 244, 226)
RED_ = (210, 50, 50)


def eiffel(cv, cx, gy, h, color=IRON, rust=False, lit=False, seed=1):
    """The Eiffel Tower: four curved legs with an arch, three platforms, lattice and a spire."""
    s = h / 1000
    if lit:
        cv.glow(cx, gy - 450 * s, 520 * s, (255, 210, 120), 120)
    lo = [(cx - 300 * s, gy), (cx - 190 * s, gy - 230 * s), (cx - 110 * s, gy - 420 * s), (cx - 50 * s, gy - 700 * s), (cx - 18 * s, gy - 930 * s)]
    ro = [(2 * cx - x, y) for x, y in lo]
    body = lo + [(cx, gy - 1000 * s)] + ro[::-1]
    cv.poly(body, fill=color, w=6 * s + 2)
    # the arch under the first platform
    arch = [(cx - 180 * s + 360 * s * t / 40, gy - 150 * s * math.sin(math.pi * t / 40) ** 0.7) for t in range(41)]
    cv.poly([(cx - 200 * s, gy + 2)] + arch + [(cx + 200 * s, gy + 2)], fill=(0, 0, 0, 0), out=None)
    sky_hole = [(cx - 170 * s, gy)] + [(cx - 170 * s + 340 * s * t / 40, gy - 140 * s * math.sin(math.pi * t / 40) ** 0.7) for t in range(41)] + [(cx + 170 * s, gy)]
    cv.poly(sky_hole, fill=(255, 255, 255, 60), w=5 * s + 1)
    lat = tuple(max(0, c - 40) for c in color)
    for k in range(14):  # lattice
        y0 = gy - 160 * s - k * 55 * s
        f0 = 1 - (k * 55 + 160) / 1000
        f1 = 1 - ((k + 1) * 55 + 160) / 1000
        w0, w1 = 300 * s * f0 ** 1.6, 300 * s * f1 ** 1.6
        cv.line([(cx - w0, y0), (cx + w1, y0 - 55 * s)], w=2.5 * s + 1, c=lat)
        cv.line([(cx + w0, y0), (cx - w1, y0 - 55 * s)], w=2.5 * s + 1, c=lat)
    for y, w in ((230, 230), (420, 140), (700, 72)):  # platforms
        cv.rect(cx - w * s, gy - y * s - 18 * s, cx + w * s, gy - y * s + 8 * s, fill=tuple(max(0, c - 25) for c in color), w=4 * s + 1)
    cv.line([(cx, gy - 1000 * s), (cx, gy - 1090 * s)], w=6 * s + 1)
    if rust:
        rnd = random.Random(seed)
        for _ in range(18):
            t = rnd.uniform(0.05, 0.75)
            y = gy - t * 1000 * s
            half = 280 * s * (1 - t) ** 1.5 + 20 * s
            cv.ell(cx + rnd.uniform(-half, half), y, rnd.uniform(14, 30) * s, rnd.uniform(9, 18) * s, fill=(*RUST, 200), out=None)
    if lit:
        for y, w in ((230, 230), (420, 140), (700, 72)):
            for k in range(7):
                cv.circle(cx - w * s + k * 2 * w * s / 6, gy - y * s - 5 * s, 5 * s + 1, fill=(255, 236, 160), out=None)


def coin(cv, x, y, r=34):
    cv.circle(x, y, r, fill=GOLD, w=4)
    cv.circle(x, y, r * 0.65, fill=None, out=(200, 150, 60), w=3)


def bulb(cv, x, y, s=1.0):
    cv.glow(x, y, 200 * s, (255, 236, 150), 150)
    cv.circle(x, y, 70 * s, fill=(255, 236, 140), w=5 * s)
    cv.rect(x - 32 * s, y + 60 * s, x + 32 * s, y + 110 * s, fill=(170, 170, 176), w=4 * s)
    for a in range(0, 360, 45):
        cv.line([pt(x, y, a, 100 * s), pt(x, y, a, 140 * s)], w=7 * s, c=(255, 220, 100))


def paris_night(cv, seed=1):
    night_sky(cv, ground=FLOOR, moon=(880, 230), seed=seed)
    rnd = random.Random(seed)
    for k in range(9):  # rooftops
        x0 = k * 130 - 30
        top = FLOOR - rnd.randint(120, 300)
        cv.rect(x0, top, x0 + 125, FLOOR, fill=(36, 38, 56), out=None)
        for j in range(3):
            if rnd.random() < 0.6:
                cv.rect(x0 + 20 + j * 34, top + 40, x0 + 40 + j * 34, top + 70, fill=(255, 220, 140, 200), out=None)


def hotel_room(cv, seed=1):
    room(cv, floor_y=FLOOR, seed=seed, wall0=(120, 40, 50), wall1=(170, 80, 80), floor0=(120, 80, 60), floor1=(70, 44, 36))
    cv.glow(540, 330, 330, (255, 220, 150), 120)
    for k in range(5):  # chandelier
        cv.line([(540, 120), (420 + k * 60, 300)], w=3, c=(220, 190, 110))
        cv.circle(420 + k * 60, 310, 16, fill=(255, 236, 170), w=3)


def s00():  # hook: glowing tower and grinning Lustig
    cv = Canvas()
    paris_night(cv, seed=2)
    eiffel(cv, 540, FLOOR + 40, 1150, lit=True)
    o, head, r = character(cv, 470, 2240, h=1250, face=0, arms=((100, 95), (20, -30)), brows="raised", mouth="grin", wink=True, **LUSTIG)
    money_bag(cv, 830, 1560, s=1.2)
    cv.save("scene_00.png", vig=0.5)


def s01():  # follow us
    cv = Canvas()
    follow_end(cv, seed=6)
    cv.save("scene_01.png", vig=0.45)


def s02():  # Paris 1925, rusting tower, money falling
    cv = Canvas()
    day_sky(cv, ground=FLOOR, sun=(860, 300))
    eiffel(cv, 540, FLOOR + 30, 1080, rust=True, seed=3)
    for k, (x, y) in enumerate(((180, 1250), (260, 1400), (860, 1300), (940, 1460), (150, 1560), (900, 1620))):
        coin(cv, x, y, 38 - k * 2)
    cv.save("scene_02.png")


def s03():  # Lustig reads the newspaper and gets the idea
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=4, wall0=(70, 66, 84), wall1=(120, 112, 130))
    bulb(cv, 540, 330, s=1.0)
    o, head, r = character(cv, 540, 1840, h=1050, face=0, arms=((140, 60), (40, 120)), brows="raised", mouth="grin", **LUSTIG)
    newspaper(cv, 330, 1080, 750, 1380, ang=-4, seed=2)
    eiffel(cv, 450, 1330, 200, color=(80, 80, 86))
    cv.save("scene_03.png")


def s04():  # forging government papers
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=5, wall0=(90, 80, 64), wall1=(140, 126, 100))
    oil_lamp(cv, 170, 1180)
    character(cv, 540, 1800, h=950, face=0, arms=((150, 60), (30, 110)), brows="neutral", mouth="smile", **LUSTIG)
    table_desk(cv, 100, 980, 1300, 1700)
    cv.rot_rect(400, 1230, 300, 150, -4, fill=PAPER2, lw=5)
    cv.rot_rect(700, 1235, 300, 150, 3, fill=PAPER2, lw=5)
    stamp(cv, 400, 1230, "OFFICIAL", 34, color=RED_, ang=-8)
    stamp(cv, 700, 1235, "PARIS", 40, color=(40, 80, 170), ang=6)
    cv.save("scene_04.png")


def s05():  # secret meeting in the hotel
    cv = Canvas()
    hotel_room(cv, seed=6)
    for x, c in ((150, (96, 104, 92)), (930, (110, 90, 110))):
        character(cv, x, 1700, h=760, face=1 if x < 540 else -1, arms=((100, 95), (80, 85)), mouth="o", brows="raised", **dict(DEALER, coat=c))
    o, head, r = character(cv, 540, 1720, h=900, face=0, arms=((-140, -40), (80, 85)), mouth="smile", brows="raised", **LUSTIG)
    table_desk(cv, 180, 900, 1420, 1720, color=(110, 70, 50))
    folder(cv, 330, 1260, 750, 1420, label="TOP SECRET")
    cv.save("scene_05.png")


def s06():  # Poisson pays
    cv = Canvas()
    hotel_room(cv, seed=7)
    character(cv, 300, 1800, h=950, face=1, arms=((-10, -10), (110, 85)), mouth="smile", brows="raised", **POISSON)
    character(cv, 800, 1800, h=1000, face=-1, arms=((190, 190), (70, 85)), mouth="grin", wink=True, **LUSTIG)
    money_bag(cv, 560, 1180, s=1.1)
    coin(cv, 620, 1330, 30)
    cv.save("scene_06.png")


def s07():  # flees with the money
    cv = Canvas()
    night_sky(cv, ground=FLOOR, moon=(840, 260), seed=7)
    eiffel(cv, 220, FLOOR, 520, color=(60, 60, 76))
    for k in range(6):
        cv.line([(60 + k * 60, 1560 + k * 22), (260 + k * 60, 1560 + k * 22)], w=6, c=(200, 200, 210, 120))
    car(cv, 640, 1700, s=1.3, color=(40, 40, 46), face=1)
    money_bag(cv, 560, 1340, s=0.7)
    money_bag(cv, 700, 1350, s=0.6)
    cv.save("scene_07.png", vig=0.5)


def s08():  # Poisson too embarrassed
    cv = Canvas()
    dark_bg(cv, (70, 40, 50), (30, 20, 26))
    o, head, r = character(cv, 540, 1840, h=1150, face=0, arms=((-120, -60), (-60, -120)), brows="worried", mouth="flat", sweat=True, **POISSON)
    hx, hy = head
    cv.ell(hx - 0.5 * r, hy + 0.35 * r, 0.28 * r, 0.16 * r, fill=(240, 110, 110, 180), out=None)
    cv.ell(hx + 0.5 * r, hy + 0.35 * r, 0.28 * r, 0.16 * r, fill=(240, 110, 110, 180), out=None)
    police(cv, 900, 1500, h=420, face=-1)
    no_sign(cv, 900, 1220, 120)
    cv.save("scene_08.png", vig=0.5)


def s09():  # back again
    cv = Canvas()
    day_sky(cv, ground=FLOOR, sun=(200, 260))
    eiffel(cv, 700, FLOOR + 20, 980)
    character(cv, 330, 1820, h=1000, face=1, arms=((-150, -100), (80, 85)), mouth="grin", brows="raised", **LUSTIG)
    cv.circle(820, 1580, 120, fill=RED_, w=6)
    text(cv, 820, 1585, "2X", 110, color=(255, 255, 255))
    cv.save("scene_09.png")


def s10():  # police, Lustig escapes
    cv = Canvas()
    paris_night(cv, seed=9)
    eiffel(cv, 820, FLOOR, 640, color=(70, 70, 86))
    police(cv, 760, 1800, h=880, face=-1, arms=((150, 160), (30, 60)), legs=((60, 110), (130, 80)), mouth="o", brows="worried")
    character(cv, 230, 1800, h=880, face=-1, arms=((40, 20), (150, 160)), legs=((60, 110), (130, 80)), mouth="grin", **LUSTIG)
    question(cv, 760, 760, 130)
    cv.save("scene_10.png", vig=0.5)


def s11():  # follow for more
    cv = Canvas()
    follow_end(cv, seed=8)
    cv.save("scene_11.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11]
