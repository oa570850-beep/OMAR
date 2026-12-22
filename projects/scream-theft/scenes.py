"""مشاهد ريلز «سرقة لوحة الصرخة» (عمودي، بلا مقدمة): المشاهد ١–١٠.
رقم الشخصية في dialogue.json هو ترتيب رسمها في المشهد (يتحرّك فمها حين تتكلّم)."""
from lib import *  # noqa

T1 = dict(glasses=False, scarf=False, mustache=True, coat=(40, 40, 46))
T2 = dict(glasses=False, scarf=False, coat=(70, 60, 80))
GUARD = dict(glasses=True, scarf=False, mustache=True, hair=False, coat=(60, 80, 70))
CHARLEY = dict(glasses=False, scarf=False, coat=(150, 140, 120))


def scream(cv, cx, cy, w=300, h=380):
    """لوحة الصرخة مبسّطة (لوحة إدفارد مونك، ملك عام)."""
    cv.rect(cx - w / 2 - 26, cy - h / 2 - 26, cx + w / 2 + 26, cy + h / 2 + 26, fill=(120, 90, 50), w=6)
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    cv.rect(x0, y0, x1, y1, fill=(230, 120, 50), w=4)
    for k, c in enumerate(((240, 160, 60), (220, 80, 40), (240, 190, 90), (200, 70, 50))):
        y = y0 + 20 + k * h * 0.09
        cv.line([(x0 + 4, y), (cx - w * 0.1, y + 18), (x1 - 4, y - 10)], w=h * 0.05, c=c)
    cv.poly([(x0, cy - h * 0.05), (cx + w * 0.1, cy + h * 0.02), (x1, cy - h * 0.08), (x1, y1), (x0, y1)], fill=(60, 80, 140), out=None)
    cv.poly([(x0, y1 - h * 0.05), (x1, cy - h * 0.02), (x1, cy + h * 0.06), (x0, y1)], fill=(170, 110, 60), out=None)
    cv.line([(x0, y1 - h * 0.12), (x1, cy - h * 0.06)], w=5, c=(90, 60, 40))
    fx, fy = cx - w * 0.05, cy + h * 0.28
    cv.ell(fx, fy + h * 0.12, w * 0.12, h * 0.12, fill=(40, 40, 50), out=None)
    cv.ell(fx, fy - h * 0.05, w * 0.1, h * 0.09, fill=(220, 210, 170), w=3)
    cv.circle(fx - w * 0.035, fy - h * 0.07, w * 0.016, fill=(40, 40, 40), out=None)
    cv.circle(fx + w * 0.035, fy - h * 0.07, w * 0.016, fill=(40, 40, 40), out=None)
    cv.ell(fx, fy - h * 0.01, w * 0.02, h * 0.025, fill=(40, 40, 40), out=None)
    for d in (-1, 1):
        cv.line([(fx + d * w * 0.1, fy - h * 0.05), (fx + d * w * 0.13, fy + h * 0.06)], w=6, c=(220, 210, 170))


def museum_out(cv, seed=1):
    night_sky(cv, ground=FLOOR, moon=(880, 220), seed=seed)
    cv.rect(0, 420, W, FLOOR, fill=(170, 150, 120), w=6)
    for k in range(4):
        cv.rect(80 + k * 260, 560, 240 + k * 260, 820, fill=(40, 46, 60), w=5)


def ladder(cv, x0, y0, x1, y1):
    for dx in (-60, 60):
        cv.line([(x0 + dx, y0), (x1 + dx, y1)], w=10, c=(150, 120, 80))
    for k in range(1, 12):
        f = k / 12
        xa, ya = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
        cv.line([(xa - 60, ya), (xa + 60, ya)], w=8, c=(150, 120, 80))


def tv(cv, x, y, s=1.0):
    cv.rrect(x - 200 * s, y - 130 * s, x + 200 * s, y + 130 * s, 20 * s, fill=(40, 40, 46), w=6 * s)
    cv.rect(x - 170 * s, y - 100 * s, x + 170 * s, y + 100 * s, fill=(20, 30, 70), w=4 * s)
    for px, py, c in ((-80, -20, GOLD), (40, -50, (255, 120, 120)), (100, 20, (140, 220, 255))):
        for a in range(0, 360, 45):
            cv.line([(x + px * s, y + py * s), (x + (px + 36 * math.cos(math.radians(a))) * s, y + (py + 36 * math.sin(math.radians(a))) * s)], w=4 * s, c=c)


def note(cv, x, y, s=1.0):
    cv.rot_rect(x, y, 300 * s, 190 * s, -6, (250, 246, 230), OUT, 5)
    text(cv, x, y - 10 * s, "شكرًا", 70 * s, color=(170, 40, 40))


def s01():  # أمام المتحف ليلة الأولمبياد
    cv = Canvas()
    museum_out(cv, 1)
    for px, py, c in ((200, 230, GOLD), (520, 150, (255, 120, 120)), (700, 300, (140, 220, 255))):
        cv.glow(px, py, 120, c, 120)
        for a in range(0, 360, 30):
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            cv.line([(px + 20 * ca, py + 20 * sa), (px + 90 * ca, py + 90 * sa)], w=6, c=c)
    character(cv, 260, 1800, h=820, face=1, arms=((-20, -40), (100, 85)), mouth="grin", brows="raised", **T1)
    character(cv, 820, 1800, h=800, face=-1, mouth="flat", **T2)
    cv.save("scene_01.png", vig=0.55)


