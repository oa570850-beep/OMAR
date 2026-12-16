"""الصورة المصغّرة ليوتيوب (1280x720): رجل سليم خلف القضبان وعليه ملصق «فصام»، ونص «أصحّاء… حُبسوا كمجانين!».
الإخراج: thumbnail.png
"""
import os

from PIL import Image

from lib import *  # noqa


def main():
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (20, 60, 44), (8, 18, 14))
    cv.glow(520, 420, 700, (150, 255, 190), 110)
    o, head, r = character(cv, 520, 2150, h=1850, face=0, arms=((100, 95), (80, 85)), brows="worried", mouth="o", **PSEUDO)
    for k in range(5):
        x = 120 + k * 200
        cv.line([(x, 0), (x, H)], w=30, c=(60, 66, 74))
        cv.line([(x - 7, 0), (x - 7, H)], w=7, c=(150, 156, 164))
    tag(cv, 560, 930, "فصام", size=90, ang=-8)
    text(cv, 1470, 220, "أصحّاء", 220, color=(255, 214, 60), stroke=14)
    text(cv, 1470, 480, "حُبسوا", 170, color=(255, 255, 255), stroke=12)
    text(cv, 1470, 710, "كمجانين", 170, color=(255, 255, 255), stroke=12)
    cv.rrect(1240, 880, 1700, 1000, 24, fill=(220, 40, 40), w=6)
    text(cv, 1470, 938, "تجربة حقيقية", 66, color=(255, 255, 255), stroke=4)
    cv.vignette(0.5)
    cv.img.resize((1280, 720), Image.LANCZOS).save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "thumbnail.png"))
    print("thumbnail.png")


if __name__ == "__main__":
    main()
