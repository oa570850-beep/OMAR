"""المشاهد ١٩–٤٠: الفصلان الثالث والرابع."""
from lib import *  # noqa


def lab_wall(cv, seed=1):
    room(cv, seed=seed, wall0=(70, 86, 96), wall1=(120, 140, 146), floor0=(120, 120, 118), floor1=(70, 70, 72))


def s19():  # ديمنت أمام لوح موجات النوم
    cv = Canvas()
    lab_wall(cv, 19)
    E.chalkboard(cv, 760, 150, 1720, 640)
    for row, amp, freq in ((0, 40, 0.5), (1, 70, 0.22), (2, 25, 1.1)):
        y = 260 + row * 140
        cv.line([(800 + i * 18, y + math.sin(i * freq) * amp * (0.6 + 0.4 * math.sin(i * 0.13))) for i in range(50)], w=5, c=CHALK)
    character(cv, 450, 1000, h=640, face=1, arms=((-20, -30), (100, 85)), hands=("point", "open"),
              mouth="smile", **DEMENT)
    cv.save("scene_19.png")


def s20():  # ديمنت يصافح بروس وراندي جالس متعب
    cv = Canvas()
    room(cv, seed=20)
    E.armchair(cv, 1300, 1700, 830, 1000)
    character(cv, 1500, 1000, h=560, face=-1, sit=True, arms=((120, 90), (70, 90)), brows="worried", mouth="flat", **RANDY)
    character(cv, 480, 1000, h=620, face=1, arms=((10, 0), (100, 85)), mouth="smile", **DEMENT)
    character(cv, 850, 1000, h=600, face=-1, arms=((170, 180), (80, 90)), mouth="smile", **BRUCE)
    cv.save("scene_20.png")


def s21():  # كلام مقطوع وحروف تتطاير
    cv = Canvas()
    room(cv, seed=21)
    o, head, r = character(cv, 600, 1000, h=640, face=1, arms=((60, 100), (110, 85)), brows="worried", mouth="o", **RANDY)
    bx, by = 1150, 300
    cv.rrect(bx - 330, by - 130, bx + 60, by + 130, 50, fill=(250, 248, 240), w=6)
    cv.poly([(bx - 300, by + 120), (bx - 380, by + 220), (bx - 230, by + 128)], fill=(250, 248, 240), w=6)
    text(cv, bx - 170, by, "كنتُ", 90)
    for k in range(3):
        cv.circle(bx - 40 + k * 30, by + 20, 8, fill=OUT, out=None)
    rnd = random.Random(3)
    for ch in "أقولُ إنّ":
        x, y = bx + rnd.uniform(120, 560), by + rnd.uniform(-180, 260)
        text(cv, x, y, ch, rnd.uniform(60, 110), color=(250, 248, 240, 200), stroke=3)
    cv.save("scene_21.png")


def s22():  # ريبة وعيون في الظلال
    cv = Canvas()
    night_room(cv, seed=22)
    rnd = random.Random(5)
    for _ in range(11):
        x, y = rnd.choice([rnd.uniform(80, 600), rnd.uniform(1320, 1840)]), rnd.uniform(100, 700)
        for dx in (-22, 22):
            cv.ell(x + dx, y, 18, 11, fill=(255, 240, 160), out=None)
            cv.circle(x + dx, y, 6, fill=OUT, out=None)
    character(cv, 960, 1000, h=640, face=-1, arms=((120, 160), (60, 100)), brows="angry", mouth="flat", look=(-1, 0), sweat=True, **RANDY)
    cv.save("scene_22.png", vig=0.8)


