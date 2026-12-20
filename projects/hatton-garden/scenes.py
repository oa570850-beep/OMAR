"""مشاهد ريلز «لصوص هاتون غاردن العجائز» (عمودي، بلا مقدمة): المشاهد ١–١٠.
رقم الشخصية في dialogue.json هو ترتيب رسمها في المشهد (يتحرّك فمها حين تتكلّم)."""
from lib import *  # noqa

BRIAN = dict(glasses=True, scarf=False, mustache=True, hair=False, coat=(70, 74, 84))
TERRY = dict(glasses=False, scarf=False, mustache=True, hair=False, coat=(110, 90, 70))
DANNY = dict(glasses=False, scarf=False, coat=(60, 90, 70))
DET = dict(glasses=True, scarf=False, coat=(40, 50, 80))


def vault_room(cv, seed=1):
    room(cv, floor_y=FLOOR, seed=seed, wall0=(80, 84, 94), wall1=(120, 124, 134), floor0=(90, 90, 96), floor1=(50, 50, 56))


def boxes_wall(cv, x0, y0, cols, rows, sw=170, sh=140, seed=1):
    rnd = random.Random(seed)
    for r_ in range(rows):
        for c_ in range(cols):
            x, y = x0 + c_ * (sw + 20), y0 + r_ * (sh + 20)
            cv.rect(x, y, x + sw, y + sh, fill=(170, 176, 186), w=5)
            if (r_ + c_) % 2 == 0:
                cv.rect(x + 16, y + 16, x + sw - 16, y + sh - 16, fill=(30, 30, 36), w=4)
                for k in range(3):
                    c = GOLD if rnd.random() < 0.5 else (170, 230, 255)
                    cv.circle(x + 45 + k * 40, y + sh / 2 + 10, 15, fill=c, w=3)
            else:
                cv.circle(x + sw - 30, y + sh / 2, 10, fill=GOLD, w=3)


def drill(cv, x, y, s=1.0):
    cv.rrect(x - 140 * s, y - 50 * s, x + 60 * s, y + 50 * s, 20 * s, fill=(230, 180, 40), w=5 * s)
    cv.rect(x + 60 * s, y - 14 * s, x + 220 * s, y + 14 * s, fill=(180, 184, 194), w=4 * s)
    cv.rect(x - 110 * s, y + 50 * s, x - 60 * s, y + 140 * s, fill=(40, 40, 46), w=4 * s)


def gems(cv, x, y, n=7, s=1.0, seed=3):
    rnd = random.Random(seed)
    for k in range(n):
        gx, gy = x + rnd.uniform(-150, 150) * s, y + rnd.uniform(-50, 50) * s
        if rnd.random() < 0.5:
            cv.circle(gx, gy, 26 * s, fill=GOLD, w=4)
        else:
            cv.poly([(gx - 28 * s, gy), (gx, gy - 30 * s), (gx + 28 * s, gy), (gx, gy + 30 * s)], fill=(170, 230, 255), w=4)


def s01():  # أمام المبنى ليلًا
    cv = Canvas()
    night_sky(cv, ground=FLOOR, moon=(880, 240), seed=1)
    cv.rect(120, 420, 960, FLOOR, fill=(120, 100, 90), w=6)
    cv.rect(200, 470, 880, 600, fill=(30, 40, 60), w=5)
    text(cv, 540, 538, "HATTON GARDEN", 64, color=GOLD)
    for k in range(3):
        cv.rect(220 + k * 230, 680, 400 + k * 230, 860, fill=(255, 230, 140) if k == 1 else (50, 56, 70), w=4)
    character(cv, 540, 1820, h=860, face=0, arms=((-150, -170), (80, 85)), mouth="smile", brows="raised", **BRIAN)
    character(cv, 200, 1820, h=800, face=1, mouth="o", brows="raised", **TERRY)
    character(cv, 880, 1820, h=820, face=-1, mouth="flat", **DANNY)
    cv.save("scene_01.png", vig=0.55)


def s02():  # بئر المصعد والحبل
    cv = Canvas()
    dark_bg(cv, (50, 50, 56), (20, 20, 24))
    cv.rect(260, 0, 820, H, fill=(70, 70, 76), w=8)
    for y in range(120, H, 240):
        cv.line([(260, y), (820, y)], w=4, c=(50, 50, 56))
    cv.line([(560, 900), (560, 1260)], w=8, c=(200, 170, 110))
    character(cv, 560, 1820, h=700, face=0, arms=((-100, -110), (-80, -70)), legs=((70, 100), (110, 80)), mouth="wavy", brows="worried", sweat=True, **DANNY)
    cv.rect(0, 900, 600, 950, fill=(90, 90, 96), w=5)
    character(cv, 200, 900, h=480, face=1, arms=((60, 40), (100, 85)), mouth="o", **TERRY)
    cv.save("scene_02.png", vig=0.6)


