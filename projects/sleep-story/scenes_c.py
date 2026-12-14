"""المشاهد ٤١–٦٦: الفصل الخامس والسادس والخاتمة."""
from lib import *  # noqa
from scenes_b import lab_wall


def s41():  # المشاهد يهزّ كتفيه
    cv = Canvas()
    room(cv, seed=41)
    E.armchair(cv, 700, 1220, 830, 1000, color=(70, 100, 150))
    character(cv, 960, 1000, h=600, face=0, sit=True, arms=((-30, -80), (210, 260)), brows="raised", mouth="smile", **VIEWER)
    for x in (700, 1220):
        E.motion_lines(cv, x, 520, n=2, dx=60 if x > 960 else -60, c=(255, 255, 255, 150))
    cv.save("scene_41.png")


def lab_beds(cv, labels=None, mood=None):
    lab_wall(cv, 42)
    xs = (380, 960, 1540)
    for i, x in enumerate(xs):
        screen_tv(cv, x - 150, 150, x + 150, 360, c=(90, 220, 140))
        bed(cv, x - 230, x + 230, 800, 1010, )
        cv.rect(x - 230, 800, x + 230, 860, fill=(235, 230, 220), w=5)
        if labels:
            cv.rrect(x - 110, 410, x + 110, 540, 24, fill=PAPER, w=5)
            text(cv, x, 478, labels[i], 90, color=(RED if labels[i] == "4" else OUT))
    return xs


def s42():
    cv = Canvas()
    lab_beds(cv)
    text(cv, 960, 600, "2003", 110, color=PAPER, stroke=6)
    cv.save("scene_42.png")


def s43():
    cv = Canvas()
    xs = lab_beds(cv, labels=("8", "6", "4"))
    for x in xs:
        cv.ell(x - 160, 760, 46, 46, fill=SKIN, w=4)
        cv.poly([(x - 120, 740), (x + 230, 760), (x + 230, 830), (x - 120, 830)], fill=(70, 110, 160), w=5)
    cv.save("scene_43.png")


def s44():  # رسم بياني
    cv = Canvas()
    dark_bg(cv, (30, 34, 46), (50, 54, 70))
    x0, y0, x1, y1 = 300, 150, 1650, 900
    cv.line([(x0, y0), (x0, y1), (x1, y1)], w=8, c=PAPER)
    bars = (("8", 0.9, GREEN), ("6", 0.45, GOLD), ("0", 0.42, RED))
    for i, (lab, v, c) in enumerate(bars):
        bx = x0 + 230 + i * 420
        cv.rect(bx - 110, y1 - (y1 - y0) * v, bx + 110, y1, fill=c, w=5)
        text(cv, bx, y1 + 70, lab, 80, color=PAPER)
    cv.line([(x0 + 520, y1 - (y1 - y0) * 0.44), (x0 + 1180, y1 - (y1 - y0) * 0.44)], w=5, c=(255, 255, 255, 160))
    text(cv, 1160, 470, "=", 150, color=PAPER, stroke=4)
    cv.save("scene_44.png", vig=0.5)


def s45():  # «أنا بخير» ومؤشر أحمر
    cv = Canvas()
    room(cv, seed=45)
    character(cv, 700, 1000, h=640, face=1, arms=((-60, -100), (100, 85)), hands=("fist", "open"), mouth="grin", **VIEWER)
    gx, gy0 = 1400, 600
    cv.chord([gx - 240, gy0 - 240, gx + 240, gy0 + 240], 180, 360, fill=(40, 40, 50), w=6)
    for k, c in enumerate(((230, 80, 60), (240, 200, 80), (90, 200, 110))):
        cv.arc(gx, gy0, 200, 180 + k * 60, 240 + k * 60, w=32, c=c)
    cv.line([(gx, gy0), pt(gx, gy0, -160, 180)], w=12, c=PAPER)
    cv.circle(gx, gy0, 20, fill=PAPER, w=4)
    cv.save("scene_45.png")


