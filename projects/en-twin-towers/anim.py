"""Scenes of the Twin Towers reel. python3 anim.py N DUR OUT | still N T OUT"""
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

PHIL = dict(glasses=False, scarf=False, coat=(40, 40, 46))
PEOPLE = {
    "PHILIPPE": PHIL,
    "DENTIST": dict(glasses=True, scarf=False, hair=False, mustache=True, coat=(240, 240, 244), long_coat=True),
    "FRIEND": dict(glasses=False, scarf=False, coat=(60, 90, 150)),
    "GUARD": dict(glasses=False, scarf=False, hair=False, mustache=True, coat=(60, 70, 100)),
    "WOMAN": dict(glasses=False, scarf=False, coat=(200, 70, 90), long_coat=True),
    "OFFICER": dict(glasses=False, scarf=False, coat=(40, 60, 120)),
    "PROSECUTOR": dict(glasses=True, scarf=False, coat=(50, 44, 60), long_coat=True),
}


def who(cv, name, x, gy, h, face, t, **kw):
    o, head, r = R.person(L, cv, name, x, gy, h, face, t, look_=PEOPLE[name], **kw)
    if name == "PHILIPPE":   # bright red hair
        hx, hy = head
        cv.chord([hx - 1.08 * r, hy - 1.18 * r, hx + 1.08 * r, hy - 0.1 * r], 180, 360, fill=(214, 90, 40), w=4)
    elif name in ("WOMAN", "PROSECUTOR"):
        L.long_hair(cv, head, r, color=(90, 50, 30))
    elif name in ("GUARD", "OFFICER"):
        hx, hy = head
        cv.rect(hx - 0.85 * r, hy - 1.3 * r, hx + 0.85 * r, hy - 0.72 * r, fill=(30, 40, 80), w=4)
        cv.ell(hx, hy - 0.72 * r, 1.15 * r, 0.17 * r, fill=(20, 26, 50), w=4)
        cv.circle(hx, hy - 1.02 * r, 0.14 * r, fill=(240, 200, 90), w=3)
    return o, head, r


def towers(cv, x0, x1, top, w, night=False, bottom=H):
    for x in (x0, x1):
        cv.rect(x - w / 2, top, x + w / 2, bottom, fill=(60, 68, 92) if night else (168, 182, 200), w=6)
        rnd = random.Random(int(x))
        for k in range(1, 8):
            xx = x - w / 2 + k * w / 8
            cv.line([(xx, top + 16), (xx, bottom)], w=5, c=(40, 46, 66) if night else (128, 142, 164))
        if night:
            for i in range(36):
                xx, yy = x - w / 2 + 14 + rnd.randint(0, 6) * w / 8, top + 40 + rnd.randint(0, 30) * 40
                cv.rect(xx, yy, xx + 18, yy + 22, fill=(255, 222, 130), out=None)


def cloud(cv, x, y, s=1.0):
    for dx, dy, r in ((-70, 10, 50), (0, -14, 70), (76, 12, 52)):
        cv.circle(x + dx * s, y + dy * s, r * s, fill=(250, 252, 255, 225), out=None)


# ---------- scenes ----------
def dentist_bg(cv):
    L.room(cv, floor_y=F, seed=3, wall0=(150, 176, 170), wall1=(190, 208, 196))
    cv.rrect(330, 480, 750, 800, 20, fill=(250, 250, 248), w=6)
    L.text(cv, 540, 640, "DENTIST", 66, color=(40, 90, 90))
    cv.rect(90, 1520, 520, 1580, fill=(120, 80, 60), w=5)


def dentist_act(cv, t, d):
    who(cv, "DENTIST", 830, 1800 + R.breathe(t, 1), 900, -1, t, brows="raised", rest="flat")
    o, _, _ = who(cv, "PHILIPPE", 300, 1720 + R.breathe(t), 800, 1, t, sit=True, arms=((30, -30), (60, -10)), rest="grin", brows="raised")
    x, y = o[0]
    cv.rot_rect(x + 40, y - 20, 210, 270, -8, fill=(250, 248, 240), lw=5)   # magazine
    for dx in (-35, 35):
        cv.rect(x + 25 + dx, y - 110, x + 55 + dx, y + 80, fill=(130, 150, 180), w=3)


def plan_bg(cv):
    L.room(cv, floor_y=F, seed=5, wall0=(60, 52, 70), wall1=(100, 86, 100))
    cv.rrect(140, 380, 940, 980, 14, fill=(36, 70, 120), w=8)   # blueprint
    for x in (340, 740):
        cv.rect(x - 70, 500, x + 70, 930, fill=None, out=(220, 235, 255), w=5)
        for y in range(560, 930, 60):
            cv.line([(x - 70, y), (x + 70, y)], w=2, c=(160, 190, 230))
    cv.line([(410, 500), (670, 500)], w=6, c=(255, 210, 60))
    cv.glow(540, 700, 500, (255, 220, 150), 70)


