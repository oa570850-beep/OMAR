---
name: video-edit
description: مونتاج فيديو الشرح بالرسوم العصوية بـ ffmpeg - دمج المشاهد، إضافة التعليق الصوتي والموسيقى والمؤثرات، ترجمة عربية، انتقالات، وتصدير أفقي أو عمودي. استخدمها عند طلب مونتاج أو تجميع أو تعديل فيديو (video edit, merge, subtitles, export).
---

# مهارة مونتاج الفيديو

الردود والنصوص بالعربية الفصحى. الأداة: `ffmpeg` و`ffprobe`.

## البنية المتوقعة للمجلد
```
scenes/scene_01.mp4 ...   مقاطع المشاهد (من image-animation أو video-ai)
audio/voice_01.mp3 ...    التعليق الصوتي لكل مشهد
audio/music.mp3           موسيقى خلفية (اختياري)
audio/sfx_*.mp3           مؤثرات (اختياري)
subs.srt                  ترجمة (اختياري)
```

## 1. توحيد المقاطع
كل مقطع بالأبعاد والمعدل نفسيهما قبل الدمج:
```bash
ffmpeg -y -i scene_01.mp4 -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:white,fps=30,format=yuv420p" -an -c:v libx264 -crf 18 norm_01.mp4
```

## 2. ربط صوت كل مشهد بمقطعه
اجعل مدة المقطع تساوي مدة الصوت (يُمدّ آخر إطار إن قصر المقطع):
```bash
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 voice_01.mp3)
ffmpeg -y -i norm_01.mp4 -i voice_01.mp3 -filter_complex "[0:v]tpad=stop_mode=clone:stop_duration=30[v]" -map "[v]" -map 1:a -t "$DUR" -c:v libx264 -crf 18 -c:a aac -b:a 192k part_01.mp4
```

## 3. الدمج
بلا انتقالات:
```bash
for f in part_*.mp4; do echo "file '$f'"; done > list.txt
ffmpeg -y -f concat -safe 0 -i list.txt -c copy joined.mp4
```
بانتقال تلاشٍ بين مقطعين (OFF = مدة الأول ناقص مدة الانتقال):
```bash
ffmpeg -y -i a.mp4 -i b.mp4 -filter_complex "[0:v][1:v]xfade=transition=fade:duration=0.5:offset=OFF[v];[0:a][1:a]acrossfade=d=0.5[a]" -map "[v]" -map "[a]" ab.mp4
```

## 4. الموسيقى مع خفضها تلقائيًا تحت الكلام
```bash
ffmpeg -y -i joined.mp4 -stream_loop -1 -i music.mp3 -filter_complex "[1:a]volume=0.25[m];[m][0:a]sidechaincompress=threshold=0.05:ratio=8:attack=20:release=300[duck];[0:a][duck]amix=inputs=2:duration=first:normalize=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k with_music.mp4
```
مؤثر في لحظة محددة (مثلًا 12.5 ث):
```bash
ffmpeg -y -i with_music.mp4 -i sfx_pop.mp3 -filter_complex "[1:a]adelay=12500|12500[s];[0:a][s]amix=inputs=2:duration=first:normalize=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac sfx.mp4
```

## 5. الترجمة العربية
- يلزم خط يدعم العربية. إن لم يظهر خط عربي في `fc-list :lang=ar` فثبّت: `apt-get install -y fonts-noto-core fonts-noto-ui-core` (أو استخدم خط Amiri/Cairo مرفقًا بالمشروع).
- أنشئ `subs.srt` من جمل التعليق الصوتي بتوقيتات المشاهد (مجموع مدد ملفات الصوت).
```bash
ffmpeg -y -i sfx.mp4 -vf "subtitles=subs.srt:force_style='FontName=Noto Sans Arabic,FontSize=22,PrimaryColour=&H00000000,OutlineColour=&H00FFFFFF,BorderStyle=1,Outline=2,Alignment=2,MarginV=40'" -c:a copy final_subs.mp4
```
- للنص الثابت على الشاشة استخدم `drawtext` مع `fontfile` لخط عربي و`text_shaping=1`.

## 6. التصدير
- يوتيوب أفقي: 1920x1080، `-c:v libx264 -crf 18 -preset slow -c:a aac -b:a 192k -movflags +faststart`.
- ريلز/تيك توك/شورتس: 1080x1920 — أعد التوحيد في الخطوة 1 بالأبعاد العمودية.
- ضبط مستوى الصوت النهائي: `-af loudnorm=I=-14:TP=-1.5:LRA=11`.

## التحقق قبل التسليم
- `ffprobe` للمدة والأبعاد ووجود مسار الصوت.
- استخرج إطارات للمعاينة: `ffmpeg -i final.mp4 -vf fps=1/5 preview_%02d.png` وانظر إليها للتأكد من ظهور الترجمة العربية متصلة الحروف وصحيحة الاتجاه.
- أرسل الملف النهائي للمستخدم ولا تُرسل الملفات الوسيطة.
