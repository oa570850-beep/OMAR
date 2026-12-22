"""مشاهد ريلز «سرقة الراديو» (عمودي، بلا مقدمة): المشاهد ١–١٠.
رقم الشخصية في dialogue.json هو ترتيب رسمها في المشهد (يتحرّك فمها حين تتكلّم)."""
from lib import *  # noqa

BOSS = dict(glasses=False, scarf=False, mustache=True, coat=(70, 80, 60))
LOOK = dict(glasses=False, scarf=False, coat=(110, 80, 60))
ROB = dict(glasses=True, scarf=False, coat=(150, 120, 90))


def helmet(cv, head, r):
    hx, hy = head
    cv.chord((hx - r * 1.05, hy - r * 1.15, hx + r * 1.05, hy + r * 0.9), 180, 360, fill=(240, 200, 40), w=5)
    cv.glow(hx, hy - r * 0.9, r * 0.7, (255, 250, 200), 200)
    cv.circle(hx, hy - r * 0.9, r * 0.18, fill=(255, 250, 210), w=4)


def walkie(cv, head, r, face=1):
    hx, hy = head
    x = hx + face * r * 1.1
    cv.rrect(x - r * 0.22, hy - r * 0.2, x + r * 0.22, hy + r * 0.9, 8, fill=(30, 30, 34), w=4)
    cv.line([(x, hy - r * 0.2), (x, hy - r * 0.8)], w=5)
    cv.circle(x, hy + r * 0.5, r * 0.1, fill=RED, out=None)


def radio_set(cv, x, y, s=1.0):
    cv.rrect(x - 220 * s, y - 120 * s, x + 220 * s, y + 120 * s, 20 * s, fill=(110, 80, 56), w=6 * s)
    cv.rect(x - 190 * s, y - 90 * s, x + 40 * s, y + 90 * s, fill=(60, 50, 40), w=4 * s)
    for k in range(5):
        cv.line([(x - 180 * s, y - 60 * s + k * 30 * s), (x + 30 * s, y - 60 * s + k * 30 * s)], w=3 * s, c=(90, 76, 60))
    for k in range(2):
        cv.circle(x + 120 * s, y - 50 * s + k * 100 * s, 36 * s, fill=(200, 190, 170), w=4 * s)
    cv.line([(x + 150 * s, y - 120 * s), (x + 260 * s, y - 330 * s)], w=6 * s)


def waves(cv, x, y, n=3, c=(255, 255, 255, 170)):
    for k in range(n):
        cv.arc(x, y, 60 + k * 50, -50, 50, w=7, c=c)
        cv.arc(x, y, 60 + k * 50, 130, 230, w=7, c=c)


def recorder(cv, x, y, s=1.0):
    cv.rrect(x - 160 * s, y - 90 * s, x + 160 * s, y + 90 * s, 16 * s, fill=(50, 50, 56), w=5 * s)
    for dx in (-70, 70):
        cv.circle(x + dx * s, y - 10 * s, 45 * s, fill=(200, 200, 206), w=4 * s)
        cv.circle(x + dx * s, y - 10 * s, 12 * s, fill=(50, 50, 56), w=3 * s)
    cv.circle(x + 120 * s, y + 60 * s, 12 * s, fill=RED, out=None)


def split_bg(cv):
    """أعلى: سطح ليلي؛ أسفل: نفق تحت الأرض."""
    night_sky(cv, ground=960, moon=(880, 200), seed=4)
    cv.rect(0, 860, W, 960, fill=(80, 70, 66), w=5)
    cv.rect(0, 960, W, H, fill=(110, 84, 60), out=None)
    rnd = random.Random(5)
    for _ in range(40):
        cv.circle(rnd.uniform(0, W), rnd.uniform(980, H), rnd.uniform(4, 12), fill=(90, 66, 48), out=None)
    cv.rrect(-40, 1200, 1120, 1880, 160, fill=(46, 38, 32), w=8)


def s01():  # الزعيم في النفق، والمراقب على السطح
    cv = Canvas()
    split_bg(cv)
    o, head, r = character(cv, 540, 1840, h=560, face=1, arms=((-30, -50), (20, 10)), mouth="flat", **BOSS)
    helmet(cv, head, r)
    walkie(cv, head, r, face=-1)
    o, head, r = character(cv, 540, 870, h=560, face=0, arms=((100, 95), (-60, -150)), mouth="flat", **LOOK)
    walkie(cv, head, r, face=1)
    cv.save("scene_01.png", vig=0.55)


def s02():  # المراقب متعب، والزعيم غاضب
    cv = Canvas()
    split_bg(cv)
    o, head, r = character(cv, 540, 870, h=560, face=0, arms=((100, 95), (-60, -150)), mouth="wavy", brows="worried", **LOOK)
    walkie(cv, head, r, face=1)
    o, head, r = character(cv, 540, 1840, h=560, face=0, arms=((-60, -150), (80, 85)), mouth="o", brows="angry" if False else "raised", **BOSS)
    helmet(cv, head, r)
    walkie(cv, head, r, face=1)
    cv.save("scene_02.png", vig=0.55)


