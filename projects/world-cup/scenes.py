"""مشاهد ريلز «سرقة كأس العالم ١٩٦٦» (عمودي، بلا مقدمة): المشاهد ١–١٠.
رقم الشخصية في dialogue.json هو ترتيب رسمها في المشهد (يتحرّك فمها حين تتكلّم)."""
from lib import *  # noqa

GUARD = dict(glasses=True, scarf=False, mustache=True, hair=False, coat=(60, 70, 90))
THIEF = dict(glasses=False, scarf=False, mustache=True, coat=(90, 80, 70))
DET = dict(glasses=False, scarf=False, coat=(70, 72, 80))
DAVID = dict(glasses=False, scarf=False, coat=(60, 110, 150))


def hat(cv, head, r, color=(50, 46, 40)):
    hx, hy = head
    cv.rrect(hx - r * 1.3, hy - r * 0.85, hx + r * 1.3, hy - r * 0.65, 10, fill=color, w=5)
    cv.rrect(hx - r * 0.8, hy - r * 1.5, hx + r * 0.8, hy - r * 0.75, 18, fill=color, w=5)


def det(cv, x, gy, h=860, face=0, **kw):
    o, head, r = character(cv, x, gy, h=h, face=face, **dict(DET, **kw))
    hat(cv, head, r)
    return o, head, r


def trophy(cv, x, y, s=1.0):
    """كأس ذهبية مبسّطة."""
    cv.glow(x, y - 80 * s, 200 * s, (255, 220, 120), 120)
    cv.rect(x - 90 * s, y + 60 * s, x + 90 * s, y + 130 * s, fill=(60, 90, 70), w=5 * s)
    cv.poly([(x - 60 * s, y + 60 * s), (x + 60 * s, y + 60 * s), (x + 30 * s, y - 20 * s), (x - 30 * s, y - 20 * s)], fill=GOLD, w=5 * s)
    cv.poly([(x - 30 * s, y - 20 * s), (x + 30 * s, y - 20 * s), (x + 20 * s, y - 120 * s), (x - 20 * s, y - 120 * s)], fill=GOLD, w=5 * s)
    cv.poly([(x - 20 * s, y - 120 * s), (x - 110 * s, y - 210 * s), (x - 40 * s, y - 170 * s)], fill=GOLD, w=4 * s)
    cv.poly([(x + 20 * s, y - 120 * s), (x + 110 * s, y - 210 * s), (x + 40 * s, y - 170 * s)], fill=GOLD, w=4 * s)
    cv.ell(x, y - 190 * s, 70 * s, 26 * s, fill=(255, 220, 110), w=5 * s)


def dog(cv, x, gy, s=1.0, face=1, wag=0):
    f = face
    cv.ell(x, gy - 110 * s, 110 * s, 55 * s, fill=(250, 250, 250), w=5 * s)
    cv.ell(x - 30 * s * f, gy - 125 * s, 60 * s, 40 * s, fill=(30, 30, 34), out=None)
    for dx in (-70, -35, 40, 75):
        cv.rect(x + dx * s - 10 * s, gy - 80 * s, x + dx * s + 10 * s, gy, fill=(250, 250, 250), w=4 * s)
    cv.line([(x - 105 * s * f, gy - 130 * s), (x - 160 * s * f, gy - 190 * s - wag)], w=12 * s, c=(30, 30, 34))
    hx, hy = x + 120 * s * f, gy - 170 * s
    cv.circle(hx, hy, 52 * s, fill=(250, 250, 250), w=5 * s)
    cv.ell(hx + 40 * s * f, hy + 14 * s, 30 * s, 22 * s, fill=(250, 250, 250), w=4 * s)
    cv.circle(hx + 66 * s * f, hy + 8 * s, 9 * s, fill=(30, 30, 34), out=None)
    cv.circle(hx + 10 * s * f, hy - 12 * s, 8 * s, fill=(30, 30, 34), out=None)
    cv.ell(hx - 30 * s * f, hy - 10 * s, 22 * s, 40 * s, fill=(30, 30, 34), out=None)


