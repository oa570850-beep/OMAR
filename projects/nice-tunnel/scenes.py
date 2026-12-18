"""مشاهد ريلز «نفق بنك نيس» (عمودي): الخطّاف s00 والمشاهد ١–١٠."""
from lib import *  # noqa

ALB = dict(glasses=False, scarf=False, mustache=True, coat=(150, 120, 80))
CREW = dict(glasses=False, scarf=False, coat=(70, 80, 60))


def vault_door(cv, x, y, r):
    cv.circle(x, y, r + 30, fill=(90, 94, 104), w=8)
    cv.circle(x, y, r, fill=(170, 176, 186), w=8)
    cv.circle(x, y, r * 0.55, fill=(140, 146, 156), w=6)
    for k in range(6):
        a = math.radians(k * 60)
        cv.line([(x, y), (x + r * 0.5 * math.cos(a), y + r * 0.5 * math.sin(a))], w=14, c=(80, 84, 94))
    cv.circle(x, y, r * 0.14, fill=GOLD, w=5)


def hat(cv, head, r, color=(60, 50, 40)):
    hx, hy = head
    cv.rrect(hx - r * 1.3, hy - r * 0.85, hx + r * 1.3, hy - r * 0.65, 10, fill=color, w=5)
    cv.rrect(hx - r * 0.8, hy - r * 1.5, hx + r * 0.8, hy - r * 0.75, 18, fill=color, w=5)


def helmet(cv, head, r):
    hx, hy = head
    cv.chord((hx - r * 1.05, hy - r * 1.15, hx + r * 1.05, hy + r * 0.9), 180, 360, fill=(240, 200, 40), w=5)
    cv.glow(hx, hy - r * 0.9, r * 0.7, (255, 250, 200), 200)
    cv.circle(hx, hy - r * 0.9, r * 0.18, fill=(255, 250, 210), w=4)


def camera(cv, x, y, s=1.0):
    cv.rrect(x - 60 * s, y - 40 * s, x + 60 * s, y + 40 * s, 10 * s, fill=(40, 40, 46), w=4 * s)
    cv.circle(x, y, 26 * s, fill=(90, 120, 160), w=4 * s)
    cv.rect(x - 50 * s, y - 56 * s, x - 14 * s, y - 40 * s, fill=(40, 40, 46), w=3 * s)


def motorbike(cv, x, gy, s=1.0, color=(200, 50, 50), face=1):
    f = face
    for dx in (-110, 110):
        cv.circle(x + dx * s, gy - 60 * s, 60 * s, fill=(30, 30, 34), w=6 * s)
        cv.circle(x + dx * s, gy - 60 * s, 22 * s, fill=(170, 170, 180), w=4 * s)
    cv.poly([(x - 120 * s * f, gy - 80 * s), (x - 40 * s * f, gy - 150 * s), (x + 70 * s * f, gy - 150 * s),
             (x + 110 * s * f, gy - 70 * s)], fill=color, w=6 * s)
    cv.rrect(x - 90 * s, gy - 180 * s, x + 30 * s, gy - 150 * s, 12, fill=(30, 30, 34), w=4 * s) if f == 1 else \
        cv.rrect(x - 30 * s, gy - 180 * s, x + 90 * s, gy - 150 * s, 12, fill=(30, 30, 34), w=4 * s)
    cv.line([(x + 80 * s * f, gy - 150 * s), (x + 110 * s * f, gy - 230 * s), (x + 150 * s * f, gy - 230 * s)], w=8 * s)


def boxes_wall(cv, x0, y0, cols, rows, sw=190, sh=150, open_every=2, seed=1):
    rnd = random.Random(seed)
    for r_ in range(rows):
        for c_ in range(cols):
            x, y = x0 + c_ * (sw + 20), y0 + r_ * (sh + 20)
            cv.rect(x, y, x + sw, y + sh, fill=(170, 176, 186), w=5)
            if (r_ + c_) % open_every == 0:
                cv.rect(x + 16, y + 16, x + sw - 16, y + sh - 16, fill=(30, 30, 36), w=4)
                if rnd.random() < 0.5:
                    cv.rect(x + 40, y + 50, x + sw - 40, y + sh - 40, fill=(110, 170, 100), w=3)
                else:
                    for k in range(3):
                        cv.circle(x + 50 + k * 45, y + sh / 2 + 10, 16, fill=GOLD, w=3)
            else:
                cv.circle(x + sw - 30, y + sh / 2, 10, fill=GOLD, w=3)


