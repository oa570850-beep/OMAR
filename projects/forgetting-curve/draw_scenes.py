"""رسم مشاهد فيديو «منحنى النسيان» محليًا بأسلوب ملوّن دافئ (عمودي 9:16).
الأسلوب مستلهم من صورة مرجعية: خلفيات خشبية متدرجة، إضاءة متوهجة، تظليل أطراف،
شخصية عصوية برأس كبير وعيون معبّرة وحواجب وشعر شائك وثياب بسيطة.
الإخراج: images/scene_01.png ... بمقاس 1080x1920.
"""
import math
import os
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1080, 1920
S = 2

OUT = (35, 25, 22)
SKIN = (206, 211, 224)
HAIR = (62, 42, 32)
TUNIC = (150, 108, 76)
BLUE = (45, 110, 210)
RED = (200, 62, 55)
GREEN = (62, 172, 92)
CHALK = (236, 236, 226)
PAPER = (246, 239, 222)
WOOD = (112, 76, 55)
WOOD_D = (84, 56, 42)
BRASS = (196, 154, 72)
BOOKS = [(170, 62, 55), (70, 110, 150), (205, 160, 80), (88, 132, 92), (140, 92, 128), (214, 204, 182), (60, 80, 110)]
LW = 5

DIR = os.path.dirname(os.path.abspath(__file__))
IMG_OUT = os.path.join(DIR, "images")


def pt(x, y, ang, length):
    a = math.radians(ang)
    return x + length * math.cos(a), y + length * math.sin(a)


class Canvas:
    def __init__(self):
        self.img = Image.new("RGB", (W * S, H * S), (0, 0, 0))
        self.d = ImageDraw.Draw(self.img, "RGBA")

    # ---------- خلفيات وإضاءة ----------
    def vgrad(self, box, c0, c1, mask=None):
        x0, y0, x1, y1 = [int(v * S) for v in box]
        h, w = max(1, y1 - y0), max(1, x1 - x0)
        t = np.linspace(0, 1, h)[:, None, None]
        arr = np.array(c0, float)[None, None, :] * (1 - t) + np.array(c1, float)[None, None, :] * t
        arr = np.repeat(arr, w, axis=1).astype(np.uint8)
        tile = Image.fromarray(arr, "RGB")
        if mask is not None:
            self.img.paste(tile, (x0, y0), mask)
        else:
            self.img.paste(tile, (x0, y0))

    def glow(self, cx, cy, r, color, alpha=110):
        f = 4
        R = int(r * S / f)
        size = 4 * R
        layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        ImageDraw.Draw(layer).ellipse([R, R, 3 * R, 3 * R], fill=color + (alpha,))
        layer = layer.filter(ImageFilter.GaussianBlur(R * 0.6)).resize((size * f, size * f), Image.BILINEAR)
        ox, oy = int(cx * S - 2 * R * f), int(cy * S - 2 * R * f)
        # قص الطبقة إلى حدود الصورة
        lx0, ly0 = max(0, -ox), max(0, -oy)
        lx1, ly1 = min(layer.width, W * S - ox), min(layer.height, H * S - oy)
        if lx1 <= lx0 or ly1 <= ly0:
            return
        box = (ox + lx0, oy + ly0, ox + lx1, oy + ly1)
        region = self.img.crop(box).convert("RGBA")
        region.alpha_composite(layer.crop((lx0, ly0, lx1, ly1)))
        self.img.paste(region.convert("RGB"), box[:2])

    def vignette(self, strength=0.5):
        arr = np.asarray(self.img).astype(np.float32)
        h, w = arr.shape[:2]
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        dx = (xx - w / 2) / (w / 2)
        dy = (yy - h * 0.45) / (h / 2)
        d = np.clip(np.sqrt(dx * dx * 0.9 + dy * dy * 0.75), 0, 1.6)
        k = 1 - strength * np.clip(d - 0.35, 0, None) ** 1.6
        arr[..., :3] *= k[..., None]
        self.img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")
        self.d = ImageDraw.Draw(self.img, "RGBA")

    # ---------- أدوات رسم ----------
    def line(self, pts, w=LW, c=OUT):
        p = [(x * S, y * S) for x, y in pts]
        self.d.line(p, fill=c, width=max(1, int(w * S)), joint="curve")
        r = w * S / 2
        for x, y in (p[0], p[-1]):
            self.d.ellipse([x - r, y - r, x + r, y + r], fill=c)

    def oline(self, pts, w, c, ow=3):
        """خط ملوّن بحدّ داكن."""
        self.line(pts, w + 2 * ow, OUT)
        self.line(pts, w, c)

    def ell(self, cx, cy, rx, ry, fill=None, out=OUT, w=LW):
        self.d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S],
                       fill=fill, outline=out, width=int(w * S) if out else 0)

    def circle(self, cx, cy, r, fill=None, out=OUT, w=LW):
        self.ell(cx, cy, r, r, fill, out, w)

    def rect(self, x0, y0, x1, y1, fill=None, out=OUT, w=LW):
        self.d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill, outline=out, width=int(w * S) if out else 0)

    def rrect(self, x0, y0, x1, y1, rad, fill=None, out=OUT, w=LW):
        self.d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=rad * S, fill=fill,
                                 outline=out, width=int(w * S) if out else 0)

    def poly(self, pts, fill=None, out=OUT, w=LW):
        self.d.polygon([(x * S, y * S) for x, y in pts], fill=fill, outline=out, width=int(w * S) if out else 0)

    def arc(self, cx, cy, r, a0, a1, w=LW, c=OUT):
        self.d.arc([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], a0, a1, fill=c, width=int(w * S))

    def chord(self, box, a0, a1, fill=None, out=OUT, w=LW):
        self.d.chord([v * S for v in box], a0, a1, fill=fill, outline=out, width=int(w * S) if out else 0)

    def rot_rect(self, cx, cy, w, h, ang, fill=None, out=OUT, lw=LW):
        a = math.radians(ang)
        pts = []
        for dx, dy in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)):
            pts.append((cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)))
        self.poly(pts, fill=fill, out=out, w=lw)
        return pts

    def check(self, cx, cy, size, c=GREEN, w=9):
        self.line([(cx - size * 0.5, cy), (cx - size * 0.15, cy + size * 0.38), (cx + size * 0.55, cy - size * 0.45)], w=w, c=c)

    def arrow(self, x0, y0, x1, y1, c=GREEN, w=8, head=22):
        self.line([(x0, y0), (x1, y1)], w=w, c=c)
        a = math.atan2(y1 - y0, x1 - x0)
        for s in (-1, 1):
            self.line([(x1, y1), (x1 - head * math.cos(a + s * 0.5), y1 - head * math.sin(a + s * 0.5))], w=w, c=c)

    def save(self, name, vig=0.55):
        self.vignette(vig)
        os.makedirs(IMG_OUT, exist_ok=True)
        self.img.convert("RGB").resize((W, H), Image.LANCZOS).save(os.path.join(IMG_OUT, name))


