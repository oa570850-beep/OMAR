"""مشاهد ريلز «الشاهدة المتأكّدة» (عمودي): الخطّاف s00 والمشاهد ١–١٠."""
from lib import *  # noqa

RONALD = dict(glasses=False, scarf=False, coat=(170, 120, 70))
POOLE = dict(glasses=False, scarf=False, coat=(110, 100, 90), mustache=True)
JEN_C = (200, 90, 120)


def jen(cv, x, gy, h=900, face=0, **kw):
    """جينيفر: شعر طويل ومعطف وردي."""
    kw.setdefault("mouth", "flat")
    o, head, r = character(cv, x, gy, h=h, face=face, glasses=False, scarf=False, hair=False, coat=JEN_C, **kw)
    long_hair(cv, head, r)
    return o, head, r


def lineup(cv, y0=520, gy=1300, pick=2, glass=True):
    cv.rect(60, y0, 1020, gy + 20, fill=(70, 80, 90), w=6)
    for k in range(6):
        y = y0 + 40 + k * (gy - y0 - 40) / 6
        cv.line([(60, y), (1020, y)], w=3, c=(150, 160, 170))
    for k in range(5):
        x = 160 + k * 190
        kw = RONALD if k == pick else dict(glasses=False, scarf=False, coat=[(90, 90, 110), (120, 80, 70), (80, 110, 90), (100, 100, 100), (130, 110, 80)][k])
        character(cv, x, gy, h=640, face=0, arms=((100, 95), (80, 85)), mouth="flat", **kw)
    if glass:
        cv.rect(60, y0, 1020, gy + 20, fill=(200, 230, 255, 40), out=None)
    if pick is not None:
        x = 160 + pick * 190
        cv.rect(x - 90, y0 + 20, x + 90, gy + 10, w=10, out=RED)


def s00():  # الخطّاف
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (30, 30, 50), (10, 10, 20))
    lineup(cv, 300, 1000, pick=2)
    o, head, r = jen(cv, 540, 2600, h=1500, face=0, arms=((100, 95), (-160, -170)), brows="raised", mouth="flat")
    question(cv, 920, 360, 220, c=RED)
    cv.save("scene_00.png", vig=0.55)


def s01():  # بيت ليلًا ونافذة مكسورة
    cv = Canvas()
    night_sky(cv) if False else cv.vgrad((0, 0, W, H), (10, 14, 36), (30, 34, 70))
    cv.circle(860, 260, 70, fill=(240, 236, 210), out=None)
    cv.rect(140, 700, 940, FLOOR, fill=(90, 80, 90), w=6)
    cv.poly([(100, 720), (540, 420), (980, 720)], fill=(70, 50, 50), w=6)
    cv.rect(220, 860, 480, 1140, fill=(250, 220, 140), w=6)
    cv.rect(600, 860, 860, 1140, fill=(20, 20, 30), w=6)
    for a, b in (((650, 900), (730, 1000)), ((730, 1000), (700, 1100)), ((730, 1000), (820, 960))):
        cv.line([a, b], w=4, c=(200, 220, 240))
    cv.ell(700, 1500, 90, 30, fill=(0, 0, 0, 120), out=None)
    cv.rect(0, FLOOR, W, H, fill=(30, 40, 30), out=None)
    mini_person(cv, 380, FLOOR + 160, s=4.5, color=(20, 20, 26), head=(20, 20, 26))
    cv.save("scene_01.png", vig=0.65)


def s02():  # عين تحفظ الوجه
    cv = Canvas()
    dark_bg(cv, (30, 30, 50), (14, 14, 24))
    cv.ell(540, 620, 300, 160, fill=(250, 248, 240), w=8)
    cv.circle(540, 620, 120, fill=(90, 140, 100), w=6)
    cv.circle(540, 620, 55, fill=(20, 20, 24), out=None)
    cv.circle(510, 590, 20, fill=(255, 255, 255), out=None)
    cv.circle(540, 1300, 260, w=6, out=(200, 200, 220))
    for x in (450, 630):
        cv.ell(x, 1250, 40, 22, w=5, out=(200, 200, 220))
    cv.line([(540, 1260), (510, 1360), (560, 1360)], w=5, c=(200, 200, 220))
    cv.arc(540, 1390, 70, 20, 160, w=5, c=(200, 200, 220))
    for k in range(6):
        a = k * 60
        x, y = 540 + 330 * math.cos(math.radians(a)), 1300 + 330 * math.sin(math.radians(a))
        cv.circle(x, y, 10, fill=GOLD, out=None)
    cv.save("scene_02.png", vig=0.55)


