"""المشاهد ٤٦–٦٦: نهاية الفصل الرابع، والفصلان الخامس والسادس، والخاتمة."""
from lib import *  # noqa
from scenes_b import heart, farmhouse


def scales(cv, cx, top, span=360):
    cv.line([(cx, top), (cx, top + 460)], w=12, c=BRASS)
    cv.line([(cx - span, top + 80), (cx + span, top + 80)], w=12, c=BRASS)
    cv.circle(cx, top, 22, fill=BRASS, w=4)
    for x in (cx - span, cx + span):
        cv.line([(x, top + 80), (x - 90, top + 300)], w=3, c=BRASS)
        cv.line([(x, top + 80), (x + 90, top + 300)], w=3, c=BRASS)
        cv.chord([x - 120, top + 240, x + 120, top + 360], 0, 180, fill=BRASS, w=5)
    cv.rect(cx - 110, top + 460, cx + 110, top + 500, fill=BRASS, w=5)


def s46():  # قلب ودماغ في ميزان متوازن
    cv = Canvas()
    dark_bg(cv, (30, 24, 40), (64, 48, 64))
    rays(cv, 960, 300, color=(255, 220, 160, 14))
    scales(cv, 960, 220)
    brain(cv, 600, 240, s=0.42)
    heart(cv, 1320, 230, s=0.9)
    cv.save("scene_46.png", vig=0.55)


def s47():  # سامي يصرخ ثم يندم
    cv = Canvas()
    room(cv, seed=47)
    cv.glow(480, 500, 380, (255, 80, 60), 100)
    o, head, r = character(cv, 480, 1000, h=600, face=1, arms=((-40, -20), (100, 85)), hands=("fist", "open"), brows="angry", mouth="o", **VIEWER)
    anger_bubble(cv, 820, 270, 300, 140)
    cv.arrow(860, 640, 1080, 640, c=GOLD, w=10, head=30)
    o, head, r = character(cv, 1440, 1000, h=600, face=0, arms=((160, 220), (80, 85)), brows="worried", mouth="flat", sweat=True, **VIEWER)
    hx, hy = head
    cv.ell(hx, hy + 0.45 * r, 0.32 * r, 0.16 * r, fill=SKIN, w=4)
    cv.save("scene_47.png", vig=0.55)


def s48():  # سامي يسهر مع هاتفه وورقة امتحان
    cv = Canvas()
    night_room(cv, seed=48)
    bed(cv, 420, 1300, 760, 1010)
    o, head, r = character(cv, 640, 760 + 0.194 * 520, h=520, face=1, sit=True, arms=((30, -40), (40, -50)), brows="raised", mouth="smile", **VIEWER)
    blanket(cv, 640, 1300, 800)
    P.phone(cv, 780, 560, ang=-15, w=70, h=120)
    table(cv, 1420, 1760, 780, 1000)
    cv.rot_rect(1590, 740, 200, 70, -4, fill=PAPER, lw=4)
    text(cv, 1590, 742, "امتحان", 40)
    clock_face(cv, 1590, 330, 90, hour=2, minute=10)
    cv.save("scene_48.png", vig=0.75)


def s49():  # شريط نمو الدماغ حتى ٢٥
    cv = Canvas()
    dark_bg(cv, (24, 30, 46), (50, 56, 76))
    x0, x1, y = 260, 1660, 720
    cv.rrect(x0, y - 50, x1, y + 50, 50, fill=(40, 44, 56), w=6)
    cv.rrect(x0 + 10, y - 40, x0 + (x1 - x0) * 0.82, y + 40, 40, fill=GREEN, out=None)
    for k, age in enumerate(("١٠", "١٥", "٢٠", "٢٥")):
        x = x0 + (x1 - x0) * (0.25 + 0.25 * k) - 40
        cv.line([(x, y + 60), (x, y + 100)], w=5, c=PAPER)
        text(cv, x, y + 160, age, 70, color=PAPER)
    for k, s in enumerate((0.25, 0.32, 0.4, 0.48)):
        x = x0 + (x1 - x0) * (0.25 + 0.25 * k) - 40
        brain(cv, x, 380 - s * 60, s=s, folds=k > 0)
    cv.glow(x1 - 40, 330, 220, FRONT, 140)
    cv.save("scene_49.png", vig=0.5)


