"""Shared frame-by-frame animation core for the long videos (same motion as the reels' anim.py).
A project's anim.py defines SCENES = {key: (background, actors)} and calls run(SCENES, ...).
Usage of a project's anim.py:
  python3 anim.py N DUR OUT [--fade-in] [--fade-out]   render script entry N (1-based) to a clip
  python3 anim.py still N T OUT                        one frame (for checking)
  python3 anim.py hook                                 images/scene_00.png (hook image) from HOOK_SCENE"""
import math
import os
import subprocess
import sys

from PIL import Image, ImageDraw

import wide
from wide import Canvas, W, H

FPS = 30

# ---------- faster glow: the blurred light layer is cached (same look as the engine's glow) ----------
_GS = Canvas.__init__.__globals__["S"]
_GLOW = {}


def _glow(self, cx, cy, r, color, alpha=110):
    from PIL import ImageFilter
    f = 4
    R = int(r * _GS / f)
    if R < 1:
        return
    key = (R, tuple(color), int(alpha))
    layer = _GLOW.get(key)
    if layer is None:
        size = 4 * R
        small = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        ImageDraw.Draw(small).ellipse([R, R, 3 * R, 3 * R], fill=tuple(color) + (int(alpha),))
        layer = small.filter(ImageFilter.GaussianBlur(R * 0.6)).resize((size * f, size * f), Image.BILINEAR)
        if len(_GLOW) > 64:
            _GLOW.clear()
        _GLOW[key] = layer
    ox, oy = int(cx * _GS - 2 * R * f), int(cy * _GS - 2 * R * f)
    lx0, ly0 = max(0, -ox), max(0, -oy)
    lx1, ly1 = min(layer.width, self.img.width - ox), min(layer.height, self.img.height - oy)
    if lx1 <= lx0 or ly1 <= ly0:
        return
    box = (ox + lx0, oy + ly0, ox + lx1, oy + ly1)
    region = self.img.crop(box).convert("RGBA")
    region.alpha_composite(layer.crop((lx0, ly0, lx1, ly1)))
    self.img.paste(region.convert("RGB"), box[:2])
    self.d = ImageDraw.Draw(self.img, "RGBA")


Canvas.glow = _glow


# ---------- motion helpers ----------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def lerp(a, b, u):
    return a + (b - a) * u


def walk(t, rate=1.6, amp=26, arm=22):
    """Walk cycle: legs and arms swing in opposite phase; returns legs, arms, bob."""
    ph = t * 2 * math.pi * rate
    s = math.sin(ph)
    l1, l2 = 90 - amp * s, 90 + amp * s
    legs = ((l1, l1 + max(0, 30 * math.sin(ph + 1.2))), (l2, l2 + max(0, 30 * math.sin(ph + math.pi + 1.2))))
    arms = ((90 + arm * s, 80 + arm * s), (90 - arm * s, 80 - arm * s))
    return legs, arms, -8 * abs(math.cos(ph))


def talk(t, on=True):
    return ["grin", "o", "smile", "o", "grin", "smile"][int(t * 8) % 6] if on else "smile"


def blink(t, period=2.3, off=0.0):
    return ((t + off) % period) < 0.12


def breathe(t, k=0.0):
    return 3 * math.sin(t * 2.2 + k)


def wave_arm(t, rise_t=0.0):
    r = ease((t - rise_t) / 0.35)
    w = -100 + 28 * math.sin((t - rise_t) * 2 * math.pi * 2.0)
    return (90 + (-150 - 90) * r, 85 + (w - 85) * r)


def pop(t, t0, d=0.25):
    """Scale 0 -> 1.15 -> 1 starting at t0 (0 before t0)."""
    u = (t - t0) / d
    if u <= 0:
        return 0.0
    return 1.0 if u >= 1.6 else (1.15 * ease(u) if u < 1 else 1.15 - 0.15 * ease((u - 1) / 0.6))


def sparkle(cv, x, y, s, a=255):
    if s <= 0:
        return
    c = (255, 255, 255, a)
    cv.poly([(x, y - 30 * s), (x + 7 * s, y - 7 * s), (x + 30 * s, y), (x + 7 * s, y + 7 * s),
             (x, y + 30 * s), (x - 7 * s, y + 7 * s), (x - 30 * s, y), (x - 7 * s, y - 7 * s)], fill=c, out=None)


