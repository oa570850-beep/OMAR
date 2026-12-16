"""الخطّاف والمشاهد ١–٢٤: المقدمة والفصلان الأول والثاني وبداية الثالث."""
from lib import *  # noqa


def teacher_at_machine(cv, x=560, lit=None, face=1, mouth="flat", brows="worried", sweat=False, look=(1, 0), arms=None):
    """المعلّم جالسًا إلى الطاولة أمام الآلة (الطاولة على يمينه)."""
    stool(cv, x, 800 - 0.194 * 620, 800)
    o, head, r = character(cv, x, 800, h=620, face=face, sit=True, arms=arms or ((20, 40), (10, 30)),
                           brows=brows, mouth=mouth, sweat=sweat, look=look, **TEACHER)
    return o, head, r


def lab_setup(cv, lit=None, wall=True, seed=1):
    lab_room(cv, seed=seed)
    table_desk(cv, 640, 1300, 590, 800)
    shock_machine(cv, 660, 360, 1280, 590, lit=lit)
    if wall:
        partition(cv, 1460, 1920, 60, 800)


def s00():  # الخطّاف: إصبع على XXX وشرارات
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (60, 10, 14), (14, 8, 12))
    rays(cv, 1300, 520, color=(255, 90, 60, 24), n=24)
    shock_machine(cv, 80, 300, 1840, 760, lit=29)
    spark(cv, 1700, 420, s=1.6, seed=3)
    spark(cv, 1500, 300, s=1.0, seed=5)
    # إصبع ويد
    cv.rrect(1640, 560, 1730, 900, 40, fill=SKIN, w=6)
    cv.rrect(1590, 760, 1840, 1080, 70, fill=SKIN, w=6)
    cv.rect(1560, 980, 1880, 1080, fill=TEACHER["coat"], w=6)
    cv.save("scene_00.png", vig=0.65)


def s01():  # رجل أمام الآلة وخلف الجدار صراخ
    cv = Canvas()
    lab_setup(cv, lit=9)
    teacher_at_machine(cv, mouth="wavy", brows="worried", sweat=True)
    shout(cv, 1690, 330, 150, "!!!", size=90, seed=1)
    cv.save("scene_01.png")


def s02():  # المجرّب يقف خلف المعلّم
    cv = Canvas()
    lab_setup(cv, lit=12, wall=False)
    teacher_at_machine(cv, mouth="wavy", look=(-1, -1))
    character(cv, 300, 820, h=760, face=1, arms=((100, 95), (80, 85)), mouth="flat", **EXP)
    bubble(cv, 420, 150, 420, 120, "أرجوك، تابع", 50, tail=(-1, 1))
    cv.save("scene_02.png")


def s03():  # سامي يرفض بثقة
    cv = Canvas()
    room(cv, seed=3)
    o, head, r = character(cv, 860, 1020, h=760, face=0, arms=((80, 95), (-30, -60)), mouth="smile", brows="neutral", **VIEWER)
    stop_hand(cv, o[1][0] + 60, o[1][1] - 60, s=0.9)
    cv.save("scene_03.png")


def s04():  # إصبع على آخر مفتاح
    cv = Canvas()
    dark_bg(cv, (30, 14, 18), (70, 24, 26))
    shock_machine(cv, -600, 220, 2200, 900, lit=29)
    spark(cv, 1700, 500, s=1.3, seed=8)
    cv.rrect(1585, 620, 1665, 960, 38, fill=SKIN, w=6)
    cv.rrect(1530, 820, 1780, 1080, 70, fill=SKIN, w=6)
    cv.save("scene_04.png", vig=0.6)


def s05():  # ملف قديم مختوم وعلامة استفهام
    cv = Canvas()
    dark_bg(cv, (30, 26, 36), (70, 56, 60))
    rays(cv, 960, 540, color=(255, 210, 120, 16))
    folder(cv, 520, 300, 1400, 880, label="YALE  1961")
    stamp(cv, 1150, 760, "سرّي", size=70)
    question(cv, 1480, 380, 360)
    cv.save("scene_05.png")