def plan_act(cv, t, d):
    who(cv, "PHILIPPE", 300, 1810 + R.breathe(t), 860, 1, t, rest="grin", brows="raised")
    o, head, r = who(cv, "FRIEND", 790, 1810 + R.breathe(t, 1), 880, -1, t, rest="flat", brows="worried")
    if Dg.speaking("PHILIPPE", t):   # hard hat pops on the friend
        hx, hy = head
        cv.chord([hx - 1.05 * r, hy - 1.55 * r, hx + 1.05 * r, hy - 0.15 * r], 180, 360, fill=(250, 190, 40), w=5)
        cv.rect(hx - 1.25 * r, hy - 0.9 * r, hx + 1.25 * r, hy - 0.72 * r, fill=(250, 190, 40), w=4)


def hide_bg(cv):
    cv.vgrad((0, 0, W, H), (26, 30, 48), (12, 14, 24))
    for x in range(60, W, 240):
        cv.rect(x, 200, x + 40, 1700, fill=(60, 66, 86), w=4)
    cv.rect(0, 660, W, 720, fill=(70, 76, 96), w=5)   # beam
    cv.rect(0, 1560, W, H, fill=(40, 42, 56), w=5)


def hide_act(cv, t, d):
    wiggle = 5 * math.sin(t * 30) if Dg.speaking("GUARD", t) else 0
    who(cv, "PHILIPPE", 720 + wiggle, 660, 420, -1, t, sit=True, arms=((150, 120), (130, 100)), rest="o", brows="worried",
        sweat=True, talk=False)
    cv.poly([(560 + wiggle, 660), (600 + wiggle, 500), (760 + wiggle, 470), (920, 660)], fill=(96, 92, 76, 235), w=5)   # tarp
    if Dg.speaking("PHILIPPE", t):
        cv.circle(690 + wiggle, 560, 13, fill=(255, 255, 255), out=None)
        cv.circle(740 + wiggle, 560, 13, fill=(255, 255, 255), out=None)
    x = 250 + 60 * math.sin(t * 0.9)
    legs, _, bob = R.walk(t, 0.9, 16, 0)
    o, _, _ = who(cv, "GUARD", x, 1600 + bob, 720, 1, t, arms=((20, -10), (100, 85)), legs=legs, rest="flat", brows="worried")
    hx, hy = o[0]
    sweep = -38 - 22 * math.sin(t * 2.4)
    a = math.radians(sweep)
    far = (hx + 800 * math.cos(a), hy + 800 * math.sin(a))
    cv.poly([(hx, hy), (far[0] - 110, far[1] - 90), (far[0] + 110, far[1] + 90)], fill=(255, 240, 170, 60), out=None)
    cv.rect(hx - 6, hy - 16, hx + 50, hy + 16, fill=(90, 90, 100), w=4)


def arrow_bg(cv):
    L.night_sky(cv, ground=H, moon=(540, 250), seed=4)
    towers(cv, 130, 950, 1100, 300, night=True)


def arrow_act(cv, t, d):
    who(cv, "PHILIPPE", 130, 1100, 430, 1, t, arms=((-10, -20), (20, -10)), rest="grin", talk=False)
    who(cv, "FRIEND", 950, 1100, 430, -1, t, rest="flat", brows="worried")
    cv.arc(190, 900, 90, 290, 70, w=12, c=(150, 100, 60))   # bow
    fly = R.ease((t - Dg.at("PHILIPPE", 0, 0.45)) / 1.1)
    if fly > 0:
        x = 230 + 640 * fly
        y = 890 - 260 * math.sin(math.pi * fly)
        pts = [(230 + 640 * u, 890 - 260 * math.sin(math.pi * u)) for u in [fly * k / 20 for k in range(21)]]
        cv.line(pts, w=4, c=(240, 240, 250))
        cv.line([(x - 70, y + 6), (x, y)], w=9, c=(200, 150, 100))
        cv.poly([(x, y - 14), (x + 34, y), (x, y + 14)], fill=(220, 224, 236), w=3)


def follow_bg(cv):
    en.follow_bg(cv)


def follow_act(cv, t, d):
    R.follow_stuff(cv, t, en)
    who(cv, "PHILIPPE", 540, 1820 + R.breathe(t), 1000, 0, t, arms=((-130 + 10 * math.sin(t * 3), -150), (40, 90)),
        brows="raised", rest="grin")


def sky_bg(cv):
    cv.vgrad((0, 0, W, H), (110, 170, 230), (225, 238, 250))
    towers(cv, 40, 1040, 1180, 260)


def wire_man(cv, t, x, gy, h, lean=0.0):
    ph = math.sin(t * 2.6)
    pole_y = gy - h * 0.5
    o, head, r = who(cv, "PHILIPPE", x + lean * 14 * ph, gy, h, 0, t, arms=((165, 110), (15, 70)),
                     legs=((80, 92), (100, 88)), rest="smile", talk=False)
    a = 0.07 * ph
    cv.line([(x - 420 * math.cos(a), pole_y - 420 * math.sin(a)), (x + 420 * math.cos(a), pole_y + 420 * math.sin(a))], w=14, c=(70, 50, 40))


