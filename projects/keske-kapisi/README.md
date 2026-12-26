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
| `kapak_kisa.png` | 1080×1920 | غلاف الفيديو القصير |

## قواعد العالم الثابتة

- لون العين يدلّ على الروح: البرتقالي لدنيز، والأزرق للأب، والوردي لإليف. فإن تبدّل الجسد بقي لون الروح.
- يظهر اسم المتكلّم فوق الترجمة بلون روحه.
- لكلّ حلقة قاعدة واحدة أو ثلاث، وموعد نهائيّ هو الغروب، وثمن عاطفيّ للعودة.
- تنتهي الحلقة الطويلة بسرّ يفتح ما بعدها. السرّ الحاليّ: الأب عبر الباب وعمره عشر سنوات، ولم يعد.
- لا عنف ولا إهانة جسدية. الصراع في الكلام والمشاعر.

## نصوص القناة (تُنسخ كما هي)

**Ad:** Keşke Kapısı

**Kullanıcı adı önerileri:** @KeskeKapisi · @KeskeKapisiTR · @KeskeKapisiCizgi

**Açıklama:**
```
Hiç "keşke onun yerinde olsam" dedin mi? Dikkat et, kapı seni duyabilir.

Keşke Kapısı'nda Deniz, Elif ve ailesi, her bölümde bir dileğin içine düşüyor: beden değiştirmeler, tuhaf kurallar ve gün batımına kadar çözülmesi gereken sırlar. Kapının bekçisi Tokmak ise hiçbir şeyi kolaylaştırmıyor!

🚪 Uzun bölümler ve kısa videolar
🔔 Abone ol, bir sonraki kapıyı kaçırma.
```

## الفيديو الطويل: `final_long.mp4`

**Başlık:** Ya Bir Günlüğüne Babanın Yerine Geçseydin? | Keşke Kapısı 1. Bölüm

**Açıklama:**
```
Deniz ve babası aynı anda "keşke" dedi. Şimdi birbirlerinin bedenindeler ve gün batımına kadar, birbirlerine hiç söylemedikleri o cümleyi bulmak zorundalar.

@@CH@@

Sen bir günlüğüne kimin yerine geçmek isterdin? Yorumlara yaz!

#KeşkeKapısı #çizgifilm #animasyon
```
**Etiketler:** keşke kapısı, beden değiştirme, çizgi film, animasyon, baba oğul, türkçe animasyon, aile, ya olsaydı

**Sabit yorum:** Sence Kemal o kapıdan geçince ne oldu? 👀

## الفيديو القصير: `final_short.mp4`

**Başlık:** Ablamla Yer Değiştirdim! 😱 #shorts

**Açıklama:** Vazoyu kim kırdı? Gerçek ortaya çıkınca kapı açıldı. Sen kiminle yer değiştirirdin? #KeşkeKapısı #animasyon #shorts

## أفكار الحلقات التالية

| الطويلة | القصيرة |
|---|---|
| Ya Baban Hiç Geri Dönmediyse? (سرّ الأب والباب) | Ya Öğretmeninle Yer Değiştirseydin? |
| Ya Herkes Seni Bir Günlüğüne Unutsaydı? | Ya Bir Gün Hiç Yalan Söyleyemeseydin? |
| Ya Bir Günlüğüne Evin En Büyüğü Sen Olsaydın? | Ya Herkes Düşünceni Duysaydı? |
| Tokmak Kapıya Dönüşmeden Önce Kimdi? | Ya Annenin Bir Gününü Yaşasaydın? |

## إعادة الإنتاج

```
python voice.py 0 1                      # الأصوات (Chatterbox، رخصة MIT) بيئة مستقلة
python render.py long timeline           # التوقيت، و short للقصير
python render.py long part 0 4           # ثم 1 و2 و3 بالتوازي
python render.py long audio && python render.py long join
```
النصّان في `script_long.py` و`script_short.py`، والرسم في `engine.py`، ولقطات التفاصيل في `inserts.py`.
الأصوات مولَّدة بالذكاء الاصطناعي. المؤثرات من `../daily-common/sfx_lib` (‏CC0)، ولا توجد موسيقى. الخطّان Lalezar وBaloo Bhaijaan 2 برخصة OFL.
