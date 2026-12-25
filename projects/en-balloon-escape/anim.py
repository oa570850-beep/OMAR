"""Scenes of the balloon escape reel. python3 anim.py N DUR OUT | still N T OUT"""
import math
import os
import random
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
sys.path.insert(0, os.path.join(DIR, "..", "en-common"))
import lib as L  # noqa: E402
import en  # noqa: E402
import reel as R  # noqa: E402
import make_script as M  # noqa: E402

en.use(L)
Dg = R.Dg
W, H, F = L.W, L.H, L.FLOOR

PEOPLE = {
    "PETER": dict(glasses=False, scarf=False, coat=(60, 100, 150)),
    "DORIS": dict(glasses=False, scarf=False, coat=(170, 80, 110), long_coat=True),
    "GUNTER": dict(glasses=False, scarf=False, mustache=True, coat=(80, 120, 80)),
    "PETRA": dict(glasses=False, scarf=False, coat=(210, 140, 50), long_coat=True),
    "BOY": dict(glasses=False, scarf=False, coat=(200, 60, 50)),
    "OFFICER": dict(glasses=False, scarf=False, hair=False, coat=(96, 100, 80)),
    "WEST COP": dict(glasses=False, scarf=False, hair=False, coat=(50, 120, 90)),
}
CLOTH = [(214, 70, 60), (240, 190, 60), (60, 120, 180), (90, 160, 100), (150, 90, 160)]


def who(cv, name, x, gy, h, face, t, **kw):
    o, head, r = R.person(L, cv, name, x, gy, h, face, t, look_=PEOPLE[name], **kw)
    hx, hy = head
    if name in ("DORIS", "PETRA"):
        L.long_hair(cv, head, r, color=(130, 80, 40) if name == "DORIS" else (60, 40, 30))
    elif name in ("OFFICER", "WEST COP"):
        c = (70, 76, 58) if name == "OFFICER" else (40, 90, 70)
        cv.rect(hx - 0.85 * r, hy - 1.3 * r, hx + 0.85 * r, hy - 0.72 * r, fill=c, w=4)
        cv.ell(hx, hy - 0.72 * r, 1.15 * r, 0.17 * r, fill=(30, 40, 30), w=4)
        cv.circle(hx, hy - 1.02 * r, 0.14 * r, fill=(230, 60, 50) if name == "OFFICER" else (240, 200, 90), w=3)
    return o, head, r


def balloon(cv, x, y, s=1.0, fire=True, t=0.0, riders=True):
    """(x, y) = centre of the envelope. Patchwork of coloured stripes, ropes, platform and flame."""
    rx, ry = 240 * s, 280 * s
    for k, c in enumerate((0, 1, 2, 3, 4)):
        f = 1 - k * 0.2
        cv.ell(x, y, rx * f, ry, fill=CLOTH[c], out=(30, 24, 22), w=4 * s)
    cv.poly([(x - 0.5 * rx, y + 0.86 * ry), (x + 0.5 * rx, y + 0.86 * ry), (x + 0.2 * rx, y + 1.22 * ry), (x - 0.2 * rx, y + 1.22 * ry)],
            fill=CLOTH[1], w=4)
    py = y + 1.85 * ry
    for dx in (-1, -0.4, 0.4, 1):
        cv.line([(x + dx * 0.22 * rx, y + 1.2 * ry), (x + dx * 0.5 * rx, py)], w=4, c=(60, 46, 36))
    if fire:
        fh = (90 + 24 * math.sin(t * 23) + 12 * math.sin(t * 41)) * s
        cv.glow(x, y + 1.3 * ry, 200 * s, (255, 160, 60), 150)
        cv.poly([(x - 36 * s, y + 1.5 * ry), (x, y + 1.5 * ry - fh), (x + 36 * s, y + 1.5 * ry)], fill=(250, 150, 40), w=3)
        cv.poly([(x - 18 * s, y + 1.5 * ry), (x, y + 1.5 * ry - fh * 0.6), (x + 18 * s, y + 1.5 * ry)], fill=(255, 230, 120), out=None)
        cv.rect(x - 22 * s, y + 1.5 * ry, x + 22 * s, py - 6, fill=(120, 124, 136), w=4)
    if riders:
        for k, dx in enumerate((-0.38, -0.13, 0.13, 0.38)):
            L.mini_person(cv, x + dx * rx, py, s=0.8 * s, color=CLOTH[(k + 2) % 5])
    cv.rect(x - 0.6 * rx, py, x + 0.6 * rx, py + 34 * s, fill=(140, 100, 66), w=5)


def forest(cv, y, seed=3, color=(24, 44, 34)):
    rnd = random.Random(seed)
    for x in range(-60, W + 100, 90):
        h = rnd.randint(150, 260)
        cv.poly([(x - 70, y), (x, y - h), (x + 70, y)], fill=color, out=None)
    cv.rect(0, y - 4, W, H, fill=color, out=None)


