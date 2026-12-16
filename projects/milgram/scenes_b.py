"""المشاهد ٢٥–٤٨: بقية الفصل الثالث والفصلان الرابع والخامس."""
from lib import *  # noqa
from scenes_a import lab_setup, teacher_at_machine


def s25():  # الآلة من الخلف وسلك مقطوع
    cv = Canvas()
    lab_room(cv, seed=25, dark=True)
    cv.rrect(560, 300, 1360, 700, 16, fill=(70, 72, 80), w=6)
    for k in range(6):
        cv.circle(660 + k * 120, 400, 24, fill=(50, 50, 56), w=3)
    cv.rect(640, 500, 1280, 640, fill=(56, 58, 64), w=3)
    cv.line([(1360, 600), (1500, 640), (1560, 760), (1600, 800)], w=10, c=(30, 30, 34))
    cv.line([(1600, 800), (1630, 790)], w=4, c=(200, 140, 60))
    cv.line([(1600, 800), (1625, 820)], w=4, c=(200, 140, 60))
    cv.glow(1620, 810, 140, (255, 210, 120), 120)
    big_x(cv, 1740, 860, 0.9)
    cv.save("scene_25.png")


def s26():  # يقرأ من ورقة أمام ميكروفون
    cv = Canvas()
    lab_setup(cv, lit=3)
    o, head, r = teacher_at_machine(cv, arms=((-10, -40), (10, 30)), mouth="o", brows="neutral")
    cv.rot_rect(o[0][0] + 50, o[0][1] - 40, 140, 180, -8, fill=PAPER, lw=4)
    for k in range(4):
        cv.line([(o[0][0] + 0, o[0][1] - 90 + k * 30), (o[0][0] + 90, o[0][1] - 96 + k * 30)], w=4, c=(120, 120, 120))
    mic(cv, 560 + 230, 420, s=0.8)
    cv.save("scene_26.png")


def s27():  # والاس يغمز
    cv = Canvas()
    lab_room(cv, seed=27, dark=True)
    cv.glow(960, 380, 500, (255, 230, 180), 110)
    stool(cv, 960, 1040 - 0.194 * 820, 1040)
    o, head, r = character(cv, 960, 1040, h=820, face=0, sit=True, arms=((80, 10), (100, 170)), wink=True, mouth="grin", **WALLACE)
    cv.save("scene_27.png")


def wall_scene(cv, lit, dark=False):
    lab_room(cv, seed=28, dark=dark)
    partition(cv, 980, 1500, 60, 800, dark=dark)
    table_desk(cv, 160, 820, 590, 800)
    shock_machine(cv, 180, 380, 800, 590, lit=lit)


def s28():  # ٧٥ فولت: آه
    cv = Canvas()
    wall_scene(cv, 4)
    bubble(cv, 1240, 380, 260, 140, "آه", 70, tail=(-1, 1))
    cv.save("scene_28.png")


def s29():  # ١٥٠ فولت: صراخ وقلب مكسور
    cv = Canvas()
    wall_scene(cv, 9)
    shout(cv, 1240, 360, 230, "أخرجوني", size=74, seed=3)
    heart(cv, 1680, 620, s=0.9, broken=True)
    cv.save("scene_29.png")


def s30():  # يلتفت إلى المجرّب
    cv = Canvas()
    lab_setup(cv, lit=9, wall=False)
    teacher_at_machine(cv, face=-1, mouth="wavy", brows="worried", sweat=True, look=(-1, -1), arms=((150, 120), (10, 30)))
    character(cv, 220, 820, h=760, face=1, arms=((100, 95), (80, 85)), mouth="flat", **EXP)
    cv.save("scene_30.png")


def s31():  # لقطة قريبة للمجرّب
    cv = Canvas()
    lab_room(cv, seed=31)
    cv.glow(960, 400, 600, (255, 255, 255), 80)
    character(cv, 960, 1900, h=2000, face=0, arms=((100, 95), (80, 85)), mouth="flat", brows="neutral", **EXP)
    cv.save("scene_31.png")


CARDS = ["أرجوك، تابع", "التجربة تتطلّب أن تتابع", "من الضروريّ أن تتابع", "ليس لديك خيار"]


def s32():  # أربع بطاقات معلّقة
    cv = Canvas()
    dark_bg(cv, (40, 44, 54), (70, 74, 90))
    cv.line([(80, 150), (1840, 150)], w=6, c=(200, 180, 140))
    for k in range(4):
        x = 280 + k * 455
        cv.line([(x, 150), (x, 330)], w=4, c=(200, 180, 140))
        card(cv, x, 520, "١٢٣٤"[k], "", w=380, h=380)
        text(cv, x, 560, "١٢٣٤"[k], 200, color=(80, 80, 90))
    cv.save("scene_32.png")


