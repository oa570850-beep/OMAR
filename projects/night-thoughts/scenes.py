"""مشاهد ريلز «عقلك لا يتوقّف قبل النوم» (عمودي): الخطّاف s00 والمشاهد ١–١٠."""
from lib import *  # noqa


def thought_icons(cv, pts, seed=1, s=1.0):
    """رموز أفكار متطايرة: هاتف، ورقة، علامة استفهام، قلب، ساعة."""
    for k, (x, y) in enumerate(pts):
        kind = (k + seed) % 5
        cv.circle(x, y, 90 * s, fill=(250, 248, 240, 230), w=5)
        if kind == 0:
            phone(cv, x, y, w=50 * s, h=90 * s, glow=False)
        elif kind == 1:
            cv.rect(x - 34 * s, y - 44 * s, x + 34 * s, y + 44 * s, fill=PAPER, w=4)
            for j in range(3):
                cv.line([(x - 20 * s, y - 20 * s + j * 20 * s), (x + 20 * s, y - 20 * s + j * 20 * s)], w=4, c=(140, 140, 140))
        elif kind == 2:
            text(cv, x, y, "؟", 110 * s, color=RED)
        elif kind == 3:
            heart(cv, x, y + 10 * s, s=0.4 * s)
        else:
            clock_face(cv, x, y, 50 * s, hour=2, minute=0)


def s00():  # الخطّاف: عينان مفتوحتان ودوامة أفكار
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (20, 22, 50), (6, 8, 20))
    rays(cv, 540, 1250, color=(150, 160, 255, 18), n=22)
    cv.rrect(-60, 1180, 1140, 1700, 120, fill=(245, 242, 235), w=6)
    o, head, r = character(cv, 540, 2700, h=1900, face=0, arms=((100, 95), (80, 85)), brows="worried", mouth="wavy", **SAMI)
    cv.poly([(-40, 1700), (1120, 1660), (1120, H), (-40, H)], fill=(50, 70, 120), w=6)
    thought_icons(cv, [(180, 520), (540, 380), (900, 520), (150, 860), (930, 860)], seed=0)
    cv.save("scene_00.png", vig=0.6)


def s01():  # نهار مزدحم
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=1, wall0=(200, 180, 140), wall1=(240, 224, 190))
    o, head, r = character(cv, 540, 1780, h=1000, face=0, arms=((-140, -100), (-40, -80)), brows="worried", mouth="o", sweat=True, **SAMI)
    phone(cv, 200, 700, w=120, h=210)
    cv.rrect(760, 620, 1020, 800, 14, fill=(60, 64, 74), w=5)
    cv.rect(780, 640, 1000, 780, fill=(140, 200, 240), out=None)
    bubble(cv, 260, 1050, 280, 110, "...", 60, tail=(1, 1))
    bubble(cv, 840, 1060, 260, 110, "...", 60, tail=(-1, 1))
    cv.save("scene_01.png")


def s02():  # الظلام وأفكار تخرج كفقاعات
    cv = Canvas()
    bedroom(cv, seed=2, night=True)
    window(cv, 640, 480, 980, 860, night=True, open_=False)
    head, r = in_bed(cv, eyes="open", mouth="flat", color=(50, 70, 120))
    hx, hy = head
    for k, (x, y, rr) in enumerate(((hx + 60, hy - 180, 24), (hx + 110, hy - 300, 36))):
        cv.circle(x, y, rr, fill=(250, 248, 240), w=4)
    thought_icons(cv, [(380, 620), (300, 880), (560, 760)], seed=1, s=0.9)
    cv.save("scene_02.png", vig=0.6)


