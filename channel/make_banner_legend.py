"""Cinematic 2560x1440 banner: nebula, light portal, 3D gold title, story world silhouettes.
Important content stays in the desktop strip y 508..931; title inside x 507..2053."""
import math
import os
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import make_brand as B

W, H = 2560, 1440
FONT = "/usr/share/fonts/truetype/noto/NotoKufiArabic-Bold.ttf"
rs = np.random.default_rng(11)
rnd = random.Random(5)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)


def noise(scale):
    a = rs.random((H // scale + 2, W // scale + 2)).astype(np.float32)
    return np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 255


def add(img, color, amount):
    """Screen-blend a colored light given by a 0..1 map."""
    a = np.clip(amount, 0, 1)[..., None]
    return 255 - (255 - img) * (1 - a * np.array(color, np.float32) / 255)


def glow(cx, cy, rx, ry):
    return np.exp(-(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2))


# ---------- sky ----------
img = np.zeros((H, W, 3), np.float32) + (10, 5, 34)
cloud = (noise(320) * .55 + noise(140) * .3 + noise(60) * .15)
img = add(img, (130, 40, 200), np.clip(cloud - .38, 0, 1) * 1.7 * glow(900, 620, 1500, 760))
cloud2 = (noise(260) * .6 + noise(90) * .4)
img = add(img, (20, 150, 230), np.clip(cloud2 - .45, 0, 1) * 2.0 * glow(330, 760, 800, 560))
img = add(img, (255, 80, 120), np.clip(cloud2 - .42, 0, 1) * 1.8 * glow(2230, 700, 800, 560))
# portal of light behind the title
ang = np.arctan2(yy - 700, xx - 1280)
rays = (np.clip(np.sin(ang * 22) * .5 + np.sin(ang * 37 + 1.7) * .5, 0, 1)) ** 2
img = add(img, (255, 190, 90), rays * glow(1280, 700, 900, 620) * .55)
img = add(img, (255, 150, 60), glow(1280, 720, 760, 330) * .75)
img = add(img, (255, 240, 200), glow(1280, 720, 330, 150) * .6)

base = Image.fromarray(img.clip(0, 255).astype(np.uint8)).convert("RGBA")


def layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def put(lay, blur=0):
    global base
    if blur:
        lay = lay.filter(ImageFilter.GaussianBlur(blur))
    base = Image.alpha_composite(base, lay)


# stars
st = layer(); d = ImageDraw.Draw(st)
for _ in range(1100):
    x, y = rnd.randrange(W), rnd.randrange(H)
    r = rnd.choice((1, 1, 1, 2, 2, 3))
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 240, 220, rnd.randrange(110, 255)))
put(st)

# orbit rings around the portal
ring = layer(); d = ImageDraw.Draw(ring)
for rx, ry, a in ((900, 300, 120), (1080, 390, 70)):
    d.ellipse([1280 - rx, 720 - ry, 1280 + rx, 720 + ry], outline=(255, 215, 130, a), width=5)
put(ring.filter(ImageFilter.GaussianBlur(7))); put(ring)

# story world on the horizon: pyramids, palace domes, castle, ship
SIL = (16, 6, 36, 255)
s = layer(); d = ImageDraw.Draw(s)
G = 935
d.polygon([(470, G), (590, 820), (710, G)], fill=SIL)
d.polygon([(640, G), (720, 862), (800, G)], fill=SIL)
for x, w, h in ((1850, 60, 110), (1935, 85, 80), (2040, 50, 140)):   # domes and towers
    d.rectangle([x - w / 2, G - h, x + w / 2, G], fill=SIL)
    d.pieslice([x - w / 2, G - h - w / 2, x + w / 2, G - h + w / 2], 180, 360, fill=SIL)
    d.line([(x, G - h - w / 2), (x, G - h - w / 2 - 26)], fill=SIL, width=6)
d.rectangle([0, G - 6, W, H], fill=SIL)
for x in range(0, W, 180):
    d.ellipse([x - 160, G - 26 - rnd.randrange(16), x + 160, G + 120], fill=SIL)
