"""مشاهد ريلز «رجلٌ ينسى كلَّ شيء» (عمودي): الخطّاف s00 والمشاهد ١–١٤."""
from lib import *  # noqa

FLOOR = 1450


def wisps(cv, cx, cy, n=6, seed=1, r=360):
    """ذكريات تتلاشى: إطارات صور صغيرة شفافة تتطاير حول الرأس."""
    rnd = random.Random(seed)
    for k in range(n):
        a = k * 360 / n + rnd.uniform(-20, 20)
        x, y = pt(cx, cy, a, r * rnd.uniform(0.8, 1.2))
        al = rnd.randint(70, 190)
        cv.rot_rect(x, y, 150, 120, rnd.uniform(-25, 25), fill=(250, 244, 230, al), out=(60, 50, 44, al), lw=4)
        cv.circle(x - 25, y - 10, 14, fill=(240, 196, 90, al), out=None)
        cv.poly([(x - 60, y + 45), (x - 10, y), (x + 20, y + 25), (x + 60, y - 10), (x + 60, y + 45)],
                fill=(110, 160, 110, al), out=None)
        for j in range(3):
            cv.circle(x + 90 + j * 30, y + 30 - j * 20, 14 - j * 3, fill=(255, 255, 255, 60), out=None)


def star_drawing(cv, cx, cy, s, wobble, seed=1, c=(40, 60, 140), w=7):
    rnd = random.Random(seed)
    pts = []
    for i in range(11):
        rr = s if i % 2 == 0 else s * 0.42
        a = math.radians(-90 + i * 36)
        pts.append((cx + rr * math.cos(a) + rnd.uniform(-wobble, wobble), cy + rr * math.sin(a) + rnd.uniform(-wobble, wobble)))
    fine = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for t in range(6):
            fine.append((x0 + (x1 - x0) * t / 6 + rnd.uniform(-wobble, wobble) * 0.6,
                         y0 + (y1 - y0) * t / 6 + rnd.uniform(-wobble, wobble) * 0.6))
    fine.append(pts[-1])
    cv.line(fine, w=w, c=c)


def paper(cv, cx, cy, w=360, h=440, ang=0):
    cv.rot_rect(cx, cy, w, h, ang, fill=PAPER, lw=5)


def s00():  # الخطّاف
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (24, 30, 70), (8, 10, 24))
    rays(cv, 540, 900, color=(140, 170, 255, 24), n=22)
    cv.glow(540, 900, 700, (120, 150, 255), 120)
    o, head, r = character(cv, 540, 2500, h=1900, face=0, arms=((100, 95), (80, 85)), brows="worried", mouth="o", **HENRY)
    wisps(cv, head[0], head[1] - 60, n=8, seed=3, r=440)
    question(cv, 860, 520, 200, c=(255, 214, 60))
    cv.save("scene_00.png", vig=0.6)


def s01():  # هنري متعب وخطوط برق
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=1)
    E.stool(cv, 540, 1536, 1720)
    o, head, r = character(cv, 540, 1720, h=950, face=0, sit=True, arms=((150, 90), (30, 90)), brows="worried", mouth="wavy", sweat=True, **HENRY)
    for k, (dx, dy) in enumerate(((-260, -140), (250, -170), (-300, 60), (290, 40))):
        P.zigzag(cv, head[0] + dx, head[1] + dy, 1.2)
    cv.save("scene_01.png", vig=0.6)


def s02():  # الدماغ والحصين
    cv = Canvas()
    dark_bg(cv, (20, 24, 44), (50, 40, 70))
    rays(cv, 540, 950, color=(255, 200, 150, 14))
    brain(cv, 540, 900, s=1.25, glow=(255, 180, 160))
    for sx in (-1, 1):
        cv.glow(540 + sx * 150, 990, 160, GOLD_GLOW, 170)
        cv.arc(540 + sx * 150, 990, 60, 200 if sx < 0 else -20, 340 if sx < 0 else 160, w=22, c=(255, 205, 80))
    cv.save("scene_02.png", vig=0.55)


def s03():  # يخرج من العملية وفقاعة فارغة
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=3, wall0=(150, 170, 176), wall1=(206, 214, 214), floor0=(170, 176, 180), floor1=(120, 126, 130))
    cv.rect(640, 520, 1000, 1450, fill=(220, 226, 230), w=6)
    cv.rect(720, 600, 920, 760, fill=(160, 200, 220), w=5)
    o, head, r = character(cv, 380, 1700, h=950, face=1, arms=((60, 100), (110, 80)), mouth="smile", **HENRY)
    cv.chord([head[0] - r * 1.02, head[1] - r * 1.2, head[0] + r * 1.02, head[1] + r * 0.2], 190, 350,
             fill=(246, 244, 238), w=4)
    E.thought_bubble(cv, 620, 330, 240, 150, (head[0] + 60, head[1] - r * 1.2))
    cv.save("scene_03.png", vig=0.55)