def pedal(cv, x, y, w, h, color):
    cv.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 20, fill=color, w=5)
    for k in range(3):
        cv.line([(x - w / 3, y - h / 4 + k * h / 4), (x + w / 3, y - h / 4 + k * h / 4)], w=4, c=(30, 30, 34))


def s50():  # دواسة وقود كبيرة ومكابح تحت التركيب
    cv = Canvas()
    dark_bg(cv, (40, 36, 40), (80, 70, 70))
    cv.rect(0, 840, W, H, fill=(40, 40, 46), out=None)
    pedal(cv, 600, 560, 260, 460, (60, 160, 90))
    pedal(cv, 1180, 680, 220, 200, (190, 70, 60))
    cv.line([(600, 330), (600, 180)], w=14, c=(80, 80, 86))
    cv.line([(1180, 580), (1180, 180)], w=14, c=(80, 80, 86))
    o, head, r = character(cv, 1520, 1020, h=480, face=-1, arms=((150, 200), (80, 90)), mouth="smile", **WORKER)
    cap(cv, head, r, color=(240, 196, 60))
    cv.rot_rect(o[0][0] - 30, o[0][1] - 10, 120, 22, 30, fill=(170, 170, 176), lw=3)
    cv.save("scene_50.png", vig=0.5)


def s51():  # نائم ودماغ قوي يرفع الأثقال
    cv = Canvas()
    night_room(cv, seed=51)
    E.arched_window(cv, (1500, 120, 1820, 560), NIGHT0, NIGHT1, moon=(1660, 280))
    sleeper(cv, 260, 1000, 800)
    zzz(cv, 520, 560)
    brain(cv, 1200, 420, s=0.55, glow=(255, 200, 160))
    P.dumbbell(cv, 1200, 220, s=1.4)
    for sx in (-1, 1):
        cv.line([(1200 + sx * 80, 380), (1200 + sx * 110, 230)], w=10, c=(220, 150, 160))
    cv.save("scene_51.png", vig=0.7)


def s52():  # عُدَّ إلى عشرة
    cv = Canvas()
    room(cv, seed=52)
    cv.glow(960, 500, 500, (140, 200, 255), 90)
    o, head, r = character(cv, 960, 1000, h=640, face=0, arms=((100, 95), (80, 85)), mouth="smile", **VIEWER)
    hx, hy = head
    cv.rect(hx - 0.6 * r, hy - 0.22 * r, hx + 0.6 * r, hy + 0.2 * r, fill=SKIN, out=None)
    for ex in (-0.34, 0.34):
        cv.arc(hx + ex * r, hy - 0.05 * r, 0.14 * r, 20, 160, w=4)
    nums = list("١٢٣٤٥٦٧٨٩") + ["١٠"]
    for k, n in enumerate(nums):
        a = math.radians(-180 + k * 20)
        x, y = 960 + 620 * math.cos(a), 560 + 420 * math.sin(a) * 0.9
        text(cv, x, y, n, 60 + k * 6, color=PAPER, stroke=4)
    cv.save("scene_52.png", vig=0.55)


