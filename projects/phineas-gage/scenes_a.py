"""المشاهد ١–٢٢ والخطّاف: المقدمة والفصلان الأول والثاني."""
from lib import *  # noqa


def worksite(cv, seed=1, sun=(1500, 520)):
    dusk_sky(cv, ground=760, sun=sun)
    mountains(cv, 760, color=(120, 96, 120), seed=seed)
    mountains(cv, 760, color=(96, 84, 96), seed=seed + 5, peaks=4)
    ground(cv, 760)
    rails(cv, 760, 830)


def s00():  # الخطّاف: غيج والفولاذ في رأسه أمام انفجار
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (90, 14, 16), (20, 8, 12))
    rays(cv, 960, 480, color=(255, 120, 60, 26), n=24)
    explosion(cv, 1480, 380, 230, seed=7)
    explosion(cv, 380, 300, 150, seed=4)
    o, head, r = character(cv, 960, 1560, h=1250, face=0, arms=((100, 95), (80, 85)), brows="raised", mouth="o", **GAGE)
    hx, hy = head
    # الفولاذ: يدخل تحت العين اليسرى (يمين المشاهد) ويخرج من أعلى الرأس
    rod(cv, hx + 1.25 * r, hy + 2.6 * r, hx + 0.5 * r, hy + 0.32 * r, w=50)
    rod(cv, hx + 0.12 * r, hy - 0.85 * r, hx - 0.3 * r, hy - 2.3 * r, w=50)
    cv.ell(hx + 0.5 * r, hy + 0.36 * r, 30, 16, fill=(110, 24, 24), out=None)
    cv.ell(hx + 0.12 * r, hy - 0.86 * r, 34, 18, fill=(110, 24, 24), out=None)
    cv.save("scene_00.png", vig=0.6)


def s01():  # موقع عمل عند الغروب
    cv = Canvas()
    worksite(cv, seed=1)
    rock(cv, 820, 1260, 560, 790, seed=2)
    o, head, r = character(cv, 640, 1000, h=560, face=1, arms=((-20, -60), (20, -40)), mouth="flat", **GAGE)
    cap(cv, head, r)
    rod(cv, 760, 280, 790, 720, w=16)
    cv.save("scene_01.png", vig=0.6)


def s02():  # رأس جانبي ومسار الفولاذ
    cv = Canvas()
    dark_bg(cv, (30, 20, 26), (60, 34, 40))
    rays(cv, 960, 540, color=(255, 120, 90, 16))
    skull_side(cv, 960, 520, s=1.15)
    cv.save("scene_02.png", vig=0.6)


def s03():  # جالس ورأسه مضمّد والعمال مذهولون
    cv = Canvas()
    worksite(cv, seed=3)
    o, head, r = character(cv, 960, 1000, h=520, face=0, sit=True, arms=((100, 60), (80, 120)), brows="raised", mouth="flat", **GAGE)
    bandage(cv, head, r)
    character(cv, 470, 1000, h=560, face=1, arms=((-150, -110), (-30, -70)), brows="raised", mouth="o", **WORKER)
    character(cv, 1450, 1000, h=560, face=-1, arms=((-150, -100), (-30, -80)), brows="raised", mouth="o", **WORKER2)
    cv.save("scene_03.png", vig=0.6)


def s04():  # هادئ وظلّه غاضب
    cv = Canvas()
    night_room(cv, seed=4)
    cv.glow(560, 300, 500, (255, 200, 120), 120)
    # الظل على الجدار: رأس بقرنين
    sh = (20, 14, 20, 190)
    cv.ell(1300, 360, 150, 150, fill=sh, out=None)
    cv.poly([(1190, 260), (1150, 120), (1240, 230)], fill=sh, out=None)
    cv.poly([(1410, 260), (1450, 120), (1360, 230)], fill=sh, out=None)
    cv.poly([(1180, 480), (1420, 480), (1480, 900), (1120, 900)], fill=sh, out=None)
    cv.poly([(1180, 520), (1010, 380), (1040, 350), (1200, 480)], fill=sh, out=None)
    cv.poly([(1420, 520), (1590, 380), (1560, 350), (1400, 480)], fill=sh, out=None)
    cv.ell(1250, 350, 24, 14, fill=(220, 50, 40), out=None)
    cv.ell(1350, 350, 24, 14, fill=(220, 50, 40), out=None)
    o, head, r = character(cv, 760, 1000, h=600, face=1, arms=((100, 95), (80, 85)), mouth="flat", **GAGE)
    closed_eye(cv, head, r)
    cv.save("scene_04.png", vig=0.75)


