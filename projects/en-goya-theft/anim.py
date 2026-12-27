"""Scenes of the Goya theft reel. python3 anim.py N DUR OUT | still N T OUT"""
import math
import os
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
    "KEMPTON": dict(glasses=True, scarf=False, hair=False, coat=(130, 104, 74)),
    "WIFE": dict(glasses=False, scarf=False, coat=(190, 90, 120), long_coat=True),
    "SON": dict(glasses=False, scarf=False, coat=(60, 100, 160)),
    "CURATOR": dict(glasses=True, scarf=False, mustache=True, coat=(60, 56, 70), long_coat=True),
    "DETECTIVE": dict(glasses=False, scarf=False, mustache=True, coat=(150, 130, 96), long_coat=True),
    "JUDGE": dict(glasses=True, scarf=False, hair=False, coat=(150, 40, 50), long_coat=True),
}


def who(cv, name, x, gy, h, face, t, **kw):
    o, head, r = R.person(L, cv, name, x, gy, h, face, t, look_=PEOPLE[name], **kw)
    hx, hy = head
    if name == "WIFE":
        L.long_hair(cv, head, r, color=(120, 80, 50))
    elif name == "DETECTIVE":   # trilby
        cv.rect(hx - 0.8 * r, hy - 1.45 * r, hx + 0.8 * r, hy - 0.75 * r, fill=(90, 74, 56), w=4)
        cv.ell(hx, hy - 0.75 * r, 1.3 * r, 0.18 * r, fill=(70, 56, 42), w=4)
    elif name == "JUDGE":       # wig
        for k in range(-3, 4):
            cv.circle(hx + k * 0.34 * r, hy - (1.0 - 0.08 * k * k) * r, 0.3 * r, fill=(236, 236, 236), w=3)
        for s in (-1, 1):
            for j in range(3):
                cv.circle(hx + s * 1.05 * r, hy - 0.3 * r + j * 0.42 * r, 0.27 * r, fill=(236, 236, 236), w=3)
    return o, head, r


def painting(cv, x, y, s=1.0, empty=False):
    cv.rrect(x - 190 * s, y - 240 * s, x + 190 * s, y + 240 * s, 12 * s, fill=(212, 168, 60), w=7)
    cv.rect(x - 148 * s, y - 198 * s, x + 148 * s, y + 198 * s, fill=(70, 60, 60) if not empty else (150, 120, 110), w=5)
    if empty:
        return
    cv.poly([(x - 120 * s, y + 195 * s), (x - 70 * s, y + 30 * s), (x + 70 * s, y + 30 * s), (x + 120 * s, y + 195 * s)], fill=(170, 36, 46), w=4)
    cv.circle(x, y - 60 * s, 72 * s, fill=(232, 196, 166), w=4)
    cv.chord([x - 80 * s, y - 150 * s, x + 80 * s, y - 40 * s], 180, 360, fill=(120, 116, 110), w=3)
    for dx in (-26, 26):
        cv.circle(x + dx * s, y - 66 * s, 8 * s, fill=(30, 24, 20), out=None)
    cv.line([(x - 24 * s, y - 20 * s), (x + 24 * s, y - 20 * s)], w=5 * s)
    for k, c in enumerate(((245, 205, 80), (230, 230, 240), (245, 205, 80))):
        cv.circle(x + (k - 1) * 40 * s, y + 90 * s, 17 * s, fill=c, w=3)


def room(cv, seed, a, b):
    L.room(cv, floor_y=F, seed=seed, wall0=a, wall1=b)


def kitchen_bg(cv):
    room(cv, 3, (130, 110, 90), (184, 160, 130))
    cv.rrect(330, 520, 750, 860, 30, fill=(90, 60, 45), w=7)     # old television
    cv.rrect(365, 550, 650, 830, 40, fill=(150, 170, 180), w=5)
    for y in (610, 700):
        cv.circle(700, y, 26, fill=(220, 200, 150), w=4)
    cv.line([(470, 520), (390, 390)], w=6)
    cv.line([(580, 520), (690, 400)], w=6)


def kitchen_act(cv, t, d):
    who(cv, "WIFE", 820, 1760 + R.breathe(t, 1), 840, -1, t, rest="flat")
    who(cv, "KEMPTON", 300, 1760 + R.breathe(t), 860, 1, t, rest="flat", brows="angry")
    cv.rect(120, 1450, 960, 1500, fill=(150, 100, 66), w=6)
    for x in (170, 900):
        cv.rect(x, 1500, x + 30, 1760, fill=(120, 80, 52), w=4)
    for x in (360, 700):
        cv.ell(x, 1438, 90, 22, fill=(240, 240, 244), w=4)


