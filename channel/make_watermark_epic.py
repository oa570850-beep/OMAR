"""Glowing 150x150 watermark: gold ring, starburst, golden brain and the mascot. Output: watermark_epic.png"""
import math
import os

from PIL import Image, ImageDraw

import make_brand as B

E = B.E
S = 600
cv = B.canvas(S, S)
cv.vgrad((0, 0, S, S), (130, 40, 220), (255, 60, 110))
B.rays(cv, 300, 300, color=(255, 240, 180, 60), n=14)
cv.glow(300, 250, 300, (255, 220, 90), 220)
B.brain(cv, 300, 125, s=0.34, glow=(255, 220, 80))
B.mascot(cv, 300, 355, 165, mouth="grin")
for x, y, r in ((100, 190, 42), (500, 165, 34), (485, 420, 24), (105, 430, 22)):   # sparkles
    cv.poly([(x, y - r), (x + r * .25, y - r * .25), (x + r, y), (x + r * .25, y + r * .25), (x, y + r),
             (x - r * .25, y + r * .25), (x - r, y), (x - r * .25, y - r * .25)], fill=(255, 255, 255), w=3)
cv.circle(300, 300, 281, fill=None, out=(255, 200, 30), w=34)
cv.circle(300, 300, 296, fill=None, out=(255, 255, 255), w=8)
cv.circle(300, 300, 262, fill=None, out=(255, 245, 170), w=6)

img = cv.img.convert("RGBA").resize((S, S), Image.LANCZOS)
mask = Image.new("L", (S, S), 0)
ImageDraw.Draw(mask).ellipse([1, 1, S - 2, S - 2], fill=255)
img.putalpha(mask)
img.resize((150, 150), Image.LANCZOS).save(os.path.join(B.DIR, "watermark_epic.png"))
img.save("/tmp/claude-0/s/485598360602/scratchpad/wm_big.png")
