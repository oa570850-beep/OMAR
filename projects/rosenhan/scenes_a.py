"""الخطّاف والمشاهد ١–٢٤."""
from lib import *  # noqa


def office(cv, seed=1):
    room(cv, seed=seed, wall0=(96, 80, 70), wall1=(150, 130, 110))
    bookshelf(cv, 1500, 120, 1860, 760, rows=4, seed=seed)
    cv.rect(140, 160, 420, 400, fill=(220, 236, 244), w=6)
    text(cv, 280, 280, "Dr.", 60, color=(80, 80, 90))


def s00():  # الخطّاف: يمسك قضبان باب حديدي
    cv = Canvas()
    hospital_hall(cv, seed=3, dark=True, doors=False)
    cv.glow(960, 420, 700, (150, 255, 190), 90)
    o, head, r = character(cv, 960, 1500, h=1500, face=0, arms=((-50, -100), (-130, -80)), hands=("fist", "fist"),
                           brows="worried", mouth="o", **PSEUDO)
    # قضبان أمامه
    for k in range(9):
        x = 160 + k * 200
        cv.line([(x, 0), (x, H)], w=26, c=(70, 76, 84))
        cv.line([(x - 6, 0), (x - 6, H)], w=6, c=(150, 156, 164))
    cv.rect(0, 120, W, 160, fill=(70, 76, 84), w=5)
    tag(cv, 1520, 860, "فصام", size=70, ang=-8)
    cv.save("scene_00.png", vig=0.65)


def s01():  # أمام طبيب نفسي
    cv = Canvas()
    office(cv)
    table_desk(cv, 700, 1300, 640, 1000)
    stool(cv, 520, 1000 - 0.194 * 640, 1000)
    character(cv, 520, 1000, h=640, face=1, sit=True, arms=((40, 60), (20, 60)), brows="worried", mouth="o", **ROSEN)
    stool(cv, 1420, 1000 - 0.194 * 640, 1000)
    character(cv, 1420, 1000, h=640, face=-1, sit=True, arms=((150, 120), (170, 150)), mouth="flat", **PSY)
    bubble(cv, 620, 220, 460, 130, "أسمع أصواتًا", 56, tail=(-1, 1))
    cv.save("scene_01.png")


def s02():  # باب حديدي يُغلق
    cv = Canvas()
    hospital_hall(cv, seed=2, doors=False)
    cv.vgrad((0, 0, W, H), (60, 70, 66), (30, 34, 32))
    cv.poly([(560, 1080), (840, 480), (1080, 480), (1360, 1080)], fill=(80, 86, 84), out=None)
    for k in range(5):
        y = 480 + k * 120
        cv.line([(840 - k * 56, y), (1080 + k * 56, y)], w=3, c=(0, 0, 0, 60))
    iron_door(cv, 780, 160, 1140, 520)
    for k in range(3):
        cv.line([(720 - k * 30, 220 + k * 30), (720 - k * 30, 440 + k * 30)], w=6, c=(255, 255, 255, 140))
    text(cv, 1400, 340, "!!", 90, color=(255, 230, 200))
    cv.save("scene_02.png", vig=0.7)


def s03():  # «أنا بخير»
    cv = Canvas()
    hospital_hall(cv, seed=3)
    character(cv, 960, 1020, h=760, face=0, arms=((-60, -100), (100, 85)), hands=("fist", "open"), mouth="grin", **PSEUDO)
    cv.save("scene_03.png")


def s04():  # أعين تحدّق وملفات
    cv = Canvas()
    hospital_hall(cv, seed=4, dark=True)
    character(cv, 960, 1020, h=700, face=0, arms=((80, 95), (100, 85)), brows="worried", mouth="flat", **PSEUDO)
    for (x, y, lk) in ((300, 220, (1, 1)), (560, 120, (1, 1)), (1360, 120, (-1, 1)), (1620, 240, (-1, 1)),
                       (220, 520, (1, 0)), (1700, 520, (-1, 0)), (420, 380, (1, 1)), (1500, 380, (-1, 1))):
        eye(cv, x, y, s=0.9, look=lk)
    for k, (x, a) in enumerate(((380, -10), (1540, 8))):
        cv.rot_rect(x, 860, 260, 200, a, fill=(220, 190, 120), lw=5)
    cv.save("scene_04.png", vig=0.7)