def s05():  # دماغ مقدمته متوهجة وعلامة استفهام
    cv = Canvas()
    dark_bg(cv)
    rays(cv, 960, 520, color=(255, 200, 130, 14))
    brain(cv, 900, 470, s=1.05, glow=(255, 180, 160))
    cv.glow(720, 470, 330, FRONT, 170)
    cv.ell(740, 500, 190, 150, fill=(255, 210, 90, 120), out=None)
    question(cv, 1550, 420, 260)
    cv.save("scene_05.png", vig=0.6)


def s06():  # فينياس غيج أمام العمال
    cv = Canvas()
    worksite(cv, seed=6, sun=(1700, 300))
    rock(cv, 1150, 1700, 520, 790, seed=6)
    o, head, r = character(cv, 640, 1000, h=640, face=0, arms=((70, 100), (110, 80)), mouth="smile", **GAGE)
    cap(cv, head, r)
    for i, x in enumerate((1150, 1330, 1520)):
        oo, hh, rr = character(cv, x, 960, h=420, face=-1, arms=((60, 100), (-60, -20)), mouth="smile",
                               **(WORKER if i % 2 == 0 else WORKER2))
        cap(cv, hh, rr, color=(70, 70, 70))
    cv.save("scene_06.png", vig=0.55)


def s07():  # يرفع إبهامه ونجمة ذهبية
    cv = Canvas()
    worksite(cv, seed=7)
    rays(cv, 900, 400, color=(255, 220, 140, 18))
    o, head, r = character(cv, 900, 1000, h=640, face=0, arms=((-160, -120), (110, 80)), hands=("fist", "open"), mouth="grin", **GAGE)
    cap(cv, head, r)
    cv.line([o[0], (o[0][0], o[0][1] - 40)], w=8)
    cv.glow(1250, 300, 200, (255, 220, 120), 120)
    E.symbol(cv, "star", 1250, 300, 100)
    character(cv, 400, 1000, h=520, face=1, arms=((-150, -110), (100, 80)), mouth="grin", **WORKER)
    character(cv, 1450, 1000, h=520, face=-1, arms=((-30, -70), (80, 90)), mouth="grin", **WORKER2)
    cv.save("scene_07.png", vig=0.55)


