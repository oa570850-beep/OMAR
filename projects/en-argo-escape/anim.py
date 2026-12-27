"""Scenes of the Canadian Caper reel. python3 anim.py N DUR OUT | still N T OUT"""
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
    "DIPLOMAT": dict(glasses=False, scarf=False, coat=(180, 80, 110), long_coat=True),
    "MARK": dict(glasses=True, scarf=False, coat=(70, 120, 90)),
    "TAYLOR": dict(glasses=True, scarf=False, mustache=True, coat=(90, 80, 70)),
    "TONY": dict(glasses=False, scarf=False, mustache=True, coat=(60, 70, 110), long_coat=True),
    "BOSS": dict(glasses=True, scarf=False, hair=False, coat=(50, 46, 56)),
    "GUARD": dict(glasses=False, scarf=False, mustache=True, coat=(90, 104, 66)),
}


def who(cv, name, x, gy, h, face, t, **kw):
    o, head, r = R.person(L, cv, name, x, gy, h, face, t, look_=PEOPLE[name], **kw)
    hx, hy = head
    if name == "DIPLOMAT":
        L.long_hair(cv, head, r, color=(150, 110, 60))
    elif name == "GUARD":
        cv.chord([hx - 1.06 * r, hy - 1.4 * r, hx + 1.06 * r, hy - 0.05 * r], 180, 360, fill=(80, 96, 60), w=4)
        cv.rect(hx - 0.2 * r, hy - 0.8 * r, hx + 1.3 * r, hy - 0.66 * r, fill=(60, 72, 46), w=3)
    return o, head, r


def room(cv, seed, a, b):
    L.room(cv, floor_y=F, seed=seed, wall0=a, wall1=b)


def storm_bg(cv):
    cv.vgrad((0, 0, W, H), (240, 150, 90), (120, 70, 60))
    cv.rect(160, 520, 920, 1260, fill=(214, 196, 160), w=8)      # embassy
    cv.poly([(130, 520), (540, 360), (950, 520)], fill=(150, 110, 80), w=7)
    for x in range(230, 860, 160):
        cv.rect(x, 620, x + 90, 780, fill=(90, 110, 140), w=5)
        cv.rect(x, 870, x + 90, 1030, fill=(90, 110, 140), w=5)
    cv.rect(470, 1080, 610, 1260, fill=(90, 60, 40), w=6)
    cv.rect(0, 1260, W, H, fill=(120, 100, 84), w=6)


def storm_act(cv, t, d):
    for k in range(7):                                           # the crowd at the gate
        x = 60 + k * 160
        y = 1330 + 14 * abs(math.sin(t * 7 + k * 1.3))
        L.mini_person(cv, x, y, s=2.0, color=(60, 56, 66))
        cv.line([(x + 40, y - 60), (x + 66, y - 180 - 20 * math.sin(t * 6 + k))], w=9, c=(90, 60, 40))
        cv.rect(x + 40, y - 250 - 20 * math.sin(t * 6 + k), x + 130, y - 180 - 20 * math.sin(t * 6 + k), fill=(240, 236, 224), w=4)
    run = R.ease((t - Dg.at("MARK", 0, 0.0)) / 2.0)
    legs, arms, bob = R.walk(t, 2.4, 32, 34)
    kw = dict(legs=legs, arms=arms, brows="worried", rest="o") if run > 0 else dict(brows="worried", rest="o")
    who(cv, "DIPLOMAT", 320 + 500 * run, 1860 + (bob if run else 0), 560, 1, t, **kw)
    who(cv, "MARK", 140 + 500 * run, 1880 + (bob if run else 0), 590, 1, t, **kw)


def hide_bg(cv):
    room(cv, 4, (96, 80, 96), (150, 126, 130))
    cv.rect(300, 420, 780, 960, fill=(40, 50, 80), w=10)
    cv.glow(540, 1300, 520, (255, 214, 140), 90)


def hide_act(cv, t, d):
    close = R.ease((t - 1.6) / 1.2)
    for s in (-1, 1):                                            # curtains closing
        edge = 540 + s * (250 - 250 * close)
        cv.rect(min(edge, 540 + s * 270), 400, max(edge, 540 + s * 270), 990, fill=(150, 50, 60), w=6)
    who(cv, "TAYLOR", 220, 1780 + R.breathe(t), 820, 1, t, rest="smile", arms=((100, 95), (10, -20)))
    who(cv, "DIPLOMAT", 650, 1780 + R.breathe(t, 1), 760, -1, t, rest="flat", brows="worried")
    who(cv, "MARK", 900, 1800 + R.breathe(t, 2), 790, -1, t, rest="flat", brows="worried")


