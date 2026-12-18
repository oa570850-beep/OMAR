"""YouTube thumbnail (1280x720): the fake head with a red arrow, the island at night under the searchlight,
three men on the raincoat raft. Output: thumbnail.png"""
import os
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import anim as A  # noqa: E402
from PIL import Image  # noqa: E402


def main():
    cv = A.Canvas()
    A.bay_bg(cv, night=True)
    A.island(cv, 1380, 640, s=0.85, night=True)
    cv.glow(1650, 330, 70, (255, 250, 200), 200)
    A.raft(cv, 1300, 900, s=0.9, inflate=1.0)
    for k, kw in enumerate((A.MORRIS, A.JOHN, A.CLAR)):
        x = 1300 + (k - 1) * 190
        o, head, r = A.character(cv, x, 890, h=380, face=1, sit=True, arms=((40, 80), (20, 50)), mouth="flat",
                                 brows="worried", **kw)
        A.paddle(cv, o[0][0], o[0][1], o[0][0] + 50, o[0][1] + 130, s=0.9)
    A.waves(cv, 0.0, 700, 1080, c=(200, 220, 255, 60), n=24)
    cv.glow(330, 560, 320, (255, 220, 160), 110)
    A.dummy_head(cv, 330, 560, s=3.4, ang=-12)
    cv.arrow(700, 280, 520, 430, c=(255, 50, 50), w=22, head=60)
    A.text(cv, 330, 860, "FAKE HEAD!", 96, color=(255, 70, 60), stroke=10)
    A.text(cv, 1300, 150, "ESCAPED ALCATRAZ", 120, color=(255, 255, 255), stroke=12)
    A.text(cv, 1300, 290, "NEVER FOUND", 140, color=(255, 214, 60), stroke=14)
    cv.vignette(0.4)
    cv.img.resize((1280, 720), Image.LANCZOS).save(os.path.join(DIR, "thumbnail.png"))
    print("thumbnail.png")


if __name__ == "__main__":
    main()
