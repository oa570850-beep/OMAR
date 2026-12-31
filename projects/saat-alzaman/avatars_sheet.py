"""يعرض الخيارات كما تظهر في يوتيوب: دوائر مرقّمة"""
import sys
from PIL import Image, ImageDraw, ImageFont
D = sys.argv[1]; R = 440; g = Image.new("RGB", (4 * 500 + 40, 2 * 580 + 40), "#f4f4f6"); d = ImageDraw.Draw(g); f = ImageFont.load_default(56)
for i in range(8):
    x = 50 + i % 4 * 500; y = 40 + i // 4 * 580; m = Image.new("L", (R * 2, R * 2)); ImageDraw.Draw(m).ellipse((0, 0, R * 2 - 1, R * 2 - 1), fill=255); g.paste(Image.open(f"{D}/{i+1}.png").convert("RGB").resize((R, R), 3), (x, y), m.resize((R, R), 3)); d.text((x + R / 2, y + R + 50), str(i + 1), fill="#22222a", font=f, anchor="mm")
g.save(sys.argv[2])
