"""المشاهد ١–١٨: المقدمة والفصلان الأول والثاني."""
from lib import *  # noqa


def s01():  # طالب وحده تحت مصباح وساعة
    cv = Canvas()
    night_room(cv, seed=11)
    cv.glow(960, 330, 700, (255, 200, 120), 110)
    cv.line([(960, 0), (960, 190)], w=4, c=(50, 40, 36))
    cv.poly([(890, 240), (1030, 240), (990, 190), (930, 190)], fill=(205, 160, 90), w=4)
    E.wall_clock(cv, 1460, 300, r=95, pendulum=True)
    character(cv, 960, 960, h=600, face=0, arms=((100, 95), (80, 85)), brows="raised", mouth="flat", **RANDY)
    text(cv, 420, 360, "١٩٦٤", 150, color=GOLD, stroke=6)
    cv.save("scene_01.png", vig=0.7)


def s02():  # تقويم تتطاير أوراقه
    cv = Canvas()
    night_room(cv, seed=12)
    x0, y0 = 1080, 230
    cv.rect(x0, y0, x0 + 520, y0 + 470, fill=PAPER, w=6)
    cv.rect(x0, y0, x0 + 520, y0 + 110, fill=RED, w=6)
    text(cv, x0 + 260, y0 + 300, "١١", 230, color=OUT)
    for i, (dx, dy, a) in enumerate(((-140, -60, -25), (-300, 40, 18), (-460, -100, -40), (-620, 60, 30))):
        cv.rot_rect(x0 + dx, y0 + 220 + dy, 260, 230, a, fill=PAPER, lw=4)
        text(cv, x0 + dx, y0 + 240 + dy, str("٧٨٩١")[i], 90, color=(150, 140, 125))
    character(cv, 500, 990, h=600, face=1, arms=((60, 100), (110, 80)), brows="raised", mouth="o", **RANDY)
    cv.save("scene_02.png", vig=0.7)


def s03():  # لافتة تتحول رجلًا + سبورة
    cv = Canvas()
    night_sky(cv, ground=800, moon=(260, 170))
    street_lamp(cv, 1500, 820)
    # ظل رجل طويل خلف اللافتة
    cv.ell(760, 300, 70, 80, fill=(20, 20, 30, 200), out=None)
    cv.poly([(700, 370), (820, 370), (850, 800), (670, 800)], fill=(20, 20, 30, 200), out=None)
    cv.line([(760, 820), (760, 380)], w=14, c=(150, 150, 156))
    cv.poly([(760, 260), (880, 380), (760, 500), (640, 380)], fill=(240, 196, 60), w=6)
    for ex in (735, 785):
        cv.circle(ex, 360, 11, fill=(255, 240, 200), out=None)
    character(cv, 1150, 1000, h=560, face=-1, arms=((140, 160), (60, 90)), brows="worried", mouth="o", sweat=True, **RANDY)
    cv.save("scene_03.png", vig=0.75)


def s04():  # المشاهد وهاتفه ليلًا
    cv = Canvas()
    night_room(cv, seed=14)
    P.gray_cloud(cv, 980, 190, 360, 130, seed=4)
    sleeper_top = 760
    bed(cv, 500, 1450, sleeper_top, 1010)
    blanket(cv, 680, 1450, sleeper_top)
    outs, head, r = character(cv, 760, sleeper_top + 0.194 * 520, h=520, face=1, sit=True,
                              arms=((30, -40), (40, -50)), brows="worried", mouth="flat", **VIEWER)
    blanket(cv, 760, 1450, sleeper_top + 40)
    P.phone(cv, 900, 560, ang=-15, w=70, h=120)
    clock_face(cv, 1650, 330, 80, hour=2, minute=40)
    cv.save("scene_04.png", vig=0.75)