# ---------- الشخصية ----------
def hand(cv, p, ang, kind="open"):
    x, y = p
    if kind == "fist":
        cv.circle(x, y, 11, fill=SKIN, w=4)
        return
    if kind == "point":
        cv.line([(x, y), pt(x, y, ang, 26)], w=4)
        cv.line([(x, y), pt(x, y, ang + 70, 10)], w=4)
        return
    for da in (-38, 0, 38):
        cv.line([(x, y), pt(x, y, ang + da, 15)], w=3.5)


def character(cv, x, gy, h=700, face=1, arms=((70, 95), (110, 85)), legs=None, sit=False,
              brows="neutral", mouth="smile", look=(0, 0), glasses=True, scarf=True, hair=True,
              wink=False, sweat=False, mustache=False, tophat=False, coat=TUNIC, long_coat=False,
              hands=("open", "open")):
    """x: منتصف الجسم، gy: مستوى القدمين. face: 1 يمين، -1 يسار، 0 أمام.
    arms/legs: زاويتا (العضد، الساعد) بالدرجات (0 يمين، 90 أسفل). يرجع اليدين ومركز الرأس ونصف قطره."""
    r = 0.16 * h
    lseg = 0.194 * h
    if sit:
        hip_y = gy - lseg
        th = 0 if face >= 0 else 180
        legs = legs or ((th, 90), (th + (6 if face >= 0 else -6), 90))
    else:
        hip_y = gy - 2 * lseg
        legs = legs or ((84, 92), (96, 88))
    neck_y = hip_y - 0.30 * h
    hx, hy = x, neck_y - 0.92 * r
    sh = (x, neck_y + 0.06 * h)
    aseg = 0.15 * h

    # الساقان والحذاءان
    for ua, la in legs:
        k = pt(x, hip_y, ua, lseg)
        f = pt(*k, la, lseg)
        cv.line([(x, hip_y), k, f], w=5)
        fd = face if face != 0 else (1 if f[0] >= x else -1)
        cv.ell(f[0] + fd * 10, f[1] - 2, 20, 10, fill=(44, 32, 30), out=OUT, w=2)

    # الثوب
    tw, bw = 0.07 * h, 0.105 * h
    bottom = hip_y + (0.20 * h if long_coat else 0.05 * h)
    if sit and long_coat:
        bottom = hip_y + 0.05 * h
    cv.poly([(x - tw, neck_y + 4), (x + tw, neck_y + 4), (x + bw, bottom), (x - bw, bottom)], fill=coat, w=4)
    for i in range(4):
        by = neck_y + 0.06 * h + i * (bottom - neck_y - 0.08 * h) / 4
        cv.ell(x + face * 0.02 * h, by, 7, 5, fill=tuple(max(0, c - 55) for c in coat), out=None)

    # الذراعان
    outs = []
    for (ua, la), kind in zip(arms, hands):
        e = pt(*sh, ua, aseg)
        hd = pt(*e, la, aseg)
        cv.line([sh, e, hd], w=5)
        hand(cv, hd, la, kind)
        outs.append(hd)

    # الوشاح
    if scarf:
        sy = neck_y + 2
        cv.oline([(x - 0.62 * r, sy), (x + 0.62 * r, sy)], w=0.05 * h, c=BLUE)
        td = -face if face != 0 else 1
        tail = [(x + td * 0.3 * r, sy + 4), (x + td * 0.48 * r, sy + 0.18 * h)]
        cv.oline(tail, w=0.042 * h, c=BLUE)
        cv.line([(tail[1][0] - 8, tail[1][1] + 14), (tail[1][0] - 8, tail[1][1] + 26)], w=3, c=BLUE)
        cv.line([(tail[1][0] + 8, tail[1][1] + 14), (tail[1][0] + 8, tail[1][1] + 26)], w=3, c=BLUE)

    # الرأس
    cv.circle(hx, hy, r, fill=SKIN, w=5)
    off = face * 0.2 * r
    lx, ly = look

    # الشعر الشائك
    if hair:
        pts = []
        n = 11
        rnd = random.Random(7)
        for i in range(n + 1):
            a = math.radians(192 + (348 - 192) * i / n)
            rr = r * (0.95 if i % 2 == 0 else 1.28 + 0.12 * rnd.random())
            pts.append((hx + rr * math.cos(a) - face * 0.06 * r, hy + rr * math.sin(a)))
        hl = [(hx + 0.97 * r, hy - 0.2 * r), (hx + 0.45 * r, hy - 0.5 * r), (hx, hy - 0.56 * r),
              (hx - 0.45 * r, hy - 0.5 * r), (hx - 0.97 * r, hy - 0.2 * r)]
        cv.poly(pts + hl, fill=HAIR, w=3)
        cv.arc(hx - face * 0.05 * r, hy - 1.42 * r, 0.22 * r, 150, 420, w=5, c=HAIR)

    if tophat:
        cv.rect(hx - 1.05 * r, hy - 0.95 * r, hx + 1.05 * r, hy - 0.78 * r, fill=(30, 26, 26), w=3)
        cv.rect(hx - 0.66 * r, hy - 2.05 * r, hx + 0.66 * r, hy - 0.9 * r, fill=(30, 26, 26), w=3)
        cv.rect(hx - 0.66 * r, hy - 1.15 * r, hx + 0.66 * r, hy - 0.95 * r, fill=(120, 40, 40), out=None)

    # العينان
    ey = hy + 0.0 * r + ly * 0.05 * r
    if face == 0:
        exs = [hx - 0.34 * r, hx + 0.34 * r]
    else:
        exs = [hx + off - 0.3 * r, hx + off + 0.34 * r]
    exs = [e + lx * 0.05 * r for e in exs]
    for i, ex in enumerate(exs):
        if wink and i == 0:
            cv.arc(ex, ey + 0.08 * r, 0.12 * r, 200, 340, w=5)
        else:
            cv.ell(ex, ey, 0.1 * r, 0.15 * r, fill=(22, 18, 18), out=None)
            cv.circle(ex - 0.03 * r, ey - 0.06 * r, 0.04 * r, fill=(255, 255, 255), out=None)
    if glasses:
        gr = 0.24 * r
        for ex in exs:
            cv.circle(ex, ey, gr, fill=(255, 255, 255, 40), w=3.5)
        cv.line([(exs[0] + gr, ey), (exs[1] - gr, ey)], w=3.5)
        side = -1 if face >= 0 else 1
        sx = exs[0] - gr if side < 0 else exs[1] + gr
        cv.line([(sx, ey), (hx + side * 0.95 * r, ey - 0.05 * r)], w=3)

    # الحاجبان
    by = ey - 0.4 * r
    for i, ex in enumerate(exs):
        inner = 1 if i == 0 else -1  # اتجاه الطرف الداخلي
        a = (ex - 0.15 * r, by)
        b = (ex + 0.15 * r, by)
        if brows == "worried":
            dy = -0.09 * r
            a, b = ((a[0], by + (dy if inner < 0 else 0)), (b[0], by + (dy if inner > 0 else 0)))
            a, b = ((a[0], a[1] + 0.03 * r), (b[0], b[1] + 0.03 * r))
        elif brows == "angry":
            dy = 0.09 * r
            a, b = ((a[0], by + (dy if inner < 0 else 0) - 0.03 * r), (b[0], by + (dy if inner > 0 else 0) - 0.03 * r))
        elif brows == "raised":
            a, b = ((a[0], by - 0.08 * r), (b[0], by - 0.12 * r)) if i == 1 else ((a[0], by - 0.12 * r), (b[0], by - 0.08 * r))
        cv.line([a, b], w=6, c=HAIR if hair else OUT)

    # الفم
    mx, my = hx + off * 1.1, hy + 0.5 * r
    if mouth == "o":
        cv.ell(mx, my, 0.09 * r, 0.13 * r, fill=(30, 20, 20), out=None)
    elif mouth == "smile":
        cv.arc(mx, my - 0.18 * r, 0.24 * r, 25, 155, w=5)
    elif mouth == "grin":
        cv.chord([mx - 0.26 * r, my - 0.2 * r, mx + 0.26 * r, my + 0.22 * r], 0, 180, fill=(40, 20, 22), w=3)
        cv.chord([mx - 0.12 * r, my + 0.02 * r, mx + 0.12 * r, my + 0.2 * r], 0, 180, fill=(210, 90, 90), out=None)
    elif mouth == "wavy":
        cv.line([(mx - 0.2 * r, my), (mx - 0.07 * r, my - 0.06 * r), (mx + 0.06 * r, my + 0.04 * r), (mx + 0.2 * r, my - 0.04 * r)], w=4.5)
    elif mouth == "flat":
        cv.line([(mx - 0.15 * r, my), (mx + 0.15 * r, my)], w=4.5)
    if mustache:
        for s in (-1, 1):
            cv.chord([mx + s * 0.16 * r - 0.22 * r, my - 0.32 * r, mx + s * 0.16 * r + 0.22 * r, my - 0.02 * r], 180, 360, fill=HAIR, out=None)
    if sweat:
        sx, sy = hx - face * 0.95 * r if face else hx + 0.95 * r, hy - 0.35 * r
        cv.poly([(sx, sy - 16), (sx + 9, sy + 2), (sx - 9, sy + 2)], fill=(120, 190, 235), out=None)
        cv.circle(sx, sy + 3, 9, fill=(120, 190, 235), out=OUT, w=2)
    return outs, (hx, hy), r


