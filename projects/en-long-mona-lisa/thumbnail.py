"""YouTube thumbnail (1280x720): the empty wall with four hooks, the thief grinning with the Mona Lisa under his arm.
Output: thumbnail.png"""
import os
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import anim as A  # noqa: E402
from PIL import Image  # noqa: E402


def main():
    cv = A.Canvas()
    A.gallery_bg(cv, "hooks", seed=1)
    cv.rect(0, 0, A.W, A.H, fill=(0, 0, 0, 70), out=None)
    cv.rect(960 - 160, 420 - 222, 960 + 160, 420 + 222, fill=(170, 80, 72), out=None)  # the faded spot on the wall
    for k in range(0, 320, 40):
        cv.line([(800 + k, 198), (820 + k, 198)], w=6, c=(255, 230, 200))
        cv.line([(800 + k, 642), (820 + k, 642)], w=6, c=(255, 230, 200))
    for k in range(0, 444, 40):
        cv.line([(800, 198 + k), (800, 218 + k)], w=6, c=(255, 230, 200))
        cv.line([(1120, 198 + k), (1120, 218 + k)], w=6, c=(255, 230, 200))
    A.hooks(cv, 960, 420, 1.25)
    A.qmark(cv, 960, 480, 200)
    cv.glow(1520, 600, 420, (255, 220, 140), 150)
    o, head, r = A.character(cv, 1380, 1060, h=720, face=0, arms=((80, 95), (20, 60)), mouth="grin", brows="raised",
                             wink=True, **{k: v for k, v in A.LOOKS["VINCENZO"].items() if not k.startswith("_")})
    A.cap(cv, head, r, face=0, color=(70, 60, 50))
    A.mona(cv, 1640, 640, 1.15, glow=120)
    cv.arrow(560, 700, 860, 560, c=(255, 50, 50), w=22, head=60)
    A.text(cv, 430, 790, "EMPTY!", 100, color=(255, 70, 60), stroke=10)
    A.text(cv, 960, 130, "HE STOLE THE", 110, color=(255, 255, 255), stroke=12)
    A.text(cv, 960, 270, "MONA LISA", 170, color=(255, 214, 60), stroke=14)
    cv.vignette(0.4)
    cv.img.resize((1280, 720), Image.LANCZOS).save(os.path.join(DIR, "thumbnail.png"))
    print("thumbnail.png")


if __name__ == "__main__":
    main()
