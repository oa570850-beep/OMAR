"""الصورة المصغّرة ليوتيوب (1280x720): وجه غيج المذهول والفولاذ يخترق رأسه، ونص «فولاذ في رأسه… وعاش!».
الإخراج: thumbnail.png
"""
import os

from PIL import Image, ImageFont

from lib import *  # noqa


def main():
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (80, 12, 14), (14, 6, 10))
    rays(cv, 520, 520, color=(255, 110, 60, 28), n=22)
    explosion(cv, 160, 200, 110, seed=5)
    o, head, r = character(cv, 540, 2150, h=1850, face=0, arms=((100, 95), (80, 85)), brows="raised", mouth="o", **GAGE)
    hx, hy = head
    rod(cv, hx + 1.0 * r, hy + 2.0 * r, hx + 0.5 * r, hy + 0.32 * r, w=64)
    rod(cv, hx + 0.12 * r, hy - 0.85 * r, hx - 0.25 * r, hy - 1.9 * r, w=64)
    cv.ell(hx + 0.5 * r, hy + 0.36 * r, 40, 22, fill=(110, 24, 24), out=None)
    cv.ell(hx + 0.12 * r, hy - 0.86 * r, 46, 24, fill=(110, 24, 24), out=None)
    # النص على اليمين
    text(cv, 1440, 300, "فولاذ", 250, color=(255, 214, 60), stroke=14)
    text(cv, 1440, 560, "في رأسه", 170, color=(255, 255, 255), stroke=12)
    w = ImageFont.truetype(FONT, 170).getlength("وعاش")
    text(cv, 1480, 790, "وعاش", 170, color=(255, 255, 255), stroke=12)
    text(cv, 1480 - w / 2 - 50, 775, "!", 180, color=(255, 214, 60), stroke=12)
    cv.rrect(1240, 930, 1720, 1050, 24, fill=(220, 40, 40), w=6)
    text(cv, 1480, 988, "قصة حقيقية", 70, color=(255, 255, 255), stroke=4)
    cv.vignette(0.5)
    img = cv.img.resize((1280, 720), Image.LANCZOS)
    img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "thumbnail.png"))
    print("thumbnail.png")


if __name__ == "__main__":
    main()