# ---------- عناصر البيئة ----------
def wood_room(cv, floor_y=1180, wall0=(96, 70, 52), wall1=(150, 116, 88), floor0=(136, 112, 94), floor1=(78, 60, 50), seed=1):
    cv.vgrad((0, 0, W, floor_y), wall0, wall1)
    rnd = random.Random(seed)
    for y in range(70, floor_y - 20, 104):
        k1, k2 = rnd.randint(-10, 18), rnd.randint(-10, 18)
        cv.line([(-10, y), (320, y + k1), (720, y + k1 - 6), (W + 10, y + k2)], w=3, c=(70, 50, 38, 150))
    cv.vgrad((0, floor_y, W, H), floor0, floor1)
    for i in range(1, 8):
        x = W / 2 + (i - 4) * 170
        cv.line([(W / 2 + (x - W / 2) * 0.55, floor_y), (x + (x - W / 2) * 0.9, H)], w=2.5, c=(60, 45, 38, 70))
    cv.line([(0, floor_y), (W, floor_y)], w=8, c=(66, 48, 38))


def plain_room(cv, floor_y, wall0, wall1, floor0, floor1):
    cv.vgrad((0, 0, W, floor_y), wall0, wall1)
    cv.vgrad((0, floor_y, W, H), floor0, floor1)
    for i in range(1, 8):
        x = W / 2 + (i - 4) * 170
        cv.line([(W / 2 + (x - W / 2) * 0.55, floor_y), (x + (x - W / 2) * 0.9, H)], w=2.5, c=(60, 45, 38, 60))
    cv.line([(0, floor_y), (W, floor_y)], w=8, c=(66, 48, 38))


def arch_mask(box, rad):
    x0, y0, x1, y1 = box
    w, h = int((x1 - x0) * S), int((y1 - y0) * S)
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    R = rad * S
    d.ellipse([0, 0, w, 2 * R], fill=255)
    d.rectangle([0, R, w, h], fill=255)
    return m


def arched_window(cv, box, sky0, sky1, moon=None, sun=None, trees=True, frame=WOOD_D):
    x0, y0, x1, y1 = box
    rad = (x1 - x0) / 2
    cv.vgrad(box, sky0, sky1, mask=arch_mask(box, rad))
    if moon:
        mx, my = moon
        cv.glow(mx, my, 120, (180, 200, 255), 90)
        cv.circle(mx, my, 42, fill=(200, 210, 235), out=None)
    if sun:
        sx, sy = sun
        cv.glow(sx, sy, 160, (255, 190, 110), 140)
        cv.circle(sx, sy, 55, fill=(255, 215, 140), out=None)
    if trees:
        rnd = random.Random(3)
        x = x0 + 4
        while x < x1 - 10:
            hgt = rnd.randint(70, 170)
            cv.poly([(x, y1), (x + 22, y1 - hgt), (x + 44, y1)], fill=(14, 32, 36), out=None)
            x += rnd.randint(18, 30)
    cv.arc((x0 + x1) / 2, y0 + rad, rad, 180, 360, w=16, c=frame)
    cv.line([(x0, y0 + rad), (x0, y1)], w=16, c=frame)
    cv.line([(x1, y0 + rad), (x1, y1)], w=16, c=frame)
    cv.line([(x0 - 10, y1), (x1 + 10, y1)], w=14, c=frame)


def desk(cv, x0, x1, top, gy, color=WOOD):
    dark = tuple(max(0, c - 28) for c in color)
    cv.poly([(x0 + 20, top - 34), (x1 - 20, top - 34), (x1, top), (x0, top)], fill=color, w=4)
    cv.rect(x0, top, x1, top + 26, fill=dark, w=4)
    for lx in (x0 + 22, x1 - 22):
        cv.rect(lx - 10, top + 26, lx + 10, gy, fill=dark, w=4)