def s04():  # ساعة رملية وذكريات تتطاير
    cv = Canvas()
    dark_bg(cv, (40, 30, 50), (90, 60, 70))
    o, head, r = character(cv, 540, 2000, h=1300, face=0, arms=((100, 95), (80, 85)), brows="worried", mouth="flat", **HENRY)
    wisps(cv, head[0], head[1] - 120, n=7, seed=4, r=400)
    E.hourglass(cv, 900, 1350, 1700)
    cv.save("scene_04.png", vig=0.6)


def magazine(cv, x, y, ang=0, s=1.0):
    cv.rot_rect(x, y, 300 * s, 400 * s, ang, fill=(220, 70, 70), lw=5)
    cv.rot_rect(x, y + 40 * s, 220 * s, 200 * s, ang, fill=(250, 220, 150), lw=4)
    cv.rot_rect(x, y - 140 * s, 220 * s, 40 * s, ang, fill=(255, 255, 255), lw=3)


def s05():  # المجلة نفسها كل يوم
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=5)
    for k in range(6):
        magazine(cv, 860, 1380 - k * 40, ang=-4 + k * 3, s=0.7)
    E.stool(cv, 420, 1536, 1720)
    o, head, r = character(cv, 420, 1720, h=950, face=1, sit=True, arms=((20, -40), (40, -30)), brows="raised", mouth="o", **HENRY)
    magazine(cv, o[1][0] + 20, o[1][1] - 60, ang=8, s=0.8)
    cv.save("scene_05.png", vig=0.55)


def s06():  # العالمة تصافحه وهو مستغرب
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=6, wall0=(110, 120, 130), wall1=(170, 176, 180))
    character(cv, 300, 1720, h=900, face=1, arms=((10, 0), (100, 85)), mouth="grin", **MILNER)
    o, head, r = character(cv, 790, 1720, h=900, face=-1, arms=((170, 180), (80, 85)), brows="raised", mouth="o", **HENRY)
    question(cv, 860, 560, 170)
    cv.save("scene_06.png", vig=0.55)


def mirror_box(cv, cx, top):
    cv.rect(cx - 300, top, cx + 300, top + 420, fill=(170, 200, 220), w=8)
    cv.line([(cx - 220, top + 60), (cx - 120, top + 180)], w=8, c=(255, 255, 255, 140))
    cv.rect(cx - 330, top + 420, cx + 330, top + 460, fill=WOOD_D, w=5)


def s07():  # اختبار المرآة
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=7)
    table(cv, 140, 940, 1250, 1720)
    mirror_box(cv, 540, 780)
    paper(cv, 700, 1200, w=260, h=110, ang=0)
    star_drawing(cv, 700, 1200, 40, 6, seed=2, w=4)
    o, head, r = character(cv, 280, 1720, h=900, face=1, arms=((10, -10), (40, 20)), hands=("point", "open"), brows="raised", mouth="flat", **HENRY)
    cv.save("scene_07.png", vig=0.55)


def s08():  # رسم نجمة متعرّج
    cv = Canvas()
    room(cv, floor_y=1700, seed=8)
    paper(cv, 540, 950, w=820, h=980, ang=-3)
    star_drawing(cv, 540, 980, 300, 45, seed=8, w=9)
    cv.save("scene_08.png", vig=0.5)


def s09():  # ثلاث نجوم تتحسن
    cv = Canvas()
    dark_bg(cv, (30, 36, 50), (60, 64, 80))
    for k, (y, wob) in enumerate(((560, 40), (1020, 18), (1480, 3))):
        paper(cv, 540, y, w=560, h=400, ang=(-4, 3, -2)[k])
        star_drawing(cv, 540, y + 10, 150, wob, seed=k + 3, w=7)
        text(cv, 180, y, ("١", "٢", "٣")[k], 90, color=GOLD, stroke=5)
    cv.arrow(900, 600, 900, 1440, c=GREEN, w=12, head=40)
    cv.save("scene_09.png", vig=0.5)


def s10():  # يرفع رسمة مثالية ويحك رأسه
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=10)
    o, head, r = character(cv, 540, 1720, h=950, face=0, arms=((-150, -150), (-30, -60)), brows="raised", mouth="wavy", **HENRY)
    paper(cv, o[1][0] + 60, o[1][1] - 80, w=330, h=330, ang=6)
    star_drawing(cv, o[1][0] + 60, o[1][1] - 70, 110, 2, seed=1, w=6)
    question(cv, 230, 560, 170)
    cv.save("scene_10.png", vig=0.55)