def vault_bg(cv, seed=1):
    room(cv, floor_y=FLOOR, seed=seed, wall0=(70, 74, 86), wall1=(110, 114, 126), floor0=(90, 90, 96), floor1=(50, 50, 56))


def tunnel_cut(cv, y0, y1):
    cv.rect(0, y0, W, y1, fill=(110, 84, 60), out=None)
    rnd = random.Random(5)
    for _ in range(60):
        x, y = rnd.uniform(0, W), rnd.uniform(y0 + 20, y1 - 20)
        cv.circle(x, y, rnd.uniform(4, 12), fill=(90, 66, 48), out=None)


def s00():  # الخطّاف: نفق يصل إلى باب الخزنة
    cv = Canvas()
    tunnel_cut(cv, 0, H)
    cv.rrect(-40, 1040, 640, 1300, 120, fill=(40, 34, 30), w=8)
    for x in (120, 300, 480):
        cv.glow(x, 1120, 90, (255, 230, 150), 160)
        cv.circle(x, 1100, 16, fill=(255, 236, 170), w=3)
    cv.rect(620, 700, 1080, 1600, fill=(70, 74, 86), w=8)
    vault_door(cv, 850, 1160, 190)
    cv.arrow(120, 1240, 560, 1240, c=GOLD, w=14, head=40)
    cv.save("scene_00.png", vig=0.6)


def s01():  # ألبير المصوّر في نيس
    cv = Canvas()
    day_sky(cv, ground=1200, sun=(860, 260))
    cv.rect(0, 1000, W, 1200, fill=(60, 140, 200), out=None)
    for k in range(4):
        x = 80 + k * 300
        cv.rect(x - 10, 760, x + 10, 1200, fill=(110, 80, 50), out=None)
        for a in (-150, -110, -70, -30):
            cv.arc(x + 60 * math.cos(math.radians(a)), 760, 70, 200, 340, w=10, c=(50, 130, 70))
    o, head, r = character(cv, 540, 1800, h=920, face=0, arms=((100, 95), (80, 85)), mouth="grin", brows="raised", **ALB)
    hat(cv, head, r)
    hx, hy = head
    camera(cv, hx, hy + r * 3.0, s=1.0)
    cv.save("scene_01.png")


def s02():  # مقطع عرضي: بنك ومجرى قرب الخزنة
    cv = Canvas()
    day_sky(cv, ground=760, sun=(880, 200))
    bank(cv, 400, 1020, 260, 760, label="BANK")
    tunnel_cut(cv, 760, H)
    cv.rect(560, 1000, 980, 1400, fill=(70, 74, 86), w=6)
    vault_door(cv, 770, 1200, 130)
    cv.rrect(-40, 1520, 1120, 1700, 90, fill=(50, 70, 80), w=8)
    for k in range(6):
        cv.arc(120 + k * 180, 1640, 40, 200, 340, w=5, c=(120, 170, 190))
    cv.arrow(300, 1500, 600, 1420, c=GOLD, w=12, head=34)
    cv.save("scene_02.png")


def s03():  # يحفرون النفق
    cv = Canvas()
    tunnel_cut(cv, 0, H)
    cv.rrect(-40, 900, 1120, 1840, 200, fill=(46, 38, 32), w=8)
    for k, x in enumerate((300, 720)):
        o, head, r = character(cv, x, 1800, h=760, face=1, arms=((-30, -50), (20, 10)), mouth="flat", brows="worried", **CREW)
        helmet(cv, head, r)
    cv.rot_rect(1000, 1400, 30, 260, 30, (150, 110, 70), OUT, 5)
    for x, y in ((980, 1700), (1040, 1740), (900, 1760)):
        cv.circle(x, y, 26, fill=(110, 84, 60), w=4)
    cv.save("scene_03.png", vig=0.6)


def s04():  # جدار الصناديق المفتوحة
    cv = Canvas()
    vault_bg(cv, 4)
    boxes_wall(cv, 70, 330, 5, 6, sw=170, sh=140)
    cv.rrect(240, 1460, 840, 1720, 40, fill=(40, 40, 46), w=6)
    for k in range(5):
        cv.circle(320 + k * 110, 1460, 40, fill=GOLD, w=5)
    text(cv, 540, 1600, "$", 140, color=GOLD, stroke=5)
    cv.save("scene_04.png", vig=0.5)