def stool(cv, x, seat, gy, color=WOOD):
    cv.ell(x, seat + 6, 95, 20, fill=color, w=4)
    for dx in (-70, 70):
        cv.line([(x + dx * 0.9, seat + 18), (x + dx, gy)], w=9, c=WOOD_D)
    cv.line([(x - 80, gy - 70), (x + 80, gy - 70)], w=6, c=WOOD_D)


def open_book(cv, cx, y, w=190):
    cv.poly([(cx, y + 6), (cx - w / 2, y - 4), (cx - w / 2 + 6, y - 40), (cx, y - 30)], fill=PAPER, w=4)
    cv.poly([(cx, y + 6), (cx + w / 2, y - 4), (cx + w / 2 - 6, y - 40), (cx, y - 30)], fill=PAPER, w=4)
    for i in range(3):
        cv.line([(cx - w * 0.38, y - 30 + i * 9), (cx - w * 0.08, y - 24 + i * 9)], w=2.5, c=(150, 140, 125))
        cv.line([(cx + w * 0.08, y - 24 + i * 9), (cx + w * 0.38, y - 30 + i * 9)], w=2.5, c=(150, 140, 125))


def desk_lamp(cv, x, base_y):
    cv.glow(x - 40, base_y - 150, 300, (255, 196, 120), 120)
    cv.ell(x, base_y - 6, 48, 12, fill=(60, 60, 64), w=4)
    cv.line([(x, base_y - 10), (x - 30, base_y - 120), (x - 70, base_y - 170)], w=8, c=(60, 60, 64))
    cv.poly([(x - 120, base_y - 140), (x - 40, base_y - 210), (x - 10, base_y - 175), (x - 75, base_y - 95)], fill=(205, 160, 90), w=4)
    cv.ell(x - 92, base_y - 112, 22, 12, fill=(255, 238, 190), out=None)


def thought_bubble(cv, cx, cy, rw, rh, from_pt, out=OUT, w=6):
    fx, fy = from_pt
    for i, rr in enumerate((12, 18, 26)):
        t = (i + 1) / 4
        cv.circle(fx + (cx - fx) * t * 0.8, fy + (cy + rh - fy) * t * 0.9, rr, fill=(250, 248, 240), out=out, w=4)
    # فقاعة سحابية
    for k in range(10):
        a = 2 * math.pi * k / 10
        cv.ell(cx + rw * 0.82 * math.cos(a), cy + rh * 0.78 * math.sin(a), rw * 0.32, rh * 0.36, fill=(250, 248, 240), out=out, w=w)
    cv.ell(cx, cy, rw * 0.86, rh * 0.82, fill=(250, 248, 240), out=None)


def symbol(cv, kind, x, y, s, c=OUT, w=6):
    if kind == "star":
        pts = []
        for i in range(10):
            rr = s if i % 2 == 0 else s * 0.45
            a = math.radians(-90 + i * 36)
            pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
        cv.poly(pts, fill=(235, 190, 70) if c == OUT else None, out=c, w=w * 0.7)
    elif kind == "tri":
        cv.poly([(x, y - s), (x + s, y + s * 0.8), (x - s, y + s * 0.8)], fill=(110, 170, 220) if c == OUT else None, out=c, w=w * 0.7)
    elif kind == "sq":
        cv.rect(x - s * 0.8, y - s * 0.8, x + s * 0.8, y + s * 0.8, fill=(220, 110, 100) if c == OUT else None, out=c, w=w * 0.7)
    elif kind == "circ":
        cv.circle(x, y, s * 0.85, fill=(120, 190, 120) if c == OUT else None, out=c, w=w * 0.7)
    elif kind == "plus":
        cv.line([(x - s, y), (x + s, y)], w=w * 1.4, c=c if c != OUT else (170, 120, 200))
        cv.line([(x, y - s), (x, y + s)], w=w * 1.4, c=c if c != OUT else (170, 120, 200))


def book_stack(cv, cx, base, n, w=170, hgt=36, seed=0):
    rnd = random.Random(seed)
    for i in range(n):
        off = rnd.randint(-14, 14)
        y = base - i * hgt
        col = BOOKS[(i + seed) % len(BOOKS)]
        cv.rect(cx - w / 2 + off, y - hgt, cx + w / 2 + off, y, fill=col, w=4)
        cv.line([(cx - w / 2 + off + 12, y - hgt / 2), (cx + w / 2 + off - 12, y - hgt / 2)], w=2.5, c=(255, 255, 255, 90))


def bookshelf(cv, x0, y0, x1, y1, rows=3, seed=2):
    cv.rect(x0, y0, x1, y1, fill=WOOD_D, w=5)
    rnd = random.Random(seed)
    rh = (y1 - y0) / rows
    for j in range(rows):
        top, bot = y0 + j * rh + 10, y0 + (j + 1) * rh - 8
        x = x0 + 14
        while x < x1 - 30:
            bw = rnd.randint(18, 34)
            bh = rnd.randint(int((bot - top) * 0.65), int(bot - top))
            cv.rect(x, bot - bh, x + bw, bot, fill=rnd.choice(BOOKS), w=3)
            x += bw + 2
        cv.rect(x0, bot, x1, bot + 10, fill=WOOD, w=3)


def calendar(cv, x0, y0, cols, rows, cell, checks=(), hooks=True, shadow=True):
    hh = cell * 0.7
    if shadow:
        cv.rect(x0 + 12, y0 - hh + 14, x0 + cols * cell + 12, y0 + rows * cell + 14, fill=(0, 0, 0, 60), out=None)
    cv.rect(x0, y0 - hh, x0 + cols * cell, y0 + rows * cell, fill=PAPER, w=5)
    cv.rect(x0, y0 - hh, x0 + cols * cell, y0, fill=BLUE, w=5)
    if hooks:
        for i in (0.25, 0.75):
            cv.line([(x0 + cols * cell * i, y0 - hh - 20), (x0 + cols * cell * i, y0 - hh + 18)], w=9, c=(80, 80, 86))
    for i in range(1, cols):
        cv.line([(x0 + i * cell, y0), (x0 + i * cell, y0 + rows * cell)], w=2.5, c=(150, 135, 115))
    for j in range(1, rows):
        cv.line([(x0, y0 + j * cell), (x0 + cols * cell, y0 + j * cell)], w=2.5, c=(150, 135, 115))
    for n in checks:
        i, j = (n - 1) % cols, (n - 1) // cols
        cv.check(x0 + (i + 0.5) * cell, y0 + (j + 0.5) * cell, cell * 0.7, w=max(5, cell * 0.11))
    cv.circle(x0 + cell * 0.5, y0 + cell * 0.5, cell * 0.15, fill=BLUE, out=None)


