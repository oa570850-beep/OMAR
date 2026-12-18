# حزمة القناة الإنجليزية: «Tales & Adventures»

> Wild true stories from history, animated.
> قصص ومغامرات حقيقية من التاريخ، متحرّكة.

قناة مستقلة تمامًا عن «حكايات العقل»:

| | حكايات العقل (العربية) | Tales & Adventures (الإنجليزية) |
|---|---|---|
| المجال | علم النفس والعقل والمشكلات اليومية | مغامرات حقيقية، ومحتالون، وسرقات، وألغاز، وغرائب التاريخ |
| الراوي على الشاشة | سامي (نظارة ووشاح أزرق) | **«سكيتش» الرحّالة الحكّاء**: معطف بيج، وقبعة فيدورا، وبوصلة وعدسة مكبّرة |
| الألوان | بني دافئ وذهبي | **كحلي داكن وذهبي** |
| رموز الهوية | المصباح والدماغ | **البوصلة، وخريطة الكنز، والشريط الذهبي** |
| القصص | قصص العقل | **قصص جديدة كليًّا**، لا تتكرر فيها قصص القناة العربية |

كل النصوص التي ستلصقها في المنصات مكتوبة بالإنجليزية داخل المربعات، والشرح بالعربية.

---

## ١. الاسم والمعرّف

| المنصة | الاسم المعروض | المعرّف المقترح (بالترتيب) |
|---|---|---|
| يوتيوب | Tales & Adventures | ‎@TalesAndAdventures ← ‎@TalesAdventuresTV ← ‎@TheTalesAndAdventures |
| تيك توك | Tales & Adventures | ‎@talesandadventures ← ‎@tales.adventures ← ‎@talesadventurestv |
| إنستغرام | Tales & Adventures | ‎@talesandadventures ← ‎@tales.adventures ← ‎@talesadventurestv |
| فيسبوك | Tales & Adventures | ‎@TalesAndAdventuresTV |

- لا أستطيع التحقق من توفّر المعرّف من هنا. جرّب الأول، فإن كان محجوزًا فانتقل إلى التالي، واجعله واحدًا في كل المنصات قدر الإمكان.
- **مهم:** لا تختصر اسم القناة إلى حرفين أبدًا (أول حرف من كل كلمة)، فهذا الاختصار له معنى غير لائق في الإنجليزية العامية. اكتب الاسم كاملًا دائمًا.

## ٢. ملفات الهوية (في مجلد `channel-en/`)

| الملف | المقاس | أين يُرفع |
|---|---|---|
| `logo.png` | 800×800 | صورة الحساب في كل المنصات (تُقصّ دائرةً تلقائيًّا) |
| `banner.png` | 2560×1440 | لافتة يوتيوب (الاسم داخل المنطقة الآمنة، فيظهر على الهاتف والحاسوب) |
| `watermark.png` | 150×150 شفافة | علامة يوتيوب المائية: الإعدادات ← التخصيص ← العلامة التجارية |

لإعادة توليدها بعد أي تعديل: `python3 channel-en/make_brand.py`
عناصر الهوية المشتركة للفيديوهات (سكيتش، والشريط الذهبي، والبوصلة، والخريطة، ومشهد الاشتراك): `projects/en-common/en.py`

**فيديو تعريف القناة (Trailer):** فيديو برج إيفل المتحرك `projects/en-eiffel-tower/final_male.mp4` (أو النسخة النسائية).

---

## ٣. وصف قناة يوتيوب (About)
```
🧭 Welcome to Tales & Adventures!

A con man who sold the Eiffel Tower. A $100 million diamond heist ruined by half a sandwich. A hijacker who jumped out of a plane and vanished forever.

Here, Sketch the storyteller takes you on the wildest TRUE adventures in history: daring escapes, epic survivals, genius con men, impossible heists and mysteries that were never solved. All animated, short, fun, and 100% real.

🗺️ Our adventures:
▪️ Survival & Escapes: people who beat impossible odds
▪️ Con Men & Heists: brilliant plans and the mistakes that ruined them
▪️ Unsolved Mysteries: stories that still have no answer
▪️ History's Weirdest: you won't believe these really happened

🎬 New Shorts every day. New full adventure every Saturday.
🔔 Subscribe and join the adventure. The next tale is even wilder!
```

**الكلمات المفتاحية للقناة** (الإعدادات ← القناة ← الكلمات الرئيسية):
```
tales and adventures, true stories, true adventures, history stories, survival stories, famous scams, heist stories, unsolved mysteries, weird history, animated history, crazy true stories, history explained
```

## ٤. نبذات المنصات الأخرى

**تيك توك (أقل من 80 حرفًا):**
```
🧭 Wild TRUE stories & adventures from history, animated 👇
```

**إنستغرام (أقل من 150 حرفًا):**
```
🧭 Tales & Adventures
Survival, escapes, con men & mysteries
🗺️ 100% true, fully animated
🎬 New tale every day 👇
```