def cia_bg(cv):
    room(cv, 7, (40, 52, 74), (80, 96, 120))
    cv.rrect(180, 400, 900, 960, 14, fill=(206, 222, 232), w=9)  # map
    for x, y, rx, ry in ((360, 600, 120, 90), (640, 560, 170, 80), (700, 760, 110, 100), (430, 800, 70, 90)):
        cv.ell(x, y, rx, ry, fill=(150, 176, 120), w=4)


def cia_act(cv, t, d):
    cv.circle(700, 660, 24 + 8 * math.sin(t * 6), fill=(230, 50, 50), w=4)
    who(cv, "BOSS", 260, 1800 + R.breathe(t), 840, 1, t, rest="o" if t > Dg.at("BOSS", 1, 0) else "flat", brows="raised" if t > Dg.at("BOSS", 1, 0) else "worried")
    who(cv, "TONY", 810, 1800 + R.breathe(t, 1), 880, -1, t, rest="grin")


def studio_bg(cv):
    cv.vgrad((0, 0, W, H), (120, 180, 230), (250, 214, 160))
    for k, x in enumerate(range(80, 1000, 150)):
        cv.rect(x, 1180 - 40 * (k % 3), x + 100, 1700, fill=(150, 120, 130), w=4)
    cv.rect(0, 1700, W, H, fill=(110, 90, 80), w=5)


def poster(cv, x, y, s, t):
    cv.rect(x - 250 * s, y - 340 * s, x + 250 * s, y + 340 * s, fill=(24, 22, 52), w=10)
    rnd = random.Random(5)
    for _ in range(30):
        cv.circle(x + rnd.randint(-230, 230) * s, y + rnd.randint(-320, 200) * s, 4 * s, fill=(255, 255, 230), out=None)
    cv.circle(x + 110 * s, y - 150 * s, 80 * s, fill=(230, 130, 80), w=4)
    bob = 10 * math.sin(t * 3)
    cv.ell(x - 60 * s, y + (20 + bob) * s, 140 * s, 40 * s, fill=(180, 190, 210), w=4)
    cv.chord([x - 110 * s, y + (-50 + bob) * s, x - 10 * s, y + (50 + bob) * s], 180, 360, fill=(120, 220, 230), w=4)
    L.text(cv, x, y + 260 * s, "ARGO", 130 * s, color=(255, 214, 60))


def studio_act(cv, t, d):
    s = 0.3 + 0.7 * R.ease((t - Dg.at("TONY", 0, 0.35)) / 0.8)
    poster(cv, 700, 760, s * 1.1, t)
    who(cv, "TONY", 270, 1850 + R.breathe(t), 860, 1, t, rest="grin", brows="raised", arms=((100, 95), (-30, -20)))


def follow_bg(cv):
    en.follow_bg(cv)


def follow_act(cv, t, d):
    R.follow_stuff(cv, t, en)
    who(cv, "TONY", 540, 1820 + R.breathe(t), 1000, 0, t, arms=((-130 + 10 * math.sin(t * 3), -150), (40, 90)),
        brows="raised", rest="grin")


def lesson_bg(cv):
    room(cv, 10, (90, 100, 76), (146, 156, 124))
    poster(cv, 540, 640, 0.7, 0)


def lesson_act(cv, t, d):
    o, _, _ = who(cv, "TONY", 240, 1800 + R.breathe(t), 850, 1, t, rest="grin", arms=((100, 95), (20, -5)))
    hx, hy = o[1]
    cv.rect(hx - 10, hy - 70, hx + 90, hy + 50, fill=(150, 40, 50), w=5)   # passport
    who(cv, "MARK", 800, 1800 + R.breathe(t, 1), 830, -1, t, rest="flat", brows="worried",
        sweat=not Dg.speaking("TONY", t), arms=((-150, -110), (-30, -70)) if Dg.speaking("MARK", t) else ((80, 95), (100, 85)))


def airport_bg(cv):
    room(cv, 12, (150, 156, 164), (196, 200, 204))
    cv.rect(120, 380, 960, 800, fill=(160, 200, 230), w=8)
    cv.ell(600, 620, 220, 44, fill=(240, 240, 244), w=5)
    cv.poly([(560, 620), (700, 480), (730, 620)], fill=(220, 224, 232), w=5)


