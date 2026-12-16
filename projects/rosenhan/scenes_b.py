"""المشاهد ٢٥–٤٨."""
from lib import *  # noqa
from scenes_a import office, asylum, eight


def glass_station(cv, x0, y0, x1, y1):
    cv.rect(x0, y0, x1, y1, fill=(140, 150, 150), w=6)
    cv.rect(x0 + 20, y0 + 20, x1 - 20, y1 - 200, fill=(200, 236, 246, 255), w=5)


def s25():  # «القفص»: غرفة زجاجية
    cv = Canvas()
    hospital_hall(cv, seed=25, doors=False)
    glass_station(cv, 560, 140, 1360, 800)
    nurse(cv, 760, 760, h=480, face=1, arms=((80, 95), (60, 100)), mouth="smile")
    character(cv, 1140, 760, h=500, face=-1, arms=((80, 95), (100, 85)), mouth="smile", **PSY)
    cv.rect(580, 160, 1340, 600, fill=(220, 245, 255, 90), out=None)
    for k in range(3):
        cv.line([(640 + k * 40, 180), (720 + k * 40, 320)], w=6, c=(255, 255, 255, 150))
    character(cv, 300, 1040, h=560, face=1, arms=((80, 95), (100, 85)), mouth="flat", look=(1, -1), **PSEUDO)
    character(cv, 1640, 1040, h=560, face=-1, arms=((80, 95), (100, 85)), mouth="flat", **PATIENT)
    cv.save("scene_25.png")


def s26():  # ساعة: أقل من ٧ دقائق
    cv = Canvas()
    hospital_hall(cv, seed=26, doors=False)
    cx, cy, r = 960, 470, 330
    cv.circle(cx, cy, r + 30, fill=(90, 70, 50), w=6)
    cv.circle(cx, cy, r, fill=(250, 248, 240), w=6)
    cv.d.pieslice([(cx - r) * E.S, (cy - r) * E.S, (cx + r) * E.S, (cy + r) * E.S], -90, -90 + 360 * 7 / 60,
                  fill=(230, 70, 60), outline=None)
    for k in range(12):
        cv.line([pt(cx, cy, k * 30, r * 0.85), pt(cx, cy, k * 30, r * 0.95)], w=6)
    cv.line([(cx, cy), pt(cx, cy, -90, r * 0.7)], w=10)
    cv.line([(cx, cy), pt(cx, cy, -80, r * 0.85)], w=6)
    cv.circle(cx, cy, 16, fill=OUT, out=None)
    cv.save("scene_26.png")


def s27():  # يرفع يده للطبيب في الممر
    cv = Canvas()
    hospital_hall(cv, seed=27)
    character(cv, 620, 1020, h=680, face=1, arms=((-40, -80), (100, 85)), brows="raised", mouth="o", **PSEUDO)
    character(cv, 1300, 1020, h=720, face=-1, arms=((80, 95), (100, 85)), legs=((70, 100), (110, 80)), mouth="flat", **PSY)
    bubble(cv, 760, 200, 400, 120, "متى سأخرج؟", 48, tail=(-1, 1))
    cv.save("scene_27.png")


def s28():  # الطبيب يمر دون أن ينظر
    cv = Canvas()
    hospital_hall(cv, seed=28)
    character(cv, 560, 1020, h=680, face=1, arms=((-40, -80), (100, 85)), brows="worried", mouth="flat", **PSEUDO)
    character(cv, 1300, 1020, h=720, face=1, arms=((60, 110), (110, 70)), legs=((70, 110), (110, 80)), mouth="flat", look=(1, -1), **PSY)
    motion_lines(cv, 1080, 700, n=4, dx=-60)
    cv.save("scene_28.png")


def s29():  # غير مرئي
    cv = Canvas()
    hospital_hall(cv, seed=29)
    ghost(cv, 960, 1000, s=6.4, alpha=60)
    nurse(cv, 520, 1020, h=640, face=1, arms=((-40, -60), (100, 85)), mouth="o")
    character(cv, 1400, 1020, h=680, face=-1, arms=((80, 95), (100, 85)), mouth="grin", **PSY)
    cv.save("scene_29.png")


def s30():  # دفتر وقلم
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (150, 120, 90), (100, 76, 56))
    notebook(cv, 960, 540, w=640, h=760, ang=-4)
    pencil(cv, 1300, 860, 1500, 420)
    cv.save("scene_30.png")


def s31():  # يكتب علنًا
    cv = Canvas()
    hospital_hall(cv, seed=31)
    table_desk(cv, 700, 1240, 760, 1000)
    stool(cv, 560, 1000 - 0.194 * 640, 1000)
    o, head, r = character(cv, 560, 1000, h=640, face=1, sit=True, arms=((30, 50), (10, 40)), mouth="smile", **PSEUDO)
    notebook(cv, 900, 720, w=200, h=150, ang=-80)
    character(cv, 1520, 1000, h=560, face=-1, arms=((80, 95), (100, 85)), mouth="flat", **PATIENT)
    cv.save("scene_31.png")


