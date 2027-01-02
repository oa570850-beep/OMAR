# خادم اللعب الجماعي

يجمع لاعبين أو ثلاثة أو أربعة في سباقات مدينة الألعاب. يعمل على Cloudflare Workers. ويدير أيضًا رموز الأصدقاء والدعوات وزيارة البيوت، ويحفظ تقدّم من يربط حسابه. لا يطلب أسماء ولا بريدًا.

## التشغيل لأول مرة

1. أنشئ حسابًا في Cloudflare.
2. في هذا المجلد: `npm install` ثم `npx wrangler login` ثم `npm run deploy`.
3. يظهر عنوان مثل `https://cute-animals.<اسمك>.workers.dev`. ضعه في `SERVER` أول ملف `apps/friends-home/build-www.mjs`، ثم أعد بناء التطبيق.
4. أصدر التطبيق من جديد: `npm run release -- <الإصدار>` في `apps/friends-home`.

العنوان نفسه يفتح اللعبة كاملة في أي متصفح، بلا حساب. يجهّزها `build-site.mjs` من نسخة التطبيق.

صفحة الخصوصية المطلوبة في المتجرين تعمل على العنوان نفسه ثم `/privacy`. نصها في `apps/friends-home/store/privacy.html`، واكتب فيه بريد التواصل قبل التشغيل.

## ربط الحسابات

رمز الاسترجاع يعمل من دون إعداد. الأزرار الأخرى تظهر في اللعبة عندما تُضبط مفاتيحها:

| الحساب | من أين | رابط الرجوع | ما يُضبط |
|---|---|---|---|
| Google | Google Cloud Console ← Credentials ← OAuth client ID من نوع Web | عنوان الخادم ثم `/acc/back/google` | `GOOGLE_ID` |
| Apple | Apple Developer ← Identifiers ← Services ID مع Sign in with Apple | عنوان الخادم ثم `/acc/back/apple` | `APPLE_ID` |
| Facebook | developers.facebook.com ← تطبيق فيه Facebook Login | عنوان الخادم ثم `/acc/back/facebook` | `FACEBOOK_ID` و`FACEBOOK_SECRET` |

من يلعب من الموقع يعود بعد الدخول إلى الموقع نفسه، ومن يلعب من التطبيق يعود إلى التطبيق. المعرّفات توضع في `vars` داخل `wrangler.jsonc`. السر يوضع بالأمر `npx wrangler secret put FACEBOOK_SECRET` ولا يُكتب في أي ملف. في iOS يطلب آبل خيار دخول يحفظ الخصوصية مثل Sign in with Apple إذا ظهر زر Google أو Facebook.

## التجربة

- `npm test`: يجرّب الخادم على جهازك.
- `npm run dev`: يشغّله محليًا على المنفذ 8787.
- عند تغيير شكل الرسائل ارفع `RULES.version` هنا و`v=1` في `online.js`، فيُطلب من النسخ القديمة التحديث.

## البلاغات والرسائل

`/contact` صفحة تواصل، و`/inbox` صندوق البلاغات والرسائل لصاحب اللعبة. يفتحه سر `INBOX_KEY` (`npx wrangler secret put INBOX_KEY`). ثلاثة بلاغات من لاعبين مختلفين خلال 30 يومًا توقف العبارات والصوت أسبوعًا. لا يمرّر الخادم نصًا بين اللاعبين، بل رقمًا من قائمة (`RULES.phrases` و`emotes` و`acts`)، ويفحص الألقاب بملف اللعبة `names.js`.