def s23():  # آلة فليبر
    cv = Canvas()
    night_room(cv, seed=23)
    cv.glow(1000, 450, 520, (255, 120, 200), 90)
    cv.poly([(760, 480), (1240, 480), (1280, 700), (720, 700)], fill=(60, 30, 80), w=6)
    cv.rect(780, 160, 1220, 470, fill=(40, 20, 60), w=6)
    cv.rect(810, 190, 1190, 440, fill=(250, 90, 160), w=4)
    text(cv, 1000, 315, "999", 70, color=(255, 255, 200), stroke=4)
    for x in (780, 1220):
        cv.line([(x, 700), (x + (40 if x < 1000 else -40), 1000)], w=18, c=(40, 30, 50))
    for x, y, c in ((880, 560, (255, 220, 80)), (1000, 600, (120, 220, 255)), (1120, 560, (255, 120, 120))):
        cv.ell(x, y, 34, 16, fill=c, w=3)
    o, head, r = character(cv, 1000, 1010, h=560, face=0, arms=((30, -20), (150, 200)), mouth="grin", **RANDY)
    o, head, r = character(cv, 1550, 1000, h=600, face=-1, arms=((-100, -150), (100, 85)), brows="worried", mouth="wavy", **DEMENT)
    question(cv, 1650, 300, 120)
    cv.save("scene_23.png", vig=0.7)


def board(cv):
    lab_wall(cv, 24)
    E.chalkboard(cv, 640, 120, 1780, 680)


def s24():  # ١٠٠ − ٧
    cv = Canvas()
    board(cv)
    text(cv, 1210, 400, "100 - 7 = ?", 170, color=CHALK)
    character(cv, 380, 1000, h=640, face=1, arms=((-30, -30), (100, 85)), hands=("point", "open"), mouth="smile", **DEMENT)
    cv.save("scene_24.png")


def s25():  # أرقام تتوقف عند ٦٥
    cv = Canvas()
    board(cv)
    for i, n in enumerate(("100", "93", "86", "79", "72", "65")):
        text(cv, 760 + i * 170, 330 + (i % 2) * 30, n, 90 if i < 5 else 120, color=CHALK if i < 5 else (255, 150, 140))
        if i < 5:
            cv.arrow(810 + i * 170, 460, 900 + i * 170, 460, c=CHALK, w=5, head=16)
    question(cv, 1650, 560, 140, c=(255, 150, 140))
    character(cv, 380, 1000, h=640, face=1, arms=((60, 100), (110, 85)), brows="worried", mouth="o", **RANDY)
    cv.save("scene_25.png")


def s26():  # مؤتمر صحفي ثم النوم
    cv = Canvas()
    dark_bg(cv, (30, 26, 34), (60, 50, 60))
    for x, y in ((300, 260), (520, 180), (1380, 200), (1620, 280)):
        cv.glow(x, y, 160, (255, 255, 255), 140)
        cv.circle(x, y, 20, fill=(255, 255, 255), out=None)
    cv.rect(600, 640, 1320, 720, fill=WOOD, w=5)
    cv.rect(620, 720, 1300, 1080, fill=WOOD_D, w=5)
    for x in (780, 900, 1020, 1140):
        cv.line([(x, 640), (x + (960 - x) * 0.25, 560)], w=8, c=(60, 60, 66))
        cv.ell(x + (960 - x) * 0.25, 545, 20, 28, fill=(40, 40, 44), w=3)
    character(cv, 960, 1120, h=700, face=0, arms=((100, 95), (80, 85)), brows="worried", mouth="smile", **RANDY)
    for x in (200, 1720):
        cv.rect(x - 70, 560, x + 70, 660, fill=(40, 40, 44), w=5)
        cv.circle(x + (40 if x < 960 else -40), 610, 34, fill=(80, 120, 160), w=4)
        cv.line([(x, 660), (x, 1080)], w=10, c=(40, 40, 44))
    cv.save("scene_26.png", vig=0.6)


def s27():  # نوم عميق وZ وساعة
    cv = Canvas()
    night_room(cv, seed=27)
    E.arched_window(cv, (1450, 110, 1800, 600), NIGHT0, NIGHT1, moon=(1625, 300))
    sleeper(cv, 300, 1250, 780)
    zzz(cv, 520, 560, 1.6)
    clock_face(cv, 1000, 300, 110, hour=10, minute=40)
    cv.arc(1000, 300, 150, -80, 200, w=8, c=(255, 220, 150))
    cv.save("scene_27.png", vig=0.65)