def step_act(cv, t, d):
    cloud(cv, (200 + 40 * t) % 1300 - 100, 420)
    cloud(cv, (800 + 25 * t) % 1300 - 100, 1500, 1.4)
    cv.line([(170, 1180), (910, 1180)], w=8, c=(30, 30, 36))
    p = R.ease((t - Dg.at("PHILIPPE", 0, 0.1)) / max(1.0, d - Dg.at("PHILIPPE", 0, 0.1)))
    wire_man(cv, t, 250 + 290 * p, 1180, 620, lean=1)


def street_bg(cv):
    cv.vgrad((0, 0, W, 1500), (120, 180, 234), (226, 238, 250))
    towers(cv, 180, 900, 260, 250, bottom=1500)
    cv.line([(305, 290), (775, 290)], w=4, c=(30, 30, 36))
    cv.vgrad((0, 1500, W, H), (110, 110, 118), (60, 60, 68))


def street_act(cv, t, d):
    x = 420 + 240 * t / d
    y = 290
    for a, b in (((0, -30), (0, -2)), ((0, -2), (-12, 0)), ((0, -2), (12, 0)), ((-40, -22), (40, -22))):
        cv.line([(x + a[0], y + a[1]), (x + b[0], y + b[1])], w=5)
    cv.circle(x, y - 40, 11, fill=L.SKIN, w=3)
    cv.circle(x, y - 26, 70 + 8 * math.sin(t * 8), fill=None, out=(255, 80, 60), w=7)
    for k in range(5):
        cx = 90 + k * 210
        L.mini_person(cv, cx, 1620 + 6 * math.sin(t * 5 + k), s=1.5, color=[(90, 110, 150), (150, 100, 80), (80, 130, 90)][k % 3])
    who(cv, "WOMAN", 540, 1880 + R.breathe(t), 760, 0, t, arms=((-150, -130), (-60, -75)), brows="raised", rest="o")


def police_bg(cv):
    cv.vgrad((0, 0, W, H), (150, 190, 232), (232, 240, 250))
    towers(cv, 80, 1000, 1220, 330)


def police_act(cv, t, d):
    cloud(cv, (300 + 30 * t) % 1300 - 100, 480)
    cv.line([(240, 1220), (840, 1220)], w=8, c=(30, 30, 36))
    who(cv, "OFFICER", 930, 1220, 520, -1, t, arms=((200 + 12 * math.sin(t * 9), 190), (90, 85)), brows="angry", rest="flat")
    lie = Dg.speaking("NARRATOR", t) and t > Dg.at("NARRATOR", 0, 0.55)
    if lie:   # lying on the wire
        cv.line([(380, 1180), (640, 1180)], w=40, c=(40, 40, 46))
        cv.circle(690, 1165, 60, fill=L.SKIN, w=5)
        cv.chord([630, 1100, 756, 1220], 180, 360, fill=(214, 90, 40), w=4)
        cv.line([(380, 1180), (250, 1200)], w=12)
        cv.line([(520, 1180), (560, 1060)], w=8)
    else:
        x = 450 + 110 * math.sin(t * 0.8)
        wire_man(cv, t, x, 1220, 500, lean=1)


def court_bg(cv):
    L.room(cv, floor_y=F, seed=8, wall0=(96, 62, 44), wall1=(150, 104, 70))
    for x in (90, 260, 820, 990):
        cv.rect(x - 34, 300, x + 34, F, fill=(226, 214, 190), w=5)
    L.text(cv, 540, 420, "COURT", 90, color=(250, 226, 160), stroke=4, stroke_color=(50, 30, 20))


def court_act(cv, t, d):
    who(cv, "PROSECUTOR", 300, 1720 + R.breathe(t), 820, 1, t, rest="flat")
    cv.rect(60, 1420, 520, F + 320, fill=(120, 78, 50), w=6)
    hop = 40 * abs(math.sin(t * 6)) if Dg.speaking("PHILIPPE", t) else 0
    who(cv, "PHILIPPE", 800, 1840 - hop, 880, -1, t, arms=((-160, -130), (-20, -50)) if hop else ((100, 95), (80, 85)),
        rest="grin", brows="raised")


def end_bg(cv):
    en.follow_bg(cv)


def end_act(cv, t, d):
    R.follow_stuff(cv, t, en)
    who(cv, "PHILIPPE", 540, 1820 + R.breathe(t), 1000, 0, t, arms=((-120 + 10 * math.sin(t * 3), -150), (40, 90)),
        brows="raised", rest="grin")
    R.comments(cv, t, L)


SCENES = {"dentist": (dentist_bg, dentist_act), "plan": (plan_bg, plan_act), "hide": (hide_bg, hide_act),
          "arrow": (arrow_bg, arrow_act), "follow": (follow_bg, follow_act), "step": (sky_bg, step_act),
          "street": (street_bg, street_act), "police": (police_bg, police_act), "court": (court_bg, court_act),
          "end": (end_bg, end_act)}

if __name__ == "__main__":
    R.run(SCENES, M, L, DIR)
