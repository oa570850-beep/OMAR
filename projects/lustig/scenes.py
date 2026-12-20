"""مشاهد ريلز «لوستيغ باع برج إيفل» (عمودي، بلا مقدمة): المشاهد ١–١٠.
رقم الشخصية في dialogue.json هو ترتيب رسمها في المشهد (يتحرّك فمها حين تتكلّم)."""
from lib import *  # noqa

LUSTIG = dict(glasses=False, scarf=False, mustache=True, tophat=True, coat=(36, 36, 46))
COLLINS = dict(glasses=False, scarf=False, coat=(110, 80, 60))
POISSON = dict(glasses=True, scarf=False, mustache=True, hair=False, coat=(120, 100, 70))
DEALER = dict(glasses=False, scarf=False, mustache=True, coat=(80, 90, 80))
IRON = (120, 96, 80)


def tower(cv, cx, base, top, w):
    """برج حديدي مشبّك (رسم عام)."""
    h = base - top
    lx = lambda y: cx - w / 2 * ((y - top) / h) ** 1.6 - 12
    rx = lambda y: cx + w / 2 * ((y - top) / h) ** 1.6 + 12
    for side in (lx, rx):
        pts = [(side(top + h * k / 20), top + h * k / 20) for k in range(21)]
        cv.line(pts, w=14, c=IRON)
    for k in range(1, 20):
        y0, y1 = top + h * k / 20, top + h * (k + 1) / 20
        cv.line([(lx(y0), y0), (rx(y1), y1)], w=4, c=IRON)
        cv.line([(rx(y0), y0), (lx(y1), y1)], w=4, c=IRON)
    for f in (0.42, 0.72):
        y = top + h * f
        cv.rect(lx(y) - 20, y - 14, rx(y) + 20, y + 10, fill=IRON, w=4)
    yb = base - h * 0.16
    cv.arc(cx, base, (rx(base) - lx(base)) * 0.28, 180, 360, w=12, c=IRON)
    cv.rect(cx - 8, top - 70, cx + 8, top, fill=IRON, out=None)


def newspaper(cv, x, y, s=1.0, ang=-8):
    cv.rot_rect(x, y, 260 * s, 190 * s, ang, (240, 236, 220), OUT, 5)
    for k in range(4):
        cv.line([(x - 100 * s, y - 50 * s + k * 32 * s), (x + 100 * s, y - 62 * s + k * 32 * s)], w=5 * s, c=(110, 110, 110))


def paris_sky(cv, seed=1):
    day_sky(cv, ground=FLOOR, sun=(900, 240))


def hotel(cv, seed=1):
    room(cv, floor_y=FLOOR, seed=seed, wall0=(150, 110, 90), wall1=(200, 160, 130), floor0=(140, 60, 60), floor1=(90, 40, 40))
    cv.rect(380, 340, 700, 760, fill=(250, 230, 160), w=6)
    cv.rect(400, 360, 680, 740, fill=(140, 180, 220), w=4)


def s01():  # في المقهى: الصحيفة والفكرة
    cv = Canvas()
    paris_sky(cv, 1)
    tower(cv, 820, FLOOR, 300, 520)
    character(cv, 300, 1800, h=880, face=1, arms=((20, 10), (100, 85)), mouth="grin", brows="raised", **LUSTIG)
    newspaper(cv, 520, 1330, s=0.8)
    character(cv, 760, 1800, h=820, face=-1, mouth="o", brows="raised", **COLLINS)
    table(cv, 420, 680, 1480, 1800)
    cv.save("scene_01.png")


def s02():  # فندق فخم: اجتماع سرّي
    cv = Canvas()
    hotel(cv, 2)
    character(cv, 540, 1800, h=900, face=0, arms=((-150, -170), (80, 85)), mouth="smile", **LUSTIG)
    character(cv, 180, 1800, h=780, face=1, mouth="o", brows="raised", **POISSON)
    character(cv, 900, 1800, h=760, face=-1, mouth="flat", **DEALER)
    cv.save("scene_02.png")