def s32():  # ممرّضة تكتب بريبة
    cv = Canvas()
    hospital_hall(cv, seed=32, doors=False)
    o, head, r = nurse(cv, 1240, 1020, h=740, face=-1, arms=((150, 100), (170, 130)), brows="angry", mouth="flat", look=(-1, 0))
    cv.rot_rect(o[0][0] - 20, o[0][1] - 30, 200, 260, 6, fill=(220, 190, 120), lw=5)
    character(cv, 460, 1020, h=600, face=1, arms=((30, 60), (100, 85)), mouth="smile", **PSEUDO)
    cv.save("scene_32.png")


def s33():  # طابور أمام المطعم وطبيب يشرح لطلاب
    cv = Canvas()
    hospital_hall(cv, seed=33, doors=False)
    cv.rect(140, 300, 460, 780, fill=WOOD, w=6)
    cv.rect(160, 220, 440, 290, fill=(250, 240, 210), w=4)
    text(cv, 300, 256, "المطعم", 40)
    for k in range(4):
        character(cv, 560 + k * 150, 1000, h=520, face=-1, arms=((80, 95), (100, 85)), mouth="flat", **(PSEUDO if k == 1 else PATIENT))
    character(cv, 1360, 1020, h=660, face=-1, arms=((-160, -150), (80, 90)), hands=("point", "open"), mouth="o", **PSY)
    for x in (1600, 1760):
        character(cv, x, 1020, h=560, face=-1, arms=((80, 95), (100, 85)), mouth="flat", **dict(DOCW))
    cv.save("scene_33.png")


def s34():  # ساعة ومرضى يتثاءبون
    cv = Canvas()
    hospital_hall(cv, seed=34, doors=False)
    clock_face(cv, 1500, 230, 110, hour=12, minute=0)
    for k, x in enumerate((360, 860, 1360)):
        o, head, r = character(cv, x, 1000, h=560, face=0, arms=((-140, -170), (100, 85)), brows="worried", mouth="o", **(PSEUDO if k == 1 else PATIENT))
    zzz(cv, 1650, 380)
    cv.save("scene_34.png")


def s35():  # يتمشى والممرّضة تسأل
    cv = Canvas()
    hospital_hall(cv, seed=35)
    character(cv, 760, 1020, h=660, face=1, arms=((60, 110), (110, 70)), legs=((70, 110), (110, 80)), mouth="flat", look=(0, 1), **PSEUDO)
    motion_lines(cv, 520, 700, n=4, dx=-60)
    nurse(cv, 1420, 1020, h=640, face=-1, arms=((-160, -150), (80, 90)), hands=("point", "open"), brows="raised", mouth="o")
    cv.save("scene_35.png")


def s36():  # صور عائلية عادية وقلب
    cv = Canvas()
    room(cv, seed=36, wall0=(130, 110, 90), wall1=(180, 160, 130))
    frame_pic(cv, 560, 400, 400, 340, kind=1)
    frame_pic(cv, 1360, 400, 400, 340, kind=0)
    heart(cv, 960, 420, s=0.9)
    cv.save("scene_36.png")


def s37():  # تقرير وختم
    cv = Canvas()
    dark_bg(cv, (50, 44, 40), (90, 80, 70))
    cv.rect(500, 80, 1420, 1040, fill=PAPER, w=6)
    text(cv, 960, 190, "تقرير طبّي", 64)
    for k in range(9):
        cv.line([(580, 300 + k * 60), (1340 - (k % 3) * 120, 300 + k * 60)], w=8, c=(150, 150, 150))
    cv.rect(560, 540, 1360, 640, fill=(255, 230, 120, 140), out=None)
    text(cv, 960, 592, "تناقض عاطفي", 64, color=RED2)
    stamp(cv, 1180, 900, "فصام", size=70)
    cv.save("scene_37.png")


def s38():  # قوة الملصق
    cv = Canvas()
    hospital_hall(cv, seed=38)
    character(cv, 960, 1020, h=740, face=0, arms=((80, 95), (100, 85)), brows="worried", mouth="flat", **PSEUDO)
    tag(cv, 960, 700, "فصام", size=70)
    for x, f in ((340, 1), (1580, -1)):
        o, head, r = character(cv, x, 1020, h=600, face=f, arms=((80, 95), (100, 85)), mouth="flat", **dict(PSY, glasses=False))
        hx, hy = head
        for sx in (-1, 1):
            cv.circle(hx + sx * 0.34 * r + f * 0.1 * r, hy, 0.24 * r, fill=(230, 40, 40, 150), w=5)
        cv.line([(hx - 0.1 * r + f * 0.1 * r, hy), (hx + 0.1 * r + f * 0.1 * r, hy)], w=5)
    cv.save("scene_38.png")


def s39():  # مرضى يتهامسون
    cv = Canvas()
    hospital_hall(cv, seed=39)
    character(cv, 400, 1020, h=600, face=-1, arms=((80, 95), (100, 85)), mouth="flat", **PSEUDO)
    character(cv, 1200, 1020, h=600, face=-1, arms=((-150, -100), (100, 85)), mouth="o", look=(-1, 0), **PATIENT)
    character(cv, 1480, 1020, h=600, face=-1, arms=((80, 95), (100, 85)), mouth="smile", look=(-1, 0), **dict(PATIENT, mustache=True))
    bubble(cv, 1340, 300, 280, 110, "...", 60, tail=(-1, 1))
    cv.save("scene_39.png")


