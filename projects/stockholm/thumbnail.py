"""الصورة المصغّرة (1280x720)."""
import os

from PIL import Image

import anim as A

DIR = os.path.dirname(os.path.abspath(__file__))
cv = A.Canvas()
A.rays((255, 196, 20), (220, 40, 60), (255, 255, 255), cx=960, cy=700)(cv)
A.kri(cv, 520, 0.0, h=1000, face=1, who=None, mouth="smile", brows="raised", gy=1320)
A.olsson(cv, 1420, 0.0, h=1040, face=-1, who=None, gy=1320)
A.text(cv, 960, 540, "؟", 380, color=(255, 255, 255), stroke=14, stroke_color=A.INK_)
cv.rrect(280, 30, 1640, 270, 40, fill=(20, 24, 60), w=12)
A.text(cv, 960, 150, "خطفها ٦ أيام", 140, color=(255, 255, 255))
cv.rot_rect(960, 930, 1500, 200, -2, (228, 30, 50), (255, 255, 255), 14)
A.text(cv, 960, 930, "فدافعت عنه", 140, color=A.YEL, stroke=10, stroke_color=A.INK_)
cv.vignette(0.2)
cv.img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(DIR, "thumbnail.png"))
