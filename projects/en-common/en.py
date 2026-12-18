"""Shared look of the English channel "Tales & Adventures" (deep navy + gold).
The narrator mascot is Sketch, the explorer-storyteller: tan coat, fedora, magnifying glass.
Works with any project's drawing library: call use(lib_module) first."""
import math
import os

from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
YELLOW = (255, 196, 40)
INK = (20, 20, 24)
NOIR0, NOIR1 = (16, 28, 42), (40, 62, 82)
DET = dict(glasses=False, scarf=False, coat=(186, 148, 96), long_coat=True)
HAT = (58, 50, 46)
L = None  # drawing library (character, text, …)


def use(lib):
    global L
    L = lib


def fedora(cv, head, r, color=HAT, tilt=0.0):
    hx, hy = head
    hy -= tilt * r
    cv.ell(hx, hy - 0.82 * r, 1.42 * r, 0.24 * r, fill=color, w=4)
    crown = [(hx - 0.78 * r, hy - 0.86 * r), (hx - 0.66 * r, hy - 1.62 * r), (hx - 0.2 * r, hy - 1.72 * r), (hx, hy - 1.58 * r),
             (hx + 0.2 * r, hy - 1.72 * r), (hx + 0.66 * r, hy - 1.62 * r), (hx + 0.78 * r, hy - 0.86 * r)]
    cv.poly(crown, fill=color, w=4)
    cv.poly([(hx - 0.76 * r, hy - 0.9 * r), (hx - 0.72 * r, hy - 1.1 * r), (hx + 0.72 * r, hy - 1.1 * r), (hx + 0.76 * r, hy - 0.9 * r)],
            fill=INK, out=None)


def magnifier(cv, x, y, s=1.0, ang=50):
    hx, hy = x + 95 * s * math.cos(math.radians(ang)), y + 95 * s * math.sin(math.radians(ang))
    ex, ey = x + 190 * s * math.cos(math.radians(ang)), y + 190 * s * math.sin(math.radians(ang))
    cv.line([(hx, hy), (ex, ey)], w=20 * s, c=(110, 70, 40))
    cv.circle(x, y, 80 * s, fill=(200, 230, 255, 90), out=(60, 60, 66), w=12 * s)
    cv.arc(x - 18 * s, y - 18 * s, 44 * s, 200, 270, w=7 * s, c=(255, 255, 255))


def hand_magnifier(cv, hand, s=1.0, ang=120):
    """Magnifier whose handle ends in the given hand."""
    a = math.radians(ang)
    magnifier(cv, hand[0] - 175 * s * math.cos(a), hand[1] - 175 * s * math.sin(a), s=s, ang=ang)


def compass(cv, x, y, r=90, ang=20):
    cv.circle(x, y, r, fill=(210, 170, 90), out=INK, w=6)
    cv.circle(x, y, r * 0.8, fill=(250, 240, 210), out=INK, w=4)
    for a in range(0, 360, 90):
        cv.line([(x + r * 0.62 * math.cos(math.radians(a)), y + r * 0.62 * math.sin(math.radians(a))),
                 (x + r * 0.75 * math.cos(math.radians(a)), y + r * 0.75 * math.sin(math.radians(a)))], w=4, c=INK)
    a = math.radians(ang - 90)
    tip = (x + r * 0.6 * math.cos(a), y + r * 0.6 * math.sin(a))
    tail = (x - r * 0.6 * math.cos(a), y - r * 0.6 * math.sin(a))
    side = (math.cos(a + math.pi / 2) * r * 0.14, math.sin(a + math.pi / 2) * r * 0.14)
    cv.poly([tip, (x + side[0], y + side[1]), (x - side[0], y - side[1])], fill=(210, 50, 50), out=None)
    cv.poly([tail, (x + side[0], y + side[1]), (x - side[0], y - side[1])], fill=(60, 60, 70), out=None)
    cv.circle(x, y, r * 0.08, fill=INK, out=None)


def treasure_map(cv, x0, y0, x1, y1):
    cv.rect(x0, y0, x1, y1, fill=(236, 214, 160), out=INK, w=6)
    cv.ell(x0, (y0 + y1) / 2, 26, (y1 - y0) / 2, fill=(214, 186, 128), out=INK, w=5)
    cv.ell(x1, (y0 + y1) / 2, 26, (y1 - y0) / 2, fill=(214, 186, 128), out=INK, w=5)
    w, h = x1 - x0, y1 - y0
    pts = [(x0 + w * t, y0 + h * (0.55 - 0.28 * math.sin(t * 5))) for t in [i / 12 for i in range(1, 11)]]
    for a, b in zip(pts[::2], pts[1::2]):
        cv.line([a, b], w=5, c=(170, 60, 40))
    ex, ey = x0 + w * 0.86, y0 + h * 0.32
    cv.line([(ex - 22, ey - 22), (ex + 22, ey + 22)], w=9, c=(200, 40, 40))
    cv.line([(ex - 22, ey + 22), (ex + 22, ey - 22)], w=9, c=(200, 40, 40))


