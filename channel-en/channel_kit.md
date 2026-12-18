# حزمة القناة الإنجليزية: «Sketchy History»

> History's wildest true stories, sketched.
> أغرب القصص الحقيقية في التاريخ، مرسومة.

قناة مستقلة تمامًا عن «حكايات العقل»، في كل شيء:

| | حكايات العقل (العربية) | Sketchy History (الإنجليزية) |
|---|---|---|
| المجال | علم النفس والعقل والمشكلات اليومية | السرقات والمحتالون والألغاز وغرائب التاريخ |
| الراوي على الشاشة | سامي (نظارة ووشاح أزرق) | **المحقق «سكيتش»** (معطف بيج، قبعة فيدورا، عدسة مكبّرة) |
| الألوان | بني دافئ وذهبي | **أسود «نوار» وأصفر شريط الشرطة** |
| الأسلوب | يشرح ما يحدث في العقل | يفتح «ملف قضية»: من، وكيف، وأين كان الخطأ |
| القصص | — | قصص جديدة كليًّا، لا تُعاد قصص القناة العربية |

كل النصوص التي ستلصقها في المنصات مكتوبة بالإنجليزية داخل المربعات، والشرح بالعربية.

---

## ١. الاسم والمعرّف

**لماذا «Sketchy History»؟** تلاعب لفظي: «sketch» تعني رسمة، و«sketchy» تعني مريب ومشبوه. فالاسم يقول: «تاريخ مرسوم» و«تاريخ مريب» معًا، وهذا بالضبط محتوى القناة.

| المنصة | الاسم المعروض | المعرّف المقترح (بالترتيب) |
|---|---|---|
| يوتيوب | Sketchy History | ‎@SketchyHistory ← ‎@SketchyHistoryTV ← ‎@TheSketchyHistory |
| تيك توك | Sketchy History | ‎@sketchyhistory ← ‎@sketchy.history ← ‎@sketchyhistorytv |
| إنستغرام | Sketchy History | ‎@sketchyhistory ← ‎@sketchy.history ← ‎@sketchyhistorytv |
| فيسبوك | Sketchy History | ‎@SketchyHistoryTV |

- لا أستطيع التحقق من توفّر المعرّف من هنا. جرّب الأول، فإن كان محجوزًا فانتقل إلى التالي، واجعله واحدًا في كل المنصات قدر الإمكان.

## ٢. ملفات الهوية (في مجلد `channel-en/`)

| الملف | المقاس | أين يُرفع |
|---|---|---|
| `logo.png` | 800×800 | صورة الحساب في كل المنصات (تُقصّ دائرةً تلقائيًّا) |
| `banner.png` | 2560×1440 | لافتة يوتيوب (الاسم داخل المنطقة الآمنة، فيظهر على الهاتف والحاسوب) |
| `watermark.png` | 150×150 شفافة | علامة يوتيوب المائية: الإعدادات ← التخصيص ← العلامة التجارية |

لإعادة توليدها بعد أي تعديل: `python3 channel-en/make_brand.py`
عناصر الهوية المشتركة للفيديوهات (المحقق، وشريط الشرطة، ومشهد الاشتراك): `projects/en-common/en.py`

**فيديو تعريف القناة (Trailer):** فيديو برج إيفل المتحرك `projects/en-eiffel-tower/final_male.mp4` (أو النسخة النسائية).

---

## ٣. وصف قناة يوتيوب (About)
```
🕵️ Welcome to Sketchy History, where we open history's shadiest files.

A con man who sold the Eiffel Tower. A hijacker who jumped out of a plane and vanished forever. A ship found sailing with no one on board.

Every week, Inspector Sketch opens a new case file and walks you through the wildest TRUE stories ever: legendary scams, impossible heists, unsolved mysteries and the weirdest moments in history. All animated, short, fun, and 100% real.

📁 Case files:
▪️ Con Men: geniuses who fooled everyone
▪️ Heists: perfect plans and the tiny mistakes that ruined them
▪️ Unsolved: mysteries that still have no answer
▪️ History's Weirdest: you won't believe these really happened

🎬 New Shorts every day. New full case every Saturday.
🔔 Subscribe and ring the bell. The next file is even sketchier.
```

**الكلمات المفتاحية للقناة** (الإعدادات ← القناة ← الكلمات الرئيسية):
```
sketchy history, true stories, history stories, famous scams, con artist, heist stories, unsolved mysteries, weird history, history explained, animated history, crazy true stories, history facts
```

## ٤. نبذات المنصات الأخرى

**تيك توك (أقل من 80 حرفًا):**
```
🕵️ History's shadiest TRUE stories, animated 📁 New case daily 👇
```

**إنستغرام (أقل من 150 حرفًا):**
```
🕵️ Sketchy History
Con men, heists & unsolved mysteries
📁 100% true, fully animated
🎬 New case every day 👇
```