def s33():  # البطاقات الأربع بنصوصها
    cv = Canvas()
    dark_bg(cv, (40, 44, 54), (70, 74, 90))
    for k in range(4):
        x, y = (520 if k % 2 == 0 else 1400), (380 if k < 2 else 790)
        card(cv, x, y, "١٢٣٤"[k], CARDS[k], w=780, h=300, size=50,
             fill=(250, 246, 232) if k < 3 else (240, 90, 80), num_c=OUT if k < 3 else (120, 20, 20))
    cv.save("scene_33.png")


def s34():  # «أنا المسؤول»
    cv = Canvas()
    lab_room(cv, seed=34)
    character(cv, 640, 1000, h=660, face=1, arms=((80, 95), (100, 85)), brows="worried", mouth="wavy", look=(1, -1), **TEACHER)
    o, head, r = character(cv, 1240, 1000, h=740, face=-1, arms=((170, 250), (80, 90)), mouth="flat", **EXP)
    cv.save("scene_34.png")


def s35():  # يد تضغط مفتاحًا
    cv = Canvas()
    dark_bg(cv, (40, 40, 46), (70, 70, 80))
    shock_machine(cv, -400, 180, 2320, 860, lit=17)
    x = -400 + 30 + 17.5 * (2720 - 60) / 30
    cv.rrect(x - 36, 640, x + 36, 920, 34, fill=SKIN, w=6)
    cv.rrect(x - 110, 820, x + 130, 1080, 70, fill=SKIN, w=6)
    cv.save("scene_35.png")


def s36():  # ٢٧٠: صرخة حادة
    cv = Canvas()
    wall_scene(cv, 17)
    shout(cv, 1240, 380, 260, "آه", size=150, fill=(255, 90, 70), color=(255, 255, 255), seed=5, spikes=24)
    cv.save("scene_36.png")


def s37():  # ٣٠٠: الجدار يهتز وطرق
    cv = Canvas()
    lab_room(cv, seed=28)
    partition(cv, 980, 1500, 60, 800, shake=True)
    table_desk(cv, 160, 820, 590, 800)
    shock_machine(cv, 180, 380, 800, 590, lit=19)
    for (x, y) in ((1120, 300), (1360, 460), (1180, 600)):
        shout(cv, x, y, 70, "طَق", size=40, fill=(255, 240, 200), color=OUT, seed=x, spikes=12)
    cv.save("scene_37.png")


def s38():  # ٣٣٠: صمت
    cv = Canvas()
    wall_scene(cv, 21, dark=True)
    for k in range(3):
        cv.circle(1160 + k * 80, 420, 18, fill=(200, 200, 200), out=None)
    cv.save("scene_38.png", vig=0.75)


def s39():  # مذعور ينظر إلى الجدار الصامت
    cv = Canvas()
    lab_room(cv, seed=39, dark=True)
    partition(cv, 1400, 1920, 60, 800, dark=True)
    o, head, r = character(cv, 760, 1060, h=860, face=1, arms=((-150, -120), (-30, -60)), brows="worried", mouth="o", sweat=True, look=(1, 0), **TEACHER)
    question(cv, 1660, 300, 220, c=(200, 200, 210))
    cv.save("scene_39.png", vig=0.7)


def s40():  # يتصبّب عرقًا ويرتجف
    cv = Canvas()
    lab_room(cv, seed=40)
    o, head, r = character(cv, 960, 1500, h=1400, face=0, arms=((100, 95), (80, 85)), brows="worried", mouth="wavy", sweat=True, **TEACHER)
    hx, hy = head
    for k in range(5):
        cv.ell(hx - 1.2 * r + k * 0.6 * r, hy - 1.2 * r - (k % 2) * 40, 12, 20, fill=(150, 200, 255), w=3)
    motion_lines(cv, hx - 1.6 * r, hy, n=4, dx=-50)
    motion_lines(cv, hx + 1.4 * r, hy, n=4, dx=50)
    cv.save("scene_40.png")


def s41():  # أطباء حول طاولة
    cv = Canvas()
    room(cv, seed=41, wall0=(90, 96, 110), wall1=(140, 146, 160))
    table_desk(cv, 420, 1500, 700, 1000)
    for k, x in enumerate((460, 760, 1160, 1460)):
        character(cv, x, 1000, h=560, face=1 if x < 960 else -1, arms=((80, 90), (-20, -40)) if k == 1 else ((80, 90), (100, 90)),
                  mouth="smile", **dict(DOCW, mustache=k % 2 == 0))
    folder(cv, 820, 560, 1100, 700, label=None)
    cv.save("scene_41.png")