def s46():  # مرآة
    cv = Canvas()
    room(cv, seed=46)
    cv.rrect(980, 150, 1600, 980, 300, fill=WOOD_D, w=6)
    cv.rrect(1020, 190, 1560, 940, 270, fill=(190, 210, 225), w=5)
    character(cv, 1290, 940, h=620, face=-1, arms=((-60, -100), (100, 85)), hands=("fist", "open"), mouth="grin", **VIEWER)
    for k in range(4):
        cv.line([(1080 + k * 120, 230), (1040 + k * 120, 330)], w=8, c=(255, 255, 255, 90))
    character(cv, 500, 1010, h=640, face=1, arms=((100, 95), (80, 85)), brows="worried", mouth="wavy", sweat=True, **VIEWER)
    for k in range(3):
        cv.arc(500, 300, 120 + k * 24, 200, 340, w=4, c=(200, 200, 210, 120))
    cv.save("scene_46.png")


def s47():  # ساعة ١٧ ومقود ممنوع
    cv = Canvas()
    dark_bg(cv, (40, 30, 30), (70, 50, 46))
    clock_face(cv, 600, 500, 260, hour=5, minute=0)
    text(cv, 600, 860, "17h", 120, color=GOLD, stroke=5)
    cx, cy = 1350, 520
    cv.circle(cx, cy, 230, fill=None, out=(40, 40, 46), w=40)
    cv.circle(cx, cy, 70, fill=(60, 60, 66), w=5)
    for a in (180, 0, 90):
        cv.line([pt(cx, cy, a, 70), pt(cx, cy, a, 215)], w=34, c=(40, 40, 46))
    no_sign(cv, cx, cy, 290, w=30)
    cv.save("scene_47.png", vig=0.6)


def test_paper(cv, x, y, checks=0, s=1.0):
    cv.rot_rect(x + 14, y + 16, 560 * s, 720 * s, 3, fill=(0, 0, 0, 60), out=None)
    cv.rot_rect(x, y, 560 * s, 720 * s, 3, fill=PAPER, lw=6)
    for i in range(3):
        yy = y - 200 * s + i * 200 * s
        cv.rect(x - 220 * s, yy - 45 * s, x - 130 * s, yy + 45 * s, fill=(255, 255, 255), w=5)
        cv.line([(x - 90 * s, yy), (x + 210 * s, yy + 4)], w=8, c=(150, 140, 125))
        if i < checks:
            cv.check(x - 175 * s, yy - 6 * s, 110 * s, w=14)


def s48():
    cv = Canvas()
    room(cv, seed=48)
    test_paper(cv, 960, 540)
    pencil(cv, 1300, 860, 1200, 700)
    cv.save("scene_48.png")


def s49():  # منبّه ورأس تحت الوسادة
    cv = Canvas()
    room(cv, seed=49, wall0=(150, 130, 110), wall1=(210, 186, 150))
    bed(cv, 500, 1500, 760, 1010)
    blanket(cv, 560, 1500, 760, color=(160, 80, 70))
    cv.rrect(520, 620, 820, 740, 40, fill=(245, 242, 235), w=5)
    for x in (540, 800):
        cv.line([(x, 700), (x + (40 if x < 600 else -40), 760)], w=5)
    alarm(cv, 1650, 520, s=1.5, ring=True)
    E.motion_lines(cv, 1500, 400, n=3, dx=-90, c=(255, 255, 255, 170))
    cv.save("scene_49.png", vig=0.45)


def s50():  # كوب قهوة ويد تمتد
    cv = Canvas()
    room(cv, seed=50, wall0=(150, 130, 110), wall1=(210, 186, 150))
    table(cv, 900, 1600, 760, 1010)
    mug(cv, 1250, 690, s=1.6)
    character(cv, 600, 1000, h=640, face=1, arms=((-10, -10), (100, 85)), brows="worried", mouth="o", **VIEWER)
    cv.save("scene_50.png", vig=0.45)


def s51():  # ينام فورًا وساعة دقيقة واحدة
    cv = Canvas()
    night_room(cv, seed=51)
    sleeper(cv, 300, 1200, 780)
    zzz(cv, 520, 560, 1.4)
    stopwatch(cv, 1550, 450, r=140, sweep=36)
    text(cv, 1550, 680, "1 min", 90, color=GOLD, stroke=4)
    cv.save("scene_51.png", vig=0.65)


def s52():  # الاختبار بعلامتين ثم شمس
    cv = Canvas()
    day_sky(cv, ground=1080, sun=None)
    rays(cv, 960, 1000, color=(255, 230, 150, 40))
    cv.glow(960, 1000, 600, (255, 220, 140), 160)
    cv.circle(960, 1100, 280, fill=(255, 210, 100), out=None)
    test_paper(cv, 960, 480, checks=2, s=0.85)
    cv.save("scene_52.png", vig=0.35)