**فيسبوك (الصفحة):**
```
Sketchy History: history's shadiest true stories, from legendary con men and impossible heists to unsolved mysteries and the weirdest moments ever, told in short animated case files by Inspector Sketch. New case every day 🕵️📁
```

**X / تويتر (أقل من 160 حرفًا):**
```
History's shadiest TRUE stories, animated 🕵️ Con men, heists, unsolved mysteries & weird history. New case file every day 📁
```

---

## ٥. قوائم التشغيل (Playlists)

| القائمة | الوصف (انسخه) |
|---|---|
| **🎩 Con Men** | `Genius scammers who fooled banks, governments and entire countries.` |
| **💰 Heists** | `Impossible robberies, and the tiny mistakes that got the thieves caught.` |
| **❓ Unsolved** | `True cases that still have no answer. What do YOU think happened?` |
| **🤯 History's Weirdest** | `Strange moments in history you won't believe really happened.` |
| **📁 All Case Files** | `Every Sketchy History Short in one place.` |

ضع فيديو برج إيفل في «Con Men» و«All Case Files».

---

## ٦. إعدادات القناة (مرة واحدة)

1. **البلد:** الولايات المتحدة، ولغة القناة الإنجليزية (الإعدادات ← القناة ← المعلومات الأساسية). هذا يرفع قيمة الإعلانات.
2. **الجمهور:** «لا، ليس مصممًا للأطفال». مهمّ جدًّا: لو اخترت «للأطفال» تُلغى الإعلانات المخصّصة والتعليقات.
3. **إعدادات الرفع الافتراضية** (الإعدادات ← الإعدادات الافتراضية للتحميل):
   - الفئة: **Education** (التعليم).
   - لغة الفيديو والعنوان: English.
   - الوسوم الافتراضية: `sketchy history, true story, history, animated story`.
4. **المحتوى المعدَّل أو الاصطناعي:** فعّله عند رفع كل فيديو، لأن صوت الراوي مولَّد بالذكاء الاصطناعي. لا يقلّل الوصول، ويحميك من العقوبة.
5. **التحقق من القناة** برقم الهاتف، لتفعيل الصور المصغّرة المخصّصة والفيديوهات الأطول من 15 دقيقة.
6. **العلامة المائية:** ارفع `watermark.png`، واجعلها تظهر «طوال الفيديو».

---

## ٧. شكل الفيديو (ثابت في كل الحلقات)

1. **الخطّاف (3 ثوانٍ):** جملة صادمة بنص أصفر كبير.
2. **الاشتراك:** المحقق سكيتش يرفع قبعته ويشير إلى زر SUBSCRIBE الأصفر، وتهتز الجرس. جملة واحدة قصيرة.
3. **القصة:** مشاهد متحركة بالكامل، وعنوان كل مشهد في **شريط أصفر بنص أسود** أعلى الشاشة، وترجمة الكلام في المنتصف.
4. **الخاتمة:** سؤال للتعليقات، ثم مشهد الاشتراك مرة أخرى.

## ٨. قالب وصف كل فيديو
```
{One-line hook from the video}

{Two sentences that tease the story without giving away the ending}

{Question for the comments} 👇
Subscribe for more of history's sketchiest stories: @SketchyHistory

📁 More case files:
▪️ Con Men: {playlist link}
▪️ Heists: {playlist link}