def bicycle(cv, x, gy, s=1.0, c=(200, 60, 60)):
    for wx in (-160, 160):
        cv.circle(x + wx * s, gy - 100 * s, 100 * s, fill=None, out=OUT, w=8)
        cv.circle(x + wx * s, gy - 100 * s, 10 * s, fill=OUT, out=None)
    pts = [(x - 160 * s, gy - 100 * s), (x - 20 * s, gy - 100 * s), (x + 100 * s, gy - 230 * s), (x - 70 * s, gy - 230 * s)]
    cv.line(pts + [(x - 160 * s, gy - 100 * s)], w=10 * s, c=c)
    cv.line([(x - 20 * s, gy - 100 * s), (x - 90 * s, gy - 270 * s)], w=10 * s, c=c)
    cv.line([(x + 100 * s, gy - 230 * s), (x + 160 * s, gy - 100 * s)], w=10 * s, c=c)
    cv.line([(x + 100 * s, gy - 230 * s), (x + 110 * s, gy - 300 * s)], w=8 * s, c=OUT)
    cv.line([(x + 80 * s, gy - 300 * s), (x + 150 * s, gy - 300 * s)], w=8 * s, c=OUT)
    cv.rrect(x - 130 * s, gy - 290 * s, x - 50 * s, gy - 265 * s, 10, fill=OUT, out=None)


def s11():  # دماغ فيه صندوقان: ألبوم صور ودراجة
    cv = Canvas()
    dark_bg(cv, (20, 24, 44), (50, 40, 70))
    brain(cv, 540, 820, s=1.2, glow=(255, 180, 160))
    for cy, col in ((1350, (120, 180, 255)), (1700, (255, 200, 90))):
        cv.glow(540, cy, 260, col, 120)
        cv.rrect(240, cy - 150, 840, cy + 150, 30, fill=(250, 246, 236), out=col, w=8)
    for k in range(3):
        cv.rot_rect(400 + k * 140, 1350, 120, 100, (-8, 4, 10)[k], fill=(240, 226, 190), lw=4)
        cv.circle(380 + k * 140, 1340, 12, fill=(240, 196, 90), out=None)
    bicycle(cv, 540, 1810, s=0.62)
    cv.line([(540, 1050), (540, 1200)], w=6, c=(255, 255, 255, 120))
    cv.save("scene_11.png", vig=0.5)


def keys(cv, x, y, s=1.0):
    cv.circle(x, y, 26 * s, fill=None, out=(200, 200, 206), w=6)
    P.key(cv, x + 40 * s, y + 20 * s, s=0.9 * s, ang=-40)
    P.key(cv, x + 10 * s, y + 50 * s, s=0.8 * s, ang=-80)


def s12():  # سامي على دراجة ومفاتيح تائهة
    cv = Canvas()
    day_sky(cv, ground=1450, sun=(860, 360))
    o, head, r = character(cv, 470, 1500, h=700, face=1, sit=True, arms=((20, -20), (30, -10)), mouth="grin", **VIEWER)
    bicycle(cv, 520, 1760, s=1.3)
    keys(cv, 820, 680, s=1.4)
    question(cv, 920, 520, 150, c=RED)
    E.motion_lines(cv, 150, 1500, n=3, dx=-60)
    cv.save("scene_12.png", vig=0.45)


def s13():  # هنري المسن قرب نافذة عند الغروب
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=13)
    E.arched_window(cv, (300, 300, 780, 1000), (70, 60, 110), (250, 170, 110), sun=(540, 860))
    cv.glow(540, 800, 600, (255, 180, 110), 100)
    E.stool(cv, 540, 1585, 1760)
    o, head, r = character(cv, 540, 1760, h=900, face=0, sit=True, arms=((100, 95), (80, 85)), mouth="smile", glasses=True,
                           scarf=False, coat=(110, 110, 130))
    hx, hy = head
    cv.chord([hx - 1.0 * r, hy - 1.3 * r, hx + 1.0 * r, hy - 0.2 * r], 190, 350, fill=(220, 220, 224), out=None)
    cv.save("scene_13.png", vig=0.6)


def s14():  # صندوق ذكريات يشع
    cv = Canvas()
    dark_bg(cv, (30, 20, 40), (70, 50, 60))
    cv.glow(540, 1000, 700, (255, 210, 120), 170)
    rays(cv, 540, 1000, color=(255, 220, 150, 26), n=20)
    cv.rect(240, 1050, 840, 1450, fill=WOOD, w=6)
    cv.poly([(240, 1050), (840, 1050), (900, 820), (300, 820)], fill=WOOD_D, w=6)
    cv.rect(500, 1180, 580, 1260, fill=BRASS, w=4)
    wisps(cv, 540, 760, n=6, seed=14, r=320)
    cv.save("scene_14.png", vig=0.5)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14]
