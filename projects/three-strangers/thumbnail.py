"""الصورة المصغّرة (1280x720)."""
import os

from PIL import Image

import anim as A

DIR = os.path.dirname(os.path.abspath(__file__))
cv = A.Canvas()
A.rays((255, 196, 20), (240, 90, 20), (255, 255, 255), cx=960, cy=700)(cv)
for x, c, face in ((360, A.RC, 1), (1560, A.DC, -1), (960, A.EC, 0)):
    o, head, r = A.character(cv, x, 1500, h=1050, face=face, coat=c, mouth="o", brows="raised", glasses=False, scarf=False,
                             hair=False, arms=((70, 100), (110, 80)))
    A.curls(cv, head, r)
cv.rrect(330, 40, 1590, 280, 40, fill=(20, 24, 60), w=12)
A.text(cv, 960, 160, "وجهٌ واحد و٣ غرباء", 130, color=(255, 255, 255))
cv.rot_rect(960, 940, 1400, 190, -2, (228, 30, 50), (255, 255, 255), 14)
A.text(cv, 960, 940, "من كان يراقبهم؟", 126, color=A.YEL, stroke=10, stroke_color=A.INK_)
cv.vignette(0.2)
cv.img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(DIR, "thumbnail.png"))
