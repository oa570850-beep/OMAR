"""المشاهد ٤٩–٧٠: نهاية الفصل الخامس والفصول السادس والسابع والخاتمة وخاتمة القناة."""
from lib import *  # noqa
from scenes_a import lab_setup, teacher_at_machine


def s49():  # الحالة الوكيلة على السبورة
    cv = Canvas()
    room(cv, seed=49)
    chalkboard(cv, 560, 100, 1800, 700)
    mini_person(cv, 820, 560, s=3.6, color=(240, 240, 230), head=(240, 240, 230), w=6)
    mini_person(cv, 1520, 560, s=1.8, color=(240, 240, 230), head=(240, 240, 230), w=6)
    cv.arrow(960, 330, 1400, 420, c=CHALK, w=10, head=34)
    text(cv, 1180, 230, "أمر", 52, color=CHALK)
    character(cv, 340, 1000, h=680, face=1, arms=((-40, -30), (80, 90)), hands=("point", "open"), mouth="smile", **MILGRAM)
    cv.save("scene_49.png")


def s50():  # دمية بخيوط
    cv = Canvas()
    dark_bg(cv, (40, 30, 44), (80, 60, 70))
    cv.glow(960, 600, 520, (255, 220, 160), 100)
    big_hand_top(cv, 960, 160, s=0.9)
    o, head, r = character(cv, 960, 1040, h=640, face=0, arms=((-20, 40), (200, 140)), legs=((80, 100), (100, 80)), brows="neutral", mouth="flat", **TEACHER)
    strings(cv, [o[0], o[1], (head[0], head[1] - r)], 250, 960)
    cv.save("scene_50.png", vig=0.65)


def s51():  # ينزل درجًا نحو الظلام
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (150, 150, 160), (10, 10, 14))
    stairs_down(cv, 60, 300, n=9, dx=200, dy=90)
    character(cv, 470, 300 + 2 * 90, h=420, face=1, arms=((95, 90), (85, 90)), legs=((70, 110), (110, 80)), mouth="flat", **TEACHER)
    for k in range(9):
        text(cv, 160 + k * 200, 270 + k * 90, str(15 * (k + 8)), 30, color=(250, 220, 120))
    cv.save("scene_51.png", vig=0.6)


def s52():  # ملفات مكدّسة
    cv = Canvas()
    room(cv, seed=52)
    table_desk(cv, 700, 1700, 640, 1000)
    rnd = random.Random(5)
    for k in range(3):
        for j in range(6):
            x = 780 + k * 300 + rnd.randint(-8, 8)
            cv.rect(x, 600 - j * 40, x + 240, 636 - j * 40, fill=(220, 190, 120) if j % 2 else (200, 170, 110), w=3)
    character(cv, 420, 1000, h=680, face=1, arms=((10, 30), (-30, -10)), mouth="o", brows="raised", **MILGRAM)
    cv.save("scene_52.png")


def s53():  # المتعلّم في الغرفة نفسها
    cv = Canvas()
    lab_setup(cv, lit=10, wall=False)
    teacher_at_machine(cv, mouth="wavy", sweat=True)
    character(cv, 1620, 800, h=600, face=-1, sit=True, arms=((100, 0), (80, 10)), brows="worried", mouth="o", **WALLACE)
    stool(cv, 1620, 800 - 0.194 * 600, 800)
    cv.save("scene_53.png")


def s54():  # يغشّ: يضغط مفتاحًا أخف، وهاتف
    cv = Canvas()
    lab_setup(cv, lit=1)
    o, head, r = teacher_at_machine(cv, mouth="grin", brows="neutral", look=(-1, 0))
    cv.circle(head[0] + 0.34 * r, head[1], 0.2 * r, fill=SKIN, out=None)
    cv.arc(head[0] + 0.34 * r, head[1] + 0.02 * r, 0.13 * r, 200, 340, w=4)
    old_phone(cv, 1660, 640, s=1.2)
    bubble(cv, 1660, 360, 360, 110, "اضغط", 48, tail=(1, 1))
    cv.save("scene_54.png")


def crossed(cv, x, h, face, **look):
    return character(cv, x, 1000, h=h, face=face, arms=((50, 170), (130, 10)), mouth="flat", brows="angry", **look)


def s55():  # اثنان يرفضان
    cv = Canvas()
    lab_room(cv, seed=55)
    crossed(cv, 520, 640, 1, **dict(glasses=True, scarf=False, coat=(90, 110, 150)))
    character(cv, 960, 1000, h=640, face=0, arms=((80, 95), (100, 85)), brows="worried", mouth="o", **TEACHER)
    crossed(cv, 1400, 640, -1, **dict(glasses=False, scarf=False, coat=(130, 90, 120), mustache=True))
    cv.save("scene_55.png")