def counter(cv):
    cv.rect(560, 1420, 1080, 1920, fill=(100, 80, 66), w=7)


def airport_act(cv, t, d):
    who(cv, "DIPLOMAT", 250, 1800 + R.breathe(t), 800, 1, t, rest="smile" if Dg.speaking("DIPLOMAT", t) else "flat",
        brows="worried", sweat=True, arms=((80, 95), (20, -5)))
    lean = 30 if t > Dg.at("GUARD", 1, 0) else 0
    who(cv, "GUARD", 820 - lean, 1620, 800, -1, t, rest="flat", brows="angry")
    counter(cv)


def bluff_act(cv, t, d):
    nice = t > Dg.at("GUARD", 0, 0.0)
    o, _, _ = who(cv, "MARK", 270, 1800 + R.breathe(t), 820, 1, t, rest="grin", arms=((100, 95), (15, -15)))
    who(cv, "GUARD", 830, 1620 + R.breathe(t, 1), 800, -1, t, rest="grin" if nice else "flat", brows="raised" if nice else "angry")
    counter(cv)
    hx, hy = o[1]
    cv.rot_rect(hx + 120, hy - 80, 300, 380, -6, fill=(250, 248, 240), lw=6)
    cv.ell(hx + 120, hy - 60, 110, 34, fill=(180, 190, 210), w=4)
    cv.chord([hx + 80, hy - 130, hx + 160, hy - 50], 180, 360, fill=(120, 220, 230), w=4)
    for k in range(3):
        cv.line([(hx + 40 + k * 70, hy - 20), (hx + 20 + k * 80, hy + 60)], w=5, c=(255, 180, 40))


def plane_bg(cv):
    cv.vgrad((0, 0, W, H), (70, 140, 220), (220, 236, 250))


def plane_act(cv, t, d):
    for k, (y, v, s) in enumerate(((420, 60, 1.2), (820, 40, 0.8), (1180, 80, 1.6))):
        x = (300 * k + 100 - v * t) % 1400 - 160
        for dx, dy, r in ((-70, 10, 50), (0, -14, 70), (76, 12, 52)):
            cv.circle(x + dx * s, y + dy * s, r * s, fill=(250, 252, 255), out=None)
    p = R.ease(t / d)
    x, y = 260 + 520 * p, 1000 - 420 * p
    cv.poly([(x - 60, y), (x - 210, y + 170), (x - 80, y + 40)], fill=(200, 206, 220), w=6)
    cv.ell(x, y, 290, 74, fill=(244, 246, 250), w=7)
    cv.poly([(x - 260, y - 20), (x - 320, y - 190), (x - 170, y - 50)], fill=(220, 40, 40), w=6)
    cv.poly([(x + 40, y + 10), (x - 130, y + 210), (x - 40, y + 20)], fill=(220, 224, 236), w=6)
    for k in range(6):
        cv.circle(x - 130 + k * 55, y - 14, 17, fill=(150, 200, 240), w=3)
    who(cv, "DIPLOMAT", 320, 1840 + R.breathe(t), 620, 1, t, rest="grin", brows="raised",
        arms=((-150, -130), (-30, -50)) if Dg.speaking("DIPLOMAT", t) else ((80, 95), (100, 85)))
    who(cv, "MARK", 770, 1850 + R.breathe(t, 1), 640, -1, t, rest="grin", brows="raised")


def end_bg(cv):
    en.follow_bg(cv)


def end_act(cv, t, d):
    R.follow_stuff(cv, t, en)
    who(cv, "TONY", 540, 1820 + R.breathe(t), 1000, 0, t, arms=((-120 + 10 * math.sin(t * 3), -150), (40, 90)),
        brows="raised", rest="grin")
    R.comments(cv, t, L)


SCENES = {"storm": (storm_bg, storm_act), "hide": (hide_bg, hide_act), "cia": (cia_bg, cia_act),
          "studio": (studio_bg, studio_act), "follow": (follow_bg, follow_act), "lesson": (lesson_bg, lesson_act),
          "airport": (airport_bg, airport_act), "bluff": (airport_bg, bluff_act), "plane": (plane_bg, plane_act),
          "end": (end_bg, end_act)}

if __name__ == "__main__":
    R.run(SCENES, M, L, DIR)
