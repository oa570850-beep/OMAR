"""YouTube thumbnail (1280x720), dialogue style: the guard holds the fake head and shouts "IT'S A FAKE HEAD!"
(speech bubble) while the three men paddle away from the island at night. Output: thumbnail.png"""
import os
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import anim as A  # noqa: E402
from PIL import Image  # noqa: E402


def main():
    cv = A.Canvas()
    A.bay_bg(cv, night=True)
    A.island(cv, 1500, 560, s=0.7, night=True)
    A.raft(cv, 1420, 860, s=0.75, inflate=1.0)
    for k, kw in enumerate((A.MORRIS, A.JOHN, A.CLAR)):
        o, head, r = A.character(cv, 1420 + (k - 1) * 160, 850, h=320, face=1, sit=True, arms=((40, 80), (20, 50)),
                                 mouth="grin", brows="raised", **kw)
        A.paddle(cv, o[0][0], o[0][1], o[0][0] + 40, o[0][1] + 110, s=0.8)
    A.waves(cv, 0.0, 700, 1080, c=(200, 220, 255, 60), n=24)
    cv.glow(520, 600, 520, (255, 220, 160), 90)
    o, head, r = A.guard(cv, 470, 1500, h=1300, face=1, arms=((100, 95), (-20, -40)), mouth="o", brows="worried",
                         sweat=True)
    A.dummy_head(cv, o[1][0] + 90, o[1][1] - 60, s=2.0, ang=-15)
    A.bubble(cv, 1080, 150, 900, 190, "IT'S A FAKE HEAD!", size=92, tail=(-1, 1), color=(200, 20, 20))
    A.text(cv, 1420, 1000, "NEVER FOUND", 120, color=(255, 214, 60), stroke=12)
    cv.vignette(0.4)
    cv.img.resize((1280, 720), Image.LANCZOS).save(os.path.join(DIR, "thumbnail.png"))
    print("thumbnail.png")


if __name__ == "__main__":
    main()