# ---------- الفصل الرابع: الدماغ ----------
def s28():
    cv = Canvas()
    dark_bg(cv)
    rays(cv, 960, 520, color=(200, 200, 255, 14))
    brain(cv, 820, 480, s=1.1, glow=(200, 160, 200))
    question(cv, 1500, 420, 360)
    cv.save("scene_28.png", vig=0.6)


def s29():  # دماغ نائم بقبعة وتروس
    cv = Canvas()
    dark_bg(cv, (16, 20, 44), (40, 40, 80))
    brain(cv, 960, 520, s=1.1)
    cv.poly([(760, 330), (1000, 120), (1180, 300)], fill=(70, 110, 180), w=5)
    cv.circle(1000, 115, 26, fill=PAPER, w=4)
    gear(cv, 880, 520, 70, color=GOLD, ang=10)
    gear(cv, 990, 570, 50, color=(200, 200, 210), ang=25)
    gear(cv, 1080, 490, 60, color=GOLD, ang=5)
    zzz(cv, 1300, 280, 1.3)
    for x in (800, 1100):
        cv.arc(x, 540, 120, 200, 250, w=5, c=(255, 255, 255, 120))
    cv.save("scene_29.png", vig=0.6)


def s30():  # مصنع داخل الدماغ يخرج نفايات
    cv = Canvas()
    dark_bg(cv)
    brain(cv, 760, 500, s=1.1, folds=False)
    cv.rect(640, 420, 880, 600, fill=(150, 150, 160), w=5)
    cv.poly([(640, 420), (700, 360), (760, 420), (820, 360), (880, 420)], fill=(120, 120, 130), w=5)
    cv.rect(830, 260, 870, 400, fill=(110, 110, 120), w=4)
    for k in range(3):
        cv.circle(860 + k * 30, 230 - k * 50, 26 + k * 10, fill=(150, 150, 150, 120), out=None)
    for i, x in enumerate((1180, 1330, 1480, 1630)):
        trash_bag(cv, x, 640 + (i % 2) * 40, s=1.1)
    cv.arrow(980, 560, 1120, 620, c=(230, 230, 230), w=8)
    cv.save("scene_30.png", vig=0.6)


def cells_bg(cv, spread=1.0, seed=2):
    dark_bg(cv, (40, 20, 30), (70, 36, 50))
    rnd = random.Random(seed)
    pos = []
    for j in range(4):
        for i in range(7):
            x = 180 + i * 260 * spread - (spread - 1) * 780 + rnd.uniform(-30, 30)
            y = 170 + j * 250 + rnd.uniform(-30, 30)
            pos.append((x, y))
            cell(cv, x, y, 70)
    return pos


def s31():  # الخلايا تتباعد وماء يغسل
    cv = Canvas()
    cells_bg(cv, spread=1.0)
    for j in range(4):
        y = 295 + j * 250
        cv.line([(i * 40, y + math.sin(i * 0.6) * 14) for i in range(50)], w=26, c=(90, 170, 240, 170))
        for k in range(5):
            P.trash_bag if False else None
            cv.ell(150 + k * 380 + j * 60, y, 20, 14, fill=(140, 100, 60), w=3)
    E.motion_lines(cv, 1700, 270, n=3, dx=120, c=(200, 230, 255, 170))
    cv.save("scene_31.png", vig=0.6)


def s32():  # بيتا أميلويد يتراكم
    cv = Canvas()
    cells_bg(cv, seed=4)
    rnd = random.Random(8)
    for _ in range(22):
        x, y = rnd.uniform(100, 1820), rnd.uniform(120, 980)
        cv.ell(x, y, rnd.uniform(30, 55), rnd.uniform(22, 38), fill=(150, 110, 60), w=4)
    cv.poly([(960, 330), (1110, 600), (810, 600)], fill=GOLD, w=8)
    text(cv, 960, 510, "!", 170, color=OUT)
    cv.save("scene_32.png", vig=0.6)