# ---------- الفصل السادس ----------
def s53():  # تقويم أسبوعي بمنبّه ثابت
    cv = Canvas()
    room(cv, seed=53, wall0=(150, 130, 110), wall1=(210, 186, 150))
    x0, y0, cell = 300, 260, 190
    cv.rect(x0, y0 - 110, x0 + 7 * cell, y0 + 300, fill=PAPER, w=6)
    cv.rect(x0, y0 - 110, x0 + 7 * cell, y0, fill=BLUE, w=6)
    for i in range(1, 7):
        cv.line([(x0 + i * cell, y0), (x0 + i * cell, y0 + 300)], w=3, c=(150, 135, 115))
    for i in range(7):
        alarm(cv, x0 + i * cell + cell / 2, y0 + 130, s=0.75)
        text(cv, x0 + i * cell + cell / 2, y0 + 250, "7:00", 40, color=OUT)
    character(cv, 960, 1020, h=420, face=0, arms=((-40, -90), (220, 270)), mouth="grin", **VIEWER)
    cv.save("scene_53.png", vig=0.4)


def s54():  # شرفة وشمس الصباح
    cv = Canvas()
    day_sky(cv, ground=700, sun=(1500, 260))
    rays(cv, 1500, 260, color=(255, 240, 180, 40))
    cv.rect(0, 700, W, 760, fill=(200, 190, 180), w=5)
    for x in range(40, W, 90):
        cv.line([(x, 760), (x, 1080)], w=12, c=(90, 80, 74))
    cv.rect(0, 900, W, 930, fill=(110, 100, 94), w=4)
    character(cv, 700, 1000, h=640, face=1, arms=((-120, -100), (-60, -80)), mouth="grin", look=(1, -1), **VIEWER)
    cv.save("scene_54.png", vig=0.3)


def s55():  # قهوة ممنوعة وساعة ٢ ظهرًا
    cv = Canvas()
    room(cv, seed=55)
    table(cv, 500, 1100, 760, 1010)
    mug(cv, 800, 700, s=1.5, steam=True)
    no_sign(cv, 800, 600, 190, w=22)
    clock_face(cv, 1450, 420, 180, hour=2, minute=0)
    text(cv, 1450, 680, "14:00", 90, color=GOLD, stroke=4)
    cv.save("scene_55.png")


def s56():  # غرفة مظلمة والهاتف في الدرج
    cv = Canvas()
    night_room(cv, seed=56)
    cv.rect(1300, 140, 1720, 620, fill=(30, 30, 40), w=6)
    for x in range(1300, 1720, 52):
        cv.rect(x, 140, x + 46, 620, fill=(90, 60, 70), w=2)
    sleeper(cv, 200, 1050, 800)
    P.drawer_desk(cv, 1250, 1800, 780, 1040, open_px=60)
    P.phone(cv, 1525, 870, ang=82, w=50, h=95, glow=False)
    cv.save("scene_56.png", vig=0.8)


def s57():  # قراءة بضوء خافت
    cv = Canvas()
    night_room(cv, seed=57)
    bed(cv, 1250, 1850, 800, 1010)
    E.armchair(cv, 520, 980, 830, 1000, color=(120, 90, 70))
    o, head, r = character(cv, 750, 1000, h=560, face=1, sit=True, arms=((40, -40), (60, -30)), mouth="smile", look=(1, 1), **VIEWER)
    E.open_book(cv, (o[0][0] + o[1][0]) / 2 + 10, (o[0][1] + o[1][1]) / 2 + 10, w=150)
    cv.line([(330, 1000), (330, 520)], w=10, c=(60, 60, 64))
    cv.glow(330, 500, 330, (255, 190, 110), 130)
    cv.poly([(260, 520), (400, 520), (370, 440), (290, 440)], fill=(230, 180, 110), w=4)
    clock_face(cv, 1550, 300, 90, hour=11, minute=20)
    cv.save("scene_57.png", vig=0.7)