def s05():  # دماغ مضيء وأيقونات
    cv = Canvas()
    dark_bg(cv)
    rays(cv, 960, 520, color=(255, 200, 130, 14))
    brain(cv, 960, 480, s=1.05, glow=(255, 180, 160))
    clock_face(cv, 420, 300, 85, hour=4, minute=50)
    bed(cv, 300, 620, 800, 900)
    question(cv, 1500, 300, 200)
    cv.rot_rect(1520, 760, 200, 250, 8, fill=PAPER, lw=5)
    for i in range(3):
        cv.rect(1450, 680 + i * 60, 1490, 720 + i * 60, fill=(255, 255, 255), w=4)
        cv.line([(1510, 700 + i * 60), (1590, 704 + i * 60)], w=5, c=(150, 140, 125))
    cv.save("scene_05.png", vig=0.6)


def s06():  # أمام مدرسة بنخيل
    cv = Canvas()
    day_sky(cv)
    cv.rect(820, 260, 1820, 760, fill=(224, 196, 160), w=6)
    cv.poly([(800, 260), (1840, 260), (1320, 140)], fill=(170, 80, 64), w=6)
    for i in range(5):
        for j in range(2):
            cv.rect(880 + i * 190, 330 + j * 180, 990 + i * 190, 440 + j * 180, fill=(150, 200, 230), w=5)
    cv.rect(1260, 620, 1380, 760, fill=WOOD, w=5)
    palm(cv, 200, 800, 520)
    palm(cv, 640, 790, 420)
    character(cv, 470, 1000, h=600, face=0, arms=((70, 100), (110, 80)), mouth="grin", **RANDY)
    cv.save("scene_06.png", vig=0.45)


def s07():  # راندي وبروس على طاولة وفقاعة أفكار
    cv = Canvas()
    room(cv, seed=17)
    E.bookshelf(cv, 120, 140, 520, 700, rows=4, seed=3)
    table(cv, 700, 1300, 780, 1000)
    notebook(cv, 900, 735, ang=-4)
    notebook(cv, 1100, 740, ang=8)
    E.desk_lamp(cv, 1270, 744)
    character(cv, 560, 1000, h=600, face=1, arms=((20, -60), (60, 10)), mouth="smile", look=(1, -1), **RANDY)
    o, head, r = character(cv, 1460, 1000, h=600, face=-1, arms=((160, 200), (120, 100)), mouth="smile", **BRUCE)
    E.thought_bubble(cv, 1000, 260, 280, 170, (1380, 330))
    question(cv, 1000, 270, 180)
    cv.save("scene_07.png")


def s08():  # علامة استفهام فوق سرير فارغ
    cv = Canvas()
    night_room(cv, seed=18)
    E.arched_window(cv, (180, 120, 520, 620), NIGHT0, NIGHT1, moon=(350, 300))
    cv.glow(1000, 420, 520, (255, 210, 120), 120)
    question(cv, 1000, 380, 380)
    bed(cv, 700, 1500, 800, 1040)
    blanket(cv, 860, 1500, 800, color=(160, 80, 70))
    cv.save("scene_08.png", vig=0.7)


def s09():  # لوحة نتائج ٢٦٠ ساعة
    cv = Canvas()
    dark_bg(cv, (40, 30, 26), (80, 56, 40))
    rays(cv, 1200, 420)
    cv.rrect(820, 150, 1620, 640, 30, fill=(30, 30, 36), w=8)
    cv.rrect(860, 190, 1580, 600, 20, fill=(10, 12, 16), w=4)
    text(cv, 1220, 360, "260", 250, color=(255, 120, 80), stroke=4, stroke_color=(80, 20, 10))
    text(cv, 1220, 530, "HOURS", 80, color=(255, 200, 120))
    for x in (900, 1540):
        cv.line([(x, 640), (x, 1080)], w=20, c=(60, 60, 66))
    character(cv, 430, 1000, h=620, face=1, arms=((-70, -100), (100, 80)), hands=("fist", "open"),
              brows="angry", mouth="grin", look=(1, -1), **RANDY)
    cv.save("scene_09.png", vig=0.6)