def s08():  # صخرة فيها ثقب وبارود والفولاذ
    cv = Canvas()
    worksite(cv, seed=8)
    rock(cv, 540, 1380, 420, 900, seed=8)
    cv.rrect(930, 460, 990, 820, 10, fill=(40, 34, 34), w=4)
    cv.rrect(936, 700, 984, 816, 8, fill=(60, 60, 64), out=None)
    for k in range(10):
        cv.circle(946 + (k % 4) * 12, 712 + (k // 4) * 30, 5, fill=(30, 30, 30), out=None)
    rod(cv, 960, 120, 960, 440, w=22)
    # كيس البارود
    cv.poly([(1460, 900), (1640, 900), (1610, 700), (1490, 700)], fill=(196, 170, 120), w=5)
    cv.line([(1500, 700), (1600, 700)], w=8, c=(120, 90, 60))
    cv.rect(1500, 760, 1600, 820, fill=(30, 30, 30), w=3)
    cv.save("scene_08.png", vig=0.55)


def s09():  # الفولاذ بأسهم قياس ورجل للمقارنة
    cv = Canvas()
    dark_bg(cv, (40, 32, 30), (80, 60, 48))
    rod(cv, 260, 560, 1450, 560, w=40)
    cv.arrow(850, 680, 260, 680, c=GOLD, w=6, head=24)
    cv.arrow(860, 680, 1450, 680, c=GOLD, w=6, head=24)
    character(cv, 1700, 1000, h=720, face=-1, arms=((150, 200), (80, 90)), brows="raised", mouth="o", **WORKER)
    cv.save("scene_09.png", vig=0.55)


def s10():  # يلتفت إلى رجاله والساعة
    cv = Canvas()
    worksite(cv, seed=10, sun=(1650, 600))
    rock(cv, 300, 760, 600, 800, seed=10)
    o, head, r = character(cv, 900, 1000, h=600, face=1, look=(-1, 0), arms=((-30, -60), (100, 85)), mouth="smile", **GAGE)
    cap(cv, head, r)
    rod(cv, 540, 360, 560, 640, w=16)
    character(cv, 1350, 1000, h=480, face=-1, arms=((70, 100), (-40, -10)), mouth="grin", **WORKER)
    character(cv, 1560, 1000, h=480, face=-1, arms=((60, 90), (100, 80)), mouth="o", **WORKER2)
    E.wall_clock(cv, 1460, 230, r=90, pendulum=False)
    cv.save("scene_10.png", vig=0.55)


def s11():  # الفولاذ ينزل في الثقب
    cv = Canvas()
    dark_bg(cv, (60, 50, 46), (120, 100, 80))
    rock(cv, 200, 1720, 380, 1100, seed=11)
    cv.rrect(900, 500, 1020, 1080, 14, fill=(40, 34, 34), w=5)
    cv.rect(908, 820, 1012, 1076, fill=(52, 52, 56), out=None)
    for k in range(18):
        cv.circle(924 + (k % 5) * 18, 840 + (k // 5) * 40, 7, fill=(20, 20, 20), out=None)
    rod(cv, 1010, -200, 960, 760, w=60)
    E.motion_lines(cv, 1100, 320, n=3, dx=60)
    cv.save("scene_11.png", vig=0.6)


def s12():  # انفجار
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (60, 30, 30), (140, 70, 40))
    rays(cv, 960, 560, color=(255, 200, 120, 30), n=28)
    explosion(cv, 960, 560, 360, seed=12)
    cv.save("scene_12.png", vig=0.5)


def s13():  # الرسم التوضيحي للجمجمة
    cv = Canvas()
    E.chalkboard(cv, 120, 70, 1800, 1010)
    skull_side(cv, 960, 480, s=1.0)
    cv.save("scene_13.png", vig=0.5)


def s14():  # الفولاذ ملقى بعيدًا
    cv = Canvas()
    worksite(cv, seed=14)
    rock(cv, 120, 520, 600, 790, seed=14)
    explosion(cv, 330, 560, 90, seed=2)
    rod(cv, 1500, 940, 1760, 900, w=16)
    cv.arrow(560, 930, 1440, 930, c=GOLD, w=8, head=30)
    cv.save("scene_14.png", vig=0.55)


def s15():  # ملقى على ظهره والعمال يركضون
    cv = Canvas()
    worksite(cv, seed=15)
    # غيج مستلقٍ
    gx, gy = 960, 930
    cv.line([(gx - 220, gy), (gx + 120, gy)], w=6)
    cv.circle(gx - 300, gy - 30, 80, fill=SKIN, w=5)
    cv.poly([(gx - 210, gy - 40), (gx + 60, gy - 40), (gx + 60, gy + 20), (gx - 210, gy + 20)], fill=GAGE["coat"], w=5)
    cv.line([(gx + 60, gy), (gx + 260, gy + 10)], w=6)
    cv.line([(gx + 60, gy - 10), (gx + 250, gy - 50)], w=6)
    for ex in (-325, -280):
        cv.line([(gx + ex - 10, gy - 40), (gx + ex + 10, gy - 20)], w=4)
        cv.line([(gx + ex + 10, gy - 40), (gx + ex - 10, gy - 20)], w=4)
    character(cv, 400, 1000, h=520, face=1, arms=((-20, 30), (160, 200)), legs=((60, 120), (120, 60)), brows="worried", mouth="o", **WORKER)
    character(cv, 1550, 1000, h=520, face=-1, arms=((160, 200), (-20, 30)), legs=((60, 120), (120, 60)), brows="worried", mouth="o", **WORKER2)
    E.motion_lines(cv, 260, 700, n=3, dx=-50)
    cv.save("scene_15.png", vig=0.6)


def s16():  # يفتح عينيه ويتكلم
    cv = Canvas()
    worksite(cv, seed=16)
    o, head, r = character(cv, 960, 1000, h=520, face=0, sit=True, arms=((60, 20), (120, 160)), brows="raised", mouth="o", **GAGE)
    comment_bubble(cv, 1260, 330, w=220, h=110)
    text(cv, 1260, 330, "...", 70)
    character(cv, 460, 1000, h=560, face=1, arms=((-150, -110), (-30, -70)), brows="raised", mouth="o", sweat=True, **WORKER)
    character(cv, 1520, 1000, h=560, face=-1, arms=((-150, -100), (-30, -80)), brows="raised", mouth="o", **WORKER2)
    cv.save("scene_16.png", vig=0.6)


def s17():  # عربة الثور
    cv = Canvas()
    dusk_sky(cv, ground=780, sun=(300, 560))
    mountains(cv, 780, color=(110, 96, 120), seed=17)
    ground(cv, 780, (160, 136, 100), (110, 90, 66))
    ox_cart(cv, 700, 1000, s=1.2)
    o, head, r = character(cv, 640, 1000 - 0.30 * 1.2 * 200, h=440, face=1, sit=True, arms=((100, 95), (80, 85)), mouth="flat", **GAGE)
    bandage(cv, head, r)
    cv.save("scene_17.png", vig=0.55)


def porch(cv):
    dusk_sky(cv, ground=760, sun=(1700, 500))
    ground(cv, 760)
    cv.rect(300, 180, 1700, 760, fill=(170, 130, 96), w=6)
    cv.poly([(260, 200), (1740, 200), (1500, 80), (500, 80)], fill=(110, 60, 50), w=6)
    for k in range(9):
        cv.line([(300, 240 + k * 58), (1700, 240 + k * 58)], w=3, c=(130, 96, 70))
    for x in (420, 1500):
        cv.rect(x, 300, x + 160, 520, fill=(250, 220, 150), w=5)
    cv.rect(900, 330, 1080, 760, fill=WOOD_D, w=5)
    cv.rect(240, 760, 1760, 800, fill=WOOD, w=5)
    cv.rect(240, 800, 1760, 880, fill=(60, 44, 36), out=None)
    for x in range(260, 1760, 180):
        cv.rect(x, 800, x + 22, 880, fill=WOOD_D, w=3)
    cv.rect(240, 860, 1760, 880, fill=WOOD, w=4)


def s18():  # جالس على كرسي أمام الفندق
    cv = Canvas()
    porch(cv)
    E.stool(cv, 1260, 870, 1000)
    o, head, r = character(cv, 1260, 870, h=520, face=-1, sit=True, arms=((100, 60), (80, 120)), mouth="flat", **GAGE)
    bandage(cv, head, r)
    cv.save("scene_18.png", vig=0.55)


def s19():  # الطبيب يصل
    cv = Canvas()
    porch(cv)
    E.stool(cv, 1260, 870, 1000)
    o, head, r = character(cv, 1260, 870, h=520, face=-1, sit=True, arms=((-160, -120), (80, 120)), mouth="smile", **GAGE)
    bandage(cv, head, r)
    o2, h2, r2 = character(cv, 560, 1020, h=620, face=1, arms=((60, 80), (110, 80)), mouth="o", brows="raised", **WILLIAMS)
    cv.rrect(o2[0][0] - 50, o2[0][1], o2[0][0] + 50, o2[0][1] + 70, 10, fill=(60, 34, 28), w=4)
    cv.save("scene_19.png", vig=0.55)


def s20():  # الطبيب مصدوم
    cv = Canvas()
    porch(cv)
    cv.glow(1060, 380, 300, (255, 240, 200), 90)
    o, head, r = character(cv, 1160, 1060, h=700, face=-1, arms=((100, 95), (80, 85)), mouth="flat", **GAGE)
    bandage(cv, head, r)
    character(cv, 640, 1060, h=700, face=1, arms=((-150, -110), (-30, -70)), brows="raised", mouth="o", sweat=True, **WILLIAMS)
    cv.save("scene_20.png", vig=0.6)


def s21():  # هارلو بضوء المصباح الزيتي
    cv = Canvas()
    night_room(cv, seed=21)
    table(cv, 1100, 1700, 760, 1000)
    oil_lamp(cv, 1580, 700)
    for k, (x, a) in enumerate(((1200, -20), (1300, 10), (1400, -8))):
        cv.rot_rect(x, 740, 90, 14, a, fill=(200, 200, 206), lw=3)
    o, head, r = character(cv, 760, 1000, h=620, face=1, arms=((-10, -50), (40, 0)), brows="worried", mouth="flat", **HARLOW)
    cv.save("scene_21.png", vig=0.7)


def s22():  # غيبوبة
    cv = Canvas()
    night_room(cv, seed=22)
    bed(cv, 520, 1400, 780, 1030)
    o, head, r = character(cv, 680, 780 + 0.194 * 520, h=520, face=1, sit=True, arms=((100, 95), (80, 85)), mouth="flat", **GAGE)
    blanket(cv, 700, 1400, 820, color=(120, 120, 140))
    bandage(cv, head, r)
    hx, hy = head
    cv.rect(hx - 0.6 * r, hy - 0.2 * r, hx + 0.6 * r, hy + 0.15 * r, fill=SKIN, out=None)
    for ex in (-0.34, 0.34):
        cv.arc(hx + ex * r, hy - 0.05 * r, 0.14 * r, 20, 160, w=4)
    for k in range(3):
        cv.line([(hx + 1.3 * r + k * 30, hy - 0.8 * r), (hx + 1.4 * r + k * 30, hy - 0.4 * r),
                 (hx + 1.3 * r + k * 30, hy)], w=6, c=(240, 120, 90))
    cv.save("scene_22.png", vig=0.8)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]