def s40():  # ٣٥ من ١١٨
    cv = Canvas()
    dark_bg(cv, (30, 36, 44), (56, 64, 76))
    rnd = random.Random(40)
    lit = set(rnd.sample(range(118), 35))
    for k in range(118):
        x, y = 200 + (k % 17) * 90, 250 + (k // 17) * 100
        if k in lit:
            cv.glow(x, y, 50, (255, 220, 120), 120)
        mini_person(cv, x, y + 40, s=0.75, color=(250, 210, 100) if k in lit else (120, 126, 140))
    cv.save("scene_40.png")


def s41():  # «أنت لستَ مجنونًا»
    cv = Canvas()
    hospital_hall(cv, seed=41)
    character(cv, 620, 1020, h=660, face=1, arms=((80, 95), (100, 85)), brows="raised", mouth="o", **PSEUDO)
    o, head, r = character(cv, 1300, 1020, h=640, face=-1, arms=((-170, -180), (80, 90)), hands=("point", "open"), mouth="grin", wink=True, **dict(PATIENT, mustache=True))
    cv.save("scene_41.png")


def s42():  # تقويم ٧–٥٢ يومًا
    cv = Canvas()
    hospital_hall(cv, seed=42, doors=False)
    calendar_x(cv, 560, 200, 7, 8, 100, 52)
    cv.save("scene_42.png")


def s43():  # خطوط عدّ على الجدار
    cv = Canvas()
    room(cv, seed=43, wall0=(140, 150, 140), wall1=(180, 186, 176))
    tally(cv, 380, 300, 19, h=150)
    character(cv, 1600, 1040, h=600, face=-1, arms=((-150, -120), (100, 85)), mouth="flat", **PSEUDO)
    cv.save("scene_43.png")


def s44():  # الطبيب يقرأ الملف بلا اهتمام
    cv = Canvas()
    office(cv, seed=44)
    o, head, r = character(cv, 960, 1020, h=760, face=0, arms=((150, 100), (30, 80)), mouth="flat", brows="neutral", look=(0, 1), **PSY)
    cv.rot_rect(o[0][0] + 40, o[0][1] - 30, 220, 280, -5, fill=(220, 190, 120), lw=5)
    zzz(cv, 1220, 250)
    cv.save("scene_44.png")


def s45():  # يخرج وعلى ظهره ملصق
    cv = Canvas()
    day_sky(cv, ground=800)
    asylum(cv, 80, 900, 800, 300)
    for k in range(8):
        x = 980 + k * 48
        cv.line([(x, 560), (x, 1000)], w=10, c=(40, 40, 46))
    character(cv, 1400, 1040, h=600, face=1, arms=((95, 90), (85, 90)), legs=((70, 110), (110, 80)), mouth="smile", **dict(PSEUDO, coat=(110, 110, 140)))
    tag(cv, 1360, 760, "فصام هادئ", size=40, ang=6)
    cv.save("scene_45.png")


def s46():  # يوقّع ورقة ويتنهد
    cv = Canvas()
    office(cv, seed=46)
    table_desk(cv, 700, 1400, 700, 1000)
    cv.rect(900, 650, 1140, 700, fill=PAPER, w=4)
    character(cv, 560, 1020, h=680, face=1, arms=((20, 40), (80, 90)), brows="worried", mouth="wavy", **PSEUDO)
    pencil(cv, 980, 690, 1060, 610)
    character(cv, 1560, 1020, h=700, face=-1, arms=((80, 95), (100, 85)), mouth="flat", **PSY)
    cv.save("scene_46.png")


def s47():  # مجلة ساينس
    cv = Canvas()
    dark_bg(cv, (40, 40, 50), (80, 80, 96))
    journal(cv, 620, 80, 1300, 1020)
    iron_door(cv, 760, 300, 1160, 800)
    text(cv, 960, 920, "1973", 64)
    cv.save("scene_47.png")


def s48():  # أطباء غاضبون يلوّحون بالمجلة
    cv = Canvas()
    office(cv, seed=48)
    for k, x in enumerate((460, 960, 1460)):
        o, head, r = character(cv, x, 1020, h=640, face=0, arms=((80, 95), (-20, -50)), brows="angry", mouth="o",
                               **dict(PSY, mustache=k != 1))
        hx, hy = o[1]
        cv.rot_rect(hx + 40, hy - 40, 110, 150, 15, fill=(240, 236, 226), lw=4)
        cv.rot_rect(hx + 50, hy - 100, 110, 30, 15, fill=(180, 40, 40), lw=3)
    cv.save("scene_48.png")


ALL = [s25, s26, s27, s28, s29, s30, s31, s32, s33, s34, s35, s36, s37, s38, s39, s40, s41, s42, s43, s44,
       s45, s46, s47, s48]