def s53():  # كتاب علم نفس فيه صورة غيج
    cv = Canvas()
    room(cv, seed=53)
    table(cv, 300, 1620, 820, 1080)
    cv.poly([(560, 300), (960, 360), (960, 820), (560, 760)], fill=PAPER, w=6)
    cv.poly([(960, 360), (1360, 300), (1360, 760), (960, 820)], fill=PAPER, w=6)
    cv.rect(640, 400, 880, 640, fill=(220, 200, 170), w=4)
    o, head, r = character(cv, 760, 640, h=220, face=0, arms=((100, 95), (80, 85)), mouth="flat", **GAGE)
    for k in range(6):
        cv.line([(1020, 400 + k * 50), (1300, 380 + k * 50)], w=4, c=(170, 160, 140))
    question(cv, 1560, 320, 240, c=RED)
    cv.save("scene_53.png", vig=0.55)


def coach_team(cv, x, gy, s=1.0, n=3):
    stagecoach(cv, x, gy, s=s)
    for k in range(n):
        horse(cv, x + (330 + k * 300) * s, gy, s=s * 0.95, color=(120 - k * 10, 80, 56))


def s54():  # عربة تجرّها خيول على طريق جبلي
    cv = Canvas()
    day_sky(cv, ground=760, sun=(1700, 160))
    mountains(cv, 760, color=(140, 120, 130), seed=54)
    mountains(cv, 760, color=(110, 104, 120), seed=55, peaks=4)
    ground(cv, 760, (190, 160, 110), (140, 110, 80))
    coach_team(cv, 360, 1010, s=0.9)
    o, head, r = character(cv, 360, 1010 - 0.9 * 390, h=300, face=1, sit=True, arms=((20, 0), (40, 20)), mouth="smile", **GAGE)
    cap(cv, head, r)
    cv.save("scene_54.png", vig=0.45)


def s55():  # الفجر يطعم حصانًا وركاب ينتظرون
    cv = Canvas()
    dusk_sky(cv, ground=780, sun=(300, 700))
    mountains(cv, 780, color=(120, 100, 130), seed=56)
    ground(cv, 780, (170, 140, 104), (110, 88, 66))
    horse(cv, 760, 1010, s=1.2, face=-1)
    o, head, r = character(cv, 420, 1010, h=560, face=1, arms=((-20, -30), (80, 90)), mouth="smile", **GAGE)
    cap(cv, head, r)
    cv.ell(o[0][0] + 20, o[0][1], 30, 20, fill=(220, 190, 80), w=3)
    character(cv, 1420, 1010, h=520, face=-1, arms=((100, 95), (80, 85)), mouth="smile", tophat=True, coat=(70, 70, 90), glasses=False, scarf=False)
    character(cv, 1650, 1010, h=480, face=-1, arms=((100, 95), (80, 85)), mouth="smile", coat=(140, 70, 110), glasses=False, scarf=False)
    cv.save("scene_55.png", vig=0.5)


def s56():  # يقود ممسكًا اللجام
    cv = Canvas()
    day_sky(cv, ground=760, sun=(300, 160))
    mountains(cv, 760, color=(140, 120, 130), seed=57)
    ground(cv, 760, (190, 160, 110), (140, 110, 80))
    stagecoach(cv, 600, 1020, s=1.4)
    o, head, r = character(cv, 600, 1020 - 1.4 * 390, h=420, face=1, sit=True, arms=((10, 0), (30, 10)), hands=("fist", "fist"), mouth="smile", **GAGE)
    cap(cv, head, r)
    horse(cv, 1250, 1020, s=1.2)
    cv.line([o[0], (1380, 640)], w=4, c=(60, 40, 30))
    cv.line([o[1], (1380, 650)], w=4, c=(60, 40, 30))
    clock_face(cv, 1650, 250, 80, hour=5, minute=0)
    cv.save("scene_56.png", vig=0.45)