def s02():  # السلّم على جدار المتحف
    cv = Canvas()
    museum_out(cv, 2)
    ladder(cv, 520, 1760, 640, 760)
    character(cv, 610, 1220, h=560, face=0, arms=((-110, -130), (-70, -50)), legs=((70, 100), (110, 80)), mouth="wavy", brows="worried", sweat=True, **T2)
    character(cv, 240, 1800, h=800, face=1, arms=((-140, -110), (100, 85)), mouth="flat", **T1)
    cv.save("scene_02.png", vig=0.55)


def s03():  # الهروب باللوحة
    cv = Canvas()
    museum_out(cv, 3)
    for k in range(7):
        a = math.radians(k * 51)
        cv.line([(720, 690), (720 + 120 * math.cos(a), 690 + 120 * math.sin(a))], w=4, c=(220, 230, 240))
    o, head, r = character(cv, 380, 1800, h=840, face=1, arms=((20, 10), (40, 30)), legs=((60, 100), (120, 80)), mouth="grin", **T1)
    scream(cv, 600, 1350, w=240, h=300)
    motion_lines(cv, 150, 1300, n=3, dx=60)
    cv.save("scene_03.png", vig=0.55)


def s04():  # رسالة الشكر
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=4, wall0=(110, 100, 90), wall1=(160, 150, 140))
    empty_wall(cv, 540, 640, w=360, h=440)
    note(cv, 540, 1050, s=1.0)
    character(cv, 250, 1800, h=820, face=1, arms=((-20, -50), (100, 85)), mouth="grin", wink=True, **T2)
    cv.save("scene_04.png")


def s05():  # الحارس يتجاهل الإنذار
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=5, wall0=(60, 64, 80), wall1=(100, 104, 120))
    for k in range(4):
        x, y = 200 + (k % 2) * 260, 560 + (k // 2) * 220
        cv.rect(x - 110, y - 80, x + 110, y + 80, fill=(30, 40, 50), w=5)
    cv.glow(860, 420, 160, (255, 60, 60), 200)
    cv.circle(860, 420, 50, fill=RED, w=5)
    character(cv, 620, 1800, h=860, face=-1, arms=((150, 160), (80, 85)), mouth="wavy", brows="worried" if False else "raised", **GUARD)
    table(cv, 100, 560, 1440, 1800)
    cv.save("scene_05.png", vig=0.5)


def s06():  # طلب الفدية
    cv = Canvas()
    dark_bg(cv, (40, 36, 50), (14, 12, 20))
    o, head, r = character(cv, 400, 1800, h=880, face=1, arms=((-60, -150), (100, 85)), mouth="flat", **T1)
    hx, hy = head
    cv.rot_rect(hx + r * 1.05, hy + r * 0.1, r * 0.35, r * 1.3, 0, (30, 30, 34), OUT, 4)
    money_bag(cv, 820, 1200, s=1.3)
    text(cv, 820, 900, "$1M", 110, color=GOLD, stroke=5)
    cv.save("scene_06.png", vig=0.55)


def s07():  # خطّة المحقق تشارلي
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=7, wall0=(80, 90, 110), wall1=(130, 140, 160))
    character(cv, 540, 1800, h=900, face=0, arms=((-150, -170), (80, 85)), mouth="smile", wink=True, **CHARLEY)
    cv.rrect(760, 1420, 1000, 1600, 20, fill=(110, 70, 40), w=6)
    cv.rect(840, 1390, 920, 1420, fill=(80, 50, 30), w=4)
    question(cv, 260, 700, 180, c=GOLD)
    cv.save("scene_07.png")


def s08():  # اللقاء في الفندق: أنا من الشرطة
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=8, wall0=(150, 110, 90), wall1=(200, 160, 130))
    character(cv, 260, 1800, h=840, face=1, mouth="o", brows="raised", **T1)
    character(cv, 800, 1800, h=880, face=-1, arms=((-150, -150), (80, 85)), mouth="smile", **CHARLEY)
    cv.circle(650, 1020, 60, fill=GOLD, w=5)
    cv.poly([(650, 980), (662, 1012), (695, 1012), (668, 1032), (678, 1064), (650, 1044), (622, 1064), (632, 1032), (605, 1012), (638, 1012)], fill=(250, 240, 200), w=2)
    scream(cv, 520, 1450, w=200, h=250)
    cv.save("scene_08.png")


def s09():  # اللوحة تعود، وسؤال وتعليقات
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=9, wall0=(110, 100, 90), wall1=(160, 150, 140))
    cv.glow(540, 640, 420, (255, 230, 170), 140)
    scream(cv, 540, 640, w=360, h=460)
    question(cv, 880, 360, 200, c=GOLD)
    for x, y, f in ((230, 1350, (250, 248, 240)), (820, 1480, (220, 240, 255)), (360, 1650, (250, 240, 220))):
        comment_bubble(cv, x, y, w=320, h=120, fill=f)
        for k in range(3):
            cv.circle(x - 60 + k * 60, y, 14, fill=(120, 120, 130), out=None)
    cv.save("scene_09.png", vig=0.5)


def s10():  # تابعونا في الختام
    cv = Canvas()
    follow_end(cv, seed=18)
    cv.save("scene_10.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10]
