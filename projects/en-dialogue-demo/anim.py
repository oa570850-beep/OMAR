"""Dialogue test clip: characters talk to each other; each mouth follows its own voice (audio loudness per frame).
python3 anim.py video OUT.mp4      |  python3 anim.py still T OUT.png"""
import importlib.util
import json
import math
import os
import subprocess
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
CO = os.path.join(DIR, "..", "en-long-db-cooper")
spec = importlib.util.spec_from_file_location("cooper_anim", os.path.join(CO, "anim.py"))
sys.path.insert(0, CO)
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
from PIL import Image, ImageDraw  # noqa: E402

W, H, FPS, CF = C.W, C.H, 30, C.CF
ease, lerp, clamp, blink, breathe, pop = C.ease, C.lerp, C.clamp, C.blink, C.breathe, C.pop
TL = json.load(open(os.path.join(DIR, "timeline.json")))


# ---------- who is talking ----------
def level(who, T):
    """Voice loudness 0..1 of this speaker at global time T (0 when silent)."""
    for ln in TL["lines"]:
        if ln["who"] == who and ln["start"] <= T < ln["end"]:
            i = int((T - ln["start"]) * FPS)
            e = ln["env"]
            return max(e[min(i, len(e) - 1)], 0.5 * e[max(0, i - 1)])
    return 0.0


def speaking(who, T):
    return any(ln["who"] == who and ln["start"] - 0.05 <= T < ln["end"] + 0.1 for ln in TL["lines"])


def mouth(who, T, rest="smile"):
    if not speaking(who, T):
        return rest
    e = level(who, T)
    return "o" if e > 0.55 else "grin" if e > 0.28 else "flat"


def line_u(who, T, k=0):
    """Progress 0..1 through this speaker's k-th line in the shot containing T."""
    ls = [ln for ln in TL["lines"] if ln["who"] == who]
    ln = ls[k]
    return clamp((T - ln["start"]) / (ln["end"] - ln["start"]))


def gesture(who, T, amp=18):
    """Small hand movement while talking."""
    return amp * level(who, T) * math.sin(T * 9)


def nod(who, T):
    return -5 * level(who, T)


# ---------- shots ----------
def cabin_wide_bg(cv):
    C.cabin_bg(cv, "day", seats=(760, 1060, 1360, 1660))


def cabin_wide(cv, t, T):
    for x, k in ((760, 0), (1660, 1)):
        C.character(cv, x - 10, CF, h=500, face=-1, sit=True, arms=((70, 10), (80, 20)), mouth="smile",
                    wink=blink(t, 2.4, k), glasses=k == 0, scarf=False, coat=[(120, 80, 60), (90, 110, 80)][k])
    give = ease((t - 3.6) / 0.8) * (1 - ease((t - 6.0) / 0.6))
    o, head, r = C.cooper(cv, 1350, CF, h=540, face=-1, sit=True,
                          arms=((100 + 70 * give, 40 + 135 * give), (100, 40)), wink=blink(t))
    u = clamp(t / 3.2)
    legs, arms, bob = C.walk(t)
    moving = 0.01 < u < 0.99
    o2, h2, r2 = C.woman(cv, lerp(-140, 1000, ease(u)), 1010 + (bob if moving else 0), h=580, face=1,
                         legs=legs if moving else None, mouth="smile", wink=blink(t, 2.7, 0.3),
                         arms=(arms[0] if moving else (100 - 110 * give, 95 - 100 * give), arms[1] if moving else (85, 85)))
    if t > 3.6:  # the note goes from his hand to hers
        m = ease((t - 4.6) / 0.6)
        nx, ny = lerp(o[0][0], o2[0][0], m) if t < 5.2 else o2[0][0], lerp(o[0][1], o2[0][1], m) if t < 5.2 else o2[0][1]
        cv.rot_rect(nx, ny, 90, 58, -8, fill=(250, 248, 240), lw=4)
    s = pop(t, 0.8)
    if s:
        cv.rrect(1350 - 80 * s, 230 - 40 * s, 1350 + 80 * s, 230 + 40 * s, 12, fill=C.GOLD, w=4)
        C.text(cv, 1350, 232, "18C", 44 * s, color=C.OUT)


def cabin_two_bg(cv):
    C.cabin_bg(cv, "day", seats=(1240,))


def cabin_two(cv, t, T):
    shock_t = TL["lines"][3]["start"] - TL["shots"][1]["start"]
    shock = t > shock_t - 0.1
    cpk = speaking("COOPER", T)
    o, head, r = C.cooper(cv, 1240, CF + nod("COOPER", T), h=700, face=-1, sit=True,
                          arms=((150 + gesture("COOPER", T), 200 + gesture("COOPER", T)) if cpk else (100, 40), (100, 40)),
                          mouth=mouth("COOPER", T, "flat"), wink=blink(t, 2.9), brows="angry" if cpk else "neutral")
    cv.rrect(1250, CF - 170, 1420, CF - 70, 10, fill=(26, 26, 30), w=5)  # briefcase on his lap
    cv.arc(1335, CF - 172, 30, 180, 360, w=8, c=C.OUT)
    sx = 5 * math.sin(t * 45) if shock and t < shock_t + 0.8 else 0
    worried = t > TL["lines"][2]["start"] - TL["shots"][1]["start"] + 2.2
    arms = ((-120, -150), (-60, -100)) if shock else ((-20 + gesture("FLO", T), 10), (80, 40))
    o2, h2, r2 = C.woman(cv, 640 + sx, 1030 + breathe(t) + nod("FLO", T), h=740, face=1, arms=arms,
                         mouth=mouth("FLO", T, "o" if shock else "flat" if worried else "smile"), wink=blink(t, 2.4, 0.5),
                         brows="worried" if (worried or shock) else "raised", sweat=shock)
    if shock:
        f = clamp((t - shock_t) / 0.6)
        cv.rot_rect(o2[0][0] + 60, o2[0][1] + 200 * f, 90, 58, -8 + 120 * f, fill=(250, 248, 240), lw=4)
        cv.rect(0, 0, W, H, fill=(255, 40, 30, int(70 * (1 - f))), out=None)
    else:
        cv.rot_rect(o2[0][0] + 30, o2[0][1] - 10, 90, 58, -8, fill=(250, 248, 240), lw=4)