def s06():  # مدينة رمادية وصحف تتطاير
    cv = Canvas()
    cv.vgrad((0, 0, W, 800), (120, 124, 134), (180, 180, 184))
    rnd = random.Random(6)
    x = 0
    while x < W:
        w, h = rnd.randint(140, 260), rnd.randint(260, 560)
        cv.rect(x, 800 - h, x + w, 800, fill=(96 + rnd.randint(-10, 10),) * 3, w=4)
        for wy in range(800 - h + 40, 780, 70):
            for wx in range(x + 24, x + w - 30, 60):
                cv.rect(wx, wy, wx + 30, wy + 36, fill=(200, 200, 180), w=2)
        x += w + rnd.randint(10, 40)
    cv.vgrad((0, 800, W, H), (110, 110, 112), (70, 70, 72))
    for k, (px, py, a) in enumerate(((400, 880, -12), (900, 940, 8), (1400, 860, -5), (1650, 600, 20), (300, 500, -25))):
        cv.rot_rect(px, py, 240, 170, a, fill=(238, 232, 214), lw=4)
        cv.rot_rect(px, py - 40, 200, 26, a, fill=(70, 70, 70), lw=0)
    cv.save("scene_06.png")


def courtroom(cv):
    room(cv, seed=7, wall0=(90, 60, 44), wall1=(140, 100, 70))
    for x in range(0, W, 240):
        cv.rect(x + 20, 80, x + 200, 700, fill=(120, 84, 60), w=3)
    cv.rect(300, 640, 1620, 1080, fill=(110, 76, 54), w=6)
    cv.rect(300, 640, 1620, 690, fill=(140, 100, 70), w=5)


def glass_booth(cv, x0, y0, x1, y1):
    cv.rect(x0, y0, x1, y1, fill=(200, 230, 240, 60), w=7)
    cv.line([(x0 + 40, y0 + 40), (x0 + 120, y0 + 160)], w=8, c=(255, 255, 255, 140))
    cv.line([(x0 + 80, y0 + 40), (x0 + 160, y0 + 160)], w=5, c=(255, 255, 255, 110))


def s07():  # قاعة محكمة وقفص زجاجي
    cv = Canvas()
    courtroom(cv)
    character(cv, 960, 640, h=420, face=0, arms=((80, 90), (100, 90)), mouth="flat", **dict(glasses=True, scarf=False, coat=(60, 60, 64)))
    glass_booth(cv, 760, 140, 1160, 660)
    for x in (400, 1500):
        character(cv, x, 1060, h=380, face=1 if x < 960 else -1, arms=((80, 90), (100, 90)), mouth="flat", **dict(glasses=False, scarf=False, coat=(40, 40, 50)))
    cv.save("scene_07.png")


def s08():  # يرفع كتفيه في القفص
    cv = Canvas()
    courtroom(cv)
    o, head, r = character(cv, 960, 700, h=560, face=0, arms=((-20, -100), (200, 280)), brows="raised", mouth="flat", **dict(glasses=True, scarf=False, coat=(60, 60, 64)))
    glass_booth(cv, 680, 80, 1240, 720)
    bubble(cv, 1530, 260, 520, 130, "", tail=(-1, 1))
    text(cv, 1530, 264, "أوامر فقط", 60)
    cv.save("scene_08.png")


def s09():  # ميلغرام يفكّر: شرير أم عادي؟
    cv = Canvas()
    room(cv, seed=9)
    o, head, r = character(cv, 520, 1000, h=680, face=1, arms=((-150, -100), (80, 90)), hands=("fist", "open"), brows="worried", mouth="flat", look=(1, -1), **MILGRAM)
    question(cv, 520, 140, 200)
    p = (1180, 1000)
    o2, h2, r2 = character(cv, 1180, 1000, h=540, face=-1, arms=((100, 90), (80, 90)), brows="angry", mouth="grin", **dict(glasses=False, scarf=False, coat=(70, 40, 50)))
    cv.poly([(h2[0] - 0.7 * r2, h2[1] - 0.8 * r2), (h2[0] - 0.95 * r2, h2[1] - 1.6 * r2), (h2[0] - 0.35 * r2, h2[1] - 0.95 * r2)], fill=(200, 40, 40), w=4)
    cv.poly([(h2[0] + 0.7 * r2, h2[1] - 0.8 * r2), (h2[0] + 0.95 * r2, h2[1] - 1.6 * r2), (h2[0] + 0.35 * r2, h2[1] - 0.95 * r2)], fill=(200, 40, 40), w=4)
    character(cv, 1580, 1000, h=540, face=-1, arms=((100, 90), (80, 90)), mouth="smile", **TEACHER)
    text(cv, 1380, 640, "أم", 80, color=GOLD, stroke=5)
    cv.save("scene_09.png")


def s10():  # ميلغرام أمام مبنى الجامعة
    cv = Canvas()
    day_sky(cv, ground=800)
    university(cv, 300, 1620, 800, 260)
    character(cv, 1500, 1040, h=620, face=-1, arms=((100, 90), (60, 100)), mouth="smile", **MILGRAM)
    cv.save("scene_10.png")


