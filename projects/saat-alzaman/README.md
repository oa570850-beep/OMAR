# Zamanı Durduran Saat (الساعة التي توقف الزمن)
الفيديو الثاني لقناة «Hayal Dünyası». عالم من الصلصال (Three.js)، وكل إطار دالة في الزمن.
```
npm install
python voices_tr.py 0,1,2 مجلد && python assemble.py ملفات_الجمل… && python timeline.py && python mix.py
node render.js all 4 && ffmpeg -framerate 24 -i frames/%05d.jpg -i audio/mix.wav -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart final.mp4
```
- `people.js`: ليلى والشيخ وأهل السوق، `world.js`: السوق واللقطات، `avatars.mjs`: خيارات الصورة والغلاف.
- `dialogue.saudi.json`: نص باللهجة السعودية لم يُستعمل. `voices_ar.py`: للتسجيل بالعربية.
- الأصوات Chatterbox (MIT)، والمؤثرات CC0، والخط Baloo Bhaijaan 2 (OFL).
