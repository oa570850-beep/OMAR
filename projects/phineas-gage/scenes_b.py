"""المشاهد ٢٣–٤٥: نهاية الفصل الثاني، والفصلان الثالث والرابع."""
from lib import *  # noqa
from scenes_a import worksite


def s23():  # تابوت وشمعة
    cv = Canvas()
    night_room(cv, seed=23)
    coffin(cv, 1300, 560, s=1.4)
    candle(cv, 760, 760, s=1.3)
    table(cv, 600, 920, 800, 1000)
    cv.save("scene_23.png", vig=0.85)


def s24():  # هارلو يعتني بغيج وضوء الفجر
    cv = Canvas()
    night_room(cv, seed=24)
    E.arched_window(cv, (1450, 120, 1800, 600), (60, 80, 140), (255, 190, 140), sun=(1625, 520))
    cv.glow(1625, 450, 600, (255, 190, 130), 90)
    bed(cv, 420, 1200, 780, 1030)
    o, head, r = character(cv, 580, 780 + 0.194 * 500, h=500, face=1, sit=True, arms=((100, 95), (80, 85)), mouth="smile", **GAGE)
    blanket(cv, 600, 1200, 820, color=(120, 120, 140))
    bandage(cv, head, r)
    character(cv, 1340, 1020, h=600, face=-1, arms=((150, 200), (80, 90)), brows="worried", mouth="smile", **HARLOW)
    cv.save("scene_24.png", vig=0.7)


def farmhouse(cv, x, gy):
    cv.rect(x - 260, gy - 360, x + 260, gy, fill=(236, 226, 200), w=6)
    cv.poly([(x - 300, gy - 360), (x + 300, gy - 360), (x, gy - 560)], fill=(150, 60, 50), w=6)
    cv.rect(x - 60, gy - 200, x + 60, gy, fill=WOOD, w=5)
    for wx in (-180, 120):
        cv.rect(x + wx, gy - 300, x + wx + 70, gy - 220, fill=(250, 220, 150), w=4)


def s25():  # يعود إلى بيت أهله
    cv = Canvas()
    day_sky(cv, ground=800, sun=(300, 180))
    farmhouse(cv, 1400, 860)
    character(cv, 1150, 1000, h=460, face=-1, arms=((-150, -110), (80, 90)), mouth="grin", coat=(120, 90, 140), glasses=False, scarf=False)
    character(cv, 1660, 1000, h=480, face=-1, arms=((-150, -110), (80, 90)), mouth="grin", **WORKER2)
    o, head, r = character(cv, 600, 1000, h=600, face=1, arms=((60, 100), (110, 80)), mouth="smile", **GAGE)
    cap(cv, head, r)
    cv.save("scene_25.png", vig=0.45)


def s26():  # مبتسم تحت الشمس
    cv = Canvas()
    day_sky(cv, ground=800, sun=(960, 260))
    rays(cv, 960, 260, color=(255, 240, 180, 30))
    o, head, r = character(cv, 960, 1020, h=680, face=0, arms=((-140, -110), (-40, -70)), mouth="grin", **GAGE)
    cap(cv, head, r)
    cv.save("scene_26.png", vig=0.45)


def s27():  # أصدقاء يتهامسون
    cv = Canvas()
    room(cv, seed=27)
    o, head, r = character(cv, 1450, 1000, h=600, face=-1, arms=((100, 95), (80, 85)), mouth="flat", **GAGE)
    cap(cv, head, r)
    character(cv, 420, 1000, h=560, face=1, arms=((-20, -100), (80, 90)), brows="worried", mouth="flat", **WORKER)
    character(cv, 700, 1000, h=560, face=-1, arms=((100, 95), (170, 220)), brows="worried", mouth="o", **WORKER2)
    question(cv, 560, 280, 150)
    cv.save("scene_27.png", vig=0.6)