def s57():  # عمال صغار يصلحون الدماغ
    cv = Canvas()
    dark_bg(cv, (24, 30, 44), (50, 56, 76))
    brain(cv, 960, 420, s=1.3, glow=(255, 200, 150))
    cv.ell(700, 470, 170, 130, fill=(150, 110, 120, 200), out=None)
    rnd = random.Random(57)
    for _ in range(12):
        x0, y0 = rnd.uniform(800, 1200), rnd.uniform(300, 600)
        x1, y1 = rnd.uniform(620, 780), rnd.uniform(380, 560)
        cv.line([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 - 40), (x1, y1)], w=5, c=(255, 230, 120, 230))
    for k, x in enumerate((620, 760, 880)):
        o, head, r = character(cv, x, 800 + k * 20, h=200, face=-1 if k else 1, arms=((-30, -60), (80, 90)), mouth="smile", **WORKER)
        cap(cv, head, r, color=(240, 196, 60))
    cv.save("scene_57.png", vig=0.55)


def s58():  # خلايا عصبية تتصل
    cv = Canvas()
    dark_bg(cv, (14, 20, 40), (34, 30, 60))
    pts = [(420, 360), (900, 620), (1420, 360), (1500, 820), (560, 860)]
    for (x0, y0), (x1, y1) in ((pts[0], pts[1]), (pts[1], pts[2]), (pts[1], pts[3]), (pts[1], pts[4]), (pts[2], pts[3])):
        cv.line([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 - 60), (x1, y1)], w=8, c=(255, 220, 120))
    for k, (x, y) in enumerate(pts):
        neuron(cv, x, y, r=40, seed=k, glow=True, color=(250, 180 + k * 10, 120))
    cv.save("scene_58.png", vig=0.5)


def s59():  # سيارة أجرة لندنية وخريطة شوارع
    cv = Canvas()
    cv.vgrad((0, 0, W, 800), (150, 160, 180), (210, 210, 220))
    for k, (x, h) in enumerate(((60, 380), (330, 480), (620, 300), (1300, 420), (1560, 520))):
        cv.rect(x, 800 - h, x + 240, 800, fill=(120 + k * 8, 110, 120), w=5)
        for j in range(int(h / 110)):
            cv.rect(x + 40, 800 - h + 40 + j * 110, x + 100, 800 - h + 100 + j * 110, fill=(250, 230, 170), w=3)
            cv.rect(x + 140, 800 - h + 40 + j * 110, x + 200, 800 - h + 100 + j * 110, fill=(250, 230, 170), w=3)
    ground(cv, 800, (90, 90, 96), (50, 50, 56))
    taxi(cv, 1100, 1000, s=1.2)
    # خريطة متشابكة داخل دماغ
    cv.rrect(820, 60, 1260, 380, 30, fill=(240, 232, 210), w=5)
    rnd = random.Random(59)
    for _ in range(16):
        x, y = rnd.uniform(850, 1230), rnd.uniform(90, 350)
        cv.line([(x, y), (x + rnd.uniform(-120, 120), y + rnd.uniform(-60, 60))], w=4, c=(150, 140, 125))
    brain(cv, 1040, 200, s=0.3, glow=(255, 200, 140))
    cv.save("scene_59.png", vig=0.45)


def s60():  # مع أمه أمام بيت على تلة
    cv = Canvas()
    dusk_sky(cv, ground=760, sun=(1650, 400))
    cv.poly([(0, 760), (700, 560), (1400, 700), (W, 640), (W, H), (0, H)], fill=(120, 140, 90), out=None)
    farmhouse(cv, 1200, 760)
    o, head, r = character(cv, 640, 1000, h=560, face=1, arms=((100, 95), (80, 85)), brows="worried", mouth="flat", **GAGE)
    closed_eye(cv, head, r)
    character(cv, 920, 1000, h=520, face=-1, arms=((160, 200), (80, 85)), brows="worried", mouth="flat", coat=(110, 70, 110), glasses=True, scarf=True)
    cv.save("scene_60.png", vig=0.6)


