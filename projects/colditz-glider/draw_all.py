"""رسم المشاهد كلها أو بعضها: python3 draw_all.py [أرقام المشاهد]
ويحفظ شبكة معاينة عمودية في preview_scenes.png."""
import os
import sys

from PIL import Image

import scenes

DIR = os.path.dirname(os.path.abspath(__file__))
ALL = ([scenes.s00] if hasattr(scenes, "s00") else [None]) + scenes.ALL


def grid(nums, path, cols=8):
    ims = [Image.open(os.path.join(DIR, "images", f"scene_{n:02d}.png")).resize((216, 384)) for n in nums]
    rows = (len(ims) + cols - 1) // cols
    g = Image.new("RGB", (216 * cols, 384 * rows), "white")
    for k, im in enumerate(ims):
        g.paste(im, ((k % cols) * 216, (k // cols) * 384))
    g.save(path)


if __name__ == "__main__":
    nums = [int(a) for a in sys.argv[1:]] or [n for n in range(len(ALL)) if ALL[n]]
    for n in nums:
        ALL[n]()
    grid(nums, os.path.join(DIR, "preview_scenes.png"))
    print("done", len(nums))