def s10():  # بروس بدفتر يراقب راندي
    cv = Canvas()
    room(cv, seed=20)
    E.wall_clock(cv, 960, 230, r=80, pendulum=False)
    character(cv, 620, 1000, h=600, face=1, arms=((80, 95), (100, 85)), mouth="smile", look=(1, 0), **RANDY)
    o, head, r = character(cv, 1300, 1000, h=600, face=-1, arms=((150, 80), (110, 60)), mouth="flat", look=(-1, 0), **BRUCE)
    notebook(cv, 1200, 640, w=140, h=170, ang=10)
    pencil(cv, 1240, 700, 1200, 620)
    cv.save("scene_10.png")


def s11():  # منبّه عند السادسة وساعة إيقاف
    cv = Canvas()
    room(cv, seed=21, wall0=(150, 130, 110), wall1=(210, 186, 150))
    E.arched_window(cv, (1450, 110, 1800, 600), (250, 190, 140), (255, 230, 180), sun=(1625, 330))
    bed(cv, 200, 900, 800, 1040)
    blanket(cv, 380, 900, 800, color=(160, 80, 70))
    character(cv, 1080, 1000, h=600, face=-1, arms=((-120, -100), (-60, -80)), mouth="o", brows="raised", **RANDY)
    alarm(cv, 600, 560, s=1.3, ring=True)
    stopwatch(cv, 1350, 520, r=110, sweep=30)
    cv.save("scene_11.png", vig=0.4)


def s12():  # كرة السلة نهارًا
    cv = Canvas()
    day_sky(cv, ground=740)
    cv.vgrad((0, 740, W, H), (190, 120, 80), (140, 84, 60))
    cv.line([(0, 860), (W, 860)], w=6, c=(255, 255, 255, 120))
    hoop(cv, 1650, 980)
    o, head, r = character(cv, 900, 1010, h=600, face=1, arms=((-60, -100), (-40, -90)), mouth="grin", look=(1, -1), **RANDY)
    basketball(cv, o[0][0] + 30, o[0][1] - 50, 45)
    character(cv, 400, 1010, h=600, face=1, arms=((-40, -80), (120, 80)), mouth="grin", **BRUCE)
    cv.save("scene_12.png", vig=0.4)


def s13():  # نظر مشوّش وكرة مهتزة
    cv = Canvas()
    room(cv, seed=23)
    o, head, r = character(cv, 800, 1000, h=640, face=1, arms=((10, -40), (40, -20)), brows="worried", mouth="wavy", look=(1, 0), **RANDY)
    bx, by = o[0][0] + 80, o[0][1] - 40
    for k, a in ((-24, 70), (24, 70)):
        cv.circle(bx + k, by, 55, fill=(226, 120, 50, a), out=(35, 25, 22, a), w=3)
    basketball(cv, bx, by, 50)
    for k in range(3):
        cv.arc(bx, by, 80 + k * 20, -50, 50, w=4, c=(255, 255, 255, 150))
        cv.arc(bx, by, 80 + k * 20, 130, 230, w=4, c=(255, 255, 255, 150))
    # عينان مشوشتان: دوائر حول الرأس
    for k in range(3):
        cv.arc(head[0], head[1], r + 30 + k * 18, 200, 340, w=4, c=(255, 255, 255, 120))
    cv.save("scene_13.png")


def s14():  # غاضب يتعثر وسحابة حمراء
    cv = Canvas()
    room(cv, seed=24)
    P.gray_cloud(cv, 960, 230, 230, 90, seed=6, color=(190, 70, 60))
    for x in (860, 960, 1060):
        cv.line([(x, 320), (x - 20, 380), (x + 10, 400), (x - 10, 450)], w=7, c=GOLD)
    character(cv, 960, 1000, h=620, face=1, arms=((-40, 40), (200, 250)), legs=((60, 130), (110, 50)),
              hands=("fist", "fist"), brows="angry", mouth="wavy", **RANDY)
    E.motion_lines(cv, 1150, 700, dx=80, c=(255, 255, 255, 140))
    cv.save("scene_14.png")


