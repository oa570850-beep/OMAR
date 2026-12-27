"""الصورة المصغّرة (1280x720)."""
import math
import os

from PIL import Image

import anim as A

DIR = os.path.dirname(os.path.abspath(__file__))
cv = A.Canvas()
A.rays((255, 196, 20), (240, 90, 20), (255, 255, 255), cx=480, cy=600)(cv)
# نصف أيسر: السجّان بحجم كبير
cv.poly([(1010, 0), (1920, 0), (1920, 1080), (880, 1080)], fill=(20, 24, 60), out=None)
cv.line([(1010, 0), (880, 1080)], w=26, c=(255, 255, 255))
o, head, r = A.character(cv, 420, 1560, h=1300, face=1, coat=A.KHAKI, mouth="grin", brows="neutral", glasses=False, scarf=False,
                         arms=((60, 20), (110, 100)))
A.shades(cv, head, r, 1)
hx, hy = head
cv.chord([hx - 1.0 * r, hy - 1.45 * r, hx + 1.0 * r, hy - 0.15 * r], 180, 360, fill=(96, 82, 52), w=8)
cv.ell(hx + 0.4 * r, hy - 0.8 * r, 1.0 * r, 0.14 * r, fill=(70, 60, 40), w=6)
A.text(cv, 1440, 190, "زيٌّ واحد", 190, color=(255, 255, 255), stroke=16, stroke_color=A.INK_)
A.text(cv, 1440, 470, "حوّلهم إلى", 150, color=A.YEL, stroke=16, stroke_color=A.INK_)
cv.rot_rect(1440, 735, 780, 270, -4, (228, 30, 50), (255, 255, 255), 14)
A.text(cv, 1440, 735, "وحوش؟", 200, color=(255, 255, 255), stroke=10, stroke_color=A.INK_)
A.prisoner(cv, 860, 0.0, "8612", h=520, face=-1, mouth="o")
cv.rrect(1140, 930, 1740, 1040, 30, fill=A.YEL, w=8)
A.text(cv, 1440, 985, "التسجيل الذي قلب القصة", 46, color=A.INK_)
cv.vignette(0.25)
cv.img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(DIR, "thumbnail.png"))
