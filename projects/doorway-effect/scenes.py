"""مشاهد ريلز «تأثير الباب» (عمودي): الخطّاف s00 والمشاهد ١–١٠."""
from lib import *  # noqa


def door(cv, x0, x1, top, gy, open_=True, inside=(255, 236, 190)):
    cv.rect(x0 - 24, top - 24, x1 + 24, gy, fill=WOOD_D, w=6)
    cv.rect(x0, top, x1, gy, fill=inside, w=5)
    if open_:
        w = (x1 - x0) * 0.35
        cv.poly([(x0, top), (x0 - w, top + 50), (x0 - w, gy + 20), (x0, gy)], fill=WOOD, w=5)
        cv.circle(x0 - w + 26, (top + gy) / 2 + 40, 12, fill=GOLD, w=3)


def key(cv, x, y, s=1.0, c=GOLD):
    cv.circle(x - 70 * s, y, 42 * s, fill=c, w=6 * s)
    cv.circle(x - 70 * s, y, 16 * s, fill=(250, 248, 240), w=4 * s)
    cv.rect(x - 30 * s, y - 12 * s, x + 90 * s, y + 12 * s, fill=c, w=5 * s)
    for dx in (50, 78):
        cv.rect(x + (dx - 10) * s, y + 10 * s, x + (dx + 8) * s, y + 38 * s, fill=c, w=4 * s)


def s00():  # الخطّاف: عند الباب يحكّ رأسه
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=11, wall0=(90, 110, 150), wall1=(150, 170, 200))
    door(cv, 280, 800, 560, FLOOR + 30)
    o, head, r = character(cv, 540, 2500, h=1900, face=0, arms=((-160, -40), (80, 85)), brows="worried", mouth="wavy", look=(0.3, -0.4), **SAMI)
    question(cv, 200, 440, 260)
    question(cv, 880, 380, 200, c=(255, 255, 255))
    cv.save("scene_00.png", vig=0.5)


def s01():  # في الباب وعلامة استفهام
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=1, wall0=(90, 110, 150), wall1=(150, 170, 200))
    door(cv, 300, 780, 640, FLOOR + 20)
    character(cv, 540, 1720, h=920, face=0, arms=((100, 95), (80, 85)), brows="worried", mouth="o", **SAMI)
    question(cv, 540, 480, 220)
    cv.save("scene_01.png")


def s02():  # الدماغ يقسّم اليوم إلى مشاهد
    cv = Canvas()
    dark_bg(cv, (30, 34, 60), (60, 50, 80))
    brain(cv, 540, 560, s=0.9)
    cols = [(250, 200, 120), (140, 200, 250), (160, 230, 160), (240, 150, 170)]
    cv.rect(0, 1000, W, 1440, fill=(25, 25, 30), out=None)
    for k in range(4):
        x0 = 40 + k * 260
        cv.rrect(x0, 1060, x0 + 230, 1380, 16, fill=cols[k], w=5)
        mini_person(cv, x0 + 115, 1340, s=0.8)
        text(cv, x0 + 115, 1110, "٠١٢٣"[k] if False else ["١", "٢", "٣", "٤"][k], 50)
    for x in range(20, W, 70):
        cv.rect(x, 1015, x + 36, 1045, fill=(240, 240, 240), out=None)
        cv.rect(x, 1395, x + 36, 1425, fill=(240, 240, 240), out=None)
    for k in range(4):
        cv.arrow(540, 800, 155 + k * 260, 1000, c=(255, 255, 255, 150), w=6, head=20)
    cv.save("scene_02.png", vig=0.55)


def s03():  # الباب حد فاصل: رمادي وملوّن
    cv = Canvas()
    cv.rect(0, 0, 540, H, fill=(150, 150, 156), out=None)
    cv.rect(540, 0, W, H, fill=(250, 210, 140), out=None)
    cv.rect(0, FLOOR, W, H, fill=(110, 90, 76), out=None)
    cv.glow(800, 800, 400, (255, 240, 180), 160)
    door(cv, 400, 680, 640, FLOOR + 20, open_=False, inside=(255, 250, 220))
    cv.arrow(160, 1100, 920, 1100, c=RED, w=16, head=46)
    brain(cv, 540, 420, s=0.6)
    cv.save("scene_03.png")