def s03():  # صور على الطاولة
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=3, wall0=(80, 90, 100), wall1=(130, 140, 150))
    table(cv, 60, 1020, 1200, 1760)
    for k in range(6):
        x, y = 220 + (k % 3) * 320, 760 + (k // 3) * 300
        cv.rect(x - 110, y - 130, x + 110, y + 130, fill=(240, 236, 226), w=5)
        mini_person(cv, x, y + 120, s=1.8, color=[(90, 90, 110), (120, 80, 70), (170, 120, 70), (80, 110, 90), (100, 100, 100), (130, 110, 80)][k])
    cv.rect(860 - 120, 760 - 140, 860 + 120, 760 + 140, w=10, out=RED)
    big_hand_top(cv, 640, 1300, s=1.0) if False else cv.arrow(700, 1500, 840, 920, c=RED, w=16, head=44)
    cv.save("scene_03.png")


def s04():  # صف الرجال وهي تشير
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (40, 44, 56), (20, 22, 30))
    lineup(cv, 380, 1120, pick=2)
    jen(cv, 540, 1900, h=780, face=0, arms=((100, 95), (-160, -175)), mouth="flat", brows="raised")
    cv.save("scene_04.png", vig=0.5)


def s05():  # خلف القضبان
    cv = Canvas()
    dark_bg(cv, (40, 40, 46), (20, 20, 24))
    character(cv, 540, 1800, h=1100, face=0, arms=((-150, -170), (-30, -10)), mouth="wavy", brows="worried", **RONALD)
    bars(cv, 100, 480, 980, 1840, n=7)
    stamp(cv, 540, 360, 1.0, size=90, color=RED) if False else None
    cv.rot_rect(540, 360, 520, 150, -8, fill=None, out=RED, lw=12)
    text(cv, 540, 360, "مذنب", 100, color=RED)
    cv.save("scene_05.png", vig=0.55)


def s06():  # الحمض النووي ورجلان متشابهان
    cv = Canvas()
    dark_bg(cv, (20, 40, 60), (10, 18, 28))
    for i in range(30):
        t = i / 29
        y = 300 + 500 * t
        dx = 160 * math.sin(t * 4 * math.pi)
        cv.circle(540 + dx, y, 16, fill=(120, 200, 255), out=None)
        cv.circle(540 - dx, y, 16, fill=(255, 160, 200), out=None)
        if i % 2 == 0:
            cv.line([(540 + dx, y), (540 - dx, y)], w=4, c=(200, 220, 240))
    character(cv, 300, 1800, h=820, face=0, arms=((100, 95), (80, 85)), mouth="o", **RONALD)
    character(cv, 780, 1800, h=820, face=0, arms=((100, 95), (80, 85)), mouth="flat", brows="angry", **POOLE)
    cv.check(300, 800, 100)
    big_x(cv, 780, 950, 0) if False else None
    cv.rot_rect(780, 820, 300, 90, -6, fill=(250, 240, 240), out=RED, lw=10)
    text(cv, 780, 820, "المجرم", 60, color=RED)
    cv.save("scene_06.png", vig=0.5)


def s07():  # الذاكرة ليست كاميرا
    cv = Canvas()
    dark_bg(cv, (40, 30, 60), (20, 14, 30))
    cv.rrect(300, 300, 780, 620, 30, fill=(70, 70, 76), w=6)
    cv.circle(540, 460, 110, fill=(30, 30, 36), w=6)
    big_x(cv, 540, 460, 220)
    brain(cv, 540, 1150, s=1.1)
    rnd = random.Random(4)
    for k in range(6):
        x, y = 200 + (k % 3) * 340, 1540 + (k // 3) * 170
        cv.rot_rect(x, y, 140, 120, rnd.randint(-20, 20), fill=[(250, 200, 120), (140, 200, 250), (160, 230, 160)][k % 3], lw=5)
    cv.save("scene_07.png", vig=0.5)


def s08():  # الوجه يتحول
    cv = Canvas()
    dark_bg(cv, (30, 30, 40), (14, 14, 20))
    o, head, r = character(cv, 260, 1400, h=700, face=0, arms=((100, 95), (80, 85)), mouth="flat", **POOLE)
    cv.rect(60, 600, 460, 1420, fill=(30, 30, 40, 150), out=None)
    cv.arrow(470, 1000, 610, 1000, c=GOLD, w=14, head=40)
    character(cv, 820, 1400, h=700, face=0, arms=((100, 95), (80, 85)), mouth="flat", **RONALD)
    o, head, r = jen(cv, 540, 2700, h=1200, face=0, arms=((100, 95), (80, 85)), mouth="flat", brows="worried")
    cv.save("scene_08.png", vig=0.5)


def s09():  # صديقان
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=9, wall0=(200, 170, 130), wall1=(240, 220, 190))
    cv.glow(540, 700, 500, (255, 230, 180), 150)
    jen(cv, 360, 1800, h=960, face=0, arms=((100, 95), (60, 60)), mouth="smile")
    character(cv, 720, 1800, h=1000, face=0, arms=((120, 120), (80, 85)), mouth="grin", **RONALD)
    heart(cv, 540, 560, s=1.2)
    cv.save("scene_09.png")


def s10():  # تابعني
    cv = Canvas()
    follow_end(cv, seed=10)
    cv.save("scene_10.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10]
