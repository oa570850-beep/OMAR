"""الصورة المصغّرة (1280x720)."""
import os

from PIL import Image

from lib import *  # noqa

cv = Canvas()
cv.vgrad((0, 0, W, H), (16, 22, 48), (60, 30, 30))
fire(cv, 560, 1060, 2.6)
kid(cv, 270, "r", gy=1400, h=1150, face=1, mouth="o", brows="worried", arms=((100, 95), (80, 85)))
kid(cv, 830, "e", gy=1400, h=1150, face=-1, mouth="o", brows="worried", arms=((100, 95), (80, 85)))
text(cv, 1460, 200, "أطفالٌ أبرياء", 140, color=(255, 214, 60), stroke=12)
text(cv, 1460, 450, "صاروا", 180, color=(255, 255, 255), stroke=12)
text(cv, 1460, 690, "أعداء", 210, color=(255, 90, 70), stroke=14)
cv.rrect(1210, 880, 1710, 1000, 24, fill=(220, 40, 40), w=6)
text(cv, 1460, 938, "تجربة حقيقية", 66, color=(255, 255, 255), stroke=4)
cv.vignette(0.4)
cv.img.resize((1280, 720), Image.LANCZOS).save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "thumbnail.png"))
