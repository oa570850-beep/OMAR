# Ay Bekçisi: النسخة التركية من «حارس القمر»
الفيديو الأول لقناة «Hayal Dünyası». العالم نفسه من `../moon-keeper`، بحوار تركي.
```
npm install
python voices_tr.py 0,1,2 مجلد && python assemble.py ملفات_الجمل… && python timeline.py && python mix.py
node render.js all 4 && ffmpeg -framerate 24 -i frames/%05d.jpg -i audio/mix.wav -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart final.mp4
```
الأصوات: Chatterbox (MIT)، والمؤثرات CC0، والخط Baloo Bhaijaan 2 (OFL).
