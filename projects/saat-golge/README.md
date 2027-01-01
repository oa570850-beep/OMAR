# Zamanı Durduran Saat 2: Gölge (الساعة التي توقف الزمن ٢: الظلّ)
الجزء الثاني من `projects/saat-alzaman`، لقناة «Hayal Dünyası». ينفصل ظلّ ليلى عنها ويريد مكانها.
```
npm install
python voices_tr.py 0,1,2 مجلد && python assemble.py ملفات_الجمل… && python timeline.py && python mix.py
node render.js all 3 && ffmpeg -framerate 24 -i frames/%05d.jpg -i audio/mix.wav -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart final.mp4
```
الأصوات Chatterbox (MIT)، والمؤثرات CC0 (`projects/daily-common/sfx_lib`) ومولّدة بالكود، والخط Baloo Bhaijaan 2 (OFL).
