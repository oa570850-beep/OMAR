# تطبيق «الحيوانات اللطيفة» لأندرويد وiOS

غلاف Capacitor للعبة الموجودة في `games/friends-home`. عدّل اللعبة هناك ثم:

- `npm install && npm run sync`: ينسخ اللعبة إلى المشروعين
- أندرويد: `cd android && ./gradlew bundleRelease` (يحتاج Android SDK 36، و`upload.jks` مع `keystore.properties` للتوقيع)
- iOS: يحتاج جهاز Mac مع Xcode 26 أو أحدث، ثم `npx cap open ios` واختيار فريق المطوّر
- `npm run art -- c`: يطبّق تصميم الأيقونة والغلاف (التصاميم في `cover.mjs`)، و`node shots.mjs`: لقطات المتجر. كلاهما يحتاج Playwright: `export NODE_PATH=$(npm root -g)`

## إصدار تحديث

`npm run release -- 1.1` يفحص اللعبة، ويرفع رقم الإصدار في أندرويد وiOS، ويبني ملف `dist/al-hayawanat-al-latifa-1.1.aab` الذي يُرفع إلى غوغل بلاي. ارفع بعده نسخة iOS من Xcode.

لا تحفظ `upload.jks` أو `keystore.properties` في المستودع.