def s28():  # غاضب يصرخ
    cv = Canvas()
    worksite(cv, seed=28)
    cv.glow(800, 500, 500, (255, 80, 60), 110)
    o, head, r = character(cv, 760, 1000, h=640, face=1, arms=((-40, -20), (-140, -160)), hands=("fist", "fist"), brows="angry", mouth="o", **GAGE)
    cap(cv, head, r)
    anger_bubble(cv, 1180, 280, 360, 170)
    character(cv, 1500, 1000, h=520, face=-1, arms=((-150, -110), (-30, -70)), legs=((70, 100), (110, 70)), brows="worried", mouth="o", sweat=True, **WORKER)
    cv.save("scene_28.png", vig=0.6)


def s29():  # عنيد يدير وجهه عن ناصحه
    cv = Canvas()
    room(cv, seed=29)
    o, head, r = character(cv, 1200, 1000, h=620, face=1, arms=((150, 30), (30, 150)), brows="angry", mouth="flat", **GAGE)
    cap(cv, head, r)
    character(cv, 650, 1000, h=600, face=1, arms=((-20, -60), (80, 90)), hands=("point", "open"), brows="worried", mouth="o", **HARLOW)
    comment_bubble(cv, 480, 280, w=260, h=110)
    text(cv, 480, 280, "...", 70)
    cv.save("scene_29.png", vig=0.6)


def s30():  # خطط ممزقة
    cv = Canvas()
    night_room(cv, seed=30)
    rnd = random.Random(30)
    for _ in range(11):
        x, y, a = rnd.uniform(200, 1700), rnd.uniform(150, 950), rnd.uniform(-40, 40)
        cv.rot_rect(x, y, 150, 190, a, fill=PAPER, lw=4)
        cv.line([pt(x, y, a + 60, -80), pt(x, y, a + 100, 10), pt(x, y, a + 60, 90)], w=4, c=(150, 140, 125))
    o, head, r = character(cv, 960, 1000, h=600, face=0, arms=((-150, -110), (-30, -70)), brows="angry", mouth="wavy", **GAGE)
    cv.save("scene_30.png", vig=0.65)


def s31():  # باب الشركة مغلق
    cv = Canvas()
    room(cv, seed=31, wall0=(110, 100, 90), wall1=(160, 150, 136))
    cv.rect(1000, 240, 1360, 1000, fill=WOOD_D, w=6)
    cv.circle(1310, 640, 16, fill=BRASS, w=3)
    cv.rect(1060, 120, 1300, 200, fill=(230, 220, 190), w=5)
    cv.line([(1080, 160), (1280, 160)], w=8, c=(90, 92, 100))
    no_sign(cv, 1180, 460, 110)
    o, head, r = character(cv, 620, 1000, h=620, face=1, arms=((100, 95), (80, 85)), brows="worried", mouth="flat", **GAGE)
    cap(cv, head, r)
    cv.save("scene_31.png", vig=0.6)


def s32():  # هارلو يكتب على ضوء شمعة
    cv = Canvas()
    night_room(cv, seed=32)
    table(cv, 760, 1500, 760, 1000)
    candle(cv, 1380, 720, s=1.2)
    notebook(cv, 1080, 720, w=220, h=150, ang=-4)
    pencil(cv, 1000, 640, 1050, 700)
    character(cv, 620, 1000, h=620, face=1, sit=False, arms=((10, -20), (40, 10)), brows="worried", mouth="flat", **HARLOW)
    cv.save("scene_32.png", vig=0.75)


def s33():  # ثلاث علامات صح وعلامة استفهام
    cv = Canvas()
    dark_bg(cv, (30, 36, 46), (60, 60, 76))
    xs = (330, 750, 1170, 1590)
    # الذكاء: مصباح، الذاكرة: كتاب، الكلام: فقاعة، والرابعة: الشخصية
    for i, x in enumerate(xs):
        cv.rrect(x - 170, 260, x + 170, 640, 40, fill=(250, 246, 236), w=6)
    cv.glow(330, 420, 120, (255, 230, 120), 120)
    cv.circle(330, 400, 70, fill=(255, 236, 140), w=5)
    cv.rect(305, 470, 355, 520, fill=(170, 170, 176), w=4)
    E.open_book(cv, 750, 470, w=220)
    comment_bubble(cv, 1170, 430, w=220, h=120)
    character(cv, 1590, 600, h=300, face=0, arms=((100, 95), (80, 85)), mouth="flat", **GAGE)
    for x in xs[:3]:
        cv.check(x, 800, 80)
    question(cv, 1590, 800, 200, c=RED)
    cv.save("scene_33.png", vig=0.5)