def cell_center(x0, y0, cols, cell, n):
    i, j = (n - 1) % cols, (n - 1) // cols
    return x0 + (i + 0.5) * cell, y0 + (j + 0.5) * cell


def chalkboard(cv, x0, y0, x1, y1):
    cv.rect(x0 - 18, y0 - 18, x1 + 18, y1 + 18, fill=WOOD, w=5)
    cv.vgrad((x0, y0, x1, y1), (46, 76, 62), (34, 58, 48))
    cv.rect(x0, y0, x1, y1, fill=None, w=4)
    rnd = random.Random(5)
    for _ in range(14):
        sx, sy = rnd.uniform(x0 + 40, x1 - 120), rnd.uniform(y0 + 30, y1 - 30)
        cv.line([(sx, sy), (sx + rnd.uniform(40, 120), sy + rnd.uniform(-8, 8))], w=10, c=(255, 255, 255, 12))
    cv.rect(x0 - 10, y1 + 18, x1 + 10, y1 + 34, fill=WOOD_D, w=4)
    cv.rect(x0 + 120, y1 + 8, x0 + 160, y1 + 20, fill=CHALK, w=2)
    cv.rect(x0 + 190, y1 + 8, x0 + 220, y1 + 20, fill=(230, 120, 110), w=2)


def chalk_axes(cv, x0, y0, x1, y1):
    cv.arrow(x0, y1, x0, y0, c=CHALK, w=6, head=20)
    cv.arrow(x0, y1, x1, y1, c=CHALK, w=6, head=20)


def wall_clock(cv, cx, cy, r=70, pendulum=True):
    if pendulum:
        cv.rrect(cx - r - 20, cy - r - 20, cx + r + 20, cy + r * 4.2, 20, fill=WOOD_D, w=5)
        cv.rect(cx - r * 0.55, cy + r * 1.3, cx + r * 0.55, cy + r * 3.9, fill=(40, 30, 26), w=4)
        cv.line([(cx, cy + r), (cx + 18, cy + r * 3.2)], w=4, c=BRASS)
        cv.circle(cx + 20, cy + r * 3.3, 20, fill=BRASS, w=3)
    cv.circle(cx, cy, r, fill=PAPER, w=6)
    for a in range(0, 360, 30):
        cv.line([pt(cx, cy, a, r * 0.78), pt(cx, cy, a, r * 0.9)], w=3)
    cv.line([(cx, cy), pt(cx, cy, -90, r * 0.6)], w=5)
    cv.line([(cx, cy), pt(cx, cy, 20, r * 0.45)], w=5)
    cv.circle(cx, cy, 6, fill=OUT, out=None)


def hanging_plants(cv, xs, y0):
    for i, x in enumerate(xs):
        y = y0 + i * 14
        cv.line([(x, y - 90), (x, y)], w=2.5, c=(60, 45, 35))
        cv.poly([(x - 18, y), (x + 18, y), (x, y + 95)], fill=(74, 102, 62), w=3)


def motion_lines(cv, x, y, n=3, dx=50, c=(255, 255, 255, 130)):
    for i in range(n):
        cv.line([(x, y + i * 18), (x + dx, y + i * 18 - 6)], w=3.5, c=c)


# ---------- المشاهد ----------
def scene_01():
    cv = Canvas()
    gy = 1570
    wood_room(cv, floor_y=1180, seed=1)
    arched_window(cv, (600, 270, 1000, 1010), (6, 10, 28), (28, 42, 88), moon=(720, 460))
    cv.glow(800, 880, 14, (255, 230, 80), 255)
    cv.circle(790, 880, 4, fill=(240, 220, 90), out=None)
    cv.circle(808, 880, 4, fill=(240, 220, 90), out=None)
    desk(cv, 480, 1020, 1300, gy)
    desk_lamp(cv, 940, 1266)
    open_book(cv, 700, 1262, w=200)
    seat = gy - 0.194 * 680
    stool(cv, 330, seat, gy)
    character(cv, 330, gy, h=680, face=1, sit=True, arms=((-150, -95), (28, -12)),
              brows="worried", mouth="wavy", sweat=True, look=(1, -1))
    # فقاعة الأفكار ورموز تتسرب منها
    bx, by = 330, 560
    thought_bubble(cv, bx, by, 270, 190, (360, 1000))
    symbol(cv, "star", bx - 120, by - 30, 40)
    symbol(cv, "tri", bx + 10, by + 40, 38)
    symbol(cv, "sq", bx + 120, by - 40, 32)
    symbol(cv, "circ", bx + 330, by - 160, 30, c=(255, 255, 255, 150), w=5)
    symbol(cv, "plus", bx + 430, by - 260, 24, c=(255, 255, 255, 90), w=4)
    symbol(cv, "star", bx + 360, by - 10, 26, c=(255, 255, 255, 110), w=4)
    motion_lines(cv, bx + 250, by - 120, 3, 45)
    cv.save("scene_01.png")


def scene_02():
    cv = Canvas()
    gy = 1600
    plain_room(cv, 1180, (44, 68, 56), (78, 104, 86), (130, 104, 86), (74, 56, 46))
    for x in range(30, W, 70):
        cv.line([(x, 0), (x, 1180)], w=10, c=(255, 255, 255, 10))
    cv.rect(0, 1100, W, 1180, fill=(70, 52, 40), out=None)
    cv.line([(0, 1100), (W, 1100)], w=5, c=(50, 36, 28))
    bookshelf(cv, 40, 230, 470, 960, rows=4)
    wall_clock(cv, 860, 360, r=72)
    # طاولة وبطاقات وشمعة
    desk(cv, 470, 1040, 1370, gy, color=(120, 80, 56))
    rnd = random.Random(4)
    for i in range(8):
        cv.rot_rect(560 + i * 55 + rnd.randint(-10, 10), 1322 + rnd.randint(-10, 8), 78, 48, rnd.randint(-18, 18), fill=PAPER, lw=3.5)
    cx = 990
    cv.glow(cx, 1180, 260, (255, 190, 110), 130)
    cv.rect(cx - 16, 1230, cx + 16, 1330, fill=(240, 230, 205), w=4)
    cv.ell(cx, 1335, 40, 10, fill=BRASS, w=3)
    cv.ell(cx, 1205, 10, 22, fill=(255, 200, 90), out=None)
    cv.ell(cx, 1212, 5, 11, fill=(255, 245, 210), out=None)
    outs, head, r = character(cv, 270, gy, h=760, face=1, arms=((35, -45), (60, -35)),
                              brows="raised", mouth="flat", glasses=False, scarf=False, hair=False,
                              mustache=True, tophat=True, coat=(70, 58, 54), long_coat=True)
    nx = (outs[0][0] + outs[1][0]) / 2 + 20
    ny = (outs[0][1] + outs[1][1]) / 2 - 20
    cv.rot_rect(nx, ny, 130, 96, -12, fill=PAPER, lw=4)
    cv.line([(nx - 45, ny - 10), (nx + 35, ny - 28)], w=2.5, c=(150, 140, 125))
    cv.line([(nx - 40, ny + 12), (nx + 40, ny - 6)], w=2.5, c=(150, 140, 125))
    cv.save("scene_02.png")


