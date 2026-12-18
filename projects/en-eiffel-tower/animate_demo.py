"""Character animation demo: Lustig walks in, stops, waves and talks (frame by frame).
python3 animate_demo.py  ->  anim_demo.mp4 (1080x1920, 30 fps)"""
import math
import os
import subprocess
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
from multiprocessing import Pool  # noqa: E402

from PIL import Image, ImageDraw  # noqa: E402

import scenes as SC  # noqa: E402
from lib import *  # noqa: E402,F401

FPS, DUR = 30, 6.0
N = int(FPS * DUR)
GY, H_ = 1830, 1000


def background():
    cv = Canvas()
    day_sky(cv, ground=FLOOR, sun=(200, 260))
    SC.eiffel(cv, 760, FLOOR + 20, 980)
    cv.vignette(0.5)
    return cv.img.copy()


BG = None


def pose(t):
    """Position and joint angles at time t (s)."""
    walk_end = 2.6
    if t < walk_end:  # walk cycle: legs and arms swing in opposite phase, body bobs
        x = -150 + (330 + 150) * (t / walk_end)
        ph = t * 2 * math.pi * 1.6
        s = math.sin(ph)
        l1 = 90 - 26 * s
        l2 = 90 + 26 * s
        legs = ((l1, l1 + max(0, 30 * math.sin(ph + 1.2))), (l2, l2 + max(0, 30 * math.sin(ph + math.pi + 1.2))))
        arms = ((90 + 22 * s, 80 + 22 * s), (90 - 22 * s, 80 - 22 * s))
        bob = -10 * abs(math.cos(ph))
        return dict(x=x, gy=GY + bob, face=1, legs=legs, arms=arms, mouth="smile", brows="neutral", wink=False)
    u = t - walk_end  # stop, turn to the viewer, wave and talk
    wave = -100 + 28 * math.sin(u * 2 * math.pi * 2.2)
    rise = min(1.0, u / 0.35)
    up = 90 + (-150 - 90) * rise
    fa = 85 + (wave - 85) * rise
    talk = ["grin", "o", "smile", "o", "grin", "smile"][int(u * 8) % 6]
    blink = (u % 1.7) < 0.12
    return dict(x=330, gy=GY, face=0, legs=None, arms=((up, fa), (80, 85)), mouth=talk, brows="raised", wink=blink)


def frame(n):
    global BG
    if BG is None:
        BG = background()
    p = pose(n / FPS)
    cv = Canvas.__new__(Canvas)
    cv.img = BG.copy()
    cv.d = ImageDraw.Draw(cv.img, "RGBA")
    character(cv, p["x"], p["gy"], h=H_, face=p["face"], arms=p["arms"], legs=p["legs"],
              mouth=p["mouth"], brows=p["brows"], wink=p["wink"], **SC.LUSTIG)
    return cv.img.convert("RGB").resize((W, H), Image.LANCZOS).tobytes()


if __name__ == "__main__":
    out = os.path.join(DIR, "anim_demo.mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", out],
                          stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for b in pool.imap(frame, range(N), chunksize=6):
            ff.stdin.write(b)
    ff.stdin.close()
    ff.wait()
    print(out)