# ---------- scenes ----------
def kitchen_bg(cv):
    L.room(cv, floor_y=F, seed=4, wall0=(120, 124, 96), wall1=(168, 166, 130))
    L.window(cv, 120, 330, 500, 760, night=True)
    cv.rrect(640, 380, 960, 640, 16, fill=(230, 222, 200), w=6)
    for k in range(5):
        cv.line([(670, 430 + k * 40), (930, 430 + k * 40)], w=4, c=(150, 140, 120))


def kitchen_act(cv, t, d):
    who(cv, "PETER", 320, 1800 + R.breathe(t), 880, 1, t, rest="flat", brows="raised")
    who(cv, "DORIS", 780, 1800 + R.breathe(t, 1), 840, -1, t, rest="flat",
        brows="worried", arms=((-30, -60), (100, 85)) if Dg.speaking("DORIS", t) else ((80, 95), (100, 85)))
    s = R.ease((t - Dg.at("PETER", 1, 0.4)) / 0.6)
    if s:
        balloon(cv, 540, 560, 0.55 * s, fire=False, t=t, riders=False)


def sew_bg(cv):
    L.room(cv, floor_y=F, seed=9, wall0=(46, 42, 62), wall1=(84, 74, 90))
    cv.glow(540, 800, 500, (255, 214, 140), 100)


def sew_act(cv, t, d):
    who(cv, "PETRA", 760, 1760 + R.breathe(t, 1), 780, -1, t, sit=True, arms=((150, 190), (130, 170)), rest="smile")
    who(cv, "GUNTER", 250, 1800 + R.breathe(t), 840, 1, t, rest="grin")
    cv.rect(360, 1500, 1000, 1540, fill=(120, 84, 56), w=5)
    cv.rrect(520, 1340, 760, 1400, 16, fill=(40, 40, 50), w=5)          # sewing machine
    cv.rect(710, 1390, 760, 1500, fill=(40, 40, 50), w=4)
    cv.line([(560, 1400), (560, 1455 + 30 * abs(math.sin(t * 14)))], w=6, c=(210, 214, 224))
    for k in range(5):   # the cloth pours off the table
        x = 360 + k * 130 + 60 * math.sin(t * 1.4 + k)
        cv.poly([(x, 1500), (x + 150, 1500), (x + 90, 1640 + 30 * math.sin(t * 3 + k)), (x - 60, 1620)], fill=CLOTH[k], w=4)


def crash_bg(cv):
    L.night_sky(cv, ground=1600, moon=(900, 240), seed=6)
    forest(cv, 1620)


def crash_act(cv, t, d):
    down = R.ease(t / max(1.5, d * 0.75))
    x = 540 + 30 * math.sin(t * 7) * (1 - down)
    y = 620 + 620 * down
    balloon(cv, x, y - 200 * down, 0.85, fire=down < 0.4 and (t % 0.3) < 0.15, t=t)
    forest(cv, 1700, seed=8, color=(16, 32, 24))
    if Dg.speaking("PETER", t):
        who(cv, "PETER", 200, 1900, 640, 1, t, rest="o", brows="worried", arms=((-150, -120), (-30, -60)), talk=False)


def hunt_bg(cv):
    L.room(cv, floor_y=F, seed=11, wall0=(70, 78, 66), wall1=(108, 116, 96))
    cv.rect(160, 340, 920, 900, fill=(222, 214, 188), w=8)   # map with the border
    cv.line([(560, 350), (520, 500), (600, 640), (540, 890)], w=12, c=(200, 40, 40))
    L.text(cv, 340, 420, "EAST", 54, color=(60, 50, 40))
    L.text(cv, 760, 420, "WEST", 54, color=(60, 50, 40))


def hunt_act(cv, t, d):
    for k, (x, y) in enumerate(((300, 700), (420, 560), (360, 820), (470, 720))):
        if t > 0.4 + k * 0.5:
            cv.circle(x, y, 26 + 6 * math.sin(t * 8), fill=None, out=(200, 40, 40), w=8)
    who(cv, "OFFICER", 640, 1840 + R.breathe(t), 940, -1, t, brows="angry", rest="flat",
        arms=((190, 200 + 10 * math.sin(t * 9)), (80, 85)))
    bang = Dg.speaking("OFFICER", t) and t > Dg.at("OFFICER", 0, 0.75)
    cv.rect(80, 1640 + (10 if bang else 0), 1000, H, fill=(110, 74, 50), w=6)


def follow_bg(cv):
    en.follow_bg(cv)


def follow_act(cv, t, d):
    R.follow_stuff(cv, t, en)
    who(cv, "DORIS", 540, 1820 + R.breathe(t), 1000, 0, t, arms=((-130 + 10 * math.sin(t * 3), -150), (40, 90)),
        brows="raised", rest="grin")


def takeoff_bg(cv):
    L.night_sky(cv, ground=1500, moon=(150, 240), seed=14)
    forest(cv, 1520)