def cockpit_bg(cv):
    C.cockpit_bg(cv)


def cockpit(cv, t, T):
    turn = 1 if t > 0.9 else -1
    pk = speaking("PILOT", T)
    calm = line_u("PILOT", T) if pk else (1.0 if T > TL["lines"][5]["end"] else 0.0)
    parm = (-40 + gesture("PILOT", T), -10) if pk and calm > 0.45 else ((150, 190) if turn < 0 else (100, 60))
    C.pilot(cv, 820, 1060 + nod("PILOT", T), h=580, face=turn, sit=True, arms=((160, 180), parm),
            mouth=mouth("PILOT", T, "o" if 0.9 < t < 6.5 else "flat"), brows="raised" if not pk else "neutral",
            wink=blink(t, 2.6))
    u = ease(t / 0.9)
    fk = speaking("FLO", T)
    C.woman(cv, 1560 - 160 * u, 1040 + breathe(t) + nod("FLO", T), h=620, face=-1,
            arms=((100, 95), (-30 + gesture("FLO", T, 30), -60 + gesture("FLO", T, 30))) if fk else ((100, 95), (80, 70)),
            mouth=mouth("FLO", T, "flat"), brows="worried", wink=blink(t, 2.2), sweat=fk)
    fu = line_u("FLO", T, 2)
    for k, (lab, at, x) in enumerate((("$200,000", 0.55, 1140), ("4 PARACHUTES", 0.83, 1560))):
        s = pop(fu, at, 0.04) if fu < 1 or T < TL["lines"][5]["end"] else 0
        if s and T < TL["lines"][5]["end"]:
            cv.rrect(x - 200 * s, 150 - 46 * s, x + 200 * s, 150 + 46 * s, 16, fill=C.GOLD, w=4)
            C.text(cv, x, 152, lab, 44 * s, color=C.OUT)


def cabin_end_bg(cv):
    C.cabin_bg(cv, "dusk", seats=(860, 1300))


def cabin_end(cv, t, T):
    C.woman(cv, 860, CF, h=600, face=1, sit=True, arms=((60, 20), (80, 30)), mouth="flat", brows="worried",
            wink=blink(t, 2.5, 0.7), sweat=True)
    cv.glow(1300, 420, 260, (255, 60, 50), int(40 + 25 * math.sin(t * 4)))
    o, head, r = C.cooper(cv, 1300, CF + nod("COOPER", T), h=680, face=-1, sit=True, sunglasses=True,
                          arms=((150 + gesture("COOPER", T), 195 + gesture("COOPER", T)), (100, 40)),
                          mouth=mouth("COOPER", T, "flat"), brows="angry")


def night_jump_bg(cv):
    C.storm_bg(cv)


def night_jump(cv, t, T):
    C.rain(cv, t, n=70)
    C.flash(cv, t, every=2.6, off=0.4)
    x = lerp(1500, 700, t / 5.0)
    C.jet(cv, x, 330, s=0.42, face=-1, night=True, stairs=1.0)
    if t > 1.0:
        f = t - 1.0
        jx, jy = x + 230 + 40 * f, 400 + 150 * f
        if f > 1.6:
            C.canopy(cv, jx, jy - 75, s=0.35)
        C.tiny_jumper(cv, jx, jy, s=0.9)
    s = pop(t, 3.0)
    if s:
        C.text(cv, 960, 760, "VANISHED", 120 * s, color=C.GOLD, stroke=8)


SHOTS = {k: (globals()[k + "_bg"], globals()[k]) for k in ("cabin_wide", "cabin_two", "cockpit", "cabin_end", "night_jump")}


def shot_at(T):
    for i, s in enumerate(TL["shots"]):
        if T < s["end"] or i == len(TL["shots"]) - 1:
            return i, s


_bases = {}


def frame(T):
    i, s = shot_at(T)
    bgf, act = SHOTS[s["key"]]
    if i not in _bases:
        cv = C.Canvas()
        bgf(cv)
        cv.vignette(0.45)
        _bases[i] = cv.img.copy()
    cv = C.Canvas.__new__(C.Canvas)
    cv.img = _bases[i].copy()
    cv.d = ImageDraw.Draw(cv.img, "RGBA")
    t = T - s["start"]
    act(cv, t, T)
    if t < 0.2:  # short dip at every cut
        cv.rect(0, 0, W, H, fill=(0, 0, 0, int(255 * (1 - t / 0.2))), out=None)
    return cv.img.convert("RGB").resize((W, H), Image.BOX)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "still":
        frame(float(a[1])).resize((W // 2, H // 2)).save(a[2])
    else:
        n = int(round(TL["total"] * FPS))
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                               "-r", str(FPS), "-i", "-", "-vf", f"fade=out:st={TL['total'] - 0.6}:d=0.6,format=yuv420p",
                               "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", a[1]], stdin=subprocess.PIPE)
        for k in range(n):
            ff.stdin.write(frame(k / FPS).tobytes())
            if k % 150 == 0:
                print(k, "/", n, flush=True)
        ff.stdin.close()
        ff.wait()
