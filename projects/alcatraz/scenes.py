"""مشاهد ريلز «الهروب من ألكاتراز» (عمودي): الخطّاف s00 والمشاهد ١–١٠."""
from lib import *  # noqa

PRISON = (90, 110, 150)
CON = dict(glasses=False, scarf=False, coat=PRISON)
GUARD = dict(glasses=False, scarf=False, coat=(60, 70, 60), mustache=True)


def sea(cv, top, c0=(20, 40, 70), c1=(8, 16, 30), seed=1):
    cv.vgrad((0, top, W, H), c0, c1)
    rnd = random.Random(seed)
    for _ in range(26):
        x, y = rnd.uniform(0, W), rnd.uniform(top + 30, H - 20)
        cv.arc(x, y, rnd.uniform(30, 60), 200, 340, w=4, c=(120, 160, 200, 120))


def island(cv, cx, top, w=760, lit=True):
    cv.poly([(cx - w / 2, top + 260), (cx - w / 2 + 80, top + 120), (cx - 120, top + 80),
             (cx + 200, top + 60), (cx + w / 2 - 60, top + 140), (cx + w / 2, top + 260)], fill=(80, 74, 68), w=6)
    cv.rect(cx - 260, top - 120, cx + 200, top + 90, fill=(200, 196, 184), w=6)
    cv.rect(cx - 220, top - 200, cx + 120, top - 120, fill=(180, 176, 166), w=6)
    for k in range(7):
        x = cx - 230 + k * 62
        cv.rect(x, top - 80, x + 30, top - 30, fill=(255, 230, 140) if lit and k % 2 else (40, 44, 54), w=3)
    cv.rect(cx + 240, top - 260, cx + 290, top + 70, fill=(230, 226, 214), w=5)
    cv.rect(cx + 228, top - 300, cx + 302, top - 250, fill=(255, 230, 140), w=5)
    if lit:
        cv.poly([(cx + 265, top - 275), (cx + 700, top - 420), (cx + 700, top - 130)], fill=(255, 240, 170, 60), out=None)


def cell_bg(cv, seed=1):
    room(cv, floor_y=FLOOR, seed=seed, wall0=(110, 114, 120), wall1=(150, 154, 160), floor0=(100, 100, 104), floor1=(60, 60, 66))


def cot(cv, x0, x1, top):
    cv.rect(x0, top, x1, top + 70, fill=(120, 130, 120), w=6)
    cv.rect(x0, top + 70, x0 + 20, top + 220, fill=(70, 74, 84), out=None)
    cv.rect(x1 - 20, top + 70, x1, top + 220, fill=(70, 74, 84), out=None)


def dummy_head(cv, x, y, r=90, hair=(150, 90, 50)):
    cv.rrect(x - r - 40, y + 20, x + r + 40, y + r + 40, 30, fill=(240, 240, 236), w=5)
    cv.circle(x, y, r, fill=(236, 200, 170), w=6)
    cv.chord((x - r, y - r, x + r, y + r), 180, 360, fill=hair, w=6)
    cv.line([(x - 40, y + 10), (x - 14, y + 10)], w=5)
    cv.line([(x + 14, y + 10), (x + 40, y + 10)], w=5)


def spoon(cv, x, y, s=1.0, ang=-40):
    cv.rot_rect(x, y, 22 * s, 200 * s, ang, (200, 204, 212), OUT, 4)
    a = math.radians(ang - 90)
    cv.circle(x + 110 * s * math.cos(a), y + 110 * s * math.sin(a), 30 * s, fill=(210, 214, 222), w=4)


def raft(cv, cx, y, w=520, people=3, s=0.55):
    cv.rrect(cx - w / 2, y - 60, cx + w / 2, y + 40, 50, fill=(240, 200, 60), w=7)
    cv.rrect(cx - w / 2 + 30, y - 40, cx + w / 2 - 30, y + 10, 30, fill=(200, 160, 40), w=4)
    for k in range(people):
        x = cx - w / 2 + 110 + k * (w - 220) / max(1, people - 1)
        mini_person(cv, x, y - 30, s=s, color=PRISON)


def s00():  # الخطّاف: رأس مزيّف على السرير تحت الكشّاف
    cv = Canvas()
    dark_bg(cv, (24, 28, 44), (8, 10, 18))
    spotlight(cv, 540, 1500, top=0, w=560)
    cot(cv, 140, 940, 1180)
    dummy_head(cv, 380, 1120, r=110)
    cv.rrect(500, 1110, 920, 1250, 40, fill=(120, 130, 150), w=6)
    bars(cv, 60, 200, 1020, 1840, n=6)
    question(cv, 780, 700, 260, c=GOLD)
    cv.save("scene_00.png", vig=0.6)


def s01():  # الجزيرة في البحر
    cv = Canvas()
    night_sky(cv, ground=1000, moon=(860, 260), seed=4)
    sea(cv, 1000)
    island(cv, 460, 960)
    cv.save("scene_01.png", vig=0.5)