def s61():  # شاهد قبر عند الغروب
    cv = Canvas()
    dusk_sky(cv, ground=780, sun=(1500, 720))
    ground(cv, 780, (110, 120, 80), (60, 70, 48))
    cv.rrect(800, 380, 1120, 860, 150, fill=(150, 150, 156), w=6)
    cv.rect(760, 840, 1160, 900, fill=(120, 120, 126), w=5)
    rod(cv, 1220, 880, 1320, 420, w=18)
    for x in (600, 1400):
        cv.line([(x, 880), (x, 820)], w=5, c=(70, 120, 60))
        cv.circle(x, 810, 14, fill=(240, 220, 120), w=3)
    cv.save("scene_61.png", vig=0.7)


def s62():  # خزانة عرض زجاجية
    cv = Canvas()
    room(cv, seed=62, wall0=(60, 50, 60), wall1=(110, 96, 100))
    cv.glow(960, 300, 600, (255, 230, 180), 120)
    display_case(cv, 560, 260, 1360, 760)
    skull(cv, 800, 520, s=1.2)
    rod(cv, 1000, 700, 1260, 300, w=20)
    cv.save("scene_62.png", vig=0.6)


def s63():  # سامي يلمس جبهته
    cv = Canvas()
    room(cv, seed=63)
    o, head, r = character(cv, 960, 1020, h=700, face=0, arms=((-160, -140), (80, 85)), hands=("point", "open"), mouth="smile", **VIEWER)
    hx, hy = head
    cv.glow(hx, hy - 0.5 * r, 1.6 * r, FRONT, 160)
    cv.save("scene_63.png", vig=0.55)


def s64():  # يصعد درجًا مضيئًا
    cv = Canvas()
    dark_bg(cv, (20, 26, 44), (60, 60, 90))
    rays(cv, 1700, 120, color=(255, 230, 160, 20))
    cv.glow(1700, 120, 600, (255, 230, 160), 120)
    for k in range(7):
        x, y = 200 + k * 230, 1000 - k * 110
        cv.rect(x, y, x + 260, y + 40, fill=(250, 220, 140), w=5)
    character(cv, 1010, 1000 - 3 * 110, h=440, face=1, arms=((-20, -60), (110, 80)), legs=((70, 40), (100, 90)), mouth="grin", **VIEWER)
    brain(cv, 1600, 300, s=0.4, glow=(255, 200, 150))
    cv.save("scene_64.png", vig=0.5)


def s65():  # فقاعات تعليقات
    cv = Canvas()
    dark_bg(cv, (40, 30, 50), (70, 50, 70))
    cols = [(250, 248, 240), (220, 240, 255), (255, 236, 200), (230, 255, 230)]
    icons = [("brain", 0), ("heart", 1), ("hand", 2), ("bed", 3)]
    for k, (x, y) in enumerate(((440, 300), (1440, 330), (560, 720), (1340, 760))):
        comment_bubble(cv, x, y, w=420, h=200, fill=cols[k])
        if k == 0:
            brain(cv, x, y - 30, s=0.22, folds=False)
        elif k == 1:
            heart(cv, x, y, s=0.5)
        elif k == 2:
            stop_hand(cv, x, y, s=0.6)
        else:
            text(cv, x, y, "ZZZ", 70, color=(80, 90, 160))
    cv.save("scene_65.png", vig=0.5)


def s66():  # يلوّحون أمام باب مفتوح مضيء
    cv = Canvas()
    room(cv, seed=66)
    P.door_light(cv, 820, 200, 1100, 1000)
    character(cv, 560, 1000, h=560, face=1, arms=((-150, -110), (80, 90)), mouth="grin", **VIEWER)
    o, head, r = character(cv, 1340, 1000, h=560, face=-1, arms=((-30, -70), (100, 85)), mouth="grin", **GAGE)
    cap(cv, head, r)
    character(cv, 1640, 1000, h=520, face=-1, arms=((-30, -70), (100, 85)), mouth="grin", **RANDY)
    cv.save("scene_66.png", vig=0.5)


ALL = [s46, s47, s48, s49, s50, s51, s52, s53, s54, s55, s56, s57, s58, s59, s60, s61, s62, s63, s64, s65, s66]