def s34():  # مسرح متحف الغرائب
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (60, 10, 20), (30, 6, 12))
    for x0, x1 in ((0, 360), (1560, W)):
        for k in range(6):
            xx = x0 + (x1 - x0) * k / 6
            cv.rect(xx, 0, xx + (x1 - x0) / 6, 820, fill=(170 - k * 6, 30, 40), w=3)
    cv.rect(0, 0, W, 90, fill=(150, 26, 36), w=4)
    cv.glow(960, 360, 500, (255, 230, 170), 130)
    cv.rect(300, 780, 1620, 860, fill=WOOD, w=5)
    o, head, r = character(cv, 960, 780, h=560, face=0, arms=((-140, -100), (80, 85)), hands=("fist", "open"), mouth="grin", **GAGE)
    closed_eye(cv, head, r)
    rod(cv, o[0][0] + 10, o[0][1] + 140, o[0][0] - 20, o[0][1] - 300, w=16)
    for i in range(9):
        x = 140 + i * 210
        cv.circle(x, 990, 70, fill=(40, 30, 34), out=None)
        cv.rect(x - 80, 1040, x + 80, 1100, fill=(40, 30, 34), out=None)
    cv.save("scene_34.png", vig=0.6)


def s35():  # يمشي وحده عند الغروب والفولاذ على كتفه
    cv = Canvas()
    dusk_sky(cv, ground=800, sun=(1500, 680))
    mountains(cv, 800, color=(110, 80, 100), seed=35)
    ground(cv, 800, (130, 100, 80), (70, 54, 44))
    cv.poly([(860, 800), (1060, 800), (1500, H), (420, H)], fill=(160, 126, 96), out=None)
    o, head, r = character(cv, 760, 1000, h=520, face=1, arms=((-40, -80), (80, 85)), legs=((70, 100), (110, 80)), mouth="flat", **GAGE)
    cap(cv, head, r)
    rod(cv, o[0][0] - 220, o[0][1] + 60, o[0][0] + 160, o[0][1] - 40, w=14)
    cv.save("scene_35.png", vig=0.65)


def s36():  # دماغ يمر به الفولاذ
    cv = Canvas()
    dark_bg(cv, (30, 20, 30), (60, 36, 50))
    rays(cv, 960, 540, color=(255, 160, 120, 14))
    brain(cv, 980, 470, s=1.0)
    rod(cv, 640, 980, 860, 80, w=40)
    question(cv, 1600, 320, 220)
    cv.save("scene_36.png", vig=0.6)


def s37():  # شاشة حاسوب عليها الجمجمة
    cv = Canvas()
    room(cv, seed=37, wall0=(50, 60, 76), wall1=(90, 100, 120))
    table(cv, 300, 1620, 840, 1080)
    cv.rrect(520, 120, 1400, 740, 20, fill=(30, 34, 40), w=6)
    cv.rect(550, 150, 1370, 710, fill=(14, 30, 40), out=None)
    cv.rect(900, 740, 1020, 840, fill=(60, 64, 70), w=4)
    skull_side(cv, 960, 400, s=0.62, rod_path=True, glow_front=True)
    for k in range(6):
        cv.line([(570, 170 + k * 100), (1350, 170 + k * 100)], w=1.5, c=(60, 160, 180, 90))
    character(cv, 1700, 1000, h=560, face=-1, arms=((150, 200), (80, 90)), brows="raised", mouth="o", **DAMASIO)
    cv.save("scene_37.png", vig=0.55)


