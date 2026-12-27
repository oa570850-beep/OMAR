# خادم اللعب الجماعي

يجمع لاعبين أو ثلاثة أو أربعة في سباق القفز. يعمل على Cloudflare Workers. لا يطلب أسماء ولا حسابات ولا يحفظ شيئًا عن اللاعبين.

## التشغيل لأول مرة

1. أنشئ حسابًا في Cloudflare.
2. في هذا المجلد: `npm install` ثم `npx wrangler login` ثم `npm run deploy`.
3. يظهر عنوان مثل `https://cute-animals.<اسمك>.workers.dev`. ضعه في `HOST` أول ملف `games/friends-home/online.js`.
4. أصدر التطبيق من جديد: `npm run release -- <الإصدار>` في `apps/friends-home`.

صفحة الخصوصية المطلوبة في المتجرين تعمل على العنوان نفسه ثم `/privacy`. نصها في `apps/friends-home/store/privacy.html`، واكتب فيه بريد التواصل قبل التشغيل.

## التجربة

- `npm test`: يجرّب الخادم على جهازك.
- `npm run dev`: يشغّله محليًا على المنفذ 8787.
- عند تغيير شكل الرسائل ارفع `RULES.version` هنا و`v=1` في `online.js`، فيُطلب من النسخ القديمة التحديث.
