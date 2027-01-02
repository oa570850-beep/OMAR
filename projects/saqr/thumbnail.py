"""الصورة المصغّرة (1280x720)."""
import os

from PIL import Image

import anim as A

DIR = os.path.dirname(os.path.abspath(__file__))
cv = A.Canvas()
A.rays((255, 196, 20), (220, 40, 60), (255, 255, 255), cx=960, cy=600)(cv)
for i, x in enumerate((1440, 1760)):
    A.soldier(cv, x, 0.0, h=720 - 60 * i, face=-1, k=i, gy=1000)
A.amir(cv, 520, 0.0, h=960, face=1, col=A.WH, mouth="o", brows="worried", sweat=True, gy=1200)
A.water(cv, 0.3, 900)
cv.rrect(160, 30, 1760, 260, 40, fill=(20, 24, 60), w=12)
A.text(cv, 960, 145, "طارده جيش كامل", 130, color=(255, 255, 255))
cv.rot_rect(960, 940, 1600, 200, -2, (228, 30, 50), (255, 255, 255), 14)
A.text(cv, 960, 940, "فأسّس دولة", 150, color=A.YEL, stroke=10, stroke_color=A.INK_)
cv.vignette(0.2)
cv.img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(DIR, "thumbnail.png"))
