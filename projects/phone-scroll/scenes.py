"""مشاهد ريلز «فتحتَ هاتفك لدقيقة… فضاعت ساعة؟» (عمودي): الخطّاف s00 والمشاهد ١–١٠."""
from lib import *  # noqa


def magnet(cv, x, y, s=1.0, ang=0):
    cv.arc(x, y, 120 * s, 180, 360, w=70 * s, c=(220, 50, 50))
    for sx in (-1, 1):
        cv.rect(x + sx * 120 * s - 35 * s, y, x + sx * 120 * s + 35 * s, y + 90 * s, fill=(220, 50, 50), w=5)
        cv.rect(x + sx * 120 * s - 35 * s, y + 90 * s, x + sx * 120 * s + 35 * s, y + 150 * s, fill=(220, 220, 226), w=5)


def slot_machine(cv, x, y, s=1.0):
    cv.rrect(x - 300 * s, y - 360 * s, x + 300 * s, y + 380 * s, 50 * s, fill=(200, 50, 60), w=7)
    cv.rrect(x - 240 * s, y - 220 * s, x + 240 * s, y + 60 * s, 20 * s, fill=(30, 30, 40), w=5)
    syms = ["؟", "♥", "؟"]
    for k in range(3):
        cx = x - 160 * s + k * 160 * s
        cv.rrect(cx - 66 * s, y - 190 * s, cx + 66 * s, y + 30 * s, 12 * s, fill=(250, 248, 240), w=4)
        if k == 1:
            heart(cv, cx, y - 80 * s, 0.55 * s)
        else:
            text(cv, cx, y - 80 * s, syms[k], 110 * s, color=RED)
    cv.rrect(x - 220 * s, y - 330 * s, x + 220 * s, y - 250 * s, 20 * s, fill=GOLD, w=5)
    text(cv, x, y - 290 * s, "JACKPOT", 50 * s)
    cv.line([(x + 300 * s, y - 40 * s), (x + 400 * s, y - 40 * s), (x + 400 * s, y - 300 * s)], w=18 * s, c=(160, 160, 170))
    cv.circle(x + 400 * s, y - 320 * s, 40 * s, fill=RED, w=5)


def s00():  # الخطّاف: يحدّق في هاتف مضيء وساعات تدور
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (16, 20, 40), (4, 6, 14))
    cv.glow(540, 1400, 700, (120, 190, 255), 150)
    o, head, r = character(cv, 540, 2500, h=1900, face=0, arms=((100, 95), (80, 85)), brows="worried", mouth="o", **SAMI)
    for k, (x, y) in enumerate(((170, 500), (900, 470), (140, 1100), (940, 1080))):
        clock_face(cv, x, y, 100, hour=(k * 3 + 1) % 12, minute=k * 15)
        motion_lines(cv, x - 130, y, n=3, dx=-30)
    box = phone_v(cv, 540, 1700, w=420, h=760)
    feed(cv, box, seed=3)
    cv.save("scene_00.png", vig=0.6)


def s01():  # هاتف كالمغناطيس
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=1, wall0=(70, 80, 110), wall1=(120, 130, 160))
    box = phone_v(cv, 780, 1000, w=260, h=470)
    feed(cv, box, seed=1)
    magnet(cv, 780, 600, s=0.9)
    character(cv, 320, 1780, h=1000, face=1, arms=((-20, -10), (-10, 10)), legs=((60, 100), (100, 80)), brows="raised", mouth="o", look=(1, 0), **SAMI)
    motion_lines(cv, 120, 1100, n=4, dx=-40)
    cv.save("scene_01.png")


def s02():  # إصبع يسحب الشاشة وعلامة استفهام
    cv = Canvas()
    dark_bg(cv, (30, 30, 60), (60, 50, 90))
    box = phone_v(cv, 540, 1080, w=600, h=1100)
    x0, y0, x1, y1 = box
    cv.rrect(x0 + 30, y0 + 40, x1 - 30, y1 - 40, 20, fill=(60, 60, 90), out=None)
    question(cv, 540, 1000, 380)
    cv.rrect(500, 1300, 580, 1700, 38, fill=SKIN, w=6)
    cv.rrect(440, 1600, 700, 1900, 70, fill=SKIN, w=6)
    cv.arrow(760, 1500, 760, 1150, c=(255, 255, 255), w=12, head=36)
    cv.save("scene_02.png")