def s11():  # مسرح وقناعان
    cv = Canvas()
    dark_bg(cv, (30, 16, 20), (60, 30, 34))
    curtains(cv, open_frac=0.55)
    cv.vgrad((0, 880, W, H), (120, 80, 50), (70, 46, 30))
    spotlight(cv, 960, 880)
    mini_person(cv, 960, 900, s=2.4, color=TEACHER["coat"])
    theater_mask(cv, 460, 420, s=1.0, happy=True)
    theater_mask(cv, 1460, 420, s=1.0, happy=False, color=(200, 210, 240))
    cv.save("scene_11.png", vig=0.65)


def s12():  # إعلان في صحيفة
    cv = Canvas()
    room(cv, seed=12, wall0=(120, 100, 80), wall1=(170, 150, 120))
    newspaper(cv, 360, 90, 1560, 1000, seed=3)
    cv.rect(520, 300, 1400, 860, fill=(250, 246, 230), w=8)
    text(cv, 960, 400, "مطلوب رجال", 80)
    text(cv, 960, 500, "لدراسة عن الذاكرة", 60)
    brain(cv, 960, 680, s=0.4, folds=True)
    text(cv, 960, 820, "$4.50", 54, color=(30, 110, 50))
    cv.save("scene_12.png")


def s13():  # صف من رجال عاديين
    cv = Canvas()
    day_sky(cv, ground=800, sun=(1700, 160))
    looks = [dict(glasses=False, scarf=False, coat=(60, 80, 150)), dict(glasses=True, scarf=False, coat=(150, 110, 80)),
             dict(glasses=False, scarf=False, coat=(110, 104, 88), mustache=True), dict(glasses=True, scarf=True, coat=(90, 130, 100)),
             dict(glasses=False, scarf=False, coat=(170, 80, 60))]
    for k, lk in enumerate(looks):
        o, head, r = character(cv, 260 + k * 350, 1000, h=560 - (k % 2) * 40, face=0, arms=((80, 90), (100, 90)), mouth="smile", **lk)
        if k == 0:
            cap(cv, head, r, color=(40, 60, 120))
        if k == 2:
            cap(cv, head, r)
    cv.save("scene_13.png")


def s14():  # المختبر والمجرّب
    cv = Canvas()
    lab_room(cv, seed=14)
    bookshelf(cv, 120, 140, 620, 760, rows=4, seed=3)
    table_desk(cv, 1100, 1800, 600, 800)
    for k in range(3):
        cv.rect(1150 + k * 210, 430, 1330 + k * 210, 600, fill=(90, 96, 104), w=5)
        cv.circle(1240 + k * 210, 500, 40, fill=(230, 230, 220), w=4)
        cv.line([(1240 + k * 210, 500), pt(1240 + k * 210, 500, -60 + k * 40, 32)], w=4)
    character(cv, 860, 1000, h=720, face=1, arms=((100, 95), (80, 85)), mouth="flat", **EXP)
    cv.save("scene_14.png")


def s15():  # والاس يصافح المعلّم
    cv = Canvas()
    lab_room(cv, seed=15)
    character(cv, 700, 1000, h=660, face=1, arms=((10, -10), (100, 90)), mouth="smile", **TEACHER)
    character(cv, 1140, 1000, h=660, face=-1, arms=((170, 190), (80, 90)), mouth="grin", **WALLACE)
    cv.save("scene_15.png")


def s16():  # سبورة: معلّم ← متعلّم
    cv = Canvas()
    lab_room(cv, seed=16)
    chalkboard(cv, 300, 120, 1620, 700)
    mini_person(cv, 600, 560, s=2.6, color=(240, 240, 230), head=(240, 240, 230), w=6)
    mini_person(cv, 1320, 560, s=2.6, color=(240, 240, 230), head=(240, 240, 230), w=6)
    cv.arrow(760, 420, 1150, 420, c=CHALK, w=10, head=34)
    text(cv, 600, 640, "معلّم", 52, color=CHALK)
    text(cv, 1320, 640, "متعلّم", 52, color=CHALK)
    character(cv, 1700, 1040, h=560, face=-1, arms=((-160, -120), (80, 90)), hands=("point", "open"), mouth="flat", **EXP)
    cv.save("scene_16.png")


def s17():  # يد تسحب ورقة من قبعة
    cv = Canvas()
    dark_bg(cv, (40, 44, 50), (80, 86, 90))
    cv.glow(960, 600, 600, (255, 230, 180), 120)
    cv.rrect(560, 760, 1360, 820, 20, fill=(40, 40, 44), w=6)
    cv.poly([(680, 780), (1240, 780), (1180, 360), (740, 360)], fill=(50, 50, 56), w=6)
    cv.ell(960, 360, 220, 40, fill=(30, 30, 34), w=6)
    cv.rot_rect(1000, 250, 180, 120, -10, fill=(250, 246, 230), lw=5)
    cv.rrect(1030, 80, 1160, 240, 50, fill=SKIN, w=6)
    cv.save("scene_17.png")


