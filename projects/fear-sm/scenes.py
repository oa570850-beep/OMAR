"""مشاهد ريلز «امرأةٌ لا تخاف» (عمودي): الخطّاف s00 والمشاهد ١–١٤."""
from lib import *  # noqa

SM = dict(glasses=False, scarf=False, coat=(176, 78, 128), long_coat=True)
DOC = dict(glasses=True, scarf=False, coat=(232, 232, 226), long_coat=True, mustache=True)
FLOOR = 1450


def snake(cv, pts, w=34, color=(90, 160, 80)):
    cv.oline(pts, w=w, c=color, ow=4)
    hx, hy = pts[-1]
    cv.ell(hx, hy, w * 0.9, w * 0.65, fill=color, w=4)
    cv.circle(hx - 8, hy - 8, 5, fill=OUT, out=None)
    cv.circle(hx + 10, hy - 8, 5, fill=OUT, out=None)
    cv.line([(hx, hy + 10), (hx, hy + 40), (hx - 10, hy + 52)], w=3, c=RED)
    cv.line([(hx, hy + 40), (hx + 10, hy + 52)], w=3, c=RED)


def spider(cv, x, y, s=1.0, c=(40, 34, 34)):
    for sx in (-1, 1):
        for k in range(4):
            k1 = (x + sx * 80 * s, y - 40 * s + k * 30 * s)
            k2 = (x + sx * 140 * s, y + 10 * s + k * 34 * s)
            cv.line([(x, y), k1, k2], w=7 * s, c=c)
    cv.ell(x, y + 40 * s, 60 * s, 70 * s, fill=c, out=None)
    cv.circle(x, y - 30 * s, 40 * s, fill=c, out=None)
    for ex in (-14, 14):
        cv.circle(x + ex * s, y - 36 * s, 8 * s, fill=(230, 60, 60), out=None)


def monster(cv, x, gy, h=800, scared=False):
    o, head, r = character(cv, x, gy, h=h, face=-1, arms=((-150, -100), (-30, -80)) if scared else ((-30, -10), (-150, -170)),
                           legs=((70, 120), (120, 70)) if scared else None, brows="raised", mouth="o", coat=(60, 50, 70),
                           glasses=False, scarf=False)
    hx, hy = head
    cv.circle(hx, hy, r * 1.05, fill=(110, 170, 90), w=5)
    for ex in (-0.35, 0.35):
        cv.circle(hx + ex * r, hy - 0.1 * r, 0.18 * r, fill=(255, 240, 120), w=4)
        cv.circle(hx + ex * r, hy - 0.1 * r, 0.06 * r, fill=OUT, out=None)
    cv.chord([hx - 0.5 * r, hy + 0.1 * r, hx + 0.5 * r, hy + 0.7 * r], 0, 180, fill=(60, 20, 20), w=4)
    for k in range(-2, 3):
        cv.poly([(hx + k * 0.18 * r - 0.07 * r, hy + 0.4 * r), (hx + k * 0.18 * r + 0.07 * r, hy + 0.4 * r), (hx + k * 0.18 * r, hy + 0.55 * r)],
                fill=(255, 255, 255), out=None)
    for sx in (-1, 1):
        cv.poly([(hx + sx * 0.6 * r, hy - 0.8 * r), (hx + sx * 0.9 * r, hy - 1.5 * r), (hx + sx * 0.3 * r, hy - 0.95 * r)], fill=(230, 220, 200), w=4)
    if scared:
        E.motion_lines(cv, hx + 1.4 * r, hy, n=3, dx=50)


def alarm_bell(cv, x, y, s=1.0, ring=True):
    if ring:
        for k in (1, 2, 3):
            cv.arc(x, y, 120 * s + k * 34 * s, 200, 250, w=8, c=(255, 120, 100))
            cv.arc(x, y, 120 * s + k * 34 * s, 290, 340, w=8, c=(255, 120, 100))
    cv.chord([x - 110 * s, y - 120 * s, x + 110 * s, y + 140 * s], 180, 360, fill=(220, 50, 50), w=6)
    cv.rect(x - 110 * s, y, x + 110 * s, y + 30 * s, fill=(220, 50, 50), w=6)
    cv.circle(x, y + 50 * s, 22 * s, fill=BRASS, w=4)