def hourglass(cv, x, top, bot):
    w = 120
    mid = (top + bot) / 2
    cv.rect(x - w - 20, top - 24, x + w + 20, top, fill=WOOD, w=4)
    cv.rect(x - w - 20, bot, x + w + 20, bot + 24, fill=WOOD, w=4)
    for dx in (-w - 6, w + 6):
        cv.line([(x + dx, top), (x + dx, bot)], w=10, c=WOOD_D)
    glass = (220, 235, 240, 120)
    cv.poly([(x - w + 10, top), (x + w - 10, top), (x + 12, mid), (x - 12, mid)], fill=glass, w=4)
    cv.poly([(x - 12, mid), (x + 12, mid), (x + w - 10, bot), (x - w + 10, bot)], fill=glass, w=4)
    sand = (230, 186, 92)
    cv.poly([(x - 62, top + (mid - top) * 0.45), (x + 62, top + (mid - top) * 0.45), (x + 10, mid - 6), (x - 10, mid - 6)], fill=sand, out=None)
    cv.line([(x, mid), (x, bot - 90)], w=4, c=sand)
    cv.poly([(x - 100, bot - 6), (x + 100, bot - 6), (x + 32, bot - 95), (x - 32, bot - 95)], fill=sand, out=None)


def scene_03():
    cv = Canvas()
    gy = 1600
    wood_room(cv, floor_y=1160, seed=3)
    bookshelf(cv, 60, 260, 1020, 980, rows=4, seed=9)
    hourglass(cv, 860, 1000, 1560)
    outs, head, r = character(cv, 430, gy, h=700, face=1, arms=((55, -5), (75, -10)),
                              legs=((62, 100), (122, 82)), brows="worried", mouth="o", sweat=True)
    base = min(o[1] for o in outs) + 6
    book_stack(cv, max(o[0] for o in outs) + 5, base, 7, w=160, hgt=34, seed=1)
    # كتب حمراء تسقط خلفه
    for cx, cy, ang in ((250, 1060, 25), (170, 1260, -35), (110, 1470, 75), (290, 1560, 8)):
        cv.rot_rect(cx, cy, 120, 36, ang, fill=RED, lw=4)
    motion_lines(cv, 235, 960, 2, 0, c=(255, 255, 255, 160))
    for (x, y) in ((240, 990), (160, 1180)):
        cv.line([(x, y), (x, y - 45)], w=4, c=(255, 255, 255, 140))
        cv.line([(x + 22, y + 4), (x + 22, y - 32)], w=4, c=(255, 255, 255, 140))
    cv.save("scene_03.png")


def classroom(cv):
    plain_room(cv, 1200, (86, 108, 104), (126, 142, 132), (140, 112, 90), (80, 60, 48))
    cv.rect(0, 1130, W, 1200, fill=(70, 86, 82), out=None)
    chalkboard(cv, 80, 230, 1000, 1000)


def curve_pts(ax0, ay0, ax1, ay1, segs):
    x_of = lambda t: ax0 + 20 + t * (ax1 - ax0 - 60)
    span = ay1 - ay0 - 40
    out = []
    for t0, t1, tau in segs:
        pts = []
        for i in range(70):
            t = t0 + (t1 - t0) * i / 69
            v = math.exp(-(t - t0) / tau) * 0.8 + 0.18
            pts.append((x_of(t), ay1 - span * v))
        out.append(pts)
    return out


def scene_04():
    cv = Canvas()
    gy = 1620
    classroom(cv)
    ax0, ay0, ax1, ay1 = 160, 300, 950, 930
    chalk_axes(cv, ax0, ay0, ax1, ay1)
    (pts,) = curve_pts(ax0, ay0, ax1, ay1, [(0, 1, 0.16)])
    cv.line(pts, w=11, c=(236, 98, 86))
    outs, head, r = character(cv, 250, gy, h=700, face=1, arms=((-40, -50), (80, 95)),
                              brows="raised", mouth="o", look=(1, -1))
    hx, hy = outs[0]
    tx, ty = pts[18]
    a = math.atan2(ty - hy, tx - hx)
    L = min(330, math.hypot(tx - hx, ty - hy) - 25)
    cv.oline([(hx, hy), (hx + L * math.cos(a), hy + L * math.sin(a))], w=6, c=(196, 150, 96), ow=2)
    cv.save("scene_04.png")


def scene_05():
    cv = Canvas()
    gy = 1620
    classroom(cv)
    ax0, ay0, ax1, ay1 = 160, 300, 950, 930
    chalk_axes(cv, ax0, ay0, ax1, ay1)
    segs = curve_pts(ax0, ay0, ax1, ay1, [(0, 0.17, 0.13), (0.17, 0.38, 0.28), (0.38, 0.64, 0.6), (0.64, 1.0, 1.5)])
    prev = None
    for k, pts in enumerate(segs):
        cv.line(pts, w=11, c=(236, 98, 86))
        if prev is not None:
            cv.arrow(prev[0], prev[1] - 8, pts[0][0], pts[0][1] + 30, c=(120, 220, 130), w=11, head=28)
        prev = pts[-1]
    outs, head, r = character(cv, 250, gy, h=700, face=1, arms=((-95, -95), (75, 100)),
                              hands=("fist", "open"), brows="raised", mouth="grin")
    for i, a in enumerate((-130, -90, -50)):
        p0 = pt(*outs[0], a, 30)
        p1 = pt(*outs[0], a, 58)
        cv.line([p0, p1], w=4, c=(255, 230, 120))
    cv.save("scene_05.png")


def bedroom_wall(cv, seed):
    wood_room(cv, floor_y=1330, seed=seed)
    # مصباح معلّق ورف
    cv.line([(760, 0), (760, 200)], w=4, c=(50, 40, 36))
    cv.glow(760, 260, 330, (255, 200, 120), 120)
    cv.poly([(690, 250), (830, 250), (790, 200), (730, 200)], fill=(205, 160, 90), w=4)
    cv.ell(760, 254, 24, 10, fill=(255, 240, 200), out=None)
    cv.rect(420, 560, 1000, 580, fill=WOOD, w=4)
    book_stack(cv, 520, 560, 3, w=120, hgt=28, seed=3)
    cv.rect(860, 470, 940, 560, fill=(170, 90, 70), w=4)
    for a in (-120, -90, -60):
        cv.oline([(900, 470), pt(900, 470, a, 60)], w=10, c=(90, 140, 80), ow=2)
    cv.rect(640, 470, 740, 560, fill=PAPER, w=4)
    cv.rect(655, 485, 725, 545, fill=(120, 160, 190), w=3)


