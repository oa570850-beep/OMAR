"""المشاهد ٤٩–٧٠: الفخّ المعاكس والمفاجأة والخاتمة وخاتمة القناة."""
from lib import *  # noqa
from scenes_a import office, asylum


def crossed(cv, x, gy, h, face, look, **kw):
    return character(cv, x, gy, h=h, face=face, arms=((50, 170), (130, 10)), **dict(look, **kw))


def s49():  # «لن يحدث عندنا»
    cv = Canvas()
    day_sky(cv, ground=800)
    asylum(cv, 900, 1820, 800, 320)
    crossed(cv, 560, 1040, 760, 0, PSY, mouth="smile", brows="angry")
    cv.save("scene_49.png")


def s50():  # روزنهان بالهاتف يبتسم
    cv = Canvas()
    office(cv, seed=50)
    table_desk(cv, 300, 1000, 700, 1000)
    old_phone(cv, 520, 640, s=0.9)
    o, head, r = character(cv, 1220, 1020, h=720, face=-1, arms=((-160, -120), (80, 90)), mouth="grin", wink=True, **ROSEN)
    cv.rrect(head[0] - 1.3 * r, head[1] - 0.2 * r, head[0] - 0.7 * r, head[1] + 0.6 * r, 20, fill=(40, 40, 44), w=4)
    calendar_x(cv, 620, 300, 3, 1, 110, 0)
    text(cv, 785, 355, "٣ أشهر", 46)
    cv.save("scene_50.png")


def s51():  # موظفون بعدسات مكبرة
    cv = Canvas()
    hospital_hall(cv, seed=51)
    for k in range(5):
        character(cv, 860 + k * 220, 1000, h=520, face=-1, arms=((80, 95), (100, 85)), mouth="flat", **PATIENT)
    o, head, r = character(cv, 420, 1020, h=660, face=1, arms=((-20, -10), (100, 85)), brows="angry", mouth="flat", **PSY)
    magnifier(cv, o[0][0] + 80, o[0][1] - 40, s=1.1, ang=150)
    o2, h2, r2 = nurse(cv, 200, 1020, h=600, face=1, arms=((-30, -20), (100, 85)), brows="angry", mouth="flat")
    cv.save("scene_51.png")


def s52():  # ملصقات: مزيّف
    cv = Canvas()
    hospital_hall(cv, seed=52)
    for k in range(6):
        x = 260 + k * 280
        character(cv, x, 1000, h=520, face=0, arms=((80, 95), (100, 85)), brows="worried" if k % 2 == 0 else "raised", mouth="o", **PATIENT)
        if k in (0, 2, 3, 5):
            tag(cv, x, 760, "مزيّف", size=40, ang=-8 + k * 3)
    cv.save("scene_52.png")


def s53():  # طبيب يشير بشكّ
    cv = Canvas()
    hospital_hall(cv, seed=53)
    for k in range(4):
        character(cv, 900 + k * 260, 1000, h=520, face=-1, arms=((80, 95), (100, 85)), mouth="flat", **PATIENT)
    character(cv, 420, 1020, h=700, face=1, arms=((-20, -10), (80, 90)), hands=("point", "open"), brows="angry", mouth="flat", **PSY)
    question(cv, 1300, 250, 160)
    cv.save("scene_53.png")


def s54():  # روزنهان يضحك وظرف فارغ
    cv = Canvas()
    office(cv, seed=54)
    table_desk(cv, 860, 1500, 700, 1000)
    envelope(cv, 1180, 600, s=0.9)
    o, head, r = character(cv, 560, 1020, h=740, face=1, arms=((-150, -110), (80, 90)), mouth="grin", brows="raised", **ROSEN)
    text(cv, 1180, 600, "0", 90, color=RED2)
    cv.save("scene_54.png")


def s55():  # مرآة تعكس الصورة بالمقلوب
    cv = Canvas()
    dark_bg(cv, (40, 40, 54), (80, 80, 100))
    cv.ell(1180, 540, 340, 440, fill=(170, 200, 220), w=14)
    cv.ell(1180, 540, 300, 400, fill=(200, 226, 240), w=4)
    character(cv, 500, 1020, h=640, face=1, arms=((80, 95), (100, 85)), mouth="smile", **PSEUDO)
    tag(cv, 500, 740, "مريض", size=46)
    character(cv, 1180, 900, h=520, face=-1, arms=((80, 95), (100, 85)), mouth="flat", **PATIENT)
    tag(cv, 1180, 680, "سليم", size=40, tc=(30, 130, 60))
    cv.line([(980, 260), (1060, 200)], w=10, c=(255, 255, 255, 150))
    cv.save("scene_55.png")


