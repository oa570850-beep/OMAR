"""رسم مشاهد الفيديو كلها أو بعضها: python3 draw_all.py [أرقام المشاهد]
ويحفظ شبكة معاينة في preview_scenes.png."""
import os
import sys

from PIL import Image

import scenes_a

MODS = [scenes_a]
for name in ("scenes_b", "scenes_c"):
    try:
        MODS.append(__import__(name))
    except ImportError:
        pass
ALL = [f for m in MODS for f in m.ALL]


def grid(nums, path, cols=6):
    ims = [Image.open(f"images/scene_{n:02d}.png").resize((320, 180)) for n in nums]
    rows = (len(ims) + cols - 1) // cols
    g = Image.new("RGB", (320 * cols, 180 * rows), "white")
    for k, im in enumerate(ims):
        g.paste(im, ((k % cols) * 320, (k // cols) * 180))
    g.save(path)


if __name__ == "__main__":
    nums = [int(a) for a in sys.argv[1:]] or list(range(1, len(ALL) + 1))
    for n in nums:
        ALL[n - 1]()
    grid(nums, os.path.join(os.path.dirname(os.path.abspath(__file__)), "preview_scenes.png"))
    print("done", len(nums))