#history #truestory #shorts
```

**صيغة التعليق المثبَّت:** سؤال يقسم المشاهدين إلى رأيين، مثل:
`Case closed… or not? Would YOU have fallen for it? 👇`

---

## ٩. جدول النشر

- **شورتس يوميًّا** (60–80 ثانية، عمودي، متحرك): الساعة **3 مساءً بتوقيت نيويورك** (11 مساءً بتوقيت السعودية).
- **فيديو طويل كل سبت** (8–12 دقيقة، أفقي): مصدر الربح الحقيقي.
- انشر الشورتس نفسه على تيك توك وإنستغرام ريلز وفيسبوك ريلز في اليوم نفسه، **بلا علامة يوتيوب المائية**.

### الأسبوع الأول
| اليوم | الفيديو | القائمة | الحالة |
|---|---|---|---|
| ١ | He Sold the Eiffel Tower… Then Tried to Sell It Again | Con Men | ✅ جاهز |
| ٢ | The Hijacker Who Jumped Out of a Plane and Vanished (D.B. Cooper) | Unsolved | يُجهَّز |
| ٣ | The $500M Art Heist That's Still Unsolved (Gardner Museum) | Heists | يُجهَّز |
| ٤ | The Fake Country That Sold Land to Thousands (Poyais) | Con Men | يُجهَّز |
| ٥ | The Ship Found Sailing With No One On Board (Mary Celeste) | Unsolved | يُجهَّز |
| ٦ | The Thieves Who Tunneled Into a Bank Under Brazil | Heists | يُجهَّز |
| ٧ | The Town Where People Danced Until They Died (1518) | History's Weirdest | يُجهَّز |

---

## ١٠. أربعون فكرة جديدة (كلها قصص حقيقية)

### 🎩 Con Men (محتالون)
1. The Fake Country That Sold Land to Thousands (Gregor MacGregor, Poyais)
2. The Man Who Invented the Ponzi Scheme (Charles Ponzi)
3. The Fake Heiress Who Fooled New York's Elite (Anna Delvey)
4. The Man Who Sold Fake Hitler Diaries for Millions (1983)
5. The Forger Who Fooled the Nazis With a Fake Vermeer (Han van Meegeren)
6. The Imposter Who Performed Real Surgery at Sea (Ferdinand Demara)
7. The Woman Who Claimed to Be a Lost Russian Princess (Anna Anderson)
8. The Con Man Who Lied About His Own Lies (Frank Abagnale): تنبيه: كشف باحثون أن كثيرًا من قصته الشهيرة مختلَق، فاروِها من هذه الزاوية.
9. The Man Who "Sold" the Brooklyn Bridge Again and Again (George C. Parker)
10. The Man Who Faked His Own Death in a Canoe (John Darwin, 2002)

### 💰 Heists (سرقات)
11. The $500M Art Heist That's Still Unsolved (Gardner Museum, 1990)
12. The Thieves Who Tunneled Into a Bank Under Brazil (Banco Central, 2005)
13. The Pensioners Who Pulled Off Britain's Biggest Heist (Hatton Garden, 2015)
14. The $1 Billion Bank Hack Stopped by a Typo (Bangladesh Bank, 2016)
15. The Man Who Stole a Tank and Drove It Through a City (San Diego, 1995)
16. The Great Train Robbery and the Fatal Game of Monopoly (1963)
17. The Thieves Who Stole a 100kg Gold Coin (Berlin, 2017)
18. The Crown Jewels Thief Who Got a Royal Pardon (Colonel Blood, 1671)
19. The Heist of 10,000 Wheels of Parmesan Cheese
20. The Robbers Who Stole $1M of Maple Syrup (Quebec, 2012)

### ❓ Unsolved (ألغاز)
21. The Hijacker Who Jumped Out of a Plane and Vanished (D.B. Cooper, 1971)
22. The Ship Found Sailing With No One On Board (Mary Celeste)
23. The Man on the Beach With a Secret Code in His Pocket (Somerton Man)
24. The Lighthouse Keepers Who Vanished Overnight (Flannan Isles, 1900)
25. The Hikers Who Fled Their Tent Into the Snow (Dyatlov Pass)
26. The Colony That Disappeared, Leaving One Word Behind (Roanoke)
27. The Book Nobody Can Read (The Voynich Manuscript)
28. The Plane That Vanished Without a Trace (Amelia Earhart)

### 🤯 History's Weirdest (غرائب التاريخ)
29. The Town Where People Danced Until They Died (Strasbourg, 1518)
30. The War Australia Lost… to Birds (The Emu War, 1932)
31. The Molasses Flood That Drowned a City Street (Boston, 1919)
32. The Soldier Who Kept Fighting for 29 Years (Hiroo Onoda)
33. The Man Who Survived Both Atomic Bombs (Tsutomu Yamaguchi)
34. The Pope Who Put a Dead Pope on Trial (Cadaver Synod, 897)
35. The Great Stink That Shut Down Parliament (London, 1858)
36. The Day It Rained Meat (Kentucky, 1876)
37. The Cat That Survived Three Sinking Ships (Unsinkable Sam)
38. The Battle Where an Army Attacked Itself (Karánsebes, 1788)
39. The Year Britain Skipped 11 Days (1752)
40. The Man Who Mailed Himself to Freedom (Henry "Box" Brown)

---

## ١١. قواعد العنوان والصورة المصغّرة والدقة

- **العنوان:** مفارقة أو رقم صادم + فضول، بلا كشف للنهاية: «…Then Tried to Sell It Again».
- **الصورة المصغّرة (للطويل):** خلفية داكنة، و3 كلمات صفراء كبيرة على الأكثر، ووجه الشخصية بتعبير قوي، وعنصر واحد غريب.
- **الدقة:** كل القصص حقيقية. تحقّق من الأرقام والتواريخ قبل النشر، فالتعليقات تفضح أي خطأ. وبعض القصص الشهيرة فيها روايات متضاربة، فاذكر ذلك بجملة.

## ١٢. شروط تحقيق الربح
- **1000 مشترك**، ومعها **4000 ساعة مشاهدة** للفيديوهات الطويلة خلال سنة، أو **10 ملايين مشاهدة شورتس** خلال 90 يومًا.
- ربح الشورتس ضعيف (أقل من 0.10 دولار لكل ألف مشاهدة). الشورتس للنمو، والفيديو الطويل للربح.