def s03():  # روبرت يسمع اللصوص في جهازه
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=3, wall0=(70, 70, 100), wall1=(110, 100, 130))
    character(cv, 300, 1800, h=860, face=1, arms=((-150, -170), (100, 85)), mouth="o", brows="raised", **ROB)
    table(cv, 480, 1040, 1400, 1800)
    radio_set(cv, 760, 1250, s=1.0)
    waves(cv, 760, 900)
    cv.save("scene_03.png", vig=0.5)


def s04():  # الشرطي يضحك ولا يصدّق
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=4, wall0=(80, 90, 110), wall1=(130, 140, 160))
    police(cv, 760, 1800, h=860, face=-1, mouth="grin", arms=((-150, -170), (80, 85)))
    character(cv, 300, 1800, h=840, face=1, arms=((-20, -40), (100, 85)), mouth="o", brows="worried", **ROB)
    cv.save("scene_04.png")


def s05():  # روبرت يسجّل
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=5, wall0=(70, 70, 100), wall1=(110, 100, 130))
    character(cv, 280, 1800, h=860, face=1, arms=((20, 10), (100, 85)), mouth="flat", brows="raised", **ROB)
    table(cv, 460, 1040, 1400, 1800)
    radio_set(cv, 820, 1250, s=0.8)
    recorder(cv, 560, 1320, s=0.8)
    waves(cv, 820, 950)
    cv.save("scene_05.png", vig=0.5)


def s06():  # خريطة البنوك
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=6, wall0=(80, 90, 110), wall1=(130, 140, 160))
    cv.rect(100, 300, 980, 1000, fill=(230, 226, 200), w=6)
    rnd = random.Random(6)
    for k in range(9):
        cv.line([(100, 330 + k * 75), (980, 300 + k * 80)], w=4, c=(200, 196, 170))
    for _ in range(40):
        x, y = rnd.uniform(150, 930), rnd.uniform(350, 950)
        cv.rect(x - 14, y - 12, x + 14, y + 12, fill=RED, w=2)
    police(cv, 540, 1800, h=780, face=0, mouth="wavy", brows="worried", arms=((-150, -170), (-30, -10)))
    question(cv, 860, 1150, 160, c=GOLD)
    cv.save("scene_06.png")


def s07():  # الشرطي فوق، واللصوص تحت في الخزنة
    cv = Canvas()
    cv.vgrad((0, 0, W, 960), (150, 140, 120), (200, 190, 170))
    cv.rect(0, 940, W, 980, fill=(80, 70, 60), w=5)
    cv.vgrad((0, 980, W, H), (60, 64, 76), (30, 32, 40))
    cv.circle(820, 600, 180, fill=(170, 176, 186), w=7)
    cv.circle(820, 600, 30, fill=GOLD, w=4)
    police(cv, 360, 940, h=560, face=1, mouth="flat")
    o, head, r = character(cv, 540, 1840, h=560, face=0, arms=((-110, -150), (80, 85)), mouth="flat", brows="worried", sweat=True, **BOSS)
    helmet(cv, head, r)
    cv.save("scene_07.png", vig=0.55)


def s08():  # الخزنة فارغة ونفق في الأرض
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=8, wall0=(80, 84, 94), wall1=(120, 124, 134), floor0=(90, 90, 96), floor1=(50, 50, 56))
    for k in range(12):
        x, y = 140 + (k % 4) * 230, 360 + (k // 4) * 190
        cv.rect(x - 90, y - 75, x + 90, y + 75, fill=(170, 176, 186), w=5)
        cv.rect(x - 70, y - 55, x + 70, y + 55, fill=(30, 30, 36), w=4)
    cv.ell(700, 1650, 220, 70, fill=(20, 16, 14), w=6)
    police(cv, 300, 1800, h=840, face=1, mouth="o", brows="raised", arms=((-150, -110), (-30, -60)))
    cv.save("scene_08.png", vig=0.55)


def s09():  # الراديو وسؤال وتعليقات
    cv = Canvas()
    dark_bg(cv, (40, 40, 60), (14, 14, 24))
    radio_set(cv, 540, 760, s=1.3)
    waves(cv, 540, 440, c=(255, 220, 150, 170))
    question(cv, 880, 400, 200, c=GOLD)
    for x, y, f in ((230, 1350, (250, 248, 240)), (820, 1480, (220, 240, 255)), (360, 1650, (250, 240, 220))):
        comment_bubble(cv, x, y, w=320, h=120, fill=f)
        for k in range(3):
            cv.circle(x - 60 + k * 60, y, 14, fill=(120, 120, 130), out=None)
    cv.save("scene_09.png", vig=0.5)


def s10():  # تابعونا في الختام
    cv = Canvas()
    follow_end(cv, seed=17)
    cv.save("scene_10.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10]