def s58():  # نوم وورش إصلاح
    cv = Canvas()
    night_room(cv, seed=58)
    sleeper(cv, 250, 1250, 780)
    for x, y, a in ((700, 450, 20), (950, 380, -30), (1200, 450, 50)):
        gear(cv, x, y, 50, color=GOLD, ang=a)
    cv.line([(820, 560), (900, 480)], w=18, c=(170, 170, 180))
    cv.circle(905, 474, 22, fill=None, out=(170, 170, 180), w=10)
    for x in (1500, 1600):
        cv.circle(x, 600, 34, fill=(120, 220, 140), w=4)
        cv.line([(x - 18, 600), (x + 18, 600)], w=8, c=PAPER)
        cv.line([(x, 582), (x, 618)], w=8, c=PAPER)
    text(cv, 1550, 300, "7-9h", 110, color=GOLD, stroke=5)
    cv.save("scene_58.png", vig=0.65)


# ---------- الخاتمة ----------
OLD = dict(glasses=True, scarf=False, coat=(110, 110, 130), hair=False)


def old_hair(cv, head, r):
    hx, hy = head
    for a in range(200, 345, 15):
        cv.circle(*pt(hx, hy, a, r * 0.98), 0.16 * r, fill=(220, 220, 220), out=None)


def s59():  # راندي مسنّ على الشرفة
    cv = Canvas()
    day_sky(cv, ground=760, sun=(1600, 200))
    cv.rect(0, 600, W, 640, fill=WOOD, w=5)
    for x in range(30, W, 110):
        cv.rect(x, 640, x + 22, 860, fill=WOOD_D, w=3)
    cv.rect(0, 860, W, H, fill=(150, 112, 80), w=5)
    E.armchair(cv, 700, 1160, 880, 1060, color=(150, 120, 90))
    o, head, r = character(cv, 930, 1060, h=560, face=1, sit=True, arms=((80, 20), (100, 30)), mouth="smile", **OLD)
    old_hair(cv, head, r)
    mug(cv, 1350, 800, s=0.8, steam=True)
    cv.save("scene_59.png", vig=0.4)


def s60():  # مستيقظ عند الثالثة فجرًا
    cv = Canvas()
    night_room(cv, seed=60)
    bed(cv, 300, 1250, 800, 1040)
    o, head, r = character(cv, 520, 800 + 0.194 * 560, h=560, face=1, sit=True, arms=((70, 30), (90, 30)),
                           brows="worried", mouth="flat", look=(1, -1), **OLD)
    old_hair(cv, head, r)
    blanket(cv, 560, 1250, 820)
    clock_face(cv, 1550, 330, 120, hour=3, minute=0)
    cv.save("scene_60.png", vig=0.75)


def s61():  # كتاب أرقام قياسية مقفل
    cv = Canvas()
    dark_bg(cv, (40, 30, 26), (80, 56, 40))
    rays(cv, 960, 540)
    cv.rect(640, 200, 1300, 920, fill=(170, 40, 40), w=8)
    cv.rect(640, 200, 700, 920, fill=(130, 30, 30), w=6)
    text(cv, 1000, 420, "★", 200, color=GOLD) if False else E.symbol(cv, "star", 1000, 420, 120)
    cv.rect(1220, 480, 1380, 640, fill=(200, 160, 70), w=6)
    cv.arc(1300, 480, 55, 180, 360, w=18, c=(170, 170, 176))
    cv.circle(1300, 550, 18, fill=OUT, out=None)
    cv.rect(700, 520, 1300, 600, fill=(60, 60, 66), w=5)
    cv.save("scene_61.png", vig=0.6)


def s62():  # قفص فارغ
    cv = Canvas()
    dark_bg(cv, (20, 22, 30), (40, 40, 50))
    cv.glow(960, 300, 420, (255, 230, 170), 90)
    cv.line([(960, 0), (960, 230)], w=4, c=(80, 80, 86))
    cv.poly([(900, 260), (1020, 260), (990, 230), (930, 230)], fill=(200, 160, 90), w=4)
    cv.rect(600, 460, 1320, 900, fill=None, out=(180, 180, 186), w=8)
    for x in range(640, 1320, 45):
        cv.line([(x, 460), (x, 900)], w=4, c=(180, 180, 186))
    cv.rect(580, 900, 1340, 940, fill=(120, 120, 126), w=5)
    cv.circle(1100, 870, 26, fill=(200, 200, 190), w=3)
    cv.save("scene_62.png", vig=0.75)