def s33():  # مدينة وإضراب عمال النظافة
    cv = Canvas()
    day_sky(cv, ground=760, sun=None)
    rnd = random.Random(9)
    for i in range(9):
        x = i * 220
        h = rnd.randint(260, 520)
        cv.rect(x + 10, 760 - h, x + 200, 760, fill=rnd.choice([(170, 140, 120), (150, 120, 110), (190, 170, 140)]), w=5)
        for j in range(int(h / 90)):
            cv.rect(x + 40, 790 - h + j * 90, x + 80, 830 - h + j * 90, fill=(250, 220, 140), w=3)
            cv.rect(x + 130, 790 - h + j * 90, x + 170, 830 - h + j * 90, fill=(120, 150, 180), w=3)
    for i in range(14):
        trash_bag(cv, 900 + rnd.uniform(-600, 900), 850 + rnd.uniform(0, 140), s=rnd.uniform(0.8, 1.2))
    for x in (260, 470):
        character(cv, x, 1020, h=420, face=1, sit=True, arms=((100, 90), (80, 90)), mouth="flat",
                  glasses=False, scarf=False, coat=(230, 140, 40))
    cv.line([(370, 1000), (370, 600)], w=8, c=WOOD_D)
    cv.rect(260, 520, 480, 640, fill=PAPER, w=5)
    no_sign(cv, 370, 580, 42, w=10)
    cv.save("scene_33.png", vig=0.45)