def s03():  # الحفر في الجدار
    cv = Canvas()
    vault_room(cv, 3)
    cv.rect(560, 500, 1080, FLOOR, fill=(150, 146, 136), w=6)
    for x, y in ((700, 900), (820, 830), (900, 960)):
        cv.circle(x, y, 50, fill=(30, 30, 34), w=5)
    character(cv, 240, 1800, h=840, face=1, arms=((-150, -170), (100, 85)), mouth="flat", **BRIAN)
    character(cv, 470, 1800, h=800, face=1, arms=((10, 0), (20, 10)), mouth="flat", brows="worried", **DANNY)
    drill(cv, 560, 1280, s=0.9)
    cv.save("scene_03.png", vig=0.55)


def s04():  # الخزانة الحديدية خلف الثقب
    cv = Canvas()
    vault_room(cv, 4)
    cv.rect(500, 600, 1040, 1300, fill=(150, 146, 136), w=6)
    cv.circle(770, 950, 220, fill=(30, 30, 34), w=6)
    cv.rect(650, 840, 890, 1080, fill=(100, 110, 120), w=5)
    for y in (890, 960, 1030):
        cv.line([(680, y), (860, y)], w=6, c=(70, 76, 86))
    character(cv, 480, 1800, h=820, face=1, arms=((-10, -20), (0, -10)), mouth="wavy", brows="worried", sweat=True, **TERRY)
    character(cv, 140, 1800, h=800, face=1, arms=((60, 90), (110, 85)), mouth="flat", **BRIAN)
    cv.save("scene_04.png", vig=0.55)


def s05():  # الخزانة سقطت والطريق مفتوح
    cv = Canvas()
    vault_room(cv, 5)
    cv.rect(500, 600, 1040, 1300, fill=(150, 146, 136), w=6)
    cv.circle(770, 950, 220, fill=(255, 230, 150), w=6)
    cv.glow(770, 950, 300, (255, 230, 150), 160)
    cv.rot_rect(800, 1640, 380, 160, -8, (100, 110, 120), OUT, 6)
    character(cv, 300, 1800, h=840, face=1, arms=((-150, -120), (-30, -60)), mouth="grin", brows="raised", **DANNY)
    cv.save("scene_05.png", vig=0.5)


def s06():  # الصناديق والكنز
    cv = Canvas()
    vault_room(cv, 6)
    boxes_wall(cv, 70, 330, 5, 4, seed=4)
    character(cv, 250, 1800, h=800, face=1, arms=((-150, -120), (100, 85)), mouth="grin", brows="raised", **TERRY)
    character(cv, 820, 1800, h=840, face=-1, arms=((170, 180), (80, 85)), mouth="flat", **BRIAN)
    gems(cv, 540, 1600, n=9)
    cv.save("scene_06.png", vig=0.5)


def s07():  # في المقهى: يتفاخرون
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=7, wall0=(120, 80, 60), wall1=(170, 120, 90))
    for k in range(3):
        cv.rect(140 + k * 300, 360, 300 + k * 300, 560, fill=(250, 220, 150), w=5)
    character(cv, 220, 1800, h=800, face=1, arms=((-150, -170), (100, 85)), mouth="grin", brows="raised", **TERRY)
    character(cv, 860, 1800, h=820, face=-1, arms=((150, 140), (80, 85)), mouth="grin", **DANNY)
    table(cv, 380, 700, 1440, 1800)
    for x in (460, 620):
        cv.rect(x - 30, 1360, x + 30, 1430, fill=(250, 250, 250), w=4)
        cv.arc(x + 40, 1395, 20, -90, 90, w=5)
    cv.save("scene_07.png")


def s08():  # المحقق يستمع إلى التسجيل
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=8, wall0=(60, 64, 80), wall1=(100, 104, 120))
    o, head, r = character(cv, 540, 1800, h=900, face=0, arms=((-150, -170), (80, 85)), mouth="smile", brows="raised", **DET)
    hx, hy = head
    cv.arc(hx, hy, r * 1.15, 180, 360, w=14, c=(30, 30, 34))
    for dx in (-1, 1):
        cv.rrect(hx + dx * r * 1.15 - 26, hy - 40, hx + dx * r * 1.15 + 26, hy + 50, 16, fill=(30, 30, 34), w=4)
    for k in range(3):
        cv.arc(hx + r * 1.4, hy, 60 + k * 50, -40, 40, w=6, c=(255, 255, 255, 160))
        cv.arc(hx - r * 1.4, hy, 60 + k * 50, 140, 220, w=6, c=(255, 255, 255, 160))
    cv.save("scene_08.png", vig=0.5)


def s09():  # أين الكنز؟ وتعليقات
    cv = Canvas()
    dark_bg(cv, (40, 40, 60), (14, 14, 24))
    cv.glow(540, 760, 420, (255, 220, 150), 140)
    gems(cv, 540, 780, n=14, s=1.6, seed=9)
    question(cv, 540, 470, 240, c=GOLD)
    for x, y, f in ((230, 1350, (250, 248, 240)), (820, 1480, (220, 240, 255)), (360, 1650, (250, 240, 220))):
        comment_bubble(cv, x, y, w=320, h=120, fill=f)
        for k in range(3):
            cv.circle(x - 60 + k * 60, y, 14, fill=(120, 120, 130), out=None)
    cv.save("scene_09.png", vig=0.5)


def s10():  # تابعونا في الختام
    cv = Canvas()
    follow_end(cv, seed=16)
    cv.save("scene_10.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10]