def s63():  # سرير = طعام = ماء
    cv = Canvas()
    room(cv, seed=63, wall0=(150, 130, 110), wall1=(210, 186, 150))
    bed(cv, 250, 650, 560, 700)
    blanket(cv, 380, 650, 560)
    text(cv, 790, 520, "=", 160, color=OUT)
    cv.ell(1060, 560, 170, 50, fill=(245, 245, 240), w=5)
    for x, c in ((1000, (90, 160, 80)), (1060, (220, 140, 60)), (1120, (200, 70, 60))):
        cv.circle(x, 530, 36, fill=c, w=4)
    text(cv, 1310, 520, "=", 160, color=OUT)
    cv.poly([(1500, 380), (1640, 380), (1620, 640), (1520, 640)], fill=(200, 230, 245), w=5)
    cv.poly([(1508, 470), (1632, 470), (1620, 640), (1520, 640)], fill=(90, 170, 230), out=None)
    cv.save("scene_63.png", vig=0.4)


def s64():  # ميزان: سرير وشمس
    cv = Canvas()
    room(cv, seed=64)
    cx = 960
    cv.line([(cx, 980), (cx, 300)], w=18, c=BRASS)
    cv.rect(cx - 160, 960, cx + 160, 1000, fill=BRASS, w=5)
    cv.line([(cx - 520, 340), (cx + 520, 340)], w=14, c=BRASS)
    for sx in (-1, 1):
        px = cx + sx * 500
        cv.line([(px, 340), (px - 150, 620)], w=4, c=(90, 80, 70))
        cv.line([(px, 340), (px + 150, 620)], w=4, c=(90, 80, 70))
        cv.chord([px - 190, 560, px + 190, 700], 0, 180, fill=BRASS, w=5)
    bed(cv, cx - 640, cx - 360, 520, 620)
    cv.glow(cx + 500, 470, 160, (255, 220, 140), 160)
    cv.circle(cx + 500, 500, 70, fill=(255, 210, 90), w=5)
    cv.circle(cx, 320, 30, fill=BRASS, w=5)
    cv.save("scene_64.png")


def s65():  # فقاعات تعليقات
    cv = Canvas()
    dark_bg(cv, (30, 34, 46), (56, 50, 66))
    rnd = random.Random(2)
    for (x, y), t in zip(((420, 260), (1000, 200), (1530, 300), (650, 560), (1270, 580), (430, 860), (1450, 860)),
                         ("8h", "5h", "6h", "7h", "4h", "9h", "6h")):
        comment_bubble(cv, x, y, w=300, h=130)
        text(cv, x, y - 4, t, 74, color=(RED if t in ("4h", "5h") else OUT))
    cv.save("scene_65.png", vig=0.55)


def s66():  # تلويح أمام باب مضيء
    cv = Canvas()
    room(cv, seed=66)
    x0, y0, x1, gy = 700, 160, 1220, 880
    cv.glow((x0 + x1) / 2, 500, 620, (255, 210, 140), 150)
    cv.vgrad((x0, y0, x1, gy), (255, 236, 190), (255, 205, 130))
    cv.rect(x0 - 22, y0 - 22, x1 + 22, gy, fill=None, out=WOOD_D, w=22)
    cv.poly([(x0, y0), (x0 + 110, y0 + 40), (x0 + 110, gy - 30), (x0, gy)], fill=WOOD, w=5)
    cv.poly([(x0, gy), (x1, gy), (x1 + 260, H), (x0 - 260, H)], fill=(255, 220, 150, 60), out=None)
    o, head, r = character(cv, 960, 1000, h=600, face=0, arms=((-25, -75), (125, 80)), brows="raised", mouth="grin", **RANDY)
    character(cv, 400, 1000, h=560, face=1, arms=((-40, -80), (110, 80)), mouth="grin", **BRUCE)
    character(cv, 1520, 1000, h=600, face=-1, arms=((-150, -110), (70, 100)), mouth="grin", **DEMENT)
    hx, hy = o[0]
    for i in range(3):
        cv.arc(hx, hy, 46 + i * 20, 200, 270, w=4, c=(255, 240, 200))
    cv.save("scene_66.png", vig=0.5)


ALL = [s41, s42, s43, s44, s45, s46, s47, s48, s49, s50, s51, s52, s53, s54, s55, s56, s57, s58,
       s59, s60, s61, s62, s63, s64, s65, s66]
