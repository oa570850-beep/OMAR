"""Brand images of the English channel "The Stick Files" (YouTube, TikTok, Instagram).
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
import lib  # noqa: E402
from lib import E, character, text, rays, room, VIEWER, GOLD, PAPER  # noqa: E402

NAME = "THE STICK FILES"
TAG = "Unbelievable true stories, told in stick figures"
LUSTIG = dict(glasses=False, scarf=False, mustache=True, tophat=True, coat=(46, 44, 56), long_coat=True)
COP = dict(glasses=False, scarf=False, coat=(40, 60, 110))
RED = (210, 40, 50)


def canvas(w, h):
    E.W, E.H = w, h
    lib.W, lib.H = w, h
    return E.Canvas()


def save(cv, name, size):
    cv.img.convert("RGB").resize(size, Image.LANCZOS).save(os.path.join(DIR, name))
    print(name)


def mascot(cv, cx, cy, r, mouth="grin"):
    """Sami's head (the mascot) at a given centre and radius."""
    h = r / 0.16
    return character(cv, cx, cy + 0.835 * h, h=h, face=0, arms=((100, 95), (80, 85)), brows="raised", mouth=mouth, **VIEWER)


def case_folder(cv, x0, y0, x1, y1, label="TOP SECRET", size=60):
    cv.poly([(x0, y0 + 40), (x0 + 0.3 * (x1 - x0), y0 + 40), (x0 + 0.36 * (x1 - x0), y0), (x0 + 0.62 * (x1 - x0), y0),
             (x0 + 0.68 * (x1 - x0), y0 + 40), (x1, y0 + 40), (x1, y1), (x0, y1)], fill=(196, 160, 96), w=6)
    cv.rect(x0, y0 + 80, x1, y1, fill=(226, 192, 124), w=6)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + 40
    w = size * (len(label) * 0.62 + 1.2)
    cv.rrect(cx - w / 2, cy - size * 0.8, cx + w / 2, cy + size * 0.8, 10, fill=(210, 40, 50, 40), out=RED, w=8)
    text(cv, cx, cy + 3, label, size, color=RED)


def logo():
    cv = canvas(800, 800)
    cv.vgrad((0, 0, 800, 800), (30, 36, 64), (12, 14, 26))
    rays(cv, 400, 430, color=(255, 210, 140, 22), n=18)
    cv.glow(400, 420, 420, (255, 190, 110), 140)
    mascot(cv, 400, 330, 200)
    case_folder(cv, 110, 540, 690, 770, label="CASE FILE", size=62)
    E.Canvas.vignette(cv, 0.4)
    save(cv, "logo.png", (800, 800))


def banner():
    cv = canvas(2560, 1440)
    room(cv, floor_y=1080, seed=5, wall0=(36, 40, 66), wall1=(70, 66, 96), floor0=(90, 74, 66), floor1=(50, 40, 38))
    cv.glow(1280, 700, 900, (255, 200, 120), 110)
    # story characters on the sides (outside the desktop safe area, visible on TV)
    character(cv, 300, 1340, h=780, face=1, arms=((-150, -100), (80, 85)), mouth="grin", wink=True, **LUSTIG)
    _, (hx, hy), r = character(cv, 2270, 1340, h=760, face=-1, arms=((100, 95), (80, 85)), mouth="o", brows="raised", **COP)
    cv.rrect(hx - 1.05 * r, hy - 1.25 * r, hx + 1.05 * r, hy - 0.55 * r, 0.3 * r, fill=COP["coat"], w=5)  # police cap
    cv.rect(hx - 1.25 * r, hy - 0.7 * r, hx + 1.25 * r, hy - 0.5 * r, fill=(25, 30, 50), w=4)
    cv.circle(hx, hy - 0.92 * r, 0.18 * r, fill=GOLD, w=3)
    # magnifier and diamond as small story props
    cv.circle(700, 300, 70, fill=(200, 230, 255, 120), w=10)
    cv.line([(750, 350), (830, 430)], w=22, c=(90, 60, 40))
    cv.poly([(1790, 280), (1830, 240), (1890, 240), (1930, 280), (1860, 360)], fill=(170, 230, 255), w=6)
    # safe area: x 507..2053, y 508..931
    cv.rrect(560, 520, 2000, 920, 40, fill=(12, 12, 20, 180), out=None)
    text(cv, 1280, 660, NAME, 150, color=GOLD, stroke=8)
    text(cv, 1280, 820, TAG, 62, color=PAPER, stroke=4)
    save(cv, "banner.png", (2560, 1440))


def watermark():
    cv = canvas(300, 300)
    cv.circle(150, 150, 140, fill=RED, out=(255, 255, 255), w=10)
    mascot(cv, 150, 165, 80, mouth="smile")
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