def s04():  # الفكرة بقيت خلف الباب
    cv = Canvas()
    cv.rect(0, 0, 500, H, fill=(120, 140, 180), out=None)
    cv.rect(500, 0, W, H, fill=(230, 200, 160), out=None)
    cv.rect(0, FLOOR, W, H, fill=(110, 90, 76), out=None)
    cv.rect(470, 0, 530, H, fill=WOOD_D, w=5)
    cv.rect(380, 600, 560, FLOOR, fill=(255, 240, 200), w=5)
    thought_bubble(cv, 230, 820, 190, 150, (300, 1150))
    key(cv, 240, 820, s=1.0)
    character(cv, 800, 1780, h=920, face=0, arms=((-160, -40), (80, 85)), brows="worried", mouth="wavy", look=(-0.6, 0), **SAMI)
    question(cv, 800, 540, 200)
    cv.save("scene_04.png")


def s05():  # تجربة نوتردام
    cv = Canvas()
    dark_bg(cv, (24, 50, 60), (20, 30, 40))
    text(cv, 540, 360, "Notre Dame", 70, color=(255, 255, 255))
    cv.line([(540, 480), (540, 1700)], w=6, c=(255, 255, 255, 80))
    door(cv, 90, 330, 840, 1400, open_=False, inside=(255, 240, 200))
    mini_person(cv, 420, 1400, s=3.6, color=(90, 140, 220))
    question(cv, 420, 820, 180)
    cv.line([(600, 1400), (1040, 1400)], w=6, c=(255, 255, 255))
    cv.line([(60, 1400), (480, 1400)], w=6, c=(255, 255, 255))
    mini_person(cv, 800, 1400, s=3.6, color=(90, 200, 140))
    cv.check(800, 820, 90)
    cv.save("scene_05.png", vig=0.5)


def s06():  # قلها بصوتك
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=6, wall0=(90, 120, 110), wall1=(160, 190, 170))
    tip_badge(cv, 540, 470, "١")
    character(cv, 380, 1780, h=960, face=0, arms=((100, 95), (-40, -70)), mouth="grin", brows="raised", **SAMI)
    cv.rrect(560, 700, 1020, 960, 60, fill=(250, 248, 240), w=6)
    cv.poly([(600, 950), (560, 1060), (680, 955)], fill=(250, 248, 240), w=6)
    cv.rect(603, 949, 677, 960, fill=(250, 248, 240), out=None)
    key(cv, 800, 830, s=1.1)
    cv.save("scene_06.png")


def s07():  # تخيّل الصورة
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=7, wall0=(70, 80, 120), wall1=(130, 140, 180))
    tip_badge(cv, 900, 300, "٢")
    o, head, r = character(cv, 460, 1780, h=900, face=1, arms=((30, 10), (-20, 0)), legs=((60, 100), (100, 80)), mouth="smile", **SAMI)
    cv.glow(560, 600, 300, (255, 220, 120), 170)
    thought_bubble(cv, 560, 600, 260, 200, (480, 920))
    key(cv, 570, 600, s=1.4)
    motion_lines(cv, 180, 1300, n=3, dx=-40)
    cv.save("scene_07.png")


def s08():  # عد إلى المكان
    cv = Canvas()
    cv.rect(0, 0, 500, H, fill=(230, 200, 160), out=None)
    cv.rect(500, 0, W, H, fill=(120, 140, 180), out=None)
    cv.rect(0, FLOOR, W, H, fill=(110, 90, 76), out=None)
    cv.rect(470, 0, 530, H, fill=WOOD_D, w=5)
    cv.rect(400, 640, 600, FLOOR, fill=(255, 240, 200), w=5)
    tip_badge(cv, 800, 470, "٣")
    o, head, r = character(cv, 270, 1780, h=900, face=0, arms=((-150, -100), (80, 85)), mouth="grin", brows="raised", **SAMI)
    cv.glow(270, 520, 260, (255, 220, 120), 170)
    thought_bubble(cv, 270, 500, 190, 140, (250, 760))
    key(cv, 280, 500, s=0.9)
    cv.arrow(880, 1250, 560, 1250, c=GOLD, w=16, head=44)
    cv.save("scene_08.png")


def s09():  # اكتبها
    cv = Canvas()
    room(cv, floor_y=FLOOR, seed=9, wall0=(150, 130, 110), wall1=(210, 190, 170))
    tip_badge(cv, 540, 470, "٤")
    notebook(cv, 540, 1000, w=560, h=640, ang=-4)
    cv.line([(330, 900), (720, 880)], w=8, c=(60, 80, 160))
    key(cv, 800, 1000, s=0.6)
    pencil(cv, 660, 1180, 900, 1000)
    cv.save("scene_09.png")


def s10():  # تابعني
    cv = Canvas()
    follow_end(cv, seed=10)
    cv.save("scene_10.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10]
