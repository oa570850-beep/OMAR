"""الصورة المصغّرة ليوتيوب (1280x720): المعلّم المذعور أمام آخر مفتاح، ونص «٤٥٠ فولت… هل كنتَ ستضغط؟».
الإخراج: thumbnail.png
"""
import os

from PIL import Image

from lib import *  # noqa


def main():
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (90, 12, 16), (16, 6, 10))
    rays(cv, 520, 480, color=(255, 90, 60, 28), n=22)
    o, head, r = character(cv, 520, 2150, h=1850, face=0, arms=((100, 95), (80, 85)), brows="worried", mouth="o", sweat=True, **TEACHER)
    hx, hy = head
    for k in range(4):
        cv.ell(hx - 1.15 * r + k * 0.75 * r, hy - 1.05 * r - (k % 2) * 50, 16, 26, fill=(150, 200, 255), w=4)
    # آخر مفتاح وإصبع
    cv.rrect(860, 760, 1180, 1060, 20, fill=(70, 72, 80), w=6)
    cv.rect(880, 780, 1160, 840, fill=(30, 20, 20), w=3)
    text(cv, 1020, 812, "XXX", 46, color=(255, 70, 50))
    cv.glow(1020, 900, 200, (255, 80, 60), 170)
    cv.rrect(990, 880, 1050, 960, 6, fill=(230, 230, 230), w=4)
    spark(cv, 900, 760, s=1.0, seed=3)
    text(cv, 1480, 230, "٤٥٠ فولت", 190, color=(255, 214, 60), stroke=14)
    text(cv, 1480, 500, "هل كنتَ", 160, color=(255, 255, 255), stroke=12)
    text(cv, 1480, 730, "ستضغط؟", 170, color=(255, 255, 255), stroke=12)
    cv.rrect(1260, 900, 1720, 1020, 24, fill=(220, 40, 40), w=6)
    text(cv, 1490, 958, "تجربة حقيقية", 66, color=(255, 255, 255), stroke=4)
    cv.vignette(0.5)
    cv.img.resize((1280, 720), Image.LANCZOS).save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "thumbnail.png"))
    print("thumbnail.png")


if __name__ == "__main__":
    main()