def s56():  # دليل التشخيص الجديد ١٩٨٠
    cv = Canvas()
    room(cv, seed=56)
    cv.rect(560, 120, 1360, 1000, fill=(60, 90, 140), w=8)
    cv.rect(600, 160, 1320, 960, fill=(70, 104, 160), w=3)
    text(cv, 960, 270, "DSM-III", 100, color=(255, 255, 255))
    text(cv, 960, 380, "1980", 60, color=GOLD)
    for k in range(5):
        y = 480 + k * 90
        cv.circle(700, y, 26, fill=(255, 255, 255), w=3)
        text(cv, 700, y + 2, str(k + 1), 30, color=(60, 90, 140))
        cv.line([(760, y), (1240 - (k % 2) * 140, y)], w=10, c=(220, 230, 250))
    cv.save("scene_56.png")


def s57():  # سوزانا كاهالان وكتاب
    cv = Canvas()
    room(cv, seed=57, wall0=(80, 70, 90), wall1=(130, 116, 140))
    bookshelf(cv, 100, 140, 600, 780, rows=4, seed=7)
    o, head, r = woman(cv, 1100, 1020, CAHALAN, h=720, face=0, arms=((80, 95), (-30, -60)), mouth="smile")
    bx, by = o[1]
    cv.rect(bx - 10, by - 220, bx + 200, by + 40, fill=(40, 40, 46), w=5)
    question(cv, bx + 95, by - 90, 130)
    cv.save("scene_57.png")


def s58():  # كاهالان أمام صورة دماغ ملتهب
    cv = Canvas()
    dark_bg(cv, (24, 30, 40), (50, 60, 76))
    cv.rect(820, 120, 1720, 860, fill=(16, 20, 26), w=8)
    brain(cv, 1270, 440, s=1.15, color=(160, 170, 190))
    cv.glow(1180, 420, 200, (255, 60, 50), 200)
    woman(cv, 460, 1040, CAHALAN, h=720, face=1, arms=((-20, -10), (80, 90)), hands=("point", "open"), mouth="o", brows="raised")
    cv.save("scene_58.png")


def s59():  # صناديق أوراق ومصباح
    cv = Canvas()
    room(cv, seed=59, wall0=(40, 36, 40), wall1=(70, 62, 66), floor0=(70, 60, 56), floor1=(36, 30, 30))
    for k, (x, y) in enumerate(((140, 560), (420, 560), (280, 360), (1440, 560), (1700, 560), (1560, 360))):
        cv.rect(x, y, x + 240, y + 200, fill=(180, 150, 110), w=5)
        cv.line([(x, y + 60), (x + 240, y + 60)], w=4)
    o, head, r = woman(cv, 960, 1020, CAHALAN, h=700, face=1, arms=((-20, 10), (80, 90)), mouth="o", brows="raised")
    fx, fy = o[0]
    cv.poly([(fx, fy), (fx + 600, fy - 200), (fx + 600, fy + 160)], fill=(255, 240, 180, 70), out=None)
    cv.rrect(fx - 20, fy - 20, fx + 50, fy + 20, 8, fill=(80, 80, 86), w=4)
    cv.save("scene_59.png", vig=0.7)


def s60():  # ملف قديم بأسطر مظللة بالأحمر
    cv = Canvas()
    dark_bg(cv, (50, 44, 40), (90, 80, 70))
    cv.rect(500, 80, 1420, 1040, fill=(236, 226, 196), w=6)
    text(cv, 960, 180, "ADMISSION", 60, color=(90, 80, 70))
    for k in range(12):
        y = 290 + k * 60
        hl = k in (3, 4, 7, 8, 9)
        if hl:
            cv.rect(570, y - 20, 1350, y + 20, fill=(240, 80, 70, 120), out=None)
        cv.line([(580, y), (1340 - (k % 3) * 100, y)], w=8, c=(110, 100, 90))
    magnifier(cv, 1420, 760, s=1.3, ang=40)
    cv.save("scene_60.png")


def s61():  # ٢ من ٧
    cv = Canvas()
    dark_bg(cv, (30, 30, 40), (60, 60, 76))
    for k in range(7):
        x = 300 + k * 220
        if k in (2, 5):
            mini_person(cv, x, 800, s=3.0, color=LANDO["coat"] if k == 2 else (150, 110, 80))
        else:
            ghost(cv, x, 800, s=3.0, alpha=40)
    cv.save("scene_61.png")


def s62():  # هاري لاندو وورقته في السلة
    cv = Canvas()
    room(cv, seed=62)
    character(cv, 520, 1020, h=720, face=1, arms=((-150, -110), (80, 90)), mouth="grin", **LANDO)
    bubble(cv, 680, 200, 300, 120, "", tail=(-1, 1))
    heart(cv, 680, 200, s=0.3, color=(60, 180, 90))
    cv.poly([(1260, 720), (1520, 720), (1490, 1020), (1290, 1020)], fill=(110, 110, 116), w=6)
    for k in range(4):
        cv.line([(1300 + k * 60, 740), (1310 + k * 54, 1000)], w=4, c=(80, 80, 86))
    cv.rot_rect(1400, 600, 180, 230, 30, fill=PAPER, lw=5)
    for k in range(4):
        cv.line([(1350, 560 + k * 30), (1440, 580 + k * 30)], w=4, c=(150, 150, 150))
    cv.arrow(1400, 720 - 30, 1390, 760, c=RED2, w=8, head=26)
    cv.save("scene_62.png")