def s02():  # ثلاثة سجناء يتهامسون
    cv = Canvas()
    cell_bg(cv, 2)
    character(cv, 540, 1800, h=880, face=0, arms=((100, 95), (80, 85)), mouth="smile", brows="raised", **CON)
    character(cv, 200, 1800, h=800, face=1, arms=((60, 90), (110, 85)), mouth="flat", **CON)
    character(cv, 880, 1800, h=800, face=-1, arms=((70, 90), (120, 85)), mouth="flat", **CON)
    cv.save("scene_02.png")


def s03():  # الحفر بالملعقة حول فتحة التهوية
    cv = Canvas()
    cell_bg(cv, 3)
    cv.rect(560, 1100, 960, 1420, fill=(60, 60, 66), w=6)
    for k in range(6):
        cv.line([(590, 1140 + k * 45), (930, 1140 + k * 45)], w=6, c=(30, 30, 34))
    cv.rect(520, 1430, 1000, 1500, fill=(230, 230, 236), w=6)
    for x, y in ((540, 1080), (980, 1120), (600, 1450), (960, 1400)):
        cv.circle(x, y, 10, fill=(200, 190, 170), out=None)
    o, head, r = character(cv, 330, 1800, h=880, face=1, arms=((-20, -30), (100, 85)), mouth="flat", brows="worried", **CON)
    spoon(cv, 560, 1150, s=1.0, ang=60)
    cv.save("scene_03.png")


def s04():  # رأس مزيّف والحارس يمرّ
    cv = Canvas()
    dark_bg(cv, (30, 34, 50), (12, 14, 22))
    cot(cv, 100, 760, 1300)
    dummy_head(cv, 280, 1240, r=100)
    cv.rrect(390, 1230, 740, 1370, 40, fill=(120, 130, 150), w=6)
    bars(cv, 40, 400, 780, 1840, n=5)
    character(cv, 900, 1800, h=860, face=-1, arms=((150, 160), (100, 85)), mouth="flat", **GUARD)
    cv.poly([(760, 1120), (300, 1200), (360, 1420)], fill=(255, 240, 170, 80), out=None)
    cv.save("scene_04.png", vig=0.55)


def s05():  # يتسلّقون السطح تحت القمر
    cv = Canvas()
    night_sky(cv, ground=1100, moon=(820, 300), seed=5)
    cv.rect(0, 1100, W, H, fill=(60, 60, 66), out=None)
    cv.poly([(0, 1100), (W, 900), (W, 1100)], fill=(80, 80, 88), w=6)
    cv.rect(820, 600, 860, 1000, fill=(90, 90, 96), w=4)
    for k, (x, gy) in enumerate(((240, 1060), (500, 1010), (760, 960))):
        character(cv, x, gy, h=380, face=1, arms=((-40, -60), (-120, -100)), legs=((60, 100), (100, 80)), mouth="flat", **CON)
    cv.save("scene_05.png", vig=0.65)


def s06():  # قارب المعاطف في البحر
    cv = Canvas()
    night_sky(cv, ground=900, moon=(240, 280), seed=6)
    sea(cv, 900, seed=3)
    island(cv, 900, 870, w=360, lit=True)
    raft(cv, 480, 1400, w=600, s=0.8)
    for k in range(4):
        cv.arc(480, 1460, 340 + k * 40, 20, 160, w=4, c=(160, 190, 220, 120))
    cv.save("scene_06.png", vig=0.55)


def s07():  # الحارس يرفع رأسًا مزيّفًا
    cv = Canvas()
    cell_bg(cv, 7)
    cot(cv, 100, 620, 1460)
    character(cv, 760, 1800, h=920, face=-1, arms=((-150, -110), (100, 85)), mouth="o", brows="raised", **GUARD)
    dummy_head(cv, 470, 900, r=90)
    cv.save("scene_07.png")


def s08():  # شرطي على الشاطئ وعلامات استفهام
    cv = Canvas()
    day_sky(cv, ground=1000, sun=None)
    sea(cv, 1000, c0=(70, 120, 160), c1=(40, 70, 110), seed=8)
    cv.poly([(0, 1500), (W, 1700), (W, H), (0, H)], fill=(200, 180, 140), w=6)
    police(cv, 300, 1820, h=820, face=1)
    for x, y, s in ((620, 820, 160), (800, 700, 200), (960, 860, 140)):
        question(cv, x, y, s, c=GOLD)
    cv.save("scene_08.png")


def s09():  # هل نجوا؟ وتعليقات
    cv = Canvas()
    night_sky(cv, ground=900, moon=(540, 300), seed=9)
    sea(cv, 900, seed=9)
    raft(cv, 540, 980, w=240, people=3, s=0.25)
    question(cv, 540, 640, 260, c=GOLD)
    for x, y, f in ((230, 1350, (250, 248, 240)), (820, 1480, (220, 240, 255)), (360, 1650, (250, 240, 220))):
        comment_bubble(cv, x, y, w=320, h=120, fill=f)
        for k in range(3):
            cv.circle(x - 60 + k * 60, y, 14, fill=(120, 120, 130), out=None)
    cv.save("scene_09.png", vig=0.5)


def s10():  # تابعونا في الختام
    cv = Canvas()
    follow_end(cv, seed=11)
    cv.save("scene_10.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10]