def twinkle(t, k):
    return max(0.0, math.sin(t * 3.0 + k * 1.7)) ** 3


def rain(cv, t, n=90, seed=1, c=(200, 210, 230, 110), slant=-0.25, y1=H):
    import random
    rnd = random.Random(seed)
    for _ in range(n):
        x0, y0, sp = rnd.uniform(0, W + 300), rnd.uniform(0, y1), rnd.uniform(900, 1300)
        y = (y0 + sp * t) % y1
        x = (x0 + slant * sp * t) % (W + 300) - 150
        cv.line([(x, y), (x + slant * 40, y + 40)], w=3, c=c)


# ---------- rendering ----------
def _scene(S, SCENES, n):
    return SCENES[S[n - 1][3]]


def render(bgf, act, dur, out, fade_in=False, fade_out=False, vig=0.45):
    cv = Canvas()
    bgf(cv)
    cv.vignette(vig)
    base = cv.img.copy()
    vf = "format=yuv420p"
    if fade_in:
        vf = "fade=in:st=0:d=0.4," + vf
    if fade_out:
        vf = f"fade=out:st={dur - 0.6}:d=0.6," + vf
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-vf", vf, "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
                           "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(int(round(dur * FPS))):
        cv.img = base.copy()
        cv.d = ImageDraw.Draw(cv.img, "RGBA")
        act(cv, i / FPS, dur)
        ff.stdin.write(cv.img.convert("RGB").resize((W, H), Image.BOX).tobytes())
    ff.stdin.close()
    ff.wait()


def frame(bgf, act, t, dur, vig=0.45):
    cv = Canvas()
    bgf(cv)
    cv.vignette(vig)
    cv.d = ImageDraw.Draw(cv.img, "RGBA")
    act(cv, t, dur)
    return cv.img.convert("RGB").resize((W, H), Image.LANCZOS)


def run(SCENES, S, project_dir, hook_scene=None, vig=None):
    vig = vig or {}
    a = sys.argv[1:]
    if a[0] == "still":
        n, t, out = int(a[1]), float(a[2]), a[3]
        key = S[n - 1][3]
        frame(*SCENES[key], t, 10.0, vig.get(key, 0.45)).resize((W // 2, H // 2)).save(out)
    elif a[0] == "hook":
        key, t, dur = hook_scene
        os.makedirs(os.path.join(project_dir, "images"), exist_ok=True)
        frame(*SCENES[key], t, dur, vig.get(key, 0.45)).save(os.path.join(project_dir, "images", "scene_00.png"))
    else:
        n = int(a[0])
        key = S[n - 1][3]
        render(*SCENES[key], float(a[1]), a[2], "--fade-in" in a, "--fade-out" in a, vig.get(key, 0.45))


# ---------- small shared props ----------
def qmark(cv, x, y, s, c=None):
    wide.text(cv, x, y, "?", s, color=c or wide.GOLD, stroke=6)


def flash(cv, t, every=3.1, off=0.7):
    if (t + off) % every < 0.12:
        cv.rect(0, 0, W, H, fill=(230, 235, 255, 90), out=None)


def clouds(cv, t, y=300, c=(90, 96, 120, 160), n=6, sp=60, seed=2):
    import random
    rnd = random.Random(seed)
    for k in range(n):
        x0, yy, r = rnd.uniform(0, W), y + rnd.uniform(-160, 160), rnd.uniform(90, 160)
        x = (x0 - sp * t) % (W + 600) - 300
        for dx, dr in ((-r, 0.7), (0, 1.0), (r, 0.75)):
            cv.circle(x + dx, yy, r * dr, fill=c, out=None)


def waves(cv, t, y0, y1, c=(255, 255, 255, 70), n=14, seed=4, sp=40):
    import random
    rnd = random.Random(seed)
    for _ in range(n):
        x0, y, w = rnd.uniform(0, W), rnd.uniform(y0, y1), rnd.uniform(60, 160)
        x = (x0 + sp * t) % (W + 200) - 100
        cv.line([(x, y), (x + w, y)], w=4, c=c)