def s15():  # شارع ليلي ولافتة ظلها رجل
    cv = Canvas()
    night_sky(cv, ground=800, moon=(1700, 160))
    street_lamp(cv, 300, 820)
    cv.ell(1300, 240, 80, 90, fill=(15, 15, 24, 220), out=None)
    cv.poly([(1230, 320), (1370, 320), (1410, 800), (1190, 800)], fill=(15, 15, 24, 220), out=None)
    cv.line([(1300, 830), (1300, 330)], w=16, c=(150, 150, 156))
    cv.poly([(1300, 190), (1440, 330), (1300, 470), (1160, 330)], fill=(240, 196, 60), w=6)
    for ex in (1270, 1330):
        cv.circle(ex, 300, 13, fill=(255, 240, 200), out=None)
    character(cv, 700, 1010, h=600, face=1, arms=((150, 170), (40, 70)), brows="worried", mouth="o", sweat=True, look=(1, -1), **RANDY)
    cv.save("scene_15.png", vig=0.75)


def s16():  # يتوهم أنه لاعب مشهور
    cv = Canvas()
    dark_bg(cv, (30, 50, 40), (60, 90, 60))
    rays(cv, 760, 450, color=(255, 230, 150, 24))
    cv.glow(760, 450, 520, (255, 220, 140), 90)
    o, head, r = character(cv, 760, 1000, h=640, face=1, arms=((-60, -100), (100, 80)), hands=("fist", "open"),
                           mouth="grin", **RANDY)
    hx, hy = head
    cv.chord([hx - 1.1 * r, hy - 1.25 * r, hx + 1.1 * r, hy + 0.9 * r], 180, 360, fill=(200, 60, 50), w=5)
    cv.rect(hx - 1.1 * r, hy - 0.2 * r, hx + 1.1 * r, hy - 0.08 * r, fill=(200, 60, 50), w=4)
    cv.line([(hx + 0.3 * r, hy + 0.1 * r), (hx + 1.0 * r, hy + 0.1 * r), (hx + 1.0 * r, hy + 0.55 * r)], w=6, c=(230, 230, 230))
    cv.ell(hx - 40, hy - r * 1.6, 36, 20, fill=(150, 80, 40), w=4)  # كرة قدم أمريكية
    character(cv, 1450, 1000, h=600, face=-1, arms=((100, 80), (130, 90)), brows="raised", mouth="flat", **BRUCE)
    question(cv, 1450, 260, 140)
    cv.save("scene_16.png", vig=0.55)


def s17():  # ضباب حول الرأس وعصابة
    cv = Canvas()
    dark_bg(cv, (40, 40, 50), (70, 66, 74))
    o, head, r = character(cv, 960, 1250, h=1100, face=0, arms=((100, 95), (80, 85)), brows="worried", mouth="wavy", **RANDY)
    hx, hy = head
    cv.rect(hx - r * 1.02, hy - 0.42 * r, hx + r * 1.02, hy - 0.22 * r, fill=(170, 60, 55), w=4)
    for k in range(-3, 4):
        cv.line([(hx + k * 30, hy - 0.42 * r), (hx + k * 30 + 12, hy - 0.22 * r)], w=3, c=(120, 40, 40))
    for i in range(12):
        a = i * 30
        x, y = pt(hx, hy, a, r * 1.35)
        cv.ell(x, y, 120, 70, fill=(200, 200, 210, 70), out=None)
    cv.save("scene_17.png", vig=0.7)


def s18():  # سيارة ليلًا تحت القمر
    cv = Canvas()
    night_sky(cv, ground=780, moon=(300, 180))
    for x in range(0, W, 240):
        cv.rect(x + 40, 860, x + 160, 875, fill=(230, 210, 120), out=None)
    car(cv, 1100, 980, s=1.4, color=(90, 120, 170))
    cv.circle(1120, 760, 46, fill=SKIN, w=4)
    cv.arc(1110, 760, 12, 20, 160, w=4)
    cv.arc(1140, 760, 12, 20, 160, w=4)
    cv.circle(1000, 770, 46, fill=SKIN, w=4)
    cv.circle(990, 766, 7, fill=OUT, out=None)
    cv.circle(1012, 766, 7, fill=OUT, out=None)
    E.motion_lines(cv, 600, 820, n=4, dx=-160, c=(255, 255, 255, 110))
    zzz(cv, 1200, 660, 0.9)
    cv.save("scene_18.png", vig=0.7)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18]