CAL = dict(x0=400, y0=900, cols=7, cell=86)


def scene_06():
    cv = Canvas()
    gy = 1660
    bedroom_wall(cv, seed=6)
    calendar(cv, CAL["x0"], CAL["y0"], 7, 4, CAL["cell"], checks=(2,))
    outs, head, r = character(cv, 230, gy, h=720, face=1, arms=((-38, -55), (75, 95)),
                              brows="neutral", mouth="smile", look=(1, -1))
    hx, hy = outs[0]
    tx, ty = cell_center(CAL["x0"], CAL["y0"], 7, CAL["cell"], 2)
    a = math.atan2(ty - hy, tx - hx)
    L = min(150, math.hypot(tx - hx, ty - hy) - 18)
    tip = (hx + L * math.cos(a), hy + L * math.sin(a))
    cv.oline([(hx - 20 * math.cos(a), hy - 20 * math.sin(a)), tip], w=24, c=GREEN, ow=3)
    cv.oline([tip, (tip[0] + 14 * math.cos(a), tip[1] + 14 * math.sin(a))], w=10, c=(30, 120, 60), ow=2)
    cv.save("scene_06.png")


def scene_07():
    cv = Canvas()
    gy = 1660
    bedroom_wall(cv, seed=6)
    calendar(cv, CAL["x0"], CAL["y0"], 7, 4, CAL["cell"], checks=(2, 5, 12))
    character(cv, 230, gy, h=720, face=1, arms=((-25, -30), (75, 95)), hands=("point", "open"),
              brows="raised", mouth="grin")
    cv.save("scene_07.png")


def armchair(cv, x0, x1, seat_y, gy, color=(150, 72, 62)):
    dark = tuple(c - 35 for c in color)
    cv.rrect(x0 + 10, seat_y - 380, x1 - 10, seat_y + 20, 60, fill=color, w=5)
    cv.rrect(x0, seat_y, x1, seat_y + 110, 30, fill=dark, w=5)
    for lx in (x0 + 30, x1 - 30):
        cv.rect(lx - 12, seat_y + 110, lx + 12, gy, fill=WOOD_D, w=4)


def kitchen_timer(cv, x, y):
    cv.circle(x, y, 52, fill=(238, 236, 228), w=5)
    cv.rect(x - 14, y - 70, x + 14, y - 50, fill=RED, w=4)
    for a in range(0, 360, 30):
        cv.line([pt(x, y, a, 38), pt(x, y, a, 46)], w=3)
    cv.line([(x, y), pt(x, y, -50, 34)], w=5, c=RED)


def flying_page(cv, cx, cy, ang):
    pts = cv.rot_rect(cx, cy, 150, 120, ang, fill=PAPER, lw=4)
    a = math.radians(ang)
    hx, hy = cx + 45 * math.sin(a), cy - 45 * math.cos(a)
    cv.rot_rect(hx, hy, 150, 30, ang, fill=BLUE, lw=4)
    for k in (-1, 0, 1):
        x0, y0 = cx + k * 38 * math.cos(a) - 10 * math.sin(a), cy + k * 38 * math.sin(a) + 10 * math.cos(a)
        cv.line([(x0 - 12 * math.sin(a) * -1, y0 - 25), (x0, y0 + 30)], w=2.5, c=(150, 135, 115))


def scene_08():
    cv = Canvas()
    gy = 1620
    wood_room(cv, floor_y=1160, seed=8)
    # مصباح أرضي
    cv.glow(880, 920, 330, (255, 196, 120), 130)
    cv.line([(880, 1600), (880, 960)], w=8, c=(50, 46, 44))
    cv.ell(880, 1600, 60, 14, fill=(50, 46, 44), w=3)
    cv.poly([(800, 960), (960, 960), (920, 860), (840, 860)], fill=(214, 170, 100), w=4)
    # صفحات تقويم متطايرة
    for cx, cy, ang in ((300, 300, -18), (560, 230, 12), (820, 330, -8), (430, 520, 20), (720, 600, -24)):
        flying_page(cv, cx, cy, ang)
    motion_lines(cv, 120, 380, 3, 60)
    motion_lines(cv, 930, 520, 3, 60)
    # كرسي وثير والفتى
    h = 680
    seat = gy - 0.194 * h
    armchair(cv, 150, 600, seat, gy)
    outs, head, r = character(cv, 360, gy, h=h, face=1, sit=True, arms=((40, -62), (58, -52)),
                              brows="neutral", mouth="smile", look=(1, 0))
    hx, hy = outs[0]
    cv.rot_rect(hx + 30, hy - 40, 120, 80, -12, fill=PAPER, out=GREEN, lw=7)
    cv.line([(hx - 2, hy - 46), (hx + 58, hy - 58)], w=3, c=(150, 140, 125))
    cv.line([(hx + 2, hy - 26), (hx + 62, hy - 38)], w=3, c=(150, 140, 125))
    # طاولة جانبية ومؤقّت
    cv.ell(760, 1430, 110, 22, fill=WOOD, w=4)
    cv.rect(750, 1450, 770, 1610, fill=WOOD_D, w=3)
    cv.ell(760, 1612, 60, 12, fill=WOOD_D, w=3)
    kitchen_timer(cv, 760, 1370)
    cv.save("scene_08.png")