def phone_booth(cv, x0, top, gy):
    cv.rect(x0, top, x0 + 380, gy, fill=(200, 40, 40), w=7)
    cv.rect(x0 + 40, top + 120, x0 + 340, gy - 120, fill=(200, 230, 240, 120), w=5)
    for k in range(1, 4):
        cv.line([(x0 + 40, top + 120 + k * (gy - top - 240) / 4), (x0 + 340, top + 120 + k * (gy - top - 240) / 4)], w=5, c=(200, 40, 40))
    text(cv, x0 + 190, top + 60, "PHONE", 50, color=(255, 255, 255))


def suitcase(cv, x, y, s=1.0, open_=False):
    if open_:
        cv.rect(x - 220 * s, y - 40 * s, x + 220 * s, y + 140 * s, fill=(110, 70, 40), w=6 * s)
        cv.rect(x - 200 * s, y - 20 * s, x + 200 * s, y + 120 * s, fill=(250, 250, 245), w=4 * s)
        for k in range(3):
            cv.rect(x - 180 * s + k * 130 * s, y - 20 * s, x - 70 * s + k * 130 * s, y + 20 * s, fill=(120, 180, 110), w=3 * s)
        cv.rect(x - 220 * s, y - 220 * s, x + 220 * s, y - 40 * s, fill=(130, 84, 50), w=6 * s)
    else:
        cv.rrect(x - 160 * s, y - 100 * s, x + 160 * s, y + 100 * s, 16 * s, fill=(110, 70, 40), w=6 * s)
        cv.rect(x - 40 * s, y - 130 * s, x + 40 * s, y - 100 * s, fill=(80, 50, 30), w=4 * s)


def hedge(cv, x0, x1, top, gy):
    cv.rrect(x0, top, x1, gy, 80, fill=(60, 130, 70), w=6)
    rnd = random.Random(3)
    for _ in range(30):
        cv.circle(rnd.uniform(x0 + 40, x1 - 40), rnd.uniform(top + 30, gy - 30), rnd.uniform(18, 34), fill=(80, 150, 80), out=None)


def street(cv, seed=1, night=False):
    if night:
        night_sky(cv, ground=FLOOR, moon=(880, 220), seed=seed)
    else:
        day_sky(cv, ground=FLOOR, sun=(880, 240))
    for k in range(3):
        x = 40 + k * 350
        cv.rect(x, 520, x + 320, FLOOR, fill=(170, 110, 90), w=5)
        cv.poly([(x - 20, 520), (x + 160, 380), (x + 340, 520)], fill=(90, 70, 60), w=5)
        cv.rect(x + 110, 640, x + 210, 760, fill=(250, 230, 150) if night else (150, 190, 220), w=4)


def s01():  # الخزانة الزجاجية فارغة
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=1, wall0=(130, 110, 90), wall1=(180, 160, 140))
    for k in range(5):
        cv.rect(80 + k * 190, 380, 220 + k * 190, 560, fill=(240, 236, 220), w=4)
    cv.rect(620, 900, 960, 1500, fill=(200, 230, 240, 70), w=6)
    cv.rect(600, 1500, 980, 1800, fill=(120, 90, 60), w=6)
    cv.rot_rect(780, 1000, 300, 30, 20, (220, 236, 245), OUT, 3)
    character(cv, 300, 1800, h=880, face=1, arms=((-150, -110), (-30, -60)), mouth="o", brows="raised", **GUARD)
    cv.save("scene_01.png")


def s02():  # اتّصال الفدية من كشك الهاتف
    cv = Canvas()
    street(cv, 2, night=True)
    phone_booth(cv, 340, 700, FLOOR + 30)
    o, head, r = character(cv, 530, 1800, h=820, face=1, arms=((-60, -150), (100, 85)), mouth="flat", **THIEF)
    hx, hy = head
    cv.rot_rect(hx + r * 1.05, hy + r * 0.1, r * 0.35, r * 1.3, 0, (30, 30, 34), OUT, 4)
    cv.save("scene_02.png", vig=0.55)