def s05():  # ٨ أشخاص و١٢ مستشفى
    cv = Canvas()
    dark_bg(cv, (30, 36, 44), (60, 70, 84))
    for k in range(12):
        x, y = 240 + (k % 6) * 290, 220 + (k // 6) * 230
        cv.rect(x - 90, y - 50, x + 90, y + 70, fill=(200, 200, 190), w=4)
        cv.poly([(x - 110, y - 50), (x, y - 110), (x + 110, y - 50)], fill=(150, 80, 70), w=4)
        cv.rect(x - 14, y - 40, x + 14, y - 10, fill=(220, 50, 50), out=None)
    for k in range(8):
        mini_person(cv, 380 + k * 165, 960, s=1.8, color=GOWN)
    question(cv, 1800, 820, 200)
    cv.save("scene_05.png")


def s06():  # روزنهان أمام الجامعة ونخلة
    cv = Canvas()
    day_sky(cv, ground=800)
    university(cv, 260, 1380, 800, 300, color=(210, 180, 140))
    palm(cv, 1520, 800, h=520)
    character(cv, 1640, 1040, h=640, face=-1, arms=((100, 90), (60, 100)), mouth="smile", **ROSEN)
    cv.save("scene_06.png")


def s07():  # شخصان متشابهان وعلامة استفهام
    cv = Canvas()
    dark_bg(cv, (40, 44, 56), (80, 84, 100))
    character(cv, 560, 1000, h=680, face=0, arms=((80, 95), (100, 85)), mouth="smile", **PSEUDO)
    character(cv, 1360, 1000, h=680, face=0, arms=((80, 95), (100, 85)), mouth="smile", **PSEUDO)
    tag(cv, 560, 700, "سليم", size=56, tc=(30, 130, 60))
    tag(cv, 1360, 700, "مريض", size=56)
    question(cv, 960, 520, 260)
    cv.save("scene_07.png")


def asylum(cv, x0, x1, gy, top, night=False):
    c = (150, 140, 130) if not night else (80, 80, 86)
    cv.rect(x0, top, x1, gy, fill=c, w=6)
    cv.poly([(x0 - 30, top), ((x0 + x1) / 2, top - 160), (x1 + 30, top)], fill=(90, 70, 70), w=6)
    for j in range(4):
        for i in range(int((x1 - x0) / 120)):
            x = x0 + 40 + i * 120
            y = top + 40 + j * 110
            if y + 70 > gy - 20:
                continue
            cv.rect(x, y, x + 60, y + 70, fill=(40, 46, 50) if not night else (255, 220, 140), w=3)
            cv.line([(x + 30, y), (x + 30, y + 70)], w=3, c=(90, 90, 90))


def s08():  # مستشفى ضخم كئيب
    cv = Canvas()
    cv.vgrad((0, 0, W, 800), (110, 116, 126), (170, 170, 170))
    asylum(cv, 200, 1720, 800, 280)
    ground(cv, 800, c0=(110, 120, 100), c1=(70, 76, 64))
    cv.save("scene_08.png")


def s09():  # طبيبان بتشخيصين مختلفين
    cv = Canvas()
    office(cv, seed=9)
    character(cv, 960, 1000, h=620, face=0, arms=((80, 95), (100, 85)), brows="worried", mouth="flat", **PATIENT)
    character(cv, 420, 1000, h=680, face=1, arms=((-20, -10), (80, 90)), hands=("point", "open"), mouth="flat", **PSY)
    character(cv, 1500, 1000, h=680, face=-1, arms=((-160, -170), (80, 90)), hands=("point", "open"), mouth="flat", **dict(PSY, mustache=False))
    tag(cv, 420, 730, "اكتئاب", size=50)
    tag(cv, 1500, 730, "فصام", size=50)
    cv.save("scene_09.png")


def s10():  # روزنهان أمام البوابة ليلًا
    cv = Canvas()
    night_sky(cv, ground=800, seed=10)
    asylum(cv, 500, 1800, 800, 300, night=True)
    for k in range(10):
        x = 60 + k * 48
        cv.line([(x, 520), (x, 1000)], w=10, c=(40, 40, 46))
    cv.line([(40, 560), (520, 560)], w=10, c=(40, 40, 46))
    character(cv, 640, 1040, h=600, face=1, arms=((95, 90), (85, 90)), mouth="flat", look=(1, -1), **ROSEN)
    cv.save("scene_10.png", vig=0.65)


LOOKS8 = [dict(glasses=False, scarf=True, coat=(90, 130, 200)), dict(glasses=True, scarf=False, coat=(120, 96, 72)),
          dict(glasses=True, scarf=False, coat=(80, 100, 90)), dict(glasses=False, scarf=False, coat=(160, 90, 80), mustache=True),
          dict(glasses=True, scarf=False, coat=(236, 236, 230), long_coat=True), dict(glasses=False, scarf=False, coat=(110, 110, 150), mustache=True),
          dict(glasses=False, scarf=False, coat=(200, 120, 150), long_coat=True), dict(glasses=False, scarf=False, coat=(230, 180, 90), long_coat=True)]
WOMEN = {2, 6, 7}


def eight(cv, gy=1000, h=480, x0=170, dx=225, props=False):
    for k, lk in enumerate(LOOKS8):
        x = x0 + k * dx
        if k in WOMEN:
            o, head, r = woman(cv, x, gy, lk, h=h, face=0, arms=((80, 95), (100, 85)), mouth="smile")
        else:
            o, head, r = character(cv, x, gy, h=h, face=0, arms=((80, 95), (100, 85)), mouth="smile", **lk)
        if props:
            px, py = o[1]
            if k == 0:
                cv.rect(px - 10, py - 30, px + 50, py + 40, fill=(60, 100, 170), w=3)
            elif k in (1, 2, 3):
                brain(cv, px + 20, py - 10, s=0.1, folds=False)
            elif k in (4, 5):
                cv.arc(px + 10, py - 20, 30, 0, 180, w=5, c=(60, 60, 66))
                cv.circle(px + 10, py + 14, 12, fill=(150, 150, 160), w=3)
            elif k == 6:
                cv.line([(px - 10, py + 30), (px + 50, py - 40)], w=8, c=WOOD)
                cv.ell(px + 54, py - 46, 12, 18, fill=(220, 60, 60), w=3)
            else:
                mug(cv, px + 20, py, s=0.4)


def s11():  # ثمانية في صف
    cv = Canvas()
    day_sky(cv, ground=800, sun=(1750, 140))
    eight(cv)
    cv.save("scene_11.png")


def s12():  # كل واحد بأداة عمله
    cv = Canvas()
    room(cv, seed=12)
    eight(cv, props=True)
    cv.save("scene_12.png")


def s14():  # يهمس للطبيب
    cv = Canvas()
    office(cv, seed=14)
    table_desk(cv, 860, 1500, 660, 1000)
    character(cv, 700, 1000, h=660, face=1, arms=((-130, -60), (80, 90)), brows="raised", mouth="o", look=(1, 0), **ROSEN)
    stool(cv, 1640, 1000 - 0.194 * 660, 1000)
    o, head, r = character(cv, 1640, 1000, h=660, face=-1, sit=True, arms=((150, 120), (170, 150)), mouth="flat", **PSY)
    cv.rect(1180, 610, 1380, 660, fill=PAPER, w=4)
    pencil(cv, 1300, 640, 1380, 560)
    cv.save("scene_14.png")


def s13():  # خريطة ودبابيس
    cv = Canvas()
    dark_bg(cv, (40, 56, 70), (70, 90, 110))
    us_map(cv, 960, 560, s=1.4)
    for (x, y) in ((-500, -120), (-460, 80), (300, -120), (420, -90), (200, 60)):
        pin(cv, 960 + x * 1.4 * 0.9, 560 + y * 1.4 * 0.9 + 20)
    cv.save("scene_13.png")


def s15():  # رأس من الجانب وموجات صوت
    cv = Canvas()
    dark_bg(cv, (30, 34, 44), (56, 60, 76))
    skull_side(cv, 1120, 520, s=1.15, rod_path=False)
    for k in range(5):
        cv.arc(1500, 540, 120 + k * 80, 150, 210, w=10, c=(180, 190, 210, 200 - k * 30))
    text(cv, 420, 300, "فارغ", 80, color=(200, 210, 230))
    text(cv, 340, 540, "أجوف", 80, color=(200, 210, 230))
    text(cv, 440, 780, "طَقّ", 80, color=(200, 210, 230))
    cv.save("scene_15.png")


def s16():  # صور عائلية
    cv = Canvas()
    room(cv, seed=16, wall0=(130, 110, 90), wall1=(180, 160, 130))
    frame_pic(cv, 480, 420, 340, 300, kind=0)
    frame_pic(cv, 960, 380, 380, 340, kind=1)
    frame_pic(cv, 1440, 420, 340, 300, kind=2)
    cv.save("scene_16.png")


def s17():  # باب الخروج وقفل ومفتاح
    cv = Canvas()
    hospital_hall(cv, seed=17, doors=False)
    iron_door(cv, 720, 160, 1200, 780, bars=False)
    cv.rect(820, 60, 1100, 140, fill=(40, 140, 70), w=5)
    text(cv, 960, 100, "EXIT", 52, color=(255, 255, 255))
    cv.rrect(900, 420, 1020, 560, 20, fill=(200, 160, 60), w=5)
    cv.arc(960, 420, 48, 180, 360, w=14, c=(120, 120, 130))
    key(cv, 1420, 520, s=1.6, ang=-30)
    cv.glow(1420, 520, 200, (255, 220, 120), 120)
    cv.save("scene_17.png")


def s18():  # ١٢ ختمًا: مقبول
    cv = Canvas()
    dark_bg(cv, (60, 56, 50), (100, 92, 80))
    for k in range(12):
        x, y = 260 + (k % 4) * 470, 240 + (k // 4) * 300
        cv.rect(x - 200, y - 120, x + 200, y + 120, fill=PAPER, w=4)
        stamp(cv, x, y, "مقبول", size=50, ang=-8 + (k % 3) * 6)
    cv.save("scene_18.png")


def s19():  # ملف: فصام
    cv = Canvas()
    dark_bg(cv, (40, 30, 34), (80, 56, 60))
    folder(cv, 460, 200, 1460, 960)
    stamp(cv, 960, 600, "فصام", size=130, ang=-10)
    cv.save("scene_19.png")


def s20():  # في الجناح مرتاحًا
    cv = Canvas()
    hospital_hall(cv, seed=20)
    character(cv, 960, 1020, h=740, face=0, arms=((100, 85), (80, 95)), mouth="smile", **PSEUDO)
    character(cv, 360, 1000, h=560, face=1, arms=((80, 95), (100, 85)), mouth="flat", look=(1, 0), **PATIENT)
    character(cv, 1560, 1000, h=560, face=-1, arms=((80, 95), (100, 85)), mouth="flat", **dict(PATIENT, mustache=True))
    cv.save("scene_20.png")


def s21():  # يلعب الورق مع مريض
    cv = Canvas()
    hospital_hall(cv, seed=21)
    table_desk(cv, 760, 1160, 760, 1000)
    stool(cv, 560, 1000 - 0.194 * 620, 1000)
    character(cv, 560, 1000, h=620, face=1, sit=True, arms=((20, 40), (10, 30)), mouth="grin", **PSEUDO)
    stool(cv, 1360, 1000 - 0.194 * 620, 1000)
    character(cv, 1360, 1000, h=620, face=-1, sit=True, arms=((160, 140), (170, 150)), mouth="smile", **dict(PATIENT, mustache=True))
    for k in range(4):
        cv.rot_rect(860 + k * 60, 740, 50, 70, -10 + k * 7, fill=(250, 250, 250), lw=3)
        text(cv, 860 + k * 60, 742, "♥♠♦♣"[k], 26, color=RED2 if k % 2 == 0 else OUT)
    cv.save("scene_21.png")


def s22():  # ينظر من نافذة بقضبان
    cv = Canvas()
    hospital_hall(cv, seed=22, dark=True, doors=False)
    barred_window(cv, 760, 160, 1360, 600)
    character(cv, 960, 1180, h=900, face=0, arms=((80, 95), (100, 85)), brows="worried", mouth="flat", look=(0, -1), **PSEUDO)
    cv.save("scene_22.png", vig=0.65)


def s23():  # صينية أكواب حبوب
    cv = Canvas()
    hospital_hall(cv, seed=23, doors=False)
    cv.rrect(300, 620, 1620, 760, 30, fill=(190, 196, 204), w=6)
    for k in range(10):
        pill_cup(cv, 400 + k * 125, 640, s=1.0, seed=k)
    rnd = random.Random(3)
    for k in range(18):
        pill(cv, rnd.uniform(320, 1600), rnd.uniform(800, 1000), s=1.2,
             color=rnd.choice([(230, 90, 90), (90, 150, 230), (250, 210, 80), (130, 200, 120)]), ang=rnd.uniform(0, 180))
    cv.save("scene_23.png")


def s24():  # حبوب في المرحاض
    cv = Canvas()
    room(cv, seed=24, wall0=(170, 200, 210), wall1=(210, 230, 236), floor0=(200, 200, 196), floor1=(150, 150, 146))
    for y in range(40, 800, 80):
        cv.line([(0, y), (W, y)], w=2, c=(255, 255, 255, 120))
    toilet(cv, 960, 1000, s=1.4)
    rnd = random.Random(5)
    for k in range(16):
        pill(cv, 960 + rnd.uniform(-170, 170), 1000 - 0.23 * 1400 / 1.4 * 1.4 + rnd.uniform(-40, 40) + 0, s=1.1,
             color=rnd.choice([(230, 90, 90), (90, 150, 230), (250, 210, 80), (130, 200, 120)]), ang=rnd.uniform(0, 180))
    cv.save("scene_24.png")


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20,
       s21, s22, s23, s24]
