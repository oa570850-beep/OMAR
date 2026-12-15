"""هوية قناة «حكايات العقل» على يوتيوب وتيك توك وإنستغرام.
الإخراج:
- logo.png      800x800   صورة الحساب (تصلح للمنصات الثلاث؛ تُقصّ دائرةً)
- banner.png    2560x1440 غلاف يوتيوب (النص داخل المنطقة الآمنة 1546x423 في المنتصف)
- watermark.png 150x150   علامة الاشتراك المائية في فيديوهات يوتيوب
"""
import os
import sys

from PIL import Image

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(DIR, "..", "projects", "sleep-story"))
import lib  # noqa: E402
from lib import E, character, text, rays, brain, room, RANDY, DEMENT, VIEWER, GOLD, OUT, PAPER  # noqa: E402

NAME = "حكايات العقل"
TAG = "قصص حقيقية تشرح كيف يعمل عقلك"


def canvas(w, h):
    E.W, E.H = w, h
    lib.W, lib.H = w, h
    return E.Canvas()


def save(cv, name, size):
    cv.img.resize(size, Image.LANCZOS).save(os.path.join(DIR, name))
    print(name)


def mascot(cv, cx, cy, r, mouth="grin"):
    """رأس سامي (التميمة) بمركز ونصف قطر محدَّدين."""
    h = r / 0.16
    gy = cy + 0.835 * h
    return character(cv, cx, gy, h=h, face=0, arms=((100, 95), (80, 85)), brows="raised", mouth=mouth, **VIEWER)


def logo():
    cv = canvas(800, 800)
    cv.vgrad((0, 0, 800, 800), (120, 70, 40), (40, 22, 18))
    rays(cv, 400, 420, color=(255, 210, 140, 26), n=18)
    cv.glow(400, 400, 420, (255, 190, 110), 150)
    # مصباح فكرة مضيء خلف الرأس
    cv.glow(400, 150, 200, (255, 236, 150), 200)
    cv.circle(400, 150, 70, fill=(255, 226, 120), w=6)
    cv.rect(372, 212, 428, 246, fill=(170, 170, 176), w=5)
    for a in range(-180, 1, 30):
        cv.line([E.pt(400, 150, a, 95), E.pt(400, 150, a, 128)], w=7, c=(255, 230, 150))
    mascot(cv, 400, 470, 210)
    E.Canvas.vignette(cv, 0.45)
    save(cv, "logo.png", (800, 800))


def banner():
    cv = canvas(2560, 1440)
    room(cv, floor_y=1080, seed=5)
    cv.glow(1280, 700, 900, (255, 200, 120), 120)
    # شخصيات الفيديوهات على الجانبين (خارج المنطقة الآمنة على الحاسوب، تظهر على التلفاز)
    character(cv, 260, 1330, h=760, face=1, arms=((-40, -80), (110, 80)), mouth="grin", **RANDY)
    character(cv, 2300, 1330, h=760, face=-1, arms=((-150, -110), (70, 100)), mouth="grin", **DEMENT)
    brain(cv, 760, 300, s=0.45, glow=(255, 180, 160))
    E.wall_clock(cv, 1830, 300, r=95, pendulum=False)
    # المنطقة الآمنة: x 507..2053 ، y 508..931
    cv.rrect(560, 520, 2000, 920, 40, fill=(20, 14, 12, 170), out=None)
    text(cv, 1280, 650, NAME, 170, color=GOLD, stroke=10)
    text(cv, 1280, 815, TAG, 70, color=PAPER, stroke=5)
    save(cv, "banner.png", (2560, 1440))


def watermark():
    cv = canvas(300, 300)
    cv.circle(150, 150, 140, fill=(200, 40, 40), out=(255, 255, 255), w=10)
    mascot(cv, 150, 165, 80, mouth="smile")
    from PIL import ImageDraw
    img = cv.img.resize((150, 150), Image.LANCZOS).convert("RGBA")
    mask = Image.new("L", (600, 600), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, 599, 599], fill=255)
    img.putalpha(mask.resize((150, 150), Image.LANCZOS))
    img.save(os.path.join(DIR, "watermark.png"))
    print("watermark.png")


if __name__ == "__main__":
    logo()
    banner()
    watermark()