def s42():  # ١ من ١٠٠٠
    cv = Canvas()
    dark_bg(cv, (30, 32, 40), (50, 54, 66))
    for i in range(40):
        for j in range(18):
            x, y = 180 + i * 40, 250 + j * 40
            red = (i, j) == (27, 7)
            cv.circle(x, y, 13 if red else 11, fill=(230, 50, 50) if red else (120, 126, 140), out=None)
    cv.glow(180 + 27 * 40, 250 + 7 * 40, 120, (255, 80, 60), 160)
    cv.save("scene_42.png")


def s43():  # ستارة تنفتح وطبول
    cv = Canvas()
    dark_bg(cv, (20, 14, 18), (50, 30, 30))
    curtains(cv, open_frac=0.15)
    cv.glow(960, 540, 300, (255, 230, 160), 120)
    question(cv, 960, 540, 300)
    for x in (300, 1620):
        cv.ell(x, 900, 160, 50, fill=(200, 60, 50), w=6)
        cv.rect(x - 160, 900, x + 160, 1060, fill=(200, 60, 50), w=6)
        cv.ell(x, 900, 160, 50, fill=(240, 230, 210), w=6)
    cv.save("scene_43.png", vig=0.6)


def s44():  # ٤٠ من ٤٠ تجاوزوا ٣٠٠
    cv = Canvas()
    dark_bg(cv, (30, 34, 44), (56, 60, 76))
    cv.line([(640, 160), (640, 1000)], w=8, c=(250, 200, 80))
    text(cv, 640, 1040, "300 V", 44, color=(250, 200, 80))
    for k in range(40):
        x = 760 + (k % 10) * 108
        gy = 340 + (k // 10) * 200
        mini_person(cv, x, gy, s=1.3, color=TEACHER["coat"])
    cv.save("scene_44.png")


def s45():  # ٦٥٪
    cv = Canvas()
    dark_bg(cv, (30, 26, 34), (60, 40, 50))
    pie(cv, 960, 560, 340, 0.65)
    text(cv, 960 + 150, 470, "26", 90, color=(255, 255, 255))
    text(cv, 960 - 170, 700, "14", 70, color=(220, 220, 230))
    cv.save("scene_45.png")


def s46():  # عائلة عادية أمام بيت
    cv = Canvas()
    day_sky(cv, ground=820)
    cv.rect(980, 380, 1720, 820, fill=(230, 214, 180), w=6)
    cv.poly([(940, 390), (1350, 140), (1760, 390)], fill=(170, 80, 70), w=6)
    cv.rect(1290, 600, 1410, 820, fill=WOOD, w=5)
    cv.rect(1060, 480, 1200, 580, fill=(180, 220, 240), w=5)
    cv.rect(1500, 480, 1640, 580, fill=(180, 220, 240), w=5)
    character(cv, 520, 1040, h=620, face=1, arms=((80, 95), (60, 100)), mouth="smile", **TEACHER)
    character(cv, 760, 1040, h=560, face=-1, arms=((80, 95), (110, 85)), mouth="smile", **dict(glasses=False, scarf=False, coat=(200, 110, 140), long_coat=True))
    character(cv, 640, 1040, h=320, face=0, arms=((80, 95), (100, 85)), mouth="grin", **dict(glasses=False, scarf=False, coat=(90, 150, 210)))
    cv.save("scene_46.png")


def s47():  # والاس يصافح المعلّم المذهول
    cv = Canvas()
    lab_room(cv, seed=47)
    character(cv, 700, 1000, h=660, face=1, arms=((10, -10), (100, 90)), brows="raised", mouth="o", **TEACHER)
    character(cv, 1140, 1000, h=660, face=-1, arms=((170, 190), (80, 90)), mouth="grin", **WALLACE)
    cv.save("scene_47.png")


def s48():  # يمشي وحيدًا ليلًا
    cv = Canvas()
    night_sky(cv, ground=820, seed=48)
    street_lamp(cv, 1200, 820 + 140, h=640)
    character(cv, 900, 960, h=560, face=1, arms=((95, 90), (85, 90)), legs=((70, 100), (110, 80)), brows="worried", mouth="flat", look=(0, 1), **TEACHER)
    question(cv, 900, 330, 120, c=(220, 220, 240))
    cv.save("scene_48.png", vig=0.65)


ALL = [s25, s26, s27, s28, s29, s30, s31, s32, s33, s34, s35, s36, s37, s38, s39, s40,
       s41, s42, s43, s44, s45, s46, s47, s48]