def heart(cv, x, y, s=1.0, color=(220, 60, 70)):
    cv.circle(x - 50 * s, y - 30 * s, 60 * s, fill=color, w=5)
    cv.circle(x + 50 * s, y - 30 * s, 60 * s, fill=color, w=5)
    cv.poly([(x - 106 * s, y - 6 * s), (x + 106 * s, y - 6 * s), (x, y + 120 * s)], fill=color, w=5)
    cv.ell(x, y - 20 * s, 90 * s, 40 * s, fill=color, out=None)


def almonds(cv, cx, cy, color=(200, 150, 110), dim=False):
    for sx in (-1, 1):
        cv.ell(cx + sx * 120, cy, 38, 24, fill=color if not dim else (140, 120, 110, 160), w=4)


def tree(cv, x, gy, s=1.0, c=(70, 130, 70)):
    cv.rect(x - 20 * s, gy - 260 * s, x + 20 * s, gy, fill=WOOD_D, w=4)
    for dx, dy, r in ((0, -360, 130), (-90, -280, 100), (90, -280, 100)):
        cv.circle(x + dx * s, gy + dy * s, r * s, fill=c, w=4)


def s00():  # الخطّاف
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (40, 10, 30), (10, 4, 14))
    rays(cv, 540, 900, color=(255, 90, 140, 24), n=22)
    o, head, r = character(cv, 540, 2450, h=1800, face=0, arms=((100, 95), (80, 85)), mouth="grin", **SM)
    snake(cv, [(60, 1500), (200, 1380), (120, 1250), (260, 1150)], w=40)
    spider(cv, 880, 1300, s=1.1)
    spider(cv, 160, 420, s=0.7)
    monster(cv, 900, 2300, h=1300)
    cv.save("scene_00.png", vig=0.6)


def s01():  # في العيادة
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=1, wall0=(130, 150, 160), wall1=(190, 200, 204))
    E.stool(cv, 330, 1536, 1720)
    character(cv, 330, 1720, h=950, face=1, sit=True, arms=((100, 60), (80, 120)), mouth="smile", **SM)
    o, head, r = character(cv, 800, 1720, h=950, face=-1, arms=((150, 160), (130, 150)), brows="raised", mouth="flat", **DOC)
    cv.rot_rect(o[0][0] - 20, o[0][1] - 40, 160, 210, -8, fill=(240, 220, 160), lw=4)
    cv.save("scene_01.png", vig=0.55)


def s02():  # اللوزة الدماغية
    cv = Canvas()
    dark_bg(cv, (24, 20, 44), (60, 40, 70))
    rays(cv, 540, 950, color=(255, 200, 150, 14))
    brain(cv, 540, 880, s=1.25, glow=(255, 180, 160))
    almonds(cv, 540, 1000, dim=True)
    for sx in (-1, 1):
        cv.line([(540 + sx * 120, 1050), (540 + sx * 220, 1260)], w=4, c=(255, 255, 255, 140))
        cv.ell(540 + sx * 250, 1330, 80, 50, fill=(150, 120, 100), w=5)
    cv.save("scene_02.png", vig=0.55)


def s03():  # علماء يكتبون وعلامة استفهام
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=3, wall0=(90, 100, 120), wall1=(140, 150, 170))
    for x, f in ((280, 1), (800, -1)):
        o, head, r = character(cv, x, 1720, h=850, face=f, arms=((10, -40), (40, -20)), brows="raised", mouth="flat", **DOC)
        notebook(cv, o[1][0], o[1][1] - 40, w=130, h=170, ang=8 * f)
    question(cv, 540, 520, 320)
    cv.save("scene_03.png", vig=0.55)


def s04():  # متجر الأفاعي
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=4, wall0=(60, 90, 70), wall1=(110, 140, 110))
    cv.rect(560, 380, 1000, 760, fill=(180, 220, 230, 90), w=6)
    spider(cv, 780, 560, s=0.9)
    cv.rect(540, 760, 1020, 800, fill=WOOD_D, w=4)
    o, head, r = character(cv, 400, 1720, h=950, face=1, arms=((-20, -40), (20, -10)), mouth="grin", **SM)
    snake(cv, [(o[0][0] - 120, o[0][1] + 40), (o[0][0], o[0][1]), (o[1][0], o[1][1] + 20), (o[1][0] + 140, o[1][1] - 100)], w=34)
    cv.save("scene_04.png", vig=0.55)


