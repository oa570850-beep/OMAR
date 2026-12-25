"""صور ثابتة للمعاينة وللخطّاف: python3 draw_all.py"""
from PIL import Image

import lib
import scenes_a as S

lib.CLOCK["t"] = 1.9
for n, f in enumerate(S.SC):
    cv = lib.Canvas()
    f(cv)
    cv.save(f"scene_{n:02d}.png")
g = Image.new("RGB", (320 * 7, 180 * 9), "white")
for n in range(len(S.SC)):
    g.paste(Image.open(f"images/scene_{n:02d}.png").resize((320, 180)), ((n % 7) * 320, (n // 7) * 180))
g.save("preview_scenes.png")
print(len(S.SC))
