"""مشاهد ريلز «سرقة الماس في أنتويرب» (عمودي): الخطّاف s00 والمشاهد ١–١٠."""
from lib import *  # noqa

LEO = dict(glasses=False, scarf=False, mustache=True, coat=(50, 54, 70))
THIEF = dict(glasses=False, scarf=False, coat=(24, 24, 30))


def diamond(cv, x, y, s=1.0, c=(170, 230, 255)):
    top = [(x - 60 * s, y - 20 * s), (x - 30 * s, y - 50 * s), (x + 30 * s, y - 50 * s), (x + 60 * s, y - 20 * s)]
    cv.poly(top + [(x, y + 60 * s)], fill=c, w=4 * s)
    cv.line([(x - 60 * s, y - 20 * s), (x + 60 * s, y - 20 * s)], w=3 * s, c=(80, 120, 160))
    cv.line([(x - 20 * s, y - 20 * s), (x, y + 60 * s), (x + 20 * s, y - 20 * s)], w=3 * s, c=(80, 120, 160))
    cv.circle(x - 20 * s, y - 32 * s, 6 * s, fill=(255, 255, 255), out=None)


def vault_door(cv, x, y, r, open_=False):
    cv.circle(x, y, r + 30, fill=(90, 94, 104), w=8)
    cv.circle(x, y, r, fill=(170, 176, 186), w=8)
    cv.circle(x, y, r * 0.55, fill=(140, 146, 156), w=6)
    for k in range(6):
        a = math.radians(k * 60)
        cv.line([(x, y), (x + r * 0.5 * math.cos(a), y + r * 0.5 * math.sin(a))], w=14, c=(80, 84, 94))
    cv.circle(x, y, r * 0.14, fill=GOLD, w=5)


def sandwich(cv, x, y, s=1.0):
    cv.rrect(x - 150 * s, y - 30 * s, x + 150 * s, y + 20 * s, 20 * s, fill=(230, 190, 120), w=5 * s)
    cv.rect(x - 140 * s, y + 10 * s, x + 140 * s, y + 34 * s, fill=(110, 190, 90), w=4 * s)
    cv.rect(x - 140 * s, y + 30 * s, x + 140 * s, y + 52 * s, fill=(200, 80, 80), w=4 * s)
    cv.rrect(x - 150 * s, y + 48 * s, x + 150 * s, y + 90 * s, 20 * s, fill=(230, 190, 120), w=5 * s)


def basement(cv, seed=1):
    room(cv, floor_y=FLOOR, seed=seed, wall0=(50, 54, 64), wall1=(80, 84, 96), floor0=(70, 70, 76), floor1=(36, 36, 40))


def s00():  # الخطّاف: خزنة وماس وساندويتش
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (20, 24, 40), (6, 8, 14))
    spotlight(cv, 540, 1700, top=0, w=520)
    vault_door(cv, 540, 700, 330)
    for k, (x, y) in enumerate(((250, 1150), (420, 1220), (700, 1180), (860, 1260), (560, 1300))):
        diamond(cv, x, y, s=1.1)
    sandwich(cv, 540, 1560, s=1.3)
    cv.save("scene_00.png", vig=0.6)


def s01():  # المبنى وتحته الخزنة
    cv = Canvas()
    day_sky(cv, ground=900, sun=(880, 220))
    bank(cv, 160, 920, 300, 900, label="DIAMOND")
    cv.rect(0, 900, W, H, fill=(90, 74, 60), out=None)
    cv.rect(140, 1180, 940, 1800, fill=(50, 54, 64), w=6)
    vault_door(cv, 540, 1490, 220)
    cv.arrow(540, 940, 540, 1150, c=GOLD, w=12, head=34)
    cv.save("scene_01.png")


def s02():  # طبقات الحماية
    cv = Canvas()
    basement(cv, 2)
    vault_door(cv, 540, 1000, 300)
    cctv(cv, 120, 380, s=1.2, face=1)
    stopwatch(cv, 880, 420, r=80, sweep=0) if False else None
    for k, (x, y) in enumerate(((150, 700), (930, 700), (150, 1350), (930, 1350))):
        cv.circle(x, y, 80, fill=(250, 248, 240), w=5)
    text(cv, 150, 705, "°C", 60, color=RED)
    for rr in (25, 45, 65):
        cv.arc(930, 730, rr, 225, 315, w=5, c=(60, 120, 200))
    cv.circle(150, 1350, 30, fill=RED, w=4)
    cv.rrect(895, 1340, 965, 1400, 10, fill=GOLD, w=4)
    cv.arc(930, 1340, 26, 180, 360, w=8, c=OUT)
    cv.rrect(300, 1500, 780, 1680, 40, fill=GOLD, w=6)
    text(cv, 540, 1590, "١٠ طبقات", 90)
    cv.save("scene_02.png", vig=0.5)


def s03():  # التاجر المزيف
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=3, wall0=(150, 140, 120), wall1=(210, 200, 180))
    character(cv, 380, 1780, h=1000, face=1, arms=((60, 90), (110, 85)), mouth="grin", **LEO)
    o, head, r = character(cv, 860, 1780, h=900, face=-1, arms=((100, 95), (80, 85)), mouth="smile", glasses=False, scarf=False, coat=(60, 60, 70))
    cap(cv, head, r, face=0, color=(40, 40, 50))
    cv.save("scene_03.png")