def s05():  # البيت المسكون
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (20, 16, 30), (50, 30, 50))
    for k in range(4):
        cv.glow(200 + k * 230, 300, 120, (120, 255, 140), 60)
    cv.rect(0, FLOOR, W, H, fill=(30, 24, 30), out=None)
    for x in (120, 960):
        cv.line([(x, 160), (x - 40, 300)], w=3, c=(200, 200, 200, 120))
    character(cv, 320, 1720, h=900, face=1, arms=((-150, -110), (-30, -60)), mouth="grin", **SM)
    monster(cv, 800, 1720, h=900, scared=True)
    cv.save("scene_05.png", vig=0.7)


def s06():  # أفلام الرعب والفشار
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (14, 14, 20), (34, 30, 40))
    cv.rrect(120, 200, 960, 760, 20, fill=(20, 20, 26), w=6)
    cv.rect(150, 230, 930, 730, fill=(40, 10, 20), out=None)
    monster(cv, 540, 1250, h=700)
    cv.rect(150, 730, 930, 760, fill=(20, 20, 26), out=None)
    cv.glow(540, 500, 500, (255, 80, 80), 60)
    E.stool(cv, 540, 1536, 1720)
    o, head, r = character(cv, 540, 1720, h=950, face=0, sit=True, arms=((100, 60), (30, -40)), mouth="grin", **SM)
    x, y = o[0][0], o[0][1] - 40
    cv.poly([(x - 70, y - 60), (x + 70, y - 60), (x + 50, y + 80), (x - 50, y + 80)], fill=(220, 60, 60), w=4)
    for k in range(7):
        cv.circle(x - 60 + k * 20, y - 70 - (k % 2) * 16, 20, fill=(255, 246, 210), w=3)
    cv.save("scene_06.png", vig=0.6)


def night_park(cv, seed=7):
    night_sky(cv, ground=FLOOR, moon=(820, 300), seed=seed)
    cv.rect(0, FLOOR, W, H, fill=(40, 56, 44), out=None)
    tree(cv, 120, FLOOR, 1.2, c=(40, 70, 50))
    tree(cv, 960, FLOOR, 1.0, c=(40, 70, 50))
    street_lamp(cv, 760, FLOOR, h=760)


def s07():  # رجل بسكين وهي هادئة
    cv = Canvas()
    night_park(cv)
    sh = (14, 12, 18, 235)
    cv.circle(300, 980, 110, fill=sh, out=None)
    cv.poly([(220, 1090), (380, 1090), (420, 1550), (180, 1550)], fill=sh, out=None)
    cv.line([(380, 1150), (500, 1200)], w=30, c=sh)
    cv.poly([(490, 1180), (620, 1160), (500, 1215)], fill=(220, 224, 230), w=3)
    for ex in (270, 330):
        cv.ell(ex, 970, 16, 8, fill=(240, 80, 70), out=None)
    character(cv, 770, 1720, h=900, face=-1, arms=((100, 95), (170, 160)), mouth="smile", **SM)
    comment_bubble(cv, 820, 620, w=240, h=110)
    text(cv, 820, 620, "...", 70)
    cv.save("scene_07.png", vig=0.7)


def s08():  # تمشي في الحديقة نهارًا
    cv = Canvas()
    day_sky(cv, ground=FLOOR, sun=(820, 300))
    cv.rect(0, FLOOR, W, H, fill=(110, 170, 100), out=None)
    cv.poly([(380, FLOOR), (700, FLOOR), (900, H), (180, H)], fill=(220, 200, 160), out=None)
    tree(cv, 150, FLOOR, 1.2)
    tree(cv, 950, FLOOR, 1.0)
    character(cv, 540, 1760, h=900, face=1, arms=((60, 100), (110, 80)), legs=((70, 100), (110, 80)), mouth="grin", **SM)
    cv.save("scene_08.png", vig=0.45)


def s09():  # جرس الإنذار والقلب
    cv = Canvas()
    dark_bg(cv, (40, 16, 24), (80, 30, 40))
    brain(cv, 540, 700, s=1.1, glow=(255, 140, 140))
    almonds(cv, 540, 810, color=(230, 90, 80))
    cv.glow(540, 810, 260, (255, 80, 60), 160)
    alarm_bell(cv, 300, 1380, s=1.0)
    heart(cv, 800, 1400, s=1.3)
    for k in (1, 2):
        cv.arc(800, 1380, 160 + k * 40, 300, 360, w=7, c=(255, 150, 150))
    cv.save("scene_09.png", vig=0.55)


