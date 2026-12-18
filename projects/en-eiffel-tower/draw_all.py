"""Draw all scenes into images/ and save the preview grid: python3 draw_all.py [scene numbers]"""
import os
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)

import lib  # noqa: E402
import scenes  # noqa: E402

_text = lib._C.text


def text_en(cv, x, y, s, size, **kw):  # the shared follow button says "تابعني"
    _text(cv, x, y, "FOLLOW" if s == "تابعني" else s, size * (0.8 if s == "تابعني" else 1), **kw)


lib._C.text = text_en
sys.path.insert(0, os.path.join(DIR, "..", "en-common"))
import en  # noqa: E402

en.use(lib)
scenes.follow_end = en.follow_end  # the English channel's own subscribe scene

from PIL import Image  # noqa: E402

ALL = [scenes.s00] + scenes.ALL

if __name__ == "__main__":
    nums = [int(a) for a in sys.argv[1:]] or list(range(len(ALL)))
    for n in nums:
        ALL[n]()
    ims = [Image.open(os.path.join(DIR, "images", f"scene_{n:02d}.png")).resize((216, 384)) for n in range(len(ALL))]
    g = Image.new("RGB", (216 * 6, 384 * 2), "white")
    for k, im in enumerate(ims):
        g.paste(im, ((k % 6) * 216, (k // 6) * 384))
    g.save(os.path.join(DIR, "preview_scenes.png"))
    print("done", len(nums))