def s63():  # خمسة ظلال تتلاشى
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (50, 50, 64), (20, 20, 26))
    for k in range(5):
        ghost(cv, 360 + k * 300, 860, s=3.2, alpha=80 - k * 14)
    question(cv, 960, 220, 200, c=(220, 220, 240))
    cv.save("scene_63.png", vig=0.7)


def s64():  # شمعة وصورة روزنهان
    cv = Canvas()
    dark_bg(cv, (20, 18, 22), (44, 38, 40))
    cv.glow(960, 420, 600, (255, 210, 140), 110)
    cv.rect(700, 140, 1220, 760, fill=WOOD, w=6)
    cv.rect(730, 170, 1190, 730, fill=(200, 190, 170), w=3)
    E.character(cv, 960, 1000, h=700, face=0, arms=((80, 95), (100, 85)), mouth="smile", **ROSEN)
    cv.rect(700, 760, 1220, 1080, fill=(20, 18, 22), out=None)
    candle(cv, 1400, 900, s=1.6)
    text(cv, 960, 830, "1929 - 2012", 50, color=(230, 220, 200))
    question(cv, 1500, 300, 160)
    cv.save("scene_64.png", vig=0.65)


def s65():  # سامي ينظر إلى شخص عليه ملصق
    cv = Canvas()
    room(cv, seed=65)
    character(cv, 560, 1020, h=740, face=1, arms=((80, 95), (100, 85)), brows="worried", mouth="flat", **VIEWER)
    character(cv, 1300, 1020, h=700, face=-1, arms=((80, 95), (100, 85)), mouth="flat", **dict(glasses=False, scarf=False, coat=(120, 130, 150)))
    tag(cv, 1300, 720, "مختلف", size=56)
    cv.save("scene_65.png")


def s66():  # سامي يزيل الملصق ويبتسمان
    cv = Canvas()
    room(cv, seed=66)
    cv.glow(960, 500, 700, (255, 230, 170), 110)
    o, head, r = character(cv, 760, 1020, h=740, face=1, arms=((-10, 20), (100, 85)), mouth="grin", **VIEWER)
    character(cv, 1220, 1020, h=700, face=-1, arms=((-160, -120), (100, 85)), mouth="grin", **dict(glasses=False, scarf=False, coat=(120, 130, 150)))
    tag(cv, o[0][0] + 10, o[0][1] - 40, "مختلف", size=40, ang=-25)
    cv.save("scene_66.png")


def s67():  # فقاعات تعليقات
    cv = Canvas()
    dark_bg(cv, (40, 30, 50), (70, 50, 70))
    cols = [(250, 248, 240), (220, 240, 255), (255, 236, 200), (230, 255, 230)]
    for k, (x, y) in enumerate(((440, 300), (1440, 330), (560, 740), (1340, 760))):
        comment_bubble(cv, x, y, w=420, h=200, fill=cols[k])
        if k == 0:
            key(cv, x, y, s=1.0)
        elif k == 1:
            notebook(cv, x, y, w=110, h=140)
        elif k == 2:
            brain(cv, x, y - 30, s=0.22, folds=False)
        else:
            question(cv, x, y, 120, c=OUT)
    cv.save("scene_67.png")


def cta_room(cv, seed=68):
    room(cv, seed=seed, wall0=(56, 76, 80), wall1=(96, 126, 126))
    cv.glow(1300, 450, 700, (255, 200, 150), 110)


def s68():
    cv = Canvas()
    cta_room(cv)
    character(cv, 520, 1040, h=860, face=0, arms=((-140, -100), (80, 90)), mouth="grin", brows="raised", **VIEWER)
    subscribe_button(cv, 1300, 480, s=1.15)
    cursor_hand(cv, 1600, 560, s=0.8)
    cv.save("scene_68.png", vig=0.45)


def s69():
    cv = Canvas()
    cta_room(cv, seed=69)
    character(cv, 520, 1040, h=860, face=1, arms=((-20, -30), (80, 90)), hands=("point", "open"), mouth="grin", **VIEWER)
    bell(cv, 1300, 470, s=1.3)
    subscribe_button(cv, 1300, 900, s=0.55, pressed=True)
    cv.save("scene_69.png", vig=0.45)


def s70():
    cv = Canvas()
    cta_room(cv, seed=70)
    character(cv, 520, 1040, h=860, face=0, arms=((-60, -100), (80, 90)), hands=("fist", "open"), mouth="grin", wink=True, **VIEWER)
    like_icon(cv, 1300, 480, s=1.15)
    cv.save("scene_70.png", vig=0.45)


ALL = [s49, s50, s51, s52, s53, s54, s55, s56, s57, s58, s59, s60, s61, s62, s63, s64, s65, s66, s67, s68, s69, s70]
