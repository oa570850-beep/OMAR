"""Brand images of the English channel "Tales & Adventures" (YouTube, TikTok, Instagram).
Deep navy and gold; mascot: Sketch the explorer-storyteller (coat, fedora, magnifier), with compass and treasure map.
Output (in this folder):
- logo.png      800x800   profile picture for all platforms (cropped to a circle)
- banner.png    2560x1440 YouTube banner (text inside the 1546x423 safe area in the middle)
- watermark.png 150x150   YouTube subscribe watermark
"""
import os
import sys

from PIL import Image, ImageDraw

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(DIR, "..", "projects", "sleep-story"))
sys.path.insert(0, os.path.join(DIR, "..", "projects", "en-common"))
import lib  # noqa: E402
from lib import E, character, text  # noqa: E402
import en  # noqa: E402

en.use(lib)
NAME = "TALES & ADVENTURES"
TAG = "Wild true stories from history, animated"
LUSTIG = dict(glasses=False, scarf=False, mustache=True, tophat=True, coat=(46, 44, 56), long_coat=True)


def canvas(w, h):
    E.W, E.H = w, h
    lib.W, lib.H = w, h
    return E.Canvas()


def save(cv, name, size):
    cv.img.convert("RGB").resize(size, Image.LANCZOS).save(os.path.join(DIR, name))
    print(name)


def head_only(cv, cx, cy, r, mouth="grin", wink=False):
    """Sketch's head and shoulders at a given head centre and radius."""
    h = r / 0.16
    o, head, rr = en.detective(cv, cx, cy + 0.835 * h, h=h, face=0, arms=((100, 95), (80, 85)), brows="raised", mouth=mouth, wink=wink)
    return head, rr


def logo():
    cv = canvas(800, 800)
    cv.vgrad((0, 0, 800, 800), en.NOIR1, en.NOIR0)
    cv.glow(400, 420, 380, (255, 220, 140), 120)
    cv.circle(400, 400, 360, fill=None, out=en.YELLOW, w=26)
    head_only(cv, 400, 430, 190, wink=True)
    en.compass(cv, 610, 600, r=95, ang=35)
    en.tape(cv, 400, 735, 1100, 6, height=80, W=800)
    E.Canvas.vignette(cv, 0.35)
    save(cv, "logo.png", (800, 800))


def banner():
    cv = canvas(2560, 1440)
    cv.vgrad((0, 0, 2560, 1080), en.NOIR0, en.NOIR1)
    for k in range(10):  # window-blind shadows
        y = 160 + k * 80
        cv.poly([(500, y), (2060, y - 90), (2060, y - 55), (500, y + 35)], fill=(255, 240, 200, 16), out=None)
    cv.vgrad((0, 1080, 2560, 1440), (60, 52, 48), (28, 24, 24))
    cv.glow(1280, 700, 900, (255, 210, 130), 100)
    # characters on the sides (outside the desktop safe area, visible on TV)
    o, _, _ = en.detective(cv, 300, 1360, h=800, face=1, arms=((100, 95), (10, -40)), mouth="grin", brows="raised")
    en.hand_magnifier(cv, o[1], s=0.9, ang=110)
    character(cv, 2260, 1360, h=780, face=-1, arms=((100, 95), (-30, -60)), mouth="grin", wink=True, **LUSTIG)
    en.tape(cv, 300, 120, 1300, -12, W=2560)
    en.tape(cv, 2300, 140, 1300, 12, W=2560)
    en.treasure_map(cv, 640, 990, 1040, 1230)
    en.compass(cv, 1880, 1110, r=110, ang=40)
    # safe area: x 507..2053, y 508..931
    cv.rrect(600, 530, 1960, 910, 30, fill=en.YELLOW, out=en.INK, w=10)
    text(cv, 1280, 665, NAME, 112, color=en.INK)
    text(cv, 1280, 815, TAG, 62, color=en.INK)
    save(cv, "banner.png", (2560, 1440))


def watermark():
    cv = canvas(300, 300)
    cv.circle(150, 150, 140, fill=en.YELLOW, out=en.INK, w=10)
    head_only(cv, 150, 175, 72, mouth="smile")
    img = cv.img.resize((150, 150), Image.LANCZOS).convert("RGBA")
    mask = Image.new("L", (600, 600), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, 599, 599], fill=255)
    img.putalpha(mask.resize((150, 150), Image.LANCZOS))
    img.save(os.path.join(DIR, "watermark.png"))
    print("watermark.png")


if __name__ == "__main__":
    logo()
    banner()
    watermark()
