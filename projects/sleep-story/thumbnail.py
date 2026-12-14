"""الصورة المصغّرة ليوتيوب (1280x720): وجه راندي المنهك بعينين محمرّتين، ونص كبير «١١ يومًا بلا نوم!».
الإخراج: thumbnail.png
"""
import os

from PIL import Image

from lib import *  # noqa


def tired_eyes(cv, hx, hy, r):
    for sx in (-1, 1):
        ex, ey = hx + sx * 0.36 * r, hy - 0.02 * r
        # هالات سوداء تحت العينين
        cv.ell(ex, ey + 0.2 * r, 0.27 * r, 0.16 * r, fill=(90, 70, 100, 150), out=None)
        cv.ell(ex, ey, 0.24 * r, 0.2 * r, fill=(255, 252, 245), w=6)
        # عروق حمراء
        for a in (-20, 15, 160, 200, 120):
            p0 = pt(ex, ey, a, 0.23 * r)
            cv.line([p0, pt(ex, ey, a + 8, 0.13 * r), pt(ex, ey, a - 6, 0.09 * r)], w=3, c=(220, 60, 60, 200))
        cv.circle(ex + sx * 0.02 * r, ey, 0.065 * r, fill=(20, 16, 16), out=None)
        cv.circle(ex + sx * 0.02 * r - 0.02 * r, ey - 0.025 * r, 0.02 * r, fill=(255, 255, 255), out=None)
        # جفن متدلٍّ
        cv.chord([ex - 0.25 * r, ey - 0.22 * r, ex + 0.25 * r, ey + 0.18 * r], 200, 340, fill=SKIN, w=6)


def main():
    cv = Canvas()
    cv.vgrad((0, 0, W, H), (70, 10, 14), (14, 6, 10))
    rays(cv, 520, 560, color=(255, 90, 60, 26), n=22)
    cv.glow(520, 560, 700, (255, 80, 60), 120)
    o, head, r = character(cv, 540, 2280, h=2000, face=0, arms=((100, 95), (80, 85)),
                           brows="worried", mouth="wavy", sweat=True, **RANDY)
    hx, hy = head
    tired_eyes(cv, hx, hy, r)
    # ساعة صغيرة متشققة عند الكتف
    clock_face(cv, 980, 250, 120, hour=3, minute=0)
    cv.line([(925, 175), (960, 230), (940, 280), (985, 330)], w=5, c=OUT)
    # النص على اليمين
    text(cv, 1480, 330, "١١ يومًا", 230, color=(255, 214, 60), stroke=14)
    from PIL import ImageFont
    w = ImageFont.truetype(FONT, 170).getlength("بلا نوم")
    text(cv, 1500, 590, "بلا نوم", 170, color=(255, 255, 255), stroke=12)
    text(cv, 1500 - w / 2 - 50, 575, "!", 180, color=(255, 214, 60), stroke=12)
    cv.rrect(1240, 790, 1720, 920, 24, fill=(220, 40, 40), w=6)
    text(cv, 1480, 850, "قصة حقيقية", 72, color=(255, 255, 255), stroke=4)
    cv.vignette(0.55)
    img = cv.img.resize((1280, 720), Image.LANCZOS)
    img.save(os.path.join(DIR, "thumbnail.png"))
    print("thumbnail.png")


if __name__ == "__main__":
    main()
