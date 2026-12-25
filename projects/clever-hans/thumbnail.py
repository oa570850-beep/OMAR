"""الصورة المصغّرة (1280x720)."""
import os

from PIL import Image

from lib import *  # noqa

CLOCK["t"] = 0.25
cv = Canvas()
cv.vgrad((0, 0, W, H), (20, 30, 60), (90, 50, 30))
cv.glow(520, 620, 800, (255, 200, 120), 120)
horse(cv, 470, 1090, s=1.9, tap=True)
text(cv, 1470, 190, "حصانٌ يحسب", 140, color=(255, 214, 60), stroke=12)
text(cv, 1470, 450, "وسرُّه", 180, color=(255, 255, 255), stroke=12)
text(cv, 1470, 700, "فيك أنت", 190, color=(255, 90, 70), stroke=14)
cv.rrect(1220, 880, 1720, 1000, 24, fill=(220, 40, 40), w=6)
text(cv, 1470, 938, "قصة حقيقية", 66, color=(255, 255, 255), stroke=4)
cv.vignette(0.4)
cv.img.resize((1280, 720), Image.LANCZOS).save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "thumbnail.png"))