def s18():  # ورقتان: معلّم ومعلّم
    cv = Canvas()
    dark_bg(cv, (40, 44, 50), (80, 86, 90))
    for x, a in ((620, -6), (1300, 5)):
        cv.rot_rect(x, 560, 520, 340, a, fill=(250, 246, 230), lw=6)
        text(cv, x, 560, "معلّم", 110)
    stamp(cv, 960, 860, "مزوّرة", size=70)
    cv.save("scene_18.png")


def s19():  # والاس مربوط بالكرسي
    cv = Canvas()
    lab_room(cv, seed=19, dark=True)
    cv.rect(800, 480, 1120, 520, fill=WOOD_D, w=5)
    cv.rect(1080, 300, 1120, 800, fill=WOOD_D, w=5)
    o, head, r = character(cv, 960, 800, h=620, face=-1, sit=True, arms=((80, 10), (100, 0)), brows="worried", mouth="flat", **WALLACE)
    for y in (560, 640):
        cv.rect(860, y, 1100, y + 26, fill=(70, 50, 40), w=4)
    hx = o[0][0]
    cv.rect(hx - 30, o[0][1] - 20, hx + 30, o[0][1] + 20, fill=(150, 150, 160), w=4)
    cv.line([(hx, o[0][1]), (hx - 200, o[0][1] + 120), (300, 900), (0, 940)], w=7, c=(40, 40, 44))
    cv.save("scene_19.png")


def s20():  # «قلبي ضعيف»
    cv = Canvas()
    lab_room(cv, seed=20)
    character(cv, 640, 1000, h=660, face=1, arms=((-130, -60), (80, 90)), brows="worried", mouth="wavy", **WALLACE)
    heart(cv, 420, 360, s=0.9)
    character(cv, 1280, 1000, h=720, face=-1, arms=((-20, -90), (80, 90)), mouth="smile", **EXP)
    cv.save("scene_20.png")


def s21():  # المعلّم أمام الآلة
    cv = Canvas()
    lab_setup(cv, wall=True)
    teacher_at_machine(cv, mouth="flat", brows="neutral")
    cv.save("scene_21.png")


def s22():  # لوحة المفاتيح وسهم ١٥ ← ٤٥٠
    cv = Canvas()
    dark_bg(cv, (40, 42, 50), (70, 74, 84))
    shock_machine(cv, 60, 200, 1860, 760)
    cv.arrow(160, 880, 1760, 880, c=(250, 200, 80), w=14, head=44)
    text(cv, 160, 960, "15 V", 60, color=(140, 220, 140))
    text(cv, 1760, 960, "450 V", 60, color=(255, 90, 70))
    cv.save("scene_22.png")


def s23():  # ملصقات التحذير
    cv = Canvas()
    dark_bg(cv, (30, 30, 36), (60, 60, 70))
    labels = ["خفيفة", "متوسطة", "قوية", "قوية جدًّا", "شديدة", "شديدة جدًّا", "خطر", "XXX"]
    for k, s in enumerate(labels):
        x0 = 40 + k * 232
        cv.rrect(x0, 380, x0 + 216, 640, 16, fill=SW_COLS[k] if k < 7 else (30, 20, 20), w=6)
        text(cv, x0 + 108, 510, s, 40 if k < 7 else 64, color=OUT if k < 6 else (255, 230, 220) if k == 6 else (255, 70, 50))
    cv.arrow(100, 760, 1820, 760, c=(255, 120, 80), w=12, head=40)
    cv.save("scene_23.png")


def s24():  # صدمة تجريبية للمعلّم
    cv = Canvas()
    lab_room(cv, seed=24)
    o, head, r = character(cv, 900, 1000, h=700, face=1, arms=((10, 0), (-140, -100)), legs=((70, 100), (110, 80)),
                           brows="raised", mouth="o", **TEACHER)
    cv.rect(o[0][0] - 10, o[0][1] - 20, o[0][0] + 90, o[0][1] + 20, fill=(160, 160, 170), w=4)
    spark(cv, o[0][0] + 40, o[0][1], s=0.8, seed=4)
    motion_lines(cv, 620, 400, n=4, dx=-40)
    cv.save("scene_24.png")


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20,
       s21, s22, s23, s24]
