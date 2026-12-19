"""مشاهد ريلز «سرقة متحف غاردنر» (عمودي، بلا مقدمة): المشاهد ١–١٠.
ترتيب رسم الشخصيات مهم: رقم الشخصية في dialogue.json هو ترتيب رسمها في المشهد (يتحرّك فمها حين تتكلّم)."""
from lib import *  # noqa

GUARD = dict(glasses=False, scarf=False, coat=(150, 128, 86))
DET = dict(glasses=False, scarf=False, mustache=True, coat=(80, 84, 94))


def guard(cv, x, gy, h=820, face=0, **kw):
    o, head, r = character(cv, x, gy, h=h, face=face, **dict(GUARD, **kw))
    cap(cv, head, r, face=face, color=(90, 70, 50))
    return o, head, r


def detective(cv, x, gy, h=860, face=0, **kw):
    o, head, r = character(cv, x, gy, h=h, face=face, **dict(DET, **kw))
    hx, hy = head
    cv.rrect(hx - r * 1.3, hy - r * 0.85, hx + r * 1.3, hy - r * 0.65, 10, fill=(70, 56, 44), w=5)
    cv.rrect(hx - r * 0.8, hy - r * 1.5, hx + r * 0.8, hy - r * 0.75, 18, fill=(70, 56, 44), w=5)
    return o, head, r


def museum(cv, seed=1, night=True):
    w0, w1 = ((60, 52, 50), (100, 84, 78)) if night else ((150, 120, 110), (200, 170, 150))
    room(cv, floor_y=FLOOR, seed=seed, wall0=w0, wall1=w1, floor0=(110, 80, 60), floor1=(60, 44, 36))


def seascape(cv, cx, cy, w=420, h=520):
    cv.rect(cx - w / 2 - 34, cy - h / 2 - 34, cx + w / 2 + 34, cy + h / 2 + 34, fill=GOLD, w=6)
    cv.vgrad((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), (90, 100, 90), (20, 40, 40))
    cv.poly([(cx - w / 2, cy + h * 0.1), (cx - w * 0.2, cy - h * 0.05), (cx + w * 0.1, cy + h * 0.15), (cx + w / 2, cy - h * 0.1),
             (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)], fill=(30, 70, 70), out=None)
    cv.poly([(cx - w * 0.3, cy + h * 0.1), (cx + w * 0.25, cy + h * 0.02), (cx + w * 0.15, cy + h * 0.2), (cx - w * 0.2, cy + h * 0.22)], fill=(90, 60, 40), w=4)
    cv.line([(cx - w * 0.02, cy + h * 0.08), (cx + w * 0.05, cy - h * 0.38)], w=6, c=(60, 40, 30))
    cv.poly([(cx + w * 0.05, cy - h * 0.38), (cx + w * 0.32, cy - h * 0.08), (cx, cy - h * 0.02)], fill=(220, 210, 180), w=4)
    cv.rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, w=4)


def empty_frame(cv, cx, cy, w=320, h=400):
    cv.rect(cx - w / 2 - 30, cy - h / 2 - 30, cx + w / 2 + 30, cy + h / 2 + 30, fill=GOLD, w=6)
    cv.rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, fill=(120, 100, 90), w=4)


def glass_door(cv, x0, y0, x1, y1):
    cv.rect(x0, y0, x1, y1, fill=(150, 190, 220, 90), w=10, out=(60, 50, 40))
    cv.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], w=8, c=(60, 50, 40))
    cv.line([(x0 + 40, y0 + 80), (x0 + 120, y0 + 20)], w=6, c=(255, 255, 255, 120))


def desk(cv, x0, x1, top):
    cv.rect(x0, top, x1, FLOOR + 40, fill=(120, 84, 56), w=6)
    cv.rect(x0 - 20, top - 30, x1 + 20, top, fill=(150, 110, 76), w=6)


def s01():  # شرطيان عند الباب الزجاجي، والحارس خلف مكتبه
    cv = Canvas()
    night_sky(cv, ground=FLOOR, moon=(200, 260), seed=2)
    cv.rect(460, 200, W, FLOOR, fill=(90, 74, 66), w=6)
    police(cv, 150, 1790, h=760, face=1, mouth="o", brows="angry" if False else "raised")
    police(cv, 330, 1790, h=720, face=1)
    guard(cv, 820, 1790, h=820, face=-1, mouth="wavy", brows="worried")
    glass_door(cv, 460, 900, 620, FLOOR)
    desk(cv, 680, 1060, 1420)
    cv.save("scene_01.png", vig=0.55)