def mask_setup(cv, head, r, scared=False):
    hx, hy = head
    cv.ell(hx, hy + 0.45 * r, 0.42 * r, 0.32 * r, fill=(200, 220, 230, 220), w=5)
    tube = [(hx + 0.3 * r, hy + 0.65 * r), (hx + 1.6 * r, hy + 1.6 * r), (hx + 1.8 * r, hy + 3.0 * r)]
    cv.line(tube, w=14, c=(80, 90, 100))
    x, y = hx + 1.9 * r, hy + 3.0 * r
    cv.rrect(x - 70, y, x + 70, y + 520, 60, fill=(90, 150, 200), w=6)
    cv.rect(x - 30, y - 40, x + 30, y, fill=(150, 150, 156), w=4)
    text(cv, x, y + 260, "CO2", 52, color=PAPER, stroke=3)


def s10():  # قناع التنفس
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=10, wall0=(110, 130, 140), wall1=(170, 180, 186))
    E.stool(cv, 380, 1536, 1720)
    o, head, r = character(cv, 380, 1720, h=950, face=0, sit=True, arms=((100, 60), (80, 120)), brows="raised", mouth="flat", **SM)
    mask_setup(cv, head, r)
    cv.save("scene_10.png", vig=0.55)


def s11():  # ذعر لأول مرة
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (90, 20, 30), (30, 8, 14))
    rays(cv, 540, 800, color=(255, 120, 120, 26), n=24)
    o, head, r = character(cv, 400, 1720, h=1000, face=0, arms=((-150, -120), (-30, -60)), brows="worried", mouth="o", sweat=True, **SM)
    mask_setup(cv, head, r)
    hx, hy = head
    for a in range(200, 360, 30):
        cv.line([pt(hx, hy, a, 1.6 * r), pt(hx, hy, a, 2.1 * r)], w=8, c=(255, 230, 120))
    cv.save("scene_11.png", vig=0.5)


def s12():  # طريقان في الدماغ
    cv = Canvas()
    dark_bg(cv, (20, 24, 44), (50, 40, 70))
    brain(cv, 540, 820, s=1.25, glow=(200, 180, 255))
    almonds(cv, 540, 940, dim=True)
    cv.line([(540, 1700), (540, 1300), (420, 960)], w=12, c=(150, 150, 160, 160))
    no_sign(cv, 420, 960, 60, w=10)
    cv.line([(560, 1700), (700, 1300), (760, 820), (620, 640)], w=14, c=(255, 210, 90))
    cv.arrow(700, 700, 620, 620, c=(255, 210, 90), w=14, head=40)
    cv.glow(560, 1700, 200, (255, 120, 120), 130)
    heart(cv, 560, 1720, s=0.8)
    cv.save("scene_12.png", vig=0.55)


def s13():  # درع يحمي من حافة جرف
    cv = Canvas()
    day_sky(cv, ground=FLOOR, sun=(200, 300))
    cv.poly([(0, FLOOR), (700, FLOOR), (720, H), (0, H)], fill=(130, 110, 90), w=6)
    cv.vgrad((720, FLOOR + 10, W, H), (90, 140, 200), (40, 70, 120))
    character(cv, 380, 1720, h=900, face=1, arms=((100, 95), (80, 85)), mouth="smile", **VIEWER)
    cv.glow(600, 1300, 300, (120, 200, 255), 150)
    cv.poly([(600, 900), (760, 980), (740, 1300), (600, 1440), (460, 1300), (440, 980)], fill=(120, 190, 255, 170), w=6)
    cv.save("scene_13.png", vig=0.45)


def s14():  # فقاعات تعليقات
    cv = Canvas()
    dark_bg(cv, (40, 26, 50), (70, 46, 70))
    for k, (x, y) in enumerate(((330, 600), (760, 900), (330, 1260), (760, 1580))):
        comment_bubble(cv, x, y, w=420, h=240, fill=((250, 248, 240), (220, 240, 255), (255, 236, 200), (230, 255, 230))[k])
        if k == 0:
            spider(cv, x, y - 20, s=0.55)
        elif k == 1:
            cv.rrect(x - 120, y - 70, x + 120, y + 70, 20, fill=(20, 20, 30), out=None)
            for ex in (-30, 30):
                cv.ell(x + ex, y, 14, 8, fill=(255, 230, 120), out=None)
        elif k == 2:
            snake(cv, [(x - 140, y + 40), (x - 40, y - 30), (x + 40, y + 30), (x + 130, y - 30)], w=24)
        else:
            text(cv, x, y, "؟", 150, color=RED, stroke=5)
    cv.save("scene_14.png", vig=0.5)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14]