**فيسبوك (الصفحة):**
```
Tales & Adventures: the wildest true stories in history, from epic survivals and daring escapes to genius con men, impossible heists and unsolved mysteries, told in short animated tales by Sketch the storyteller. New tale every day 🧭🗺️
```

**X / تويتر (أقل من 160 حرفًا):**
```
Wild TRUE stories & adventures from history, animated 🧭 Survival, escapes, con men, heists & mysteries. New tale every day 🗺️
```

---

## ٥. قوائم التشغيل (Playlists)

| القائمة | الوصف (انسخه) |
|---|---|
| **🧭 Survival & Escapes** | `People who survived the impossible and escaped against all odds.` |
| **🎩 Con Men & Heists** | `Genius scammers, impossible robberies, and the tiny mistakes that ruined them.` |
| **❓ Unsolved Mysteries** | `True stories that still have no answer. What do YOU think happened?` |
| **🤯 History's Weirdest** | `Strange moments in history you won't believe really happened.` |
| **🎬 All Tales** | `Every Tales & Adventures Short in one place.` |

ضع فيديو برج إيفل في «Con Men & Heists» و«All Tales».

---

## ٦. إعدادات القناة (مرة واحدة)

1. **البلد:** الولايات المتحدة، ولغة القناة الإنجليزية (الإعدادات ← القناة ← المعلومات الأساسية). هذا يرفع قيمة الإعلانات.
2. **الجمهور:** «لا، ليس مصممًا للأطفال». مهمّ جدًّا: لو اخترت «للأطفال» تُلغى الإعلانات المخصّصة والتعليقات.
3. **إعدادات الرفع الافتراضية** (الإعدادات ← الإعدادات الافتراضية للتحميل):
   - الفئة: **Education** (التعليم).
   - لغة الفيديو والعنوان: English.
   - الوسوم الافتراضية: `tales and adventures, true story, history, animated story`.
4. **المحتوى المعدَّل أو الاصطناعي:** فعّله عند رفع كل فيديو، لأن صوت الراوي مولَّد بالذكاء الاصطناعي. لا يقلّل الوصول، ويحميك من العقوبة.
5. **التحقق من القناة** برقم الهاتف، لتفعيل الصور المصغّرة المخصّصة والفيديوهات الأطول من 15 دقيقة.
6. **العلامة المائية:** ارفع `watermark.png`، واجعلها تظهر «طوال الفيديو».

---

## ٧. شكل الفيديو (ثابت في كل الحلقات)

1. **الخطّاف (3 ثوانٍ):** جملة صادمة بنص ذهبي كبير.
2. **الاشتراك:** سكيتش يرفع قبعته ويشير إلى زر SUBSCRIBE الذهبي، والجرس يهتز، والشريط الذهبي «TALES & ADVENTURES» في الأعلى. جملة واحدة قصيرة.
3. **القصة:** مشاهد متحركة بالكامل، وعنوان كل مشهد في **شريط ذهبي بنص أسود** أعلى الشاشة، وترجمة الكلام في المنتصف.
4. **الخاتمة:** سؤال للتعليقات، ثم مشهد الاشتراك مرة أخرى.

## ٨. قالب وصف كل فيديو
```
{One-line hook from the video}

{Two sentences that tease the story without giving away the ending}

{Question for the comments} 👇
Subscribe for more wild true stories: @TalesAndAdventures

🗺️ More adventures:
▪️ Survival & Escapes: {playlist link}
▪️ Con Men & Heists: {playlist link}