def gallery_bg(cv):
    room(cv, 6, (110, 40, 50), (156, 70, 76))
    cv.rect(180, 1500, 900, 1530, fill=(220, 190, 90), w=4)
    for x in (200, 880):
        cv.rect(x - 10, 1420, x + 10, 1700, fill=(220, 190, 90), w=4)


def gallery_act(cv, t, d):
    painting(cv, 540, 700, 1.25)
    cv.glow(540, 700, 420, (255, 230, 170), int(60 + 25 * math.sin(t * 3)))
    who(cv, "CURATOR", 260, 1830 + R.breathe(t), 760, 1, t, rest="grin", brows="raised", arms=((100, 95), (-20, -45)))
    for k, x in enumerate((760, 940)):
        L.mini_person(cv, x, 1780 + 5 * math.sin(t * 3 + k), s=2.2, color=[(90, 110, 150), (150, 100, 80)][k])


def empty_act(cv, t, d):
    painting(cv, 540, 700, 1.25, empty=True)
    L.question(cv, 540, 700 + 12 * math.sin(t * 4), 260, c=(255, 214, 60))
    who(cv, "CURATOR", 250, 1830, 760, 1, t, rest="o", brows="worried", sweat=True, arms=((-150, -110), (-30, -70)))
    legs, _, bob = R.walk(t, 0.8, 10, 0)
    who(cv, "DETECTIVE", 820 + 40 * math.sin(t), 1830 + bob, 780, -1, t, legs=legs, rest="flat", brows="worried")


def letter_bg(cv):
    room(cv, 9, (44, 40, 62), (84, 70, 86))
    cv.glow(330, 760, 560, (255, 214, 140), 110)
    painting(cv, 830, 560, 0.7)


def letter_act(cv, t, d):
    who(cv, "KEMPTON", 330, 1720 + R.breathe(t), 900, 1, t, arms=((10, -5), (40, 20)), rest="grin", brows="raised")
    cv.rect(380, 1330, 1040, 1380, fill=(130, 86, 56), w=6)
    cv.rot_rect(720, 1090, 520, 420, -4, fill=(248, 244, 232), lw=6)
    L.text(cv, 720, 930, "DEAR POLICE,", 56, color=(40, 30, 30))
    p = R.clamp(t / max(1.0, d - 1))
    for k in range(int(p * 6) + 1):
        cv.line([(520, 1010 + k * 45), (910 - 60 * (k % 2), 1002 + k * 45)], w=9, c=(70, 70, 90))


def follow_bg(cv):
    en.follow_bg(cv)


def follow_act(cv, t, d):
    R.follow_stuff(cv, t, en)
    who(cv, "KEMPTON", 540, 1820 + R.breathe(t), 1000, 0, t, arms=((-130 + 10 * math.sin(t * 3), -150), (40, 90)),
        brows="raised", rest="grin")


def bedroom_bg(cv):
    room(cv, 11, (90, 110, 130), (140, 160, 176))
    cv.rect(60, 1380, 520, 1600, fill=(150, 90, 100), w=6)
    cv.rect(60, 1240, 110, 1700, fill=(110, 70, 50), w=5)


def bedroom_act(cv, t, d):
    peek = R.ease((t - Dg.at("WIFE", 0, 0.45)) / 0.6)
    painting(cv, 700 - 150 * peek, 820, 0.85)
    cv.rect(640, 420, 1000, 1560, fill=(120, 80, 54), w=8)       # wardrobe
    cv.line([(820, 420), (820, 1560)], w=6)
    for x in (790, 850):
        cv.circle(x, 1000, 14, fill=(230, 200, 100), w=3)
    who(cv, "WIFE", 260, 1800 + R.breathe(t), 760, 1, t, rest="flat", brows="raised")
    jump = 50 * abs(math.sin(t * 8)) if Dg.speaking("KEMPTON", t) else 0
    who(cv, "KEMPTON", 640, 1840 - jump, 800, -1, t, arms=((200, 190), (-20, -10)), rest="flat", brows="worried", sweat=peek > 0.5)


def station_bg(cv):
    room(cv, 13, (100, 96, 100), (150, 146, 146))
    for r in range(3):
        for c in range(6):
            x, y = 90 + c * 155, 560 + r * 190
            cv.rect(x, y, x + 140, y + 170, fill=(70, 110, 120), w=5)
            cv.circle(x + 112, y + 85, 10, fill=(230, 200, 100), w=3)
    cv.rrect(220, 330, 860, 470, 16, fill=(40, 40, 48), w=6)
    L.text(cv, 540, 400, "LEFT LUGGAGE", 68, color=(255, 214, 60))