def s38():  # المدير التنفيذي في مقدمة الدماغ
    cv = Canvas()
    dark_bg(cv, (24, 28, 44), (52, 46, 64))
    brain(cv, 1060, 430, s=1.25, glow=(255, 180, 160))
    cv.glow(760, 470, 280, FRONT, 150)
    cv.ell(780, 500, 210, 170, fill=(255, 220, 140, 170), w=4)
    table(cv, 690, 870, 560, 640)
    character(cv, 760, 640, h=190, face=1, sit=True, arms=((20, -10), (40, 10)), mouth="smile", coat=(50, 54, 70), glasses=True, scarf=False)
    cv.rect(820, 540, 850, 560, fill=PAPER, w=2)
    cv.save("scene_38.png", vig=0.6)


def s39():  # خريطة، ميزان، لافتة تحذير
    cv = Canvas()
    dark_bg(cv, (30, 36, 46), (60, 60, 76))
    # خريطة
    cv.poly([(220, 300), (420, 260), (600, 300), (600, 700), (420, 660), (220, 700)], fill=(240, 226, 190), w=5)
    cv.line([(420, 260), (420, 660)], w=3, c=(170, 150, 120))
    cv.line([(260, 640), (340, 520), (460, 560), (560, 380)], w=6, c=RED)
    cv.circle(560, 380, 16, fill=RED, out=None)
    # ميزان
    cv.line([(960, 260), (960, 700)], w=10, c=BRASS)
    cv.line([(780, 340), (1140, 340)], w=10, c=BRASS)
    for x in (800, 1120):
        cv.line([(x, 340), (x - 60, 500)], w=3, c=BRASS)
        cv.line([(x, 340), (x + 60, 500)], w=3, c=BRASS)
        cv.chord([x - 80, 440, x + 80, 560], 0, 180, fill=BRASS, w=4)
    cv.rect(880, 700, 1040, 740, fill=BRASS, w=4)
    # لافتة تحذير
    cv.line([(1560, 720), (1560, 480)], w=12, c=(90, 92, 100))
    cv.poly([(1560, 250), (1720, 520), (1400, 520)], fill=(250, 200, 50), w=6)
    text(cv, 1560, 430, "!", 140)
    cv.save("scene_39.png", vig=0.5)


def s40():  # غاضب ويد قف من دماغه
    cv = Canvas()
    room(cv, seed=40)
    cv.glow(560, 500, 400, (255, 80, 60), 100)
    o, head, r = character(cv, 560, 1000, h=640, face=1, arms=((-40, -20), (100, 85)), hands=("fist", "open"), brows="angry", mouth="o", **VIEWER)
    hx, hy = head
    brain(cv, 1250, 330, s=0.45)
    cv.line([(hx + 1.2 * r, hy - 0.5 * r), (1060, 330)], w=4, c=(255, 255, 255, 120))
    stop_hand(cv, 1300, 700, s=1.4)
    cv.save("scene_40.png", vig=0.55)


def s41():  # سيارة بلا مكابح على منحدر
    cv = Canvas()
    day_sky(cv, ground=1080, sun=(1700, 160))
    cv.poly([(0, 480), (W, 1000), (W, H), (0, H)], fill=(110, 100, 90), out=None)
    cv.line([(0, 480), (W, 1000)], w=8, c=(70, 60, 54))
    import math as _m
    ang = _m.degrees(_m.atan2(520, W))
    car(cv, 900, 480 + 900 * 520 / W - 10, s=1.3, face=1, headlight=False)
    for k in range(6):
        x = 560 - k * 40
        cv.line([(x, 520 + x * 0.27), (x - 120, 470 + x * 0.27)], w=5, c=(255, 255, 255, 160))
    for k in range(8):
        x = 760 + k * 18
        cv.circle(x, 760 + (k % 3) * 10, 6, fill=(255, 200, 60), out=None)
    no_sign(cv, 1600, 400, 110)
    cv.circle(1600, 400, 60, fill=None, out=OUT, w=10)
    cv.save("scene_41.png", vig=0.45)