#history #truestory #shorts
```

**صيغة التعليق المثبَّت:** سؤال يقسم المشاهدين إلى رأيين، مثل:
`Would YOU have survived this? Yes or no 👇`

---

## ٩. جدول النشر

- **شورتس يوميًّا** (60–80 ثانية، عمودي، متحرك): الساعة **3 مساءً بتوقيت نيويورك** (11 مساءً بتوقيت السعودية).
- **فيديو طويل كل سبت** (8–12 دقيقة، أفقي): مصدر الربح الحقيقي.
- انشر الشورتس نفسه على تيك توك وإنستغرام ريلز وفيسبوك ريلز في اليوم نفسه، **بلا علامة يوتيوب المائية**.

### الأسبوع الأول
| اليوم | الفيديو | القائمة | الحالة |
|---|---|---|---|
| ١ | He Sold the Eiffel Tower… Then Tried to Sell It Again | Con Men & Heists | ✅ جاهز |
| ٢ | The Hijacker Who Jumped Out of a Plane and Vanished (D.B. Cooper) | Unsolved Mysteries | يُجهَّز |
| ٣ | Lost at Sea for 438 Days… and He Survived (José Salvador Alvarenga) | Survival & Escapes | يُجهَّز |
| ٤ | The Fake Country That Sold Land to Thousands (Poyais) | Con Men & Heists | يُجهَّز |
| ٥ | The Ship Found Sailing With No One On Board (Mary Celeste) | Unsolved Mysteries | يُجهَّز |
| ٦ | The Man Who Mailed Himself to Freedom (Henry "Box" Brown) | Survival & Escapes | يُجهَّز |
| ٧ | The War Australia Lost… to Birds (The Emu War) | History's Weirdest | يُجهَّز |

---

## ١٠. أربعون فكرة جديدة (كلها قصص حقيقية)

### 🧭 Survival & Escapes (نجاة وهروب)
1. Lost at Sea for 438 Days… and He Survived (José Salvador Alvarenga, 2012–2014)
2. The Man Who Mailed Himself to Freedom (Henry "Box" Brown, 1849)
3. The Girl Who Fell 3km From the Sky and Walked Out of the Jungle (Juliane Koepcke, 1971)
4. Trapped on Antarctic Ice for 2 Years, Nobody Died (Shackleton's Endurance)
5. The Prisoners Who Escaped Alcatraz With Spoons and Fake Heads (1962)
6. The Soldier Who Kept Fighting for 29 Years (Hiroo Onoda)
7. The Climber Who Cut Off His Own Arm to Survive (Aron Ralston, 2003)
8. The 33 Miners Trapped Underground for 69 Days (Chile, 2010)
9. The Cat That Survived Three Sinking Ships (Unsinkable Sam)
10. The Man Who Survived Both Atomic Bombs (Tsutomu Yamaguchi)

### 🎩 Con Men & Heists (محتالون وسرقات)
11. The Fake Country That Sold Land to Thousands (Gregor MacGregor, Poyais)
12. The Man Who Invented the Ponzi Scheme (Charles Ponzi)
13. The Man Who "Sold" the Brooklyn Bridge Again and Again (George C. Parker)
14. The Forger Who Fooled the Nazis With a Fake Vermeer (Han van Meegeren)
15. The Imposter Who Performed Real Surgery at Sea (Ferdinand Demara)
16. The $500M Art Heist That's Still Unsolved (Gardner Museum, 1990)
17. The Thieves Who Tunneled Into a Bank Under Brazil (Banco Central, 2005)
18. The Pensioners Who Pulled Off Britain's Biggest Heist (Hatton Garden, 2015)
19. The $1 Billion Bank Hack Stopped by a Typo (Bangladesh Bank, 2016)
20. The Crown Jewels Thief Who Got a Royal Pardon (Colonel Blood, 1671)

### ❓ Unsolved Mysteries (ألغاز)
21. The Hijacker Who Jumped Out of a Plane and Vanished (D.B. Cooper, 1971)
22. The Ship Found Sailing With No One On Board (Mary Celeste, 1872)
23. The Man on the Beach With a Secret Code in His Pocket (Somerton Man)
24. The Lighthouse Keepers Who Vanished Overnight (Flannan Isles, 1900)
25. The Hikers Who Fled Their Tent Into the Snow (Dyatlov Pass, 1959)
26. The Colony That Disappeared, Leaving One Word Behind (Roanoke)
27. The Book Nobody Can Read (The Voynich Manuscript)
28. The Pilot Who Vanished Over the Pacific (Amelia Earhart, 1937)

### 🤯 History's Weirdest (غرائب التاريخ)
29. The Town Where People Danced Until They Died (Strasbourg, 1518)
30. The War Australia Lost… to Birds (The Emu War, 1932)
31. The Molasses Flood That Swept Through a City (Boston, 1919)
32. The Pope Who Put a Dead Pope on Trial (Cadaver Synod, 897)
33. The Great Stink That Shut Down Parliament (London, 1858)
34. The Day It Rained Meat (Kentucky, 1876)
35. The Battle Where an Army Attacked Itself (Karánsebes, 1788)
36. The Year Britain Skipped 11 Days (1752)
37. The Man Who Faked His Own Death in a Canoe (John Darwin, 2002)
38. The Great Train Robbery and the Fatal Game of Monopoly (1963)
39. The Thieves Who Stole $18M of Maple Syrup (Quebec, 2012)
40. The Man Who Stole a Tank and Drove It Through a City (San Diego, 1995)

---

## ١١. قواعد العنوان والصورة المصغّرة والدقة

- **العنوان:** مفارقة أو رقم صادم + فضول، بلا كشف للنهاية: «…Then Tried to Sell It Again»، «…and He Survived».
- **الصورة المصغّرة (للطويل):** خلفية كحلية داكنة، و3 كلمات ذهبية كبيرة على الأكثر، ووجه الشخصية بتعبير قوي، وعنصر واحد لافت.
- **الدقة:** كل القصص حقيقية. تحقّق من الأرقام والتواريخ قبل النشر، فالتعليقات تفضح أي خطأ. وبعض القصص الشهيرة فيها روايات متضاربة، فاذكر ذلك بجملة.

## ١٢. شروط تحقيق الربح
- **1000 مشترك**، ومعها **4000 ساعة مشاهدة** للفيديوهات الطويلة خلال سنة، أو **10 ملايين مشاهدة شورتس** خلال 90 يومًا.
- ربح الشورتس ضعيف (أقل من 0.10 دولار لكل ألف مشاهدة). الشورتس للنمو، والفيديو الطويل للربح.