def scene_09():
    cv = Canvas()
    gy = 1680
    plain_room(cv, 1120, (214, 202, 180), (190, 172, 146), (176, 150, 120), (110, 88, 70))
    for x0 in (90, 640):
        cv.vgrad((x0, 260, x0 + 350, 960), (150, 200, 235), (210, 232, 240))
        cv.rect(x0, 260, x0 + 350, 960, w=14, out=(240, 236, 226))
        cv.line([(x0 + 175, 260), (x0 + 175, 960)], w=10, c=(240, 236, 226))
        cv.line([(x0, 610), (x0 + 350, 610)], w=10, c=(240, 236, 226))
        cv.poly([(x0, 960), (x0 + 350, 960), (x0 + 470, 1500), (x0 - 40, 1500)], fill=(255, 250, 225, 40), out=None)
    # صفوف طاولات خلفية أصغر
    for x0 in (60, 400, 740):
        desk(cv, x0, x0 + 260, 1220, 1330, color=(150, 110, 80))
        cv.rect(x0 + 90, 1175, x0 + 170, 1186, fill=PAPER, w=2)
    # طاولة الفتى
    h = 680
    seat = gy - 0.194 * h
    stool(cv, 300, seat, gy)
    desk(cv, 470, 1010, 1440, gy, color=(150, 110, 80))
    cv.rot_rect(700, 1418, 220, 18, -2, fill=PAPER, lw=3)
    outs, head, r = character(cv, 300, gy, h=h, face=1, sit=True, arms=((30, -12), (20, 0)),
                              brows="raised", mouth="smile", look=(1, 1))
    hx, hy = outs[1]
    cv.oline([(hx - 6, hy + 4), (hx + 40, hy - 44)], w=6, c=(240, 190, 60), ow=2)
    for s in (0, 1):
        cv.line([(hx + 60 + s * 30, hy - 20), (hx + 80 + s * 30, hy - 40)], w=3.5, c=(90, 70, 60))
    # فقاعة أفكار مرتبة
    bx, by = 560, 560
    thought_bubble(cv, bx, by, 360, 230, (head[0] + 60, head[1] - r - 20), out=GREEN, w=7)
    kinds = ["star", "tri", "sq", "circ", "plus", "star", "tri", "sq"]
    for i, k in enumerate(kinds):
        symbol(cv, k, bx - 210 + (i % 4) * 140, by - 70 + (i // 4) * 130, 36)
    cv.save("scene_09.png", vig=0.45)


def alarm_clock(cv, x, y):
    for s in (-1, 1):
        cv.circle(x + s * 40, y - 52, 18, fill=GREEN, w=4)
        cv.line([(x + s * 30, y + 48), (x + s * 44, y + 68)], w=6)
    cv.circle(x, y, 60, fill=GREEN, w=5)
    cv.circle(x, y, 44, fill=PAPER, w=4)
    cv.line([(x, y), (x, y - 30)], w=5)
    cv.line([(x, y), (x + 22, y + 8)], w=5)


def scene_10():
    cv = Canvas()
    gy = 1640
    wood_room(cv, floor_y=1200, seed=10)
    cv.glow(540, 500, 420, (255, 200, 130), 70)
    cx, top = 560, 640
    tilt = -9
    cv.poly([(cx - 140, 1580), (cx + 140, 1580), (cx + 40, 1530), (cx - 40, 1530)], fill=BRASS, w=5)
    cv.oline([(cx, 1530), (cx, top)], w=14, c=BRASS, ow=3)
    L = 330
    lx, ly = pt(cx, top, 180 + tilt, L)
    rx, ry = pt(cx, top, tilt, L)
    cv.oline([(lx, ly), (rx, ry)], w=14, c=BRASS, ow=3)
    cv.circle(cx, top, 22, fill=BRASS, w=4)
    pans = []
    for px, py in ((lx, ly), (rx, ry)):
        cv.line([(px, py), (px - 120, py + 260)], w=3.5)
        cv.line([(px, py), (px + 120, py + 260)], w=3.5)
        cv.chord([px - 160, py + 200, px + 160, py + 320], 0, 180, fill=BRASS, w=5)
        pans.append((px, py + 260))
    alarm_clock(cv, pans[0][0], pans[0][1] - 72)
    cv.line([(pans[0][0] - 130, pans[0][1] - 150), (pans[0][0] - 100, pans[0][1] - 120)], w=4, c=(255, 255, 255, 150))
    cv.line([(pans[0][0] + 130, pans[0][1] - 150), (pans[0][0] + 100, pans[0][1] - 120)], w=4, c=(255, 255, 255, 150))
    book_stack(cv, pans[1][0], pans[1][1] - 2, 8, w=200, hgt=32, seed=2)
    character(cv, 880, gy, h=600, face=-1, arms=((140, 170), (95, 80)), hands=("point", "open"),
              brows="raised", mouth="smile", wink=True)
    cv.save("scene_10.png")


def scene_11():
    cv = Canvas()
    gy = 1640
    wood_room(cv, floor_y=1200, seed=11)
    arched_window(cv, (290, 260, 790, 1120), (60, 40, 90), (240, 150, 90), sun=(540, 900), trees=True)
    hanging_plants(cv, (880, 950, 1020), 620)
    hanging_plants(cv, (60, 130), 640)
    cv.glow(540, 1300, 420, (255, 190, 120), 60)
    outs, head, r = character(cv, 540, gy, h=780, face=0, arms=((-25, -75), (125, 80)),
                              brows="raised", mouth="grin")
    hx, hy = outs[0]
    for i in range(3):
        cv.arc(hx, hy, 46 + i * 20, 200, 270, w=4, c=(255, 240, 200))
    hx2, hy2 = outs[1]
    calendar(cv, hx2 - 140, hy2 - 20, 4, 2, 46, checks=(2, 5, 7), hooks=False, shadow=False)
    cv.save("scene_11.png")


def scene_00():
    """المقطع الافتتاحي: لقطة قريبة لسامي مصدومًا وأفكاره تتطاير من رأسه."""
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (46, 18, 16), (20, 10, 12))
    # أشعة تنطلق من خلف الرأس
    cx, cy = 540, 1060
    for k in range(18):
        a0 = math.radians(k * 20)
        a1 = math.radians(k * 20 + 9)
        cv.poly([(cx, cy), (cx + 2000 * math.cos(a0), cy + 2000 * math.sin(a0)),
                 (cx + 2000 * math.cos(a1), cy + 2000 * math.sin(a1))], fill=(255, 140, 90, 22), out=None)
    cv.glow(cx, cy, 520, (255, 120, 70), 120)
    # رموز الأفكار تتطاير للخارج مع خطوط حركة
    rnd = random.Random(21)
    kinds = ["star", "tri", "sq", "circ", "plus"]
    hx, hy = 540, 1006
    for k in range(14):
        a = math.radians(-175 + k * (170 / 13) + rnd.uniform(-4, 4))
        dist = rnd.uniform(300, 470)
        x, y = hx + dist * math.cos(a) * 1.05, hy + dist * math.sin(a) * 0.95
        if y < 690:
            y = 690 + rnd.uniform(0, 40)
        d = math.hypot(x - hx, y - hy)
        ang = math.degrees(math.atan2(y - hy, x - hx))
        cv.line([pt(hx, hy, ang, d - 160), pt(hx, hy, ang, d - 60)], w=5, c=(255, 230, 200, 120))
        symbol(cv, kinds[k % 5], x, y, rnd.uniform(28, 42))
    character(cv, 540, 2050, h=1250, face=0, arms=((-150, -107), (-30, -73)),
              brows="worried", mouth="o", sweat=True, look=(0, -1))
    cv.save("scene_00.png", vig=0.75)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        for name in sys.argv[1:]:
            globals()[f"scene_{int(name):02d}"]()
        sys.exit()
    for fn in (scene_00, scene_01, scene_02, scene_03, scene_04, scene_05, scene_06,
               scene_07, scene_08, scene_09, scene_10, scene_11):
        fn()
    print("done")