def detective(cv, x, gy, h=900, face=0, hat_tilt=0.0, **kw):
    kw.setdefault("mouth", "smile")
    o, head, r = L.character(cv, x, gy, h=h, face=face, **dict(DET, **kw))
    fedora(cv, head, r, tilt=hat_tilt)
    return o, head, r


def tape(cv, cx, cy, length, ang, text="TALES & ADVENTURES  •  ", height=90, W=1080):
    """Gold ribbon across the frame (rotated band with repeated text)."""
    S = cv.img.width / W
    w, h = int(length * S), int(height * S)
    band = Image.new("RGBA", (w, h), YELLOW + (255,))
    d = ImageDraw.Draw(band)
    d.rectangle([0, 0, w - 1, int(6 * S)], fill=INK)
    d.rectangle([0, h - int(6 * S), w - 1, h - 1], fill=INK)
    f = ImageFont.truetype(FONT, int(height * 0.5 * S))
    x = 0
    while x < w:
        d.text((x, h / 2), text, font=f, fill=INK, anchor="lm")
        x += d.textlength(text, font=f)
    band = band.rotate(ang, expand=True, resample=Image.BICUBIC)
    cv.img.alpha_composite(band, (int(cx * S - band.width / 2), int(cy * S - band.height / 2))) if cv.img.mode == "RGBA" else \
        cv.img.paste(band, (int(cx * S - band.width / 2), int(cy * S - band.height / 2)), band)


def noir_room(cv, floor_y=1450, W=1080, H=1920):
    cv.vgrad((0, 0, W, floor_y), NOIR0, NOIR1)
    for k in range(9):  # window-blind shadows
        y = 260 + k * 70
        cv.poly([(W * 0.15, y), (W * 0.85, y - 60), (W * 0.85, y - 30), (W * 0.15, y + 30)], fill=(255, 240, 200, 18), out=None)
    cv.vgrad((0, floor_y, W, H), (60, 52, 48), (28, 24, 24))
    cv.line([(0, floor_y), (W, floor_y)], w=8, c=(20, 18, 18))
    cv.glow(540, 700, 620, (255, 220, 150), 90)


def subscribe_btn(cv, x, y, s=1.0):
    cv.rrect(x - 300 * s, y - 80 * s, x + 300 * s, y + 80 * s, 24 * s, fill=YELLOW, out=INK, w=8 * s)
    L.text(cv, x, y + 2 * s, "SUBSCRIBE", 74 * s, color=INK)


def bell(cv, x, y, s=1.0, swing=0.0):
    a = math.radians(swing)
    pts = [(-60, 40), (-48, -30), (-28, -62), (0, -72), (28, -62), (48, -30), (60, 40)]
    rot = [(x + px * s * math.cos(a) - py * s * math.sin(a), y + px * s * math.sin(a) + py * s * math.cos(a)) for px, py in pts]
    cv.poly(rot, fill=YELLOW, out=INK, w=6 * s)
    cv.circle(x - 50 * s * math.sin(a), y + 52 * s, 14 * s, fill=YELLOW, out=INK, w=5 * s)


# ---------- the follow / subscribe scene ----------
def follow_bg(cv, seed=1):
    noir_room(cv)
    tape(cv, 540, 170, 1500, 8)


def follow_act(cv, t=0.0, d=1.0, talking=True):
    """Sketch tips his hat and points to the subscribe button; it pulses, the bell rings."""
    tip = 0.25 * max(0.0, math.sin(t * 2 * math.pi * 0.7))
    mouth = ["grin", "o", "smile", "o", "grin", "smile"][int(t * 8) % 6] if talking and t < d - 1.0 else "grin"
    blink = (t % 2.3) < 0.12
    o, _, _ = detective(cv, 540, 1800 + 4 * math.sin(t * 2.2), h=1000, face=0, hat_tilt=tip,
                        arms=((-120 + 10 * math.sin(t * 3), -150), (40, -30)), mouth=mouth, brows="raised", wink=blink)
    hand_magnifier(cv, o[1], s=0.9)
    s = 1 + 0.05 * math.sin(t * 2 * math.pi * 1.2)
    subscribe_btn(cv, 470, 520, s)
    bell(cv, 900, 520, s=1.1, swing=18 * math.sin(t * 9) * (0.5 + 0.5 * math.sin(t * 1.3)))


def follow_end(cv, seed=1, title=None):
    """Static version (drop-in replacement for the Arabic channel's follow_end)."""
    follow_bg(cv, seed)
    follow_act(cv, 0.9, 10, talking=False)