def s02():  # الشرطي الثاني يشير إلى الحارس
    cv = Canvas()
    museum(cv, 2)
    police(cv, 560, 1800, h=860, face=-1, arms=((180, 170), (100, 85)), mouth="flat")
    police(cv, 860, 1800, h=820, face=-1)
    guard(cv, 230, 1800, h=800, face=1, arms=((-150, -120), (-30, -60)), mouth="o", brows="raised")
    cv.save("scene_02.png")


def s03():  # المتحف الفارغ ليلًا وضوء المصباح
    cv = Canvas()
    museum(cv, 3)
    seascape(cv, 300, 700, w=300, h=380)
    painting(cv, 800, 700, w=260, h=340, lisa=False)
    stairs_down(cv, 600, 1380, n=4, dx=120, dy=100, c0=(80, 70, 66))
    cv.poly([(1080, 1100), (200, 600), (220, 900)], fill=(255, 240, 170, 70), out=None)
    cv.save("scene_03.png", vig=0.65)


def s04():  # أمام لوحة رامبرانت
    cv = Canvas()
    museum(cv, 4)
    seascape(cv, 540, 720, w=520, h=640)
    police(cv, 250, 1800, h=800, face=1, arms=((-40, -70), (100, 85)), mouth="grin")
    police(cv, 850, 1800, h=800, face=-1)
    cv.save("scene_04.png", vig=0.55)


def s05():  # إخراج اللوحة من إطارها
    cv = Canvas()
    museum(cv, 5)
    empty_frame(cv, 540, 640, w=400, h=480)
    police(cv, 300, 1800, h=820, face=1, arms=((-20, -40), (100, 85)), mouth="flat")
    police(cv, 780, 1800, h=820, face=-1, arms=((150, 160), (30, 20)), mouth="smile")
    cv.rot_rect(560, 1560, 360, 60, -10, (210, 200, 170), OUT, 5)
    cv.save("scene_05.png", vig=0.55)


def s06():  # يخرجان باللوحات الملفوفة
    cv = Canvas()
    night_sky(cv, ground=1500, moon=(860, 260), seed=6)
    cv.rect(0, 600, 380, 1500, fill=(90, 74, 66), w=6)
    car(cv, 820, 1720, s=1.5, color=(50, 50, 60), face=1)
    police(cv, 330, 1800, h=760, face=1, arms=((20, 10), (100, 85)), mouth="grin")
    police(cv, 560, 1800, h=740, face=1, arms=((20, 10), (100, 85)))
    for x in (330, 560):
        cv.rot_rect(x + 120, 1380, 40, 300, 70, (220, 210, 180), OUT, 5)
    cv.rrect(640, 380, 980, 560, 40, fill=GOLD, w=6)
    text(cv, 810, 470, "١٣", 110)
    cv.save("scene_06.png", vig=0.55)


def s07():  # المحقق يجد الحارس في القبو صباحًا
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=7, wall0=(90, 90, 96), wall1=(130, 130, 136), floor0=(100, 100, 104), floor1=(60, 60, 66))
    cv.glow(800, 300, 300, (255, 240, 200), 160)
    detective(cv, 760, 1800, h=880, face=-1, arms=((150, 170), (100, 85)), mouth="o", brows="raised")
    guard(cv, 280, 1800, h=780, face=1, arms=((-150, -110), (-30, -60)), mouth="o", brows="worried")
    cv.save("scene_07.png")


def s08():  # الإطارات الفارغة
    cv = Canvas()
    museum(cv, 8, night=False)
    for x, y, w_, h_ in ((230, 560, 240, 300), (560, 520, 260, 340), (880, 580, 220, 280)):
        empty_frame(cv, x, y, w_, h_)
    detective(cv, 700, 1800, h=860, face=-1, arms=((180, 200), (100, 85)), mouth="wavy", brows="worried")
    guard(cv, 280, 1800, h=780, face=1, mouth="flat", brows="worried")
    cv.save("scene_08.png")


def s09():  # أين اللوحات؟ وتعليقات
    cv = Canvas()
    museum(cv, 9)
    empty_frame(cv, 540, 640, w=420, h=520)
    question(cv, 540, 640, 300, c=GOLD)
    for x, y, f in ((230, 1350, (250, 248, 240)), (820, 1480, (220, 240, 255)), (360, 1650, (250, 240, 220))):
        comment_bubble(cv, x, y, w=320, h=120, fill=f)
        for k in range(3):
            cv.circle(x - 60 + k * 60, y, 14, fill=(120, 120, 130), out=None)
    cv.save("scene_09.png", vig=0.5)


def s10():  # تابعونا في الختام
    cv = Canvas()
    follow_end(cv, seed=13)
    cv.save("scene_10.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10]