def s03():  # أمام البرج
    cv = Canvas()
    paris_sky(cv, 3)
    tower(cv, 540, FLOOR, 200, 900)
    character(cv, 300, 1820, h=760, face=1, arms=((-140, -110), (100, 85)), mouth="grin", brows="raised", **POISSON)
    character(cv, 790, 1820, h=820, face=-1, mouth="smile", **LUSTIG)
    cv.save("scene_03.png")


def s04():  # الرشوة الصغيرة
    cv = Canvas()
    hotel(cv, 4)
    character(cv, 280, 1800, h=780, face=1, mouth="flat", brows="worried", **POISSON)
    character(cv, 780, 1800, h=880, face=-1, arms=((150, 140), (80, 85)), mouth="smile", wink=True, **LUSTIG)
    cv.save("scene_04.png")


def s05():  # المال مقابل البرج
    cv = Canvas()
    paris_sky(cv, 5)
    tower(cv, 540, 1500, 250, 600)
    cv.rect(0, 1500, W, H, fill=(170, 150, 120), out=None)
    character(cv, 300, 1820, h=800, face=1, arms=((0, 10), (100, 85)), mouth="grin", **POISSON)
    money_bag(cv, 560, 1300, s=1.0)
    character(cv, 800, 1820, h=860, face=-1, arms=((170, 180), (80, 85)), mouth="grin", **LUSTIG)
    cv.save("scene_05.png")


def s06():  # في القطار إلى فيينا
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=6, wall0=(110, 70, 50), wall1=(150, 100, 70))
    cv.rrect(120, 360, 960, 900, 60, fill=(150, 200, 120), w=8)
    for k in range(5):
        cv.circle(200 + k * 180, 700 + (k % 2) * 40, 70, fill=(80, 150, 80), out=None)
    motion_lines(cv, 600, 520, n=4, dx=80)
    character(cv, 280, 1800, h=820, face=1, arms=((-150, -120), (100, 85)), mouth="grin", brows="raised", **COLLINS)
    character(cv, 780, 1800, h=860, face=-1, mouth="smile", **LUSTIG)
    money_bag(cv, 540, 1600, s=0.9)
    cv.save("scene_06.png")


def s07():  # بواسون يخجل
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=7, wall0=(120, 110, 100), wall1=(170, 160, 150))
    character(cv, 540, 1800, h=880, face=0, arms=((-150, -170), (-30, -10)), mouth="wavy", brows="worried", sweat=True, **POISSON)
    for x, y in ((200, 600), (880, 560), (260, 1000), (840, 980)):
        text(cv, x, y, "ههه", 70, color=(200, 60, 60))
    cv.save("scene_07.png", vig=0.5)


def s08():  # يعود ليبيعه مرّة ثانية
    cv = Canvas()
    paris_sky(cv, 8)
    tower(cv, 540, FLOOR, 260, 700)
    character(cv, 300, 1820, h=880, face=1, arms=((-150, -170), (100, 85)), mouth="grin", brows="raised", **LUSTIG)
    character(cv, 800, 1820, h=800, face=-1, arms=((-150, -120), (-30, -60)), mouth="o", brows="raised", **COLLINS)
    cv.save("scene_08.png")


def s09():  # هل كنت ستصدّقه؟ وتعليقات
    cv = Canvas()
    dark_bg(cv, (40, 40, 60), (14, 14, 24))
    cv.glow(540, 700, 500, (255, 220, 150), 120)
    tower(cv, 540, 1200, 260, 620)
    question(cv, 860, 420, 240, c=GOLD)
    for x, y, f in ((230, 1400, (250, 248, 240)), (820, 1520, (220, 240, 255)), (380, 1700, (250, 240, 220))):
        comment_bubble(cv, x, y, w=320, h=120, fill=f)
        for k in range(3):
            cv.circle(x - 60 + k * 60, y, 14, fill=(120, 120, 130), out=None)
    cv.save("scene_09.png", vig=0.5)


def s10():  # تابعونا في الختام
    cv = Canvas()
    follow_end(cv, seed=15)
    cv.save("scene_10.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10]
