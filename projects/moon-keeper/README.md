# حارس القمر — فيديو قصير تجريبي (53 ثانية، 1080×1920)

قصة أصلية: ينطفئ القمر ذات ليلة، فيبحث حارسه الصغير «سراج» عن نورٍ يعيده، حتى تتبرّع مدينة كاملة بأنوار نوافذها.
مجسّمات ثلاثية الأبعاد مرسومة كلها بالبرمجة، بأدوات مجانية فقط، وبلا موسيقى (مؤثرات صوتية فقط).

## الملفات
- `dialogue.json` الحوار وأصوات الشخصيات
- `world.js` العالم والشخصيات والكاميرا والإضاءة (Three.js، وحركات GSAP)، وكل إطار دالة في الزمن
- `timeline.py` التوقيت والكتابة من الصوت، و`mix.py` المؤثرات والمزج، و`render.js` تصيير الإطارات

## إعادة البناء
```
npm install
python ../daily-common/voices.py .      # بيئة Chatterbox؛ الجمل محفوظة في audio/lines
python timeline.py && python mix.py
node render.js all 4                    # أو: node render.js test 7.5 26.8
ffmpeg -framerate 24 -i frames/%05d.jpg -i audio/mix.wav -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart final.mp4
```

## المصادر
- الأصوات: Chatterbox (MIT). سراج بنبرة الراوي، والنجمة وليلى بصوت نسائي هادئ مرجعه `ljspeech` (عيّنة من Piper، بياناتها في الملكية العامة). `recast.py` يُدخل التسجيلات المختارة.
- المؤثرات: `daily-common/sfx_lib` (CC0) مع أصوات مولّدة بالبرمجة. الخط: Baloo Bhaijaan 2 (OFL).