def station_act(cv, t, d):
    p = R.ease(t / 2.0)
    x = 200 + 260 * p
    legs, _, bob = R.walk(t, 1.5, 22, 0) if p < 1 else (((84, 90), (96, 90)), None, 0)
    open_ = R.ease((t - Dg.at("NARRATOR", 0, 0.6)) / 0.5)
    o, _, _ = who(cv, "KEMPTON", x, 1800 + bob, 820, 1, t, legs=legs, arms=((20, 0), (40, 20)), rest="flat", brows="worried")
    hx, hy = o[0]
    if open_ <= 0:
        cv.rrect(hx - 20, hy - 130, hx + 190, hy + 140, 10, fill=(176, 130, 80), w=6)
        cv.line([(hx - 20, hy), (hx + 190, hy)], w=6, c=(100, 70, 44))
    else:
        painting(cv, 760, 1250, 0.4 + 0.55 * open_)


def police_bg(cv):
    room(cv, 15, (66, 90, 110), (120, 142, 156))
    cv.rrect(330, 400, 750, 540, 16, fill=(30, 50, 100), w=6)
    L.text(cv, 540, 470, "POLICE", 80, color=(255, 255, 255))


def police_act(cv, t, d):
    who(cv, "KEMPTON", 300, 1800 + R.breathe(t), 840, 1, t, rest="grin", arms=((100, 95), (-30, -60)) if t < 1.5 else ((80, 95), (100, 85)))
    who(cv, "DETECTIVE", 800, 1800 + R.breathe(t, 1), 860, -1, t, rest="o", brows="raised")
    if Dg.speaking("DETECTIVE", t):
        L.question(cv, 800, 700, 200, c=(255, 214, 60))


def court_bg(cv):
    room(cv, 8, (96, 62, 44), (150, 104, 70))
    for x in (90, 260, 820, 990):
        cv.rect(x - 34, 300, x + 34, F, fill=(226, 214, 190), w=5)
    L.text(cv, 540, 420, "COURT", 90, color=(250, 226, 160), stroke=4, stroke_color=(50, 30, 20))


def court_act(cv, t, d):
    bang = max(0, math.sin(t * 11)) if t < 0.9 else 0
    o, _, _ = who(cv, "JUDGE", 320, 1500 + R.breathe(t), 800, 1, t, arms=((100, 95), (-40 + 70 * bang, -60 + 70 * bang)), rest="flat")
    hx, hy = o[1]
    cv.rect(hx - 14, hy - 60, hx + 80, hy, fill=(130, 80, 46), w=4)
    cv.rect(50, 1300, 620, F + 320, fill=(120, 78, 50), w=6)
    painting(cv, 850, 720, 0.6, empty=True)
    who(cv, "KEMPTON", 820, 1860, 800, -1, t, rest="o", brows="raised", arms=((-160, -130), (-20, -50)) if Dg.speaking("KEMPTON", t) else ((80, 95), (100, 85)))


def confess_bg(cv):
    cv.vgrad((0, 0, W, H), (30, 34, 56), (16, 16, 28))
    cv.glow(540, 800, 640, (255, 220, 150), 90)
    cv.rect(340, 330, 740, 800, fill=(70, 90, 130), w=10)        # the window
    cv.line([(540, 330), (540, 800)], w=8)
    cv.line([(340, 565), (740, 565)], w=8)


def confess_act(cv, t, d):
    who(cv, "SON", 300, 1780 + R.breathe(t), 860, 1, t, rest="flat", brows="worried")
    who(cv, "DETECTIVE", 800, 1780 + R.breathe(t, 1), 860, -1, t, rest="o" if t > Dg.at("DETECTIVE", 0, 0.0) else "flat", brows="raised")


def end_bg(cv):
    en.follow_bg(cv)


def end_act(cv, t, d):
    R.follow_stuff(cv, t, en)
    who(cv, "KEMPTON", 540, 1820 + R.breathe(t), 1000, 0, t, arms=((-120 + 10 * math.sin(t * 3), -150), (40, 90)),
        brows="raised", rest="grin")
    R.comments(cv, t, L)


SCENES = {"kitchen": (kitchen_bg, kitchen_act), "gallery": (gallery_bg, gallery_act), "empty": (gallery_bg, empty_act),
          "letter": (letter_bg, letter_act), "follow": (follow_bg, follow_act), "bedroom": (bedroom_bg, bedroom_act),
          "station": (station_bg, station_act), "police": (police_bg, police_act), "court": (court_bg, court_act),
          "confess": (confess_bg, confess_act), "end": (end_bg, end_act)}

if __name__ == "__main__":
    R.run(SCENES, M, L, DIR)
