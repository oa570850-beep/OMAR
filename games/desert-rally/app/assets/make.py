"""يوزّع الأيقونة وشاشة البداية على مقاسات أندرويد وآيفون: python3 assets/make.py"""
from pathlib import Path
from PIL import Image, ImageDraw
A = Path(__file__).parent; R = A.parent
icon, wide, splash = (Image.open(A / f).convert('RGB') for f in ('icon.png', 'icon-wide.png', 'splash.png'))
res = R / 'android/app/src/main/res'
for n, k in dict(mdpi=1, hdpi=1.5, xhdpi=2, xxhdpi=3, xxxhdpi=4).items():
    d = res / f'mipmap-{n}'; s = int(48 * k); big = s * 4
    for name, shape in (('ic_launcher', 'r'), ('ic_launcher_round', 'c')):
        m = Image.new('L', (big, big)); g = ImageDraw.Draw(m)
        g.ellipse((0, 0, big - 1, big - 1), fill=255) if shape == 'c' else g.rounded_rectangle((0, 0, big - 1, big - 1), big * .2, fill=255)
        o = icon.resize((s, s), Image.LANCZOS).convert('RGBA'); o.putalpha(m.resize((s, s), Image.LANCZOS)); o.save(d / f'{name}.png')
    a = int(108 * k); wide.resize((a, a), Image.LANCZOS).save(d / 'ic_launcher_background.png')
    Image.new('RGBA', (a, a)).save(d / 'ic_launcher_foreground.png')
for f in res.glob('drawable*/splash.png'):
    w, h = Image.open(f).size; s = max(w, h); q = splash.resize((s, s), Image.LANCZOS)
    q.crop(((s - w) // 2, (s - h) // 2, (s - w) // 2 + w, (s - h) // 2 + h)).save(f, optimize=True)
x = R / 'ios/App/App/Assets.xcassets'
icon.save(x / 'AppIcon.appiconset/AppIcon-512@2x.png')
for f in (x / 'Splash.imageset').glob('*.png'):
    splash.save(f, optimize=True)