def s03():  # المحقق وحقيبة الطُّعم
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=3, wall0=(80, 90, 110), wall1=(130, 140, 160))
    det(cv, 300, 1800, h=880, face=1, arms=((10, 20), (100, 85)), mouth="smile", wink=True)
    table(cv, 480, 1040, 1420, 1800)
    suitcase(cv, 760, 1330, s=0.9, open_=True)
    cv.save("scene_03.png")


def s04():  # اللقاء في الحديقة
    cv = Canvas()
    day_sky(cv, ground=FLOOR, sun=(880, 240))
    for k in range(3):
        x = 140 + k * 400
        cv.rect(x - 16, 700, x + 16, FLOOR, fill=(100, 70, 50), out=None)
        cv.circle(x, 640, 170, fill=(70, 140, 80), w=5)
    character(cv, 280, 1820, h=820, face=1, mouth="flat", **THIEF)
    det(cv, 780, 1820, h=860, face=-1, arms=((100, 95), (80, 85)))
    suitcase(cv, 900, 1500, s=0.6)
    cv.save("scene_04.png")


def s05():  # القبض على اللص
    cv = Canvas()
    day_sky(cv, ground=FLOOR, sun=None)
    car(cv, 820, 1700, s=1.4, color=(30, 40, 70), face=-1)
    det(cv, 560, 1820, h=860, face=-1, arms=((180, 170), (100, 85)), mouth="o")
    character(cv, 200, 1820, h=800, face=1, arms=((-150, -120), (-30, -60)), mouth="wavy", brows="worried", sweat=True, **THIEF)
    cv.save("scene_05.png")


def s06():  # نزهة مع بيكلز
    cv = Canvas()
    street(cv, 6)
    hedge(cv, 560, 1080, 1400, FLOOR + 40)
    character(cv, 260, 1820, h=860, face=1, arms=((30, 20), (100, 85)), mouth="smile", **DAVID)
    dog(cv, 600, 1820, s=1.6, face=1)
    cv.line([(330, 1280), (700, 1560)], w=4, c=(150, 40, 40))
    cv.save("scene_06.png")


def s07():  # الكأس تحت الشجيرة
    cv = Canvas()
    street(cv, 7)
    hedge(cv, 600, 1080, 1400, FLOOR + 40)
    character(cv, 300, 1820, h=860, face=1, arms=((-150, -170), (-30, -10)), mouth="o", brows="raised", **DAVID)
    trophy(cv, 500, 1600, s=0.75)
    cv.rot_rect(420, 1740, 220, 120, -15, (236, 232, 216), OUT, 4)
    for k in range(3):
        cv.line([(400, 1700 + k * 25), (540, 1665 + k * 25)], w=4, c=(120, 120, 120))
    dog(cv, 900, 1820, s=1.4, face=-1, wag=30)
    cv.save("scene_07.png")


def s08():  # في مركز الشرطة: البطل الحقيقي
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=8, wall0=(80, 90, 110), wall1=(130, 140, 160))
    det(cv, 820, 1820, h=860, face=-1, arms=((150, 160), (80, 85)), mouth="o", brows="raised")
    character(cv, 280, 1820, h=840, face=1, arms=((60, 40), (100, 85)), mouth="grin", **DAVID)
    dog(cv, 540, 1820, s=1.2, face=1, wag=20)
    trophy(cv, 560, 1100, s=0.6)
    cv.save("scene_08.png")


def s09():  # الكأس تلمع، وسؤال وتعليقات
    cv = Canvas()
    dark_bg(cv, (40, 40, 60), (14, 14, 24))
    trophy(cv, 540, 900, s=1.6)
    question(cv, 860, 420, 200, c=GOLD)
    for x, y, f in ((230, 1400, (250, 248, 240)), (820, 1520, (220, 240, 255)), (380, 1700, (250, 240, 220))):
        comment_bubble(cv, x, y, w=320, h=120, fill=f)
        for k in range(3):
            cv.circle(x - 60 + k * 60, y, 14, fill=(120, 120, 130), out=None)
    cv.save("scene_09.png", vig=0.5)


def s10():  # تابعونا في الختام
    cv = Canvas()
    follow_end(cv, seed=19)
    cv.save("scene_10.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10]