def s03():  # دماغ وقائمة مهام
    cv = Canvas()
    dark_bg(cv, (30, 30, 60), (60, 50, 90))
    brain(cv, 540, 640, s=0.9)
    cv.rect(260, 1000, 820, 1600, fill=PAPER, w=6)
    for k in range(5):
        y = 1080 + k * 105
        cv.rect(310, y - 30, 370, y + 30, fill=(255, 255, 255), w=4)
        cv.line([(400, y), (760 - (k % 2) * 100, y)], w=10, c=(150, 150, 150))
    alarm(cv, 860, 940, s=0.9, ring=True)
    cv.save("scene_03.png")


def s04():  # الساعة الثانية وعينان مفتوحتان
    cv = Canvas()
    bedroom(cv, seed=4, night=True)
    clock_face(cv, 540, 700, 220, hour=2, minute=0)
    head, r = in_bed(cv, eyes="open", mouth="wavy", color=(50, 70, 120), sweat=True)
    cv.save("scene_04.png", vig=0.65)


def s05():  # يكتب مهام الغد
    cv = Canvas()
    bedroom(cv, seed=5, night=True)
    tip_badge(cv, 540, 560, "١")
    cv.glow(760, 1100, 400, (255, 220, 150), 150)
    desk_lamp(cv, 900, 1260)
    cv.rect(560, 1260, 1060, 1300, fill=WOOD, w=5)
    stool(cv, 380, 1720 - 0.194 * 900, 1720)
    o, head, r = character(cv, 380, 1720, h=900, face=1, sit=True, arms=((30, 50), (10, 40)), mouth="smile", **SAMI)
    notebook(cv, 720, 1220, w=220, h=110, ang=-6)
    pencil(cv, 690, 1230, 760, 1160)
    cv.save("scene_05.png", vig=0.55)


def s06():  # أسرع بتسع دقائق
    cv = Canvas()
    dark_bg(cv, (20, 40, 50), (40, 80, 90))
    stopwatch(cv, 540, 900, r=280, sweep=54)
    cv.arrow(900, 700, 900, 1150, c=(90, 220, 120), w=22, head=60)
    text(cv, 540, 1380, "Baylor University", 46, color=(220, 230, 240))
    cv.save("scene_06.png")


def s07():  # دماغ نائم بجانب الدفتر
    cv = Canvas()
    bedroom(cv, seed=7, night=True)
    cv.glow(540, 800, 500, (200, 200, 255), 110)
    brain(cv, 540, 760, s=0.85)
    for sx in (-1, 1):
        cv.arc(540 + sx * 100, 760, 46, 20, 160, w=7)
    cv.arc(540, 820, 60, 30, 150, w=7)
    zzz(cv, 860, 520, s=1.5)
    notebook(cv, 540, 1300, w=360, h=260, ang=-4)
    cv.check(470, 1260, 50)
    cv.save("scene_07.png", vig=0.55)


def s08():  # يقرأ بضوء خافت
    cv = Canvas()
    bedroom(cv, seed=8, night=True)
    tip_badge(cv, 540, 560, "٢")
    clock_face(cv, 880, 560, 90, hour=12, minute=20)
    cv.glow(600, 1100, 450, (255, 200, 120), 140)
    armchair(cv, 200, 880, 1450, 1720)
    character(cv, 540, 1720, h=900, face=0, sit=True, arms=((60, 0), (120, 180)), mouth="smile", look=(0, 1), **SAMI)
    cv.rect(440, 1300, 640, 1430, fill=(170, 60, 60), w=5)
    cv.line([(540, 1300), (540, 1430)], w=4)
    cv.save("scene_08.png", vig=0.6)


def s09():  # السرير للنوم والهاتف بعيد
    cv = Canvas()
    bedroom(cv, seed=9, night=True)
    window(cv, 340, 440, 740, 860, night=True, open_=True)
    tip_badge(cv, 900, 620, "٣")
    head, r = in_bed(cv, eyes="closed", mouth="smile", color=(50, 70, 120))
    zzz(cv, 420, 1000, s=1.2)
    cv.save("scene_09.png", vig=0.55)


def s10():
    cv = Canvas()
    follow_end(cv, seed=10)
    cv.save("scene_10.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10]
