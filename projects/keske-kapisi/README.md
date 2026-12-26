# Keşke Kapısı: حزمة القناة

> **Dilek tut. Kapıyı aç. Yer değiştir.** (تمنَّ. افتح الباب. بدّل مكانك.)

قناة كرتون تركية مستقلة. كلّ من يقول «keşke» (ليتني) يظهر له باب أزرق يحرسه مقبض نحاسيّ متكلّم اسمه Tokmak، فيعيش يومًا في حياة شخص آخر.

## ملفات القناة (`kanal/`)

| الملف | المقاس | الاستعمال |
|---|---|---|
| `logo.png` | 800×800 | صورة القناة |
| `banner.png` | 2560×1440 | لافتة يوتيوب، والاسم داخل المنطقة الآمنة |
| `filigran.png` | 150×150 شفافة | العلامة المائية |
| `karakterler.png` | 1920×1080 | بطاقة الشخصيات |
| `kapak_uzun.png` | 1280×720 | الصورة المصغّرة للفيديو الطويل |
| `kapak_kisa.png`، `kapak_kisa2.png` | 1080×1920 | غلافا الريلزين |

## قواعد العالم الثابتة

- لون العين يدلّ على الروح: البرتقالي لدنيز، والأزرق للأب، والوردي لإليف. فإن تبدّل الجسد بقي لون الروح.
- يظهر اسم المتكلّم فوق الترجمة بلون روحه.
- لكلّ حلقة قاعدة واحدة أو ثلاث، وموعد نهائيّ هو الغروب، وثمن عاطفيّ للعودة.
- تنتهي الحلقة الطويلة بسرّ يفتح ما بعدها. السرّ الحاليّ: الأب عبر الباب وعمره عشر سنوات، ولم يعد.
- لا عنف ولا إهانة جسدية. الصراع في الكلام والمشاعر.

## إنشاء القناة والنشر

الخطوات والنصوص التركية ومواعيد النشر في [`YOUTUBE.md`](YOUTUBE.md).

## أفكار الحلقات التالية

| الطويلة | القصيرة |
|---|---|
| Ya Baban Hiç Geri Dönmediyse? (سرّ الأب والباب) | Ya Öğretmeninle Yer Değiştirseydin? |
| Ya Herkes Seni Bir Günlüğüne Unutsaydı? | Ya Bir Gün Hiç Yalan Söyleyemeseydin? |
| Ya Bir Günlüğüne Evin En Büyüğü Sen Olsaydın? | Ya Herkes Düşünceni Duysaydı? |
| Tokmak Kapıya Dönüşmeden Önce Kimdi? | Ya Annenin Bir Gününü Yaşasaydın? |

## إعادة الإنتاج

```
GEMINI_KEY_FILE=... python gbatch.py gen     # أصوات Google AI Studio، طلبات قليلة لكل شخصية
python gbatch.py split dz0 dz1               # القصّ والتحقق (faster-whisper) إلى ses_final/
python render.py long timeline               # و short و short2
python render.py long part 0 4               # ثم 1 و2 و3 بالتوازي
python render.py long audio && python render.py long join
python brand.py a && python brand.py b       # الشعار والبانر والأغلفة
```
النصوص في `script_*.py`، والرسم في `engine.py`، ولقطات التفاصيل في `inserts.py`. المفتاح لا يُحفظ في المستودع أبدًا.
الأصوات مولَّدة بالذكاء الاصطناعي (Gemini TTS). المؤثرات من `../daily-common/sfx_lib` (‏CC0)، ولا توجد موسيقى. الخطّان Lalezar وBaloo Bhaijaan 2 برخصة OFL.
