"""Wide (1920x1080) drawing kit for the long English videos of "Tales & Adventures".
Loads the horizontal drawing library of ../milgram (engine + character + props), plus the channel look (../en-common/en.py),
and adds a wide version of Sketch's subscribe scene."""
import importlib.util
import math
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("milgramlib_wide", os.path.join(_HERE, "..", "milgram", "lib.py"))
_M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_M)
globals().update({k: v for k, v in vars(_M).items() if not k.startswith("_") and k not in ("DIR", "IMG")})
W, H = 1920, 1080
FLOOR = 880

sys.path.insert(0, os.path.join(_HERE, "..", "en-common"))
import en  # noqa: E402

en.use(sys.modules[__name__])
YELLOW, INK = en.YELLOW, en.INK
detective, fedora, tape, hand_magnifier = en.detective, en.fedora, en.tape, en.hand_magnifier


def setup(img_dir):
    for m in (_M._G.E, _M._G.P.E):
        m.IMG_OUT = img_dir


# ---------- the subscribe scene (wide) ----------
def follow_bg(cv, seed=1):
    cv.vgrad((0, 0, W, FLOOR), en.NOIR0, en.NOIR1)
    for k in range(8):  # window-blind shadows
        y = 200 + k * 62
        cv.poly([(W * 0.45, y), (W * 0.95, y - 50), (W * 0.95, y - 24), (W * 0.45, y + 26)], fill=(255, 240, 200, 18), out=None)
    cv.vgrad((0, FLOOR, W, H), (60, 52, 48), (28, 24, 24))
    cv.line([(0, FLOOR), (W, FLOOR)], w=8, c=(20, 18, 18))
    cv.glow(1350, 520, 520, (255, 220, 150), 90)
    tape(cv, 960, 170, 2600, 2.5, height=66, W=W)


def follow_act(cv, t=0.0, d=1.0, talking=True):
    """Sketch tips his hat and points at the subscribe button; it pulses and the bell rings."""
    tip = 0.25 * max(0.0, math.sin(t * 2 * math.pi * 0.7))
    mouth = ["grin", "o", "smile", "o", "grin", "smile"][int(t * 8) % 6] if talking and t < d - 1.0 else "grin"
    o, _, _ = detective(cv, 1380, 1010 + 4 * math.sin(t * 2.2), h=760, face=0, hat_tilt=tip,
                        arms=((-160 + 10 * math.sin(t * 3), -175), (40, -30)), mouth=mouth, brows="raised",
                        wink=(t % 2.3) < 0.12)
    hand_magnifier(cv, o[1], s=0.7)
    s = 1 + 0.05 * math.sin(t * 2 * math.pi * 1.2)
    en.subscribe_btn(cv, 600, 430, s)
    en.bell(cv, 1000, 430, s=1.1, swing=18 * math.sin(t * 9) * (0.5 + 0.5 * math.sin(t * 1.3)))
    click = (t % 1.4) < 0.15
    cursor_hand(cv, 680 + (0 if click else 12), 540 + (0 if click else 14), s=0.7)


_text = text


def text(cv, x, y, s, size, **kw):
    """Same as the library's text(), but skips text too small to draw (pop-in animations start at size 0)."""
    if size * 2 < 2:
        return
    _text(cv, x, y, s, size, **kw)


for _m in (_M, _M._G, getattr(_M._G, "_L", None), getattr(_M._G, "P", None)):
    if _m is not None and getattr(_m, "text", None) is _text:
        _m.text = text  # stamps, bubbles, … use the safe version too