def shelves(cv, boxes_temp=4, boxes_perm=6, fallen=False):
    room(cv, seed=34)
    cv.rect(120, 300, 520, 330, fill=WOOD, w=4)
    cv.rect(1400, 200, 1820, 900, fill=WOOD_D, w=6)
    for j in range(3):
        cv.rect(1400, 400 + j * 200, 1820, 420 + j * 200, fill=WOOD, w=4)
    for i in range(boxes_perm):
        cv.rect(1430 + (i % 3) * 130, 290 + (i // 3) * 200, 1530 + (i % 3) * 130, 390 + (i // 3) * 200, fill=(230, 196, 120), w=4)
    for i in range(boxes_temp):
        cv.rect(140 + i * 95, 220, 220 + i * 95, 300, fill=(150, 200, 230), w=4)
    # حزام ناقل
    cv.rrect(500, 640, 1400, 700, 30, fill=(70, 70, 76), w=5)
    for x in range(540, 1380, 90):
        cv.circle(x, 670, 18, fill=(140, 140, 146), w=3)
    if not fallen:
        for x in (700, 900, 1100):
            cv.rect(x - 45, 550, x + 45, 640, fill=(190, 210, 170), w=4)
        cv.arrow(700, 500, 1200, 500, c=GREEN, w=10)
    else:
        for x, a in ((700, 30), (900, -50), (1150, 70)):
            cv.rot_rect(x, 860, 90, 90, a, fill=(190, 210, 170), lw=4)
        cv.line([(800, 520), (1000, 600)], w=10, c=RED)
        cv.line([(1000, 520), (800, 600)], w=10, c=RED)


def s34():
    cv = Canvas()
    shelves(cv)
    cv.save("scene_34.png")


def s35():
    cv = Canvas()
    shelves(cv, fallen=True)
    character(cv, 300, 1020, h=560, face=1, arms=((150, 170), (60, 90)), brows="worried", mouth="o", **RANDY)
    cv.save("scene_35.png")


def s36():  # لوزة حمراء ومؤشر +٦٠٪
    cv = Canvas()
    dark_bg(cv)
    brain(cv, 720, 500, s=1.05)
    cv.glow(780, 600, 200, (255, 60, 40), 200)
    cv.ell(780, 600, 40, 30, fill=(240, 60, 50), w=4)
    gx, gy0 = 1450, 620
    cv.chord([gx - 260, gy0 - 260, gx + 260, gy0 + 260], 180, 360, fill=(40, 40, 50), w=6)
    for k, c in enumerate(((90, 200, 110), (240, 200, 80), (230, 80, 60))):
        cv.arc(gx, gy0, 220, 180 + k * 60, 240 + k * 60, w=34, c=c)
    cv.line([(gx, gy0), pt(gx, gy0, -25, 200)], w=12, c=PAPER)
    cv.circle(gx, gy0, 20, fill=PAPER, w=4)
    text(cv, gx, gy0 + 120, "+60%", 120, color=(255, 110, 90), stroke=5)
    cv.save("scene_36.png", vig=0.6)


def s37():  # سيارة بلا مكابح على منحدر
    cv = Canvas()
    day_sky(cv, ground=900, sun=(300, 160))
    cv.poly([(0, 380), (W, 980), (W, H), (0, H)], fill=(110, 100, 90), w=5)
    car(cv, 900, 700, s=1.2, color=(220, 90, 60), headlight=False)
    E.motion_lines(cv, 500, 470, n=4, dx=-140, c=(255, 255, 255, 180))
    cv.rect(1450, 420, 1700, 560, fill=PAPER, w=5)
    cv.rect(1480, 500, 1580, 540, fill=(60, 60, 66), w=4)
    cv.line([(1520, 440), (1560, 520)], w=8, c=RED)
    cv.line([(1560, 440), (1520, 520)], w=8, c=RED)
    cv.save("scene_37.png", vig=0.45)


def s38():  # أضواء الدماغ تنطفئ
    cv = Canvas()
    dark_bg(cv, (8, 10, 22), (20, 22, 40))
    brain(cv, 960, 500, s=1.25, color=(120, 90, 110), folds=True)
    rnd = random.Random(6)
    for i in range(30):
        x, y = 960 + rnd.uniform(-280, 280), 500 + rnd.uniform(-150, 180)
        on = rnd.random() > 0.45
        if on:
            cv.glow(x, y, 50, (255, 230, 140), 160)
        cv.circle(x, y, 12, fill=(255, 230, 140) if on else (60, 56, 70), out=None)
    cv.save("scene_38.png", vig=0.7)


def s39():  # عينان مفتوحتان ومصباح ينطفئ في الرأس
    cv = Canvas()
    room(cv, seed=39)
    character(cv, 960, 1180, h=820, face=0, arms=((100, 95), (80, 85)), brows="neutral", mouth="flat", **VIEWER)
    bx, by = 960, 150
    cv.circle(bx, by, 70, fill=(110, 110, 120), w=5)
    cv.rect(bx - 30, by + 62, bx + 30, by + 100, fill=(150, 150, 156), w=4)
    for a in range(-170, 10, 30):
        cv.line([pt(bx, by, a, 95), pt(bx, by, a, 125)], w=5, c=(140, 140, 150, 140))
    for k in (1, 2):
        cv.arc(960, 360, 150 + k * 30, 200, 340, w=4, c=(255, 255, 255, 90))
    cv.save("scene_39.png", vig=0.6)


def s40():  # طريق سريع ليلي ومسافة ٥٠ مترًا
    cv = Canvas()
    night_sky(cv, ground=640, moon=(1700, 140))
    cv.poly([(0, 640), (W, 640), (W, H), (0, H)], fill=(44, 44, 52), out=None)
    for x in range(0, W, 200):
        cv.rect(x + 30, 840, x + 140, 856, fill=(230, 210, 120), out=None)
    car(cv, 420, 960, s=1.1, color=(200, 200, 210))
    cv.circle(470, 765, 40, fill=SKIN, w=4)
    cv.arc(480, 765, 10, 20, 160, w=4)
    cv.arc(500, 765, 10, 20, 160, w=4)
    cv.arrow(720, 730, 1760, 730, c=GOLD, w=10, head=30)
    cv.line([(720, 700), (720, 760)], w=8, c=GOLD)
    text(cv, 1240, 660, "+50 m", 110, color=GOLD, stroke=5)
    cv.save("scene_40.png", vig=0.65)


ALL = [s19, s20, s21, s22, s23, s24, s25, s26, s27, s28, s29, s30, s31, s32, s33, s34, s35, s36, s37, s38, s39, s40]