def heart(cv, x, y, s=1.0, color=(220, 60, 70)):
    cv.circle(x - 50 * s, y - 30 * s, 60 * s, fill=color, w=5)
    cv.circle(x + 50 * s, y - 30 * s, 60 * s, fill=color, w=5)
    cv.poly([(x - 106 * s, y - 6 * s), (x + 106 * s, y - 6 * s), (x, y + 120 * s)], fill=color, w=5)
    cv.ell(x, y - 20 * s, 90 * s, 40 * s, fill=color, out=None)


def s42():  # دماغ وقلب متداخلان
    cv = Canvas()
    dark_bg(cv, (30, 22, 36), (60, 40, 60))
    rays(cv, 960, 520, color=(255, 170, 170, 14))
    brain(cv, 820, 470, s=0.9, glow=(255, 180, 160))
    heart(cv, 1250, 560, s=1.6)
    cv.save("scene_42.png", vig=0.55)


def s43():  # داماسيو وصورة أشعة ومريض
    cv = Canvas()
    room(cv, seed=43, wall0=(70, 90, 100), wall1=(130, 150, 156))
    cv.rect(760, 140, 1200, 560, fill=(20, 24, 30), w=6)
    brain(cv, 980, 320, s=0.62, color=(170, 190, 200))
    cv.ell(860, 330, 70, 60, fill=(255, 120, 90, 160), out=None)
    character(cv, 560, 1000, h=620, face=1, arms=((-30, -40), (80, 90)), hands=("point", "open"), mouth="smile", **DAMASIO)
    E.stool(cv, 1450, 840, 1000)
    o, head, r = character(cv, 1450, 840, h=520, face=-1, sit=True, arms=((100, 60), (80, 120)), mouth="flat", **WORKER2)
    cv.save("scene_43.png", vig=0.55)


def s44():  # اختبار ممتاز ومفترق طرق
    cv = Canvas()
    day_sky(cv, ground=780, sun=None)
    ground(cv, 780, (120, 160, 100), (80, 120, 70))
    cv.poly([(840, 780), (1080, 780), (1300, H), (620, H)], fill=(196, 176, 140), out=None)
    cv.poly([(900, 780), (600, 560), (520, 560), (840, 780)], fill=(196, 176, 140), out=None)
    cv.poly([(1020, 780), (1400, 560), (1480, 560), (1080, 780)], fill=(196, 176, 140), out=None)
    cv.line([(960, 760), (960, 420)], w=12, c=WOOD_D)
    cv.poly([(960, 440), (720, 440), (680, 480), (720, 520), (960, 520)], fill=WOOD, w=5)
    cv.poly([(960, 540), (1200, 540), (1240, 580), (1200, 620), (960, 620)], fill=WOOD, w=5)
    o, head, r = character(cv, 960, 1040, h=440, face=0, arms=((-140, -110), (80, 90)), brows="worried", mouth="wavy", **WORKER2)
    question(cv, 1100, 720, 130)
    cv.rot_rect(320, 360, 240, 300, -6, fill=PAPER, lw=5)
    text(cv, 320, 380, "A+", 120, color=GREEN, stroke=3, stroke_color=OUT)
    cv.save("scene_44.png", vig=0.45)


def s45():  # تقويمان وساعة تدور
    cv = Canvas()
    room(cv, seed=45)
    for x0 in (320, 1240):
        E.calendar(cv, x0, 180, 4, 3, 80, checks=(), hooks=True)
    for x0, n in ((320, 6), (1240, 7)):
        cx, cy = E.cell_center(x0, 180, 4, 80, n)
        cv.circle(cx, cy, 36, fill=None, out=RED, w=6)
    clock_face(cv, 960, 300, 110, hour=7, minute=40)
    for k in range(3):
        cv.arc(960, 300, 140 + k * 20, -60 + k * 20, 20 + k * 20, w=5, c=(255, 255, 255, 140))
    o, head, r = character(cv, 960, 1020, h=480, face=0, arms=((-150, -150), (80, 90)), brows="worried", mouth="wavy", sweat=True, **WORKER2)
    cv.save("scene_45.png", vig=0.55)


ALL = [s23, s24, s25, s26, s27, s28, s29, s30, s31, s32, s33, s34, s35, s36, s37, s38, s39, s40, s41, s42, s43, s44, s45]