def s05():  # عشاء داخل الخزنة
    cv = Canvas()
    vault_bg(cv, 5)
    boxes_wall(cv, 70, 330, 5, 4, sw=170, sh=140, seed=3)
    character(cv, 200, 1800, h=780, face=1, arms=((40, 60), (100, 85)), mouth="grin", **CREW)
    character(cv, 880, 1800, h=780, face=-1, arms=((140, 120), (80, 85)), mouth="smile", **CREW)
    table(cv, 320, 760, 1420, 1800)
    for x in (400, 680):
        cv.ell(x, 1400, 70, 20, fill=(250, 250, 250), w=4)
        cv.circle(x, 1392, 22, fill=(200, 120, 70), w=3)
    cv.rect(520, 1300, 560, 1400, fill=(120, 40, 60), w=4)
    cv.circle(470, 1370, 16, fill=(230, 200, 120), w=3)
    cv.save("scene_05.png")


def s06():  # الرسالة على الجدار
    cv = Canvas()
    vault_bg(cv, 6)
    cv.rect(80, 420, 1000, 1180, fill=(200, 196, 186), w=6)
    for k, line in enumerate(("بلا سلاح", "ولا عنف", "ولا كراهية")):
        text(cv, 540, 560 + k * 220, line, 120, color=(170, 30, 40))
    cv.rect(140, 1230, 200, 1500, fill=(170, 30, 40), w=4)
    cv.rot_rect(170, 1210, 40, 40, 45, (170, 30, 40), OUT, 4)
    cv.save("scene_06.png", vig=0.45)


def s07():  # القفزة من النافذة إلى الدراجة
    cv = Canvas()
    day_sky(cv, ground=1700, sun=None)
    cv.rect(0, 200, 520, 1700, fill=(210, 190, 160), w=6)
    for row in range(3):
        cv.rect(120, 300 + row * 380, 400, 560 + row * 380, fill=(120, 160, 200), w=6)
    cv.rect(110, 1050, 410, 1080, fill=(240, 240, 240), w=4)
    o, head, r = character(cv, 640, 1100, h=520, face=1, arms=((-140, -110), (-40, -70)), legs=((50, 110), (120, 70)), mouth="o", brows="raised", **ALB)
    motion_lines(cv, 470, 760, n=3, dx=60)
    motorbike(cv, 780, 1780, s=1.3, face=1)
    cv.arrow(700, 1180, 760, 1480, c=GOLD, w=12, head=34)
    cv.save("scene_07.png")


def s08():  # الدراجة تبتعد والشرطيان حائران
    cv = Canvas()
    cv.vgrad((0, 0, W, 1200), (250, 160, 110), (250, 210, 150))
    cv.glow(540, 1150, 300, (255, 220, 140), 200)
    cv.circle(540, 1150, 110, fill=(255, 210, 120), out=None)
    cv.vgrad((0, 1200, W, H), (120, 100, 80), (70, 60, 50))
    cv.poly([(440, 1200), (640, 1200), (1000, H), (80, H)], fill=(80, 80, 86), out=None)
    motorbike(cv, 540, 1290, s=0.35, face=1)
    police(cv, 170, 1840, h=700, face=1)
    police(cv, 910, 1840, h=700, face=-1)
    question(cv, 170, 1000, 150, c=GOLD)
    question(cv, 910, 1000, 150, c=GOLD)
    cv.save("scene_08.png", vig=0.4)


def s09():  # بطل أم لص؟ وتعليقات
    cv = Canvas()
    dark_bg(cv, (40, 34, 54), (16, 14, 24))
    spotlight(cv, 540, 1300, top=0, w=420)
    o, head, r = character(cv, 540, 1300, h=760, face=0, arms=((100, 95), (80, 85)), mouth="smile", **ALB)
    hat(cv, head, r)
    cv.poly([(110, 560), (150, 460), (200, 530), (250, 440), (300, 530), (350, 460), (390, 560)], fill=GOLD, w=6)
    for dx in (-75, 75):
        cv.circle(930 + dx, 540, 52, w=16, out=(170, 176, 186))
        cv.rect(930 + dx - 22, 470, 930 + dx + 22, 500, fill=(150, 156, 166), w=4)
    for k in range(3):
        cv.circle(905 + k * 25, 540, 12, w=6, out=(150, 156, 166))
    question(cv, 540, 260, 180, c=GOLD)
    for x, y, f in ((230, 1450, (250, 248, 240)), (820, 1560, (220, 240, 255)), (380, 1720, (250, 240, 220))):
        comment_bubble(cv, x, y, w=320, h=120, fill=f)
        for k in range(3):
            cv.circle(x - 60 + k * 60, y, 14, fill=(120, 120, 130), out=None)
    cv.save("scene_09.png", vig=0.5)


def s10():  # تابعونا في الختام
    cv = Canvas()
    follow_end(cv, seed=12)
    cv.save("scene_10.png", vig=0.45)


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10]