def s04():  # يدرس المخطط
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=4, wall0=(60, 64, 80), wall1=(100, 104, 120))
    cv.rect(120, 340, 960, 980, fill=(240, 236, 220), w=6)
    cv.rect(200, 420, 600, 760, w=5, out=(60, 90, 160))
    cv.rect(600, 420, 880, 600, w=5, out=(60, 90, 160))
    cv.rect(600, 600, 880, 900, w=5, out=(60, 90, 160))
    cv.circle(740, 760, 70, w=8, out=RED)
    for x, y in ((260, 860), (480, 880), (880, 380)):
        cv.circle(x, y, 14, fill=RED, w=3)
    character(cv, 540, 1800, h=860, face=0, arms=((100, 95), (-150, -170)), mouth="smile", brows="raised", **LEO)
    cv.save("scene_04.png")


def s05():  # ينزلون إلى القبو
    cv = Canvas()
    basement(cv, 5)
    stairs_down(cv, 0, 500, n=8, dx=130, dy=110, c0=(90, 90, 100))
    for k in range(3):
        idx = 2 + k * 2
        x, gy = idx * 130 + 80, 500 + idx * 110
        o, head, r = character(cv, x, gy, h=560, face=1, arms=((-20, -40), (100, 85)), legs=((60, 100), (100, 80)), mouth="flat", **THIEF)
        cv.poly([(x + 70, gy - 360), (x + 340, gy - 440), (x + 340, gy - 260)], fill=(255, 240, 170, 80), out=None)
    cv.save("scene_05.png", vig=0.65)


def s06():  # صناديق مفتوحة وماس
    cv = Canvas()
    basement(cv, 6)
    for k in range(20):
        x, y = 110 + (k % 5) * 215, 380 + (k // 5) * 200
        cv.rect(x - 95, y - 85, x + 95, y + 85, fill=(170, 176, 186), w=5)
        if k % 3 != 1:
            cv.rect(x - 75, y - 65, x + 75, y + 65, fill=(30, 30, 36), w=4)
            diamond(cv, x, y, s=0.5)
    cv.rrect(240, 1300, 840, 1700, 40, fill=(40, 40, 46), w=6)
    for x, y in ((340, 1290), (480, 1270), (640, 1290), (760, 1280), (560, 1240)):
        diamond(cv, x, y, s=1.0)
    text(cv, 540, 1540, "$100M", 120, color=GOLD, stroke=5)
    cv.save("scene_06.png", vig=0.55)


def s07():  # يرمون الكيس في الغابة
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (14, 18, 40), (30, 40, 60))
    cv.circle(860, 260, 60, fill=(240, 236, 210), out=None)
    for k in range(7):
        x = 60 + k * 170
        cv.rect(x - 14, 700, x + 14, 1300, fill=(50, 36, 30), out=None)
        cv.poly([(x - 120, 900), (x, 560 + (k % 2) * 60), (x + 120, 900)], fill=(30, 70, 50), w=4)
    cv.rect(0, 1300, W, H, fill=(40, 36, 34), out=None)
    car(cv, 700, 1600, s=1.6, color=(60, 60, 70), face=-1)
    trash_bag(cv, 300, 1440, s=1.4)
    motion_lines(cv, 460, 1400, n=3, dx=60)
    cv.save("scene_07.png", vig=0.6)


def s08():  # صاحب الأرض يجد الكيس
    cv = Canvas()
    day_sky(cv, ground=FLOOR, sun=(900, 240))
    for k in range(4):
        x = 100 + k * 300
        cv.rect(x - 14, 600, x + 14, FLOOR, fill=(90, 64, 44), out=None)
        cv.poly([(x - 140, 820), (x, 420), (x + 140, 820)], fill=(70, 150, 90), w=4)
    character(cv, 300, 1800, h=900, face=1, arms=((-20, -40), (100, 85)), mouth="o", brows="raised", glasses=True, scarf=False, mustache=True, coat=(110, 130, 80))
    trash_bag(cv, 620, 1600, s=1.4)
    cv.glow(760, 1200, 200, (255, 240, 170), 200)
    sandwich(cv, 760, 1200, s=0.9)
    folder(cv, 620, 1300, 760, 1400, label=None)
    cv.save("scene_08.png")


def s09():  # السجن والماس المفقود
    cv = Canvas()
    dark_bg(cv, (40, 40, 46), (20, 20, 24))
    character(cv, 540, 1800, h=1000, face=0, arms=((-150, -170), (-30, -10)), mouth="wavy", brows="worried", **LEO)
    bars(cv, 100, 760, 980, 1840, n=7)
    diamond(cv, 540, 460, s=2.2)
    question(cv, 760, 360, 200, c=GOLD)
    cv.save("scene_09.png", vig=0.55)


def s10():  # أين الماس؟ وتعليقات
    cv = Canvas()
    dark_bg(cv, (30, 30, 50), (14, 14, 24))
    cv.glow(540, 800, 500, (170, 230, 255), 140)
    diamond(cv, 540, 820, s=3.4)
    question(cv, 860, 520, 280, c=GOLD)
    for x, y, f in ((230, 1350, (250, 248, 240)), (820, 1480, (220, 240, 255)), (360, 1650, (250, 240, 220))):
        comment_bubble(cv, x, y, w=320, h=120, fill=f)
        for k in range(3):
            cv.circle(x - 60 + k * 60, y, 14, fill=(120, 120, 130), out=None)
    cv.save("scene_10.png", vig=0.5)


def s11():  # تابعونا في الختام
    cv = Canvas()
    follow_end(cv, seed=10)
    cv.save("scene_11.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11]