def s56():  # الثلاثة معًا وأشعة
    cv = Canvas()
    dark_bg(cv, (60, 50, 40), (120, 90, 60))
    rays(cv, 960, 400, color=(255, 220, 140, 30), n=24)
    cv.glow(960, 400, 700, (255, 220, 140), 140)
    for x, lk, a in ((540, dict(glasses=True, scarf=False, coat=(90, 110, 150)), ((-40, -80), (100, 85))),
                     (960, TEACHER, ((-60, -90), (120, 85))),
                     (1380, dict(glasses=False, scarf=False, coat=(130, 90, 120), mustache=True), ((80, 95), (-140, -100)))):
        character(cv, x, 1040, h=660, face=0, arms=a, mouth="grin", **lk)
    cv.save("scene_56.png")


def s57():  # ميزان
    cv = Canvas()
    dark_bg(cv, (30, 36, 50), (60, 70, 90))
    pans = balance(cv, 960, 260, s=1.25, tilt=40)
    mini_person(cv, pans[0][0], pans[0][1] - 10, s=1.6, color=(200, 200, 206))
    for k in range(3):
        mini_person(cv, pans[1][0] - 90 + k * 90, pans[1][1] - 10, s=1.3, color=(90, 110, 150))
    text(cv, pans[0][0], pans[0][1] - 230, "السلطة", 50, color=GOLD)
    text(cv, pans[1][0], pans[1][1] - 230, "الموقف", 50, color=GOLD)
    cv.save("scene_57.png")


def s58():  # كتب جامعية
    cv = Canvas()
    room(cv, seed=58)
    table_desk(cv, 360, 1560, 700, 1000)
    cols = [(160, 60, 60), (60, 100, 160), (70, 130, 80), (180, 140, 60), (120, 80, 140)]
    for k in range(5):
        cv.rect(560 - k * 6, 660 - k * 60, 1100 + k * 8, 700 - k * 60, fill=cols[k], w=4)
    cv.rect(1180, 260, 1520, 700, fill=(60, 100, 160), w=6)
    shock_machine(cv, 1200, 400, 1500, 520, n=12, labels=False)
    text(cv, 1350, 320, "PSYCHOLOGY", 34, color=(240, 240, 230))
    question(cv, 760, 220, 180)
    cv.save("scene_58.png")


def s59():  # جينا بيري تستمع
    cv = Canvas()
    room(cv, seed=59, wall0=(80, 70, 70), wall1=(130, 116, 110))
    for row in range(3):
        cv.rect(900, 120 + row * 210, 1820, 140 + row * 210, fill=WOOD_D, w=4)
        for k in range(6):
            tape_reel(cv, 980 + k * 150, 60 + row * 210 + 10, r=58)
    table_desk(cv, 200, 900, 700, 1000)
    tape_reel(cv, 420, 620, r=70)
    tape_reel(cv, 640, 620, r=70)
    cv.rect(330, 640, 730, 700, fill=(70, 70, 76), w=4)
    o, head, r = character(cv, 780, 1000, h=640, face=-1, arms=((120, 160), (80, 90)), mouth="o", brows="raised", **PERRY)
    long_hair(cv, head, r)
    headphones(cv, head, r)
    cv.save("scene_59.png")


def s60():  # المجرّب وفقاعات كثيرة
    cv = Canvas()
    lab_room(cv, seed=60)
    character(cv, 540, 1020, h=760, face=1, arms=((100, 95), (-20, -60)), hands=("open", "point"), mouth="o", **EXP)
    rnd = random.Random(60)
    for k in range(7):
        x, y = 900 + rnd.randint(0, 800), 160 + k * 110 + rnd.randint(-20, 20)
        bubble(cv, x, y, 380, 100, "تابع", 44, tail=(-1, 1))
    cv.save("scene_60.png")


def s61():  # البطاقة الرابعة تحت الضوء
    cv = Canvas()
    dark_bg(cv, (14, 14, 20), (30, 30, 40))
    cv.poly([(860, 0), (1060, 0), (1500, 1080), (420, 1080)], fill=(255, 240, 200, 40), out=None)
    cv.glow(960, 560, 500, (255, 120, 100), 120)
    card(cv, 960, 560, "٤", "ليس لديك خيار", w=1000, h=380, size=80, fill=(240, 90, 80), num_c=(120, 20, 20))
    cv.save("scene_61.png", vig=0.7)


def s62():  # يقف ويرفض
    cv = Canvas()
    lab_setup(cv, lit=14, wall=False)
    cv.rot_rect(560, 760, 130, 30, 40, fill=WOOD, lw=4)
    cv.line([(500, 790), (470, 800)], w=8, c=WOOD_D)
    o, head, r = character(cv, 700, 1000, h=720, face=-1, arms=((-150, -110), (80, 90)), brows="angry", mouth="flat", **TEACHER)
    stop_hand(cv, o[0][0] - 50, o[0][1] - 50, s=0.8)
    character(cv, 220, 1000, h=720, face=1, arms=((100, 95), (80, 85)), brows="raised", mouth="o", **EXP)
    cv.save("scene_62.png")


