"""Draw the scenes of ../diamond-heist into images/ with English labels: python3 draw_all.py
Also saves the preview grid preview_scenes.png."""
import os
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(DIR, "..", "diamond-heist")
sys.path.insert(0, SRC)

import lib  # noqa: E402  (the Arabic reel's drawing library)
import scenes  # noqa: E402

lib.setup(os.path.join(DIR, "images"))
EN = {"تابعني": "FOLLOW", "١٠ طبقات": "10 LAYERS"}
_text = scenes.text


def text_en(cv, x, y, s, size, **kw):
    s2 = EN.get(s, s)
    _text(cv, x, y, s2, size * (0.8 if s2 != s else 1), **kw)


scenes.text = text_en
lib._C.text = text_en  # follow_end lives in the shared library
sys.path.insert(0, os.path.join(DIR, "..", "en-common"))
import en  # noqa: E402

en.use(lib)
scenes.follow_end = en.follow_end  # the English channel's own subscribe scene (Sketch)

from PIL import Image  # noqa: E402

ALL = [scenes.s00] + scenes.ALL

if __name__ == "__main__":
    for f in ALL:
        f()
    ims = [Image.open(os.path.join(DIR, "images", f"scene_{n:02d}.png")).resize((216, 384)) for n in range(len(ALL))]
    g = Image.new("RGB", (216 * 6, 384 * 2), "white")
    for k, im in enumerate(ims):
        g.paste(im, ((k % 6) * 216, (k // 6) * 384))
    g.save(os.path.join(DIR, "preview_scenes.png"))
    print("done", len(ALL))