def s03():  # آلة القمار ودماغ يتوهّج
    cv = Canvas()
    dark_bg(cv, (40, 16, 30), (80, 30, 50))
    rays(cv, 540, 1100, color=(255, 200, 100, 20))
    slot_machine(cv, 500, 1150, s=1.1)
    brain(cv, 540, 560, s=0.6, glow=(255, 200, 120))
    cv.save("scene_03.png")


def s04():  # شاشة لا تنتهي
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (10, 10, 20), (40, 40, 70))
    for k in range(6):
        y0 = 1900 - k * 330
        w = 560 * (1 - k * 0.12)
        cv.rrect(540 - w / 2, y0 - 320, 540 + w / 2, y0, 20, fill=(30, 30, 34), w=4)
        feed(cv, (540 - w / 2 + 14, y0 - 310, 540 + w / 2 - 14, y0 - 10), seed=k)
    cv.rect(0, 0, W, 500, fill=(10, 10, 20, 160), out=None)
    import math
    pts = [(540 + 170 * math.sin(t / 60 * 2 * math.pi), 300 + 90 * math.sin(t / 60 * 4 * math.pi)) for t in range(61)]
    cv.line(pts, w=30, c=(255, 255, 255))
    cv.save("scene_04.png", vig=0.6)


def s05():  # هاتف ملوّن وهاتف رمادي
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=5, wall0=(90, 100, 120), wall1=(150, 160, 180))
    tip_badge(cv, 540, 560, "١")
    b1 = phone_v(cv, 280, 1050, w=330, h=600)
    app_grid(cv, b1, seed=2)
    b2 = phone_v(cv, 800, 1050, w=330, h=600, gray=True)
    app_grid(cv, b2, seed=2, gray=True)
    cv.arrow(470, 1050, 610, 1050, c=GOLD, w=14, head=36)
    cv.save("scene_05.png")


def s06():  # شاشة رئيسية شبه فارغة ومجلد
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=6, wall0=(90, 100, 120), wall1=(150, 160, 180))
    tip_badge(cv, 540, 560, "٢")
    box = phone_v(cv, 540, 1150, w=520, h=940)
    x0, y0, x1, y1 = box
    cv.vgrad((x0, y0, x1, y1), (70, 110, 160), (140, 180, 210))
    app_grid(cv, box, seed=4, empty=True)
    cv.rrect(x0 + 150, y1 - 260, x1 - 150, y1 - 90, 30, fill=(250, 250, 250, 160), w=4)
    for k in range(4):
        cv.rrect(x0 + 175 + (k % 2) * 80, y1 - 245 + (k // 2) * 75, x0 + 235 + (k % 2) * 80, y1 - 185 + (k // 2) * 75, 10,
                 fill=[(240, 80, 90), (80, 170, 240), (250, 200, 60), (200, 110, 230)][k], out=None)
    cv.save("scene_06.png")


def s07():  # مؤقت عند ٢٠ دقيقة
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=7, wall0=(90, 100, 120), wall1=(150, 160, 180))
    tip_badge(cv, 540, 560, "٣")
    stopwatch(cv, 380, 1050, r=240, sweep=120)
    text(cv, 380, 1380, "٢٠ دقيقة", 70)
    box = phone_v(cv, 830, 1100, w=280, h=500)
    feed(cv, box, seed=5)
    cv.save("scene_07.png")


def s08():  # الهاتف خارج الغرفة
    cv = Canvas()
    bedroom(cv, seed=8, night=True)
    tip_badge(cv, 540, 560, "٤")
    # باب مفتوح والهاتف في الخارج
    cv.rect(700, 760, 1060, 1450, fill=(200, 180, 140), w=6)
    cv.rect(760, 1180, 1000, 1210, fill=WOOD, w=4)
    phone(cv, 880, 1120, w=70, h=120, glow=True)
    cv.poly([(700, 760), (620, 800), (620, 1420), (700, 1450)], fill=WOOD, w=5)
    bed(cv, 40, 560, 1420, 1780, blanket=(50, 70, 120))
    cv.rect(560, 1300, 680, 1330, fill=WOOD, w=4)
    alarm(cv, 620, 1240, s=0.7)
    cv.save("scene_08.png", vig=0.6)


def s09():  # يضحك ويغطي فمه
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=9, wall0=(200, 180, 140), wall1=(240, 224, 190))
    o, head, r = character(cv, 540, 1780, h=1050, face=0, arms=((-150, -120), (60, 120)), hands=("fist", "open"), brows="raised", mouth="grin", wink=True, **SAMI)
    phone(cv, o[1][0], o[1][1], w=90, h=160)
    cv.save("scene_09.png")


def s10():
    cv = Canvas()
    follow_end(cv, seed=10)
    cv.save("scene_10.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10]