put(s)
rim = s.filter(ImageFilter.GaussianBlur(14))
glowline = Image.new("RGBA", (W, H), (255, 120, 150, 0)); glowline.putalpha(rim.getchannel("A").point(lambda v: v // 3))
base = Image.alpha_composite(Image.alpha_composite(base, glowline), s)


# ---------- characters and glowing brains ----------
def sprite(fn, size=700):
    """Draw with the channel's library on black and on white to recover a transparent sprite."""
    out = []
    for bg in ((0, 0, 0), (255, 255, 255)):
        cv = B.canvas(size, size)
        ImageDraw.Draw(cv.img).rectangle([0, 0, cv.img.width, cv.img.height], fill=bg)
        fn(cv)
        out.append(np.asarray(cv.img.convert("RGB").resize((size, size), Image.LANCZOS), np.float32))
    a = np.clip(255 - (out[1] - out[0]).mean(axis=2), 0, 255)
    rgb = np.clip(out[0] / np.maximum(a[..., None] / 255, 1e-3), 0, 255)
    return Image.fromarray(np.dstack([rgb, a]).astype(np.uint8), "RGBA")


def place(spr, cx, cy, halo, blur=26):
    lay = layer()
    lay.alpha_composite(spr, (int(cx - spr.width / 2), int(cy - spr.height / 2)))
    h = Image.new("RGBA", (W, H), halo + (0,))
    h.putalpha(lay.getchannel("A").filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(blur)))
    put(h); put(h); put(lay)


hero = sprite(lambda cv: B.mascot(cv, 350, 260, 140, mouth="grin"))
fade = np.asarray(hero).copy()
ramp = np.clip((620 - np.arange(700)) / 120, 0, 1)[:, None]
fade[..., 3] = (fade[..., 3] * ramp).astype(np.uint8)
hero = Image.fromarray(fade, "RGBA")
place(hero, 300, 730 + 90, (60, 200, 255))
place(hero.transpose(Image.FLIP_LEFT_RIGHT), 2260, 730 + 90, (255, 170, 60))


def brain_spr(s):
    return sprite(lambda cv: B.brain(cv, 350, 350, s=s, glow=(0, 0, 0)))


place(brain_spr(.26), 545, 585, (255, 90, 190), 30)
place(brain_spr(.22), 2030, 590, (255, 200, 60), 30)


# ---------- gold title ----------
def mask(text, size, cx, cy):
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).text((cx, cy), text, font=ImageFont.truetype(FONT, size), anchor="mm", fill=255,
                           direction="rtl", language="ar")
    return m


def solid(color, m):
    lay = Image.new("RGBA", (W, H), color + (0,))
    lay.putalpha(m)
    return lay


m = mask(B.NAME, 200, 1280, 655)
fat = m.filter(ImageFilter.MaxFilter(23))
put(solid((0, 0, 0), fat), 22)
put(solid((255, 140, 20), fat), 34)
for k in range(22, 0, -1):   # 3D extrusion
    put(solid((95 + (22 - k) * 3, 42 + (22 - k), 6), Image.fromarray(np.roll(np.asarray(fat), k, axis=0))))
put(solid((70, 24, 4), fat))
box = m.getbbox()
t = np.clip((yy - box[1]) / (box[3] - box[1]), 0, 1)
stops = [0, .35, .52, .6, 1]
cols = [(255, 253, 220), (255, 218, 70), (214, 130, 10), (255, 196, 40), (255, 240, 150)]
grad = np.dstack([np.interp(t, stops, [c[i] for c in cols]) for i in range(3)]).astype(np.uint8)
gold = Image.fromarray(grad).convert("RGBA"); gold.putalpha(m)
put(gold)
hi = np.clip(np.asarray(m, np.int16) - np.roll(np.asarray(m, np.int16), 6, axis=0), 0, 255).astype(np.uint8)
put(solid((255, 255, 255), Image.fromarray(hi)))

# tagline on a ribbon
r = layer(); d = ImageDraw.Draw(r)
d.rounded_rectangle([660, 822, 1900, 924], 51, fill=(22, 6, 50, 225), outline=(255, 205, 70, 255), width=6)
put(r)
put(solid((0, 0, 0), mask(B.TAG, 56, 1282, 872)), 3)
put(solid((255, 255, 255), mask(B.TAG, 56, 1280, 868)))


def spark(x, y, R):
    lay = layer(); d = ImageDraw.Draw(lay)
    d.polygon([(x, y - R), (x + R * .12, y - R * .12), (x + R, y), (x + R * .12, y + R * .12), (x, y + R),
               (x - R * .12, y + R * .12), (x - R, y), (x - R * .12, y - R * .12)], fill=(255, 250, 225, 255))
    put(lay, 9); put(lay)


for a in ((855, 565, 46), (1700, 735, 34), (1560, 545, 26), (760, 775, 24), (1850, 540, 30), (1010, 515, 16)):
    spark(*a)

# vignette
v = 1 - np.clip(((xx - 1280) / 1750) ** 2 + ((yy - 720) / 1050) ** 2, 0, 1) * .55
out = (np.asarray(base.convert("RGB"), np.float32) * v[..., None]).clip(0, 255).astype(np.uint8)
Image.fromarray(out).save(os.path.join(B.DIR, "banner_legend.png"))
Image.fromarray(out[508:931]).resize((1600, 264), Image.LANCZOS).save("/tmp/claude-0/s/485598360602/scratchpad/leg_strip.png")
