"""New 2560x1440 YouTube banner. Everything important sits in the desktop strip y 508..931 (safe x 507..2053)."""
import math
import os
import random

import make_brand as B

E = B.E
cv = B.canvas(2560, 1440)
cv.vgrad((0, 0, 2560, 720), (18, 8, 56), (92, 28, 150))
cv.vgrad((0, 720, 2560, 1440), (92, 28, 150), (20, 6, 40))
B.rays(cv, 1280, 720, color=(255, 190, 90, 34), n=28)
cv.glow(1280, 720, 1000, (255, 90, 170), 130)
cv.glow(330, 720, 420, (60, 200, 255), 150)
cv.glow(2230, 720, 420, (255, 190, 60), 150)
rnd = random.Random(7)
for _ in range(420):   # stars
    x, y, r = rnd.randrange(2560), rnd.randrange(1440), rnd.choice((2, 2, 3, 4))
    cv.circle(x, y, r, fill=(255, 245, 220), out=None)


def spark(x, y, r, c=(255, 235, 150)):
    cv.glow(x, y, r * 2, c, 130)
    cv.poly([(x, y - r), (x + r * .2, y - r * .2), (x + r, y), (x + r * .2, y + r * .2), (x, y + r),
             (x - r * .2, y + r * .2), (x - r, y), (x - r * .2, y - r * .2)], fill=(255, 255, 255), out=None)


for a in ((560, 545, 30), (2010, 565, 36), (600, 900, 22), (1950, 895, 24), (900, 330, 34), (1750, 1100, 40)):
    spark(*a)

B.mascot(cv, 300, 735, 150, mouth="grin")   # the hero, left
B.mascot(cv, 2130, 745, 140, mouth="smile")
B.brain(cv, 2390, 680, s=0.40, glow=(255, 200, 90))
B.brain(cv, 300, 562, s=0.18, glow=(120, 220, 255))
for x, y, s, c in ((130, 600, 110, (120, 230, 255)), (480, 640, 80, (255, 220, 90)),
                   (1940, 640, 90, (255, 220, 90)), (2480, 860, 100, (255, 130, 190))):
    B.text(cv, x, y, "؟", s, color=c, stroke=6)

cv.glow(1280, 690, 620, (255, 170, 40), 90)
cv.rrect(585, 532, 1975, 912, 70, fill=(255, 196, 40), out=None)
cv.rrect(595, 542, 1965, 902, 62, fill=(24, 10, 50), out=None)
B.text(cv, 1286, 672, B.NAME, 185, color=(120, 60, 0), stroke=14, stroke_color=(120, 60, 0))   # drop shadow
B.text(cv, 1280, 662, B.NAME, 185, color=(255, 214, 60), stroke=8, stroke_color=(255, 245, 190))
B.text(cv, 1280, 825, B.TAG, 66, color=(255, 255, 255), stroke=5, stroke_color=(60, 20, 90))
B.save(cv, "banner_epic.png", (2560, 1440))
