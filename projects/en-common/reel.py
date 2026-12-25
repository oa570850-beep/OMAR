"""Shared animation code for the dialogue reels: motion helpers, lip sync and the frame renderer.
A project's anim.py defines SCENES = {key: (background, actors)} and calls reel.run(SCENES, M)."""
import json
import math
import os
import subprocess
import sys

from PIL import ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "en-long-common"))
import dialog as Dg  # noqa: E402

FPS = 30


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def walk(t, rate=1.6, amp=24, arm=22):
    ph = t * 2 * math.pi * rate
    s = math.sin(ph)
    l1, l2 = 90 - amp * s, 90 + amp * s
    legs = ((l1, l1 + max(0, 30 * math.sin(ph + 1.2))), (l2, l2 + max(0, 30 * math.sin(ph + math.pi + 1.2))))
    arms = ((90 + arm * s, 80 + arm * s), (90 - arm * s, 80 - arm * s))
    return legs, arms, -10 * abs(math.cos(ph))


def breathe(t, k=0.0):
    return 4 * math.sin(t * 2.2 + k)


def person(L, cv, who, x, gy, h, face, t, look_=None, arms=((80, 95), (100, 85)), rest="smile", talk=True, **kw):
    """A character whose mouth follows this speaker's voice; while talking it nods and moves one hand."""
    kw = dict(look_ or {}, **kw)
    kw.setdefault("wink", ((t + (len(who or "x") % 7) * 0.33) % 2.7) < 0.12)
    mouth = kw.pop("mouth", rest)
    arms = [list(a) for a in arms]
    if who and Dg.speaking(who, t):
        mouth = Dg.mouth(who, t, mouth)
        gy += Dg.nod(who, t, 9)
        j = 1 if face >= 0 else 0
        if talk and math.sin(math.radians(arms[j][0])) > 0.6:  # a relaxed arm comes up to explain
            goal = (45, -15) if j == 1 else (135, 195)
            r = ease((t - min(l["start"] for l in Dg.lines(who) if l["end"] + 0.1 > t)) / 0.3)
            arms[j] = [arms[j][0] + (goal[0] - arms[j][0]) * r,
                       arms[j][1] + (goal[1] - arms[j][1]) * r + 22 * math.sin(t * 7) * r]
    return L.character(cv, x, gy, h=h, face=face, arms=arms, mouth=mouth, **kw)


def run(SCENES, M, L, proj, vig=None):
    """python3 anim.py N DUR OUT [--fade-in] [--fade-out]   |   python3 anim.py still N T OUT"""
    vig = vig or {}

    def canvas(key):
        bgf, act = SCENES[key]
        cv = L.Canvas()
        bgf(cv)
        cv.vignette(vig.get(key, 0.45))
        return cv, act

    def frame(cv, base, act, t, dur):
        cv.img = base.copy()
        cv.d = ImageDraw.Draw(cv.img, "RGBA")
        act(cv, t, dur)
        return cv.img.convert("RGB").resize((L.W, L.H))

    a = sys.argv[1:]
    if a[0] == "still":
        n, t = int(a[1]), float(a[2])
        Dg.load(proj, n)
        tl = os.path.join(proj, "timeline.json")
        dur = json.load(open(tl))["durations"][n - 1] if os.path.exists(tl) else 8.0
        cv, act = canvas(M.S[n - 1][3])
        frame(cv, cv.img.copy(), act, t, dur).save(a[3])
        return
    n, dur, out = int(a[0]), float(a[1]), a[2]
    Dg.load(proj, n)
    cv, act = canvas(M.S[n - 1][3])
    base = cv.img.copy()
    vf = "format=yuv420p"
    if "--fade-in" in a:
        vf = "fade=in:st=0:d=0.3," + vf
    if "--fade-out" in a:
        vf = f"fade=out:st={dur - 0.5}:d=0.5," + vf
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{L.W}x{L.H}",
                           "-r", str(FPS), "-i", "-", "-vf", vf, "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
                           "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    N = int(round(dur * FPS))
    for i in range(N):
        t = i / FPS
        im = frame(cv, base, act, t, dur)
        z = 1.0 + 0.06 * i / N   # slow push-in, like a camera
        w, h = L.W / z, L.H / z
        im = im.resize((L.W, L.H), 2, box=((L.W - w) / 2, (L.H - h) / 2, (L.W + w) / 2, (L.H + h) / 2))
        ff.stdin.write(im.tobytes())
    ff.stdin.close()
    assert ff.wait() == 0


def follow_stuff(cv, t, en):
    """Subscribe button and bell for the follow line."""
    en.subscribe_btn(cv, 470, 520, 1 + 0.05 * math.sin(t * 7.5))
    en.bell(cv, 900, 520, s=1.1, swing=18 * math.sin(t * 9) * (0.5 + 0.5 * math.sin(t * 1.3)))


def comments(cv, t, L, y=700):
    for (x, yy, f), k in zip(((230, y, (250, 248, 240)), (850, y + 60, (220, 240, 255))), (0, 1)):
        L.comment_bubble(cv, x, yy, w=300, h=120, fill=f)
        for j in range(3):
            up = 10 * max(0, math.sin(t * 6 - j * 0.9 - k))
            cv.circle(x - 60 + j * 60, yy - up, 14, fill=(120, 120, 130), out=None)