def takeoff_act(cv, t, d):
    up = R.ease((t - Dg.at("GUNTER", 1, 0.3)) / 2.2)
    balloon(cv, 700, 700 - 320 * up, 0.9, t=t)
    if Dg.speaking("BOY", t) or (t > Dg.at("BOY", 0) and t < Dg.at("GUNTER", 1, 0.8)):
        for k in range(3):
            fx, fy = 640 + 70 * k, 930 - 320 * up
            fh = 70 + 30 * math.sin(t * 25 + k * 2)
            cv.poly([(fx - 30, fy), (fx, fy - fh), (fx + 30, fy)], fill=(255, 130, 40), w=3)
    who(cv, "GUNTER", 260, 1820 + R.breathe(t), 780, 1, t, brows="worried", rest="flat",
        arms=((100, 95), (-20, -50)) if Dg.speaking("GUNTER", t) else ((80, 95), (100, 85)))
    who(cv, "BOY", 560, 1840 + R.breathe(t, 1), 500, -1 if not Dg.speaking("BOY", t) else 1, t, brows="worried", rest="o",
        arms=((-70, -80), (100, 85)) if Dg.speaking("BOY", t) else ((80, 95), (100, 85)), talk=False)


def search_bg(cv):
    L.night_sky(cv, ground=1700, moon=(900, 260), seed=20)
    forest(cv, 1730)


def search_act(cv, t, d):
    a = -90 + 34 * math.sin(t * 1.7)
    ox, oy = 180, 1600
    far = (ox + 1700 * math.cos(math.radians(a)), oy + 1700 * math.sin(math.radians(a)))
    cv.poly([(ox, oy), (far[0] - 190, far[1]), (far[0] + 190, far[1])], fill=(255, 250, 200, 62), out=None)
    cv.rect(ox - 40, oy - 30, ox + 40, oy + 60, fill=(80, 84, 96), w=5)
    up = 420 * R.ease((t - Dg.at("PETER", 0)) / max(1.0, d - Dg.at("PETER", 0)))
    balloon(cv, 640 + 20 * math.sin(t * 2), 830 - up, 0.75, t=t)
    who(cv, "PETRA", 320, 1900, 640, 1, t, brows="worried", rest="o", arms=((-40, -50), (100, 85)))
    who(cv, "PETER", 820, 1900, 660, -1, t, brows="angry", rest="flat",
        arms=((-150, -120), (-30, -60)) if Dg.speaking("PETER", t) else ((80, 95), (100, 85)))


def land_bg(cv):
    cv.vgrad((0, 0, W, 1500), (24, 34, 66), (90, 90, 130))
    forest(cv, 1520, seed=21)


def land_act(cv, t, d):
    p = R.ease(t / max(1.5, d * 0.55))
    balloon(cv, 700, 300 + 560 * p, 0.75, fire=p < 0.5, t=t, riders=p < 0.9)
    forest(cv, 1660, seed=22, color=(16, 34, 26))
    if p > 0.9:
        who(cv, "DORIS", 420, 1860 + R.breathe(t), 820, 1, t, brows="worried", rest="o", look=(math.sin(t * 3), 0))


def free_bg(cv):
    L.night_sky(cv, ground=1500, moon=(860, 240), seed=25)
    forest(cv, 1520, seed=26)
    cv.rrect(560, 1230, 1060, 1560, 70, fill=(60, 130, 90), w=7)     # police car
    cv.rrect(640, 1270, 960, 1400, 30, fill=(170, 200, 230), w=5)
    for x in (660, 960):
        cv.circle(x, 1570, 70, fill=(30, 30, 36), w=6)


def free_act(cv, t, d):
    cv.rrect(760, 1180, 860, 1232, 12, fill=(40, 90, 230) if (t % 0.5) < 0.25 else (150, 190, 255), w=4)
    cv.glow(810, 1200, 180, (80, 140, 255), 120 if (t % 0.5) < 0.25 else 40)
    yes = Dg.speaking("DORIS", t)
    hop = 50 * abs(math.sin(t * 6)) if yes else 0
    who(cv, "PETER", 180, 1840 - hop, 800, 1, t, rest="smile", brows="worried",
        arms=((-160, -130), (-20, -50)) if yes else ((80, 95), (100, 85)))
    who(cv, "DORIS", 430, 1870 - hop, 760, 1, t, rest="smile",
        arms=((-160, -130), (-20, -50)) if yes else ((80, 95), (100, 85)))
    who(cv, "WEST COP", 850, 1850 + R.breathe(t), 820, -1, t, rest="grin")


def end_bg(cv):
    en.follow_bg(cv)


def end_act(cv, t, d):
    R.follow_stuff(cv, t, en)
    balloon(cv, 150, 900 + 30 * math.sin(t * 2), 0.35, t=t, riders=False)
    who(cv, "PETER", 600, 1820 + R.breathe(t), 960, 0, t, arms=((-120 + 10 * math.sin(t * 3), -150), (40, 90)),
        brows="raised", rest="grin")
    R.comments(cv, t, L)


SCENES = {"kitchen": (kitchen_bg, kitchen_act), "sew": (sew_bg, sew_act), "crash": (crash_bg, crash_act),
          "hunt": (hunt_bg, hunt_act), "follow": (follow_bg, follow_act), "takeoff": (takeoff_bg, takeoff_act),
          "searchlight": (search_bg, search_act), "land": (land_bg, land_act), "free": (free_bg, free_act),
          "end": (end_bg, end_act)}

if __name__ == "__main__":
    R.run(SCENES, M, L, DIR)
