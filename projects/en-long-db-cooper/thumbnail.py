"""YouTube thumbnail (1280x720), dialogue style: Cooper in sunglasses tells the terrified flight attendant
"I HAVE A BOMB." (speech bubble), the jet escaping into the night behind. Output: thumbnail.png"""
import os
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import anim as A  # noqa: E402
from PIL import Image  # noqa: E402


def main():
    cv = A.Canvas()
    A.cabin_bg(cv, "night", seats=())
    cv.rect(0, 0, A.W, A.H, fill=(120, 0, 0, 90), out=None)
    cv.glow(1450, 560, 520, (255, 60, 40), 120)
    A.woman(cv, 1470, 1420, h=1050, face=0, kind=A.FLO, arms=((215, 255), (-35, -75)), mouth="o",
            brows="worried", sweat=True, look=(-1, 0))
    for sx in (-1, 1):  # hands up in shock, drawn over the long hair
        pts = [(1470 + sx * 70, 730), (1470 + sx * 230, 590), (1470 + sx * 250, 430)]
        cv.line(pts, w=9)
        cv.circle(pts[-1][0], pts[-1][1] - 14, 22, fill=A.SKIN, w=5)
    for k in range(3):
        cv.arc(1470, 520, 330 + k * 40, 200 + 0, 235, w=7, c=(255, 255, 255, 180))
        cv.arc(1470, 520, 330 + k * 40, -55, -20, w=7, c=(255, 255, 255, 180))
    o, head, r = A.cooper(cv, 470, 1500, h=1350, face=0, sunglasses=True, arms=((100, 95), (80, 85)), mouth="flat",
                          brows="angry")
    A.bubble(cv, 1010, 150, 860, 190, "I HAVE A BOMB.", size=96, tail=(-1, 1), color=(200, 20, 20))
    A.text(cv, 1030, 990, "THEN HE VANISHED", 104, color=(255, 214, 60), stroke=12)
    cv.vignette(0.4)
    cv.img.resize((1280, 720), Image.LANCZOS).save(os.path.join(DIR, "thumbnail.png"))
    print("thumbnail.png")


if __name__ == "__main__":
    main()
