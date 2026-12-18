"""YouTube thumbnail (1280x720): Cooper in sunglasses, the jet with its back stairs open in a storm, a jumper, flying cash.
Output: thumbnail.png"""
import math
import os
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import anim as A  # noqa: E402
from PIL import Image  # noqa: E402


def main():
    cv = A.Canvas()
    A.storm_bg(cv)
    A.rays(cv, 1300, 300, color=(255, 200, 120, 18), n=22)
    A.jet(cv, 1350, 250, s=0.75, face=1, night=True, stairs=1.0, ang=4)
    A.canopy(cv, 1080, 560, s=0.9, color=(240, 240, 230))
    A.tiny_jumper(cv, 1080, 760, s=1.3)
    cv.circle(1080, 700, 150, fill=None, out=(255, 50, 50), w=14)
    for k, (x, y, a) in enumerate(((1500, 520, 20), (1650, 640, -30), (1380, 700, 50), (1750, 420, 10), (1560, 820, -10))):
        A.bill(cv, x, y, s=1.0, ang=a)
    o, head, r = A.cooper(cv, 400, 1500, h=1500, face=0, sunglasses=True, arms=((100, 95), (80, 85)))
    A.text(cv, 1370, 900, "HE VANISHED", 138, color=(255, 214, 60), stroke=14)
    A.text(cv, 1370, 1020, "WITH $200,000", 92, color=(255, 255, 255), stroke=10)
    cv.vignette(0.45)
    cv.img.resize((1280, 720), Image.LANCZOS).save(os.path.join(DIR, "thumbnail.png"))
    print("thumbnail.png")


if __name__ == "__main__":
    main()