def s63():  # ينظر إلى الجامعة المضيئة
    cv = Canvas()
    dusk_sky(cv, ground=800, sun=None)
    university(cv, 700, 1800, 800, 280, glow=True)
    ground(cv, 800, c0=(110, 110, 100), c1=(70, 70, 64))
    character(cv, 420, 1040, h=640, face=1, arms=((95, 90), (85, 90)), mouth="smile", brows="raised", look=(1, -1), **TEACHER)
    cv.save("scene_63.png")


def s64():  # قناع ذهبي يخفي وجهًا مظلمًا
    cv = Canvas()
    dark_bg(cv, (10, 10, 14), (30, 26, 34))
    cv.ell(1060, 560, 300, 360, fill=(30, 30, 36), w=6)
    for sx in (-1, 1):
        cv.ell(1060 + sx * 110, 470, 50, 24, fill=(255, 60, 50), out=None)
    cv.glow(860, 540, 400, (255, 210, 110), 120)
    theater_mask(cv, 860, 560, s=2.2, happy=True)
    cv.save("scene_64.png", vig=0.7)


def s65():  # لجنة أخلاقيات وختم موافقة
    cv = Canvas()
    room(cv, seed=65, wall0=(70, 90, 110), wall1=(120, 140, 160))
    table_desk(cv, 300, 1620, 700, 1000)
    for k, x in enumerate((440, 760, 1160, 1480)):
        character(cv, x, 1000, h=520, face=1 if x < 960 else -1, arms=((80, 90), (100, 90)), mouth="smile",
                  **dict(glasses=k % 2 == 0, scarf=False, coat=[(90, 90, 110), (150, 100, 80), (70, 110, 90), (110, 70, 90)][k]))
    cv.rect(820, 380, 1100, 640, fill=PAPER, w=5)
    stamp(cv, 960, 520, "موافقة", size=50, color=(40, 150, 70))
    cv.save("scene_65.png")


def s66():  # سامي يشير إلى نفسه
    cv = Canvas()
    room(cv, seed=66)
    cv.glow(960, 500, 600, (255, 230, 170), 110)
    character(cv, 960, 1040, h=820, face=0, arms=((150, -20), (80, 90)), hands=("point", "open"), mouth="smile", brows="neutral", **VIEWER)
    cv.save("scene_66.png")


def s67():  # تعليقات بأرقام الفولت
    cv = Canvas()
    dark_bg(cv, (40, 30, 50), (70, 50, 70))
    cols = [(250, 248, 240), (220, 240, 255), (255, 236, 200), (230, 255, 230), (255, 220, 220)]
    vals = ["75 V", "150 V", "?", "300 V", "0 V"]
    for k, (x, y) in enumerate(((420, 300), (1460, 290), (960, 520), (520, 780), (1400, 790))):
        comment_bubble(cv, x, y, w=400, h=180, fill=cols[k])
        if vals[k] == "?":
            question(cv, x, y, 140, c=OUT)
        else:
            text(cv, x, y, vals[k], 76, color=(60, 60, 80))
    cv.save("scene_67.png")


# ---------- خاتمة القناة: سامي يخاطب المتابعين ----------
def cta_room(cv, seed=68):
    room(cv, seed=seed, wall0=(70, 56, 80), wall1=(120, 96, 120))
    cv.glow(1300, 450, 700, (255, 200, 150), 110)


def s68():  # سامي يلوّح وزر الاشتراك
    cv = Canvas()
    cta_room(cv)
    character(cv, 520, 1040, h=860, face=0, arms=((-140, -100), (80, 90)), mouth="grin", brows="raised", **VIEWER)
    subscribe_button(cv, 1300, 480, s=1.15)
    cursor_hand(cv, 1600, 560, s=0.8)
    cv.save("scene_68.png", vig=0.45)


def s69():  # يشير إلى الجرس
    cv = Canvas()
    cta_room(cv, seed=69)
    o, head, r = character(cv, 520, 1040, h=860, face=1, arms=((-20, -30), (80, 90)), hands=("point", "open"), mouth="grin", **VIEWER)
    bell(cv, 1300, 470, s=1.3)
    subscribe_button(cv, 1300, 900, s=0.55, pressed=True)
    cv.save("scene_69.png", vig=0.45)


def s70():  # يرفع إبهامه وأيقونة الإعجاب
    cv = Canvas()
    cta_room(cv, seed=70)
    o, head, r = character(cv, 520, 1040, h=860, face=0, arms=((-60, -100), (80, 90)), hands=("fist", "open"), mouth="grin", wink=True, **VIEWER)
    like_icon(cv, 1300, 480, s=1.15)
    cv.save("scene_70.png", vig=0.45)


ALL = [s49, s50, s51, s52, s53, s54, s55, s56, s57, s58, s59, s60, s61, s62, s63, s64, s65, s66, s67, s68, s69, s70]
