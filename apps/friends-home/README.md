# تطبيق «بيت الأصدقاء» لأندرويد وiOS

غلاف Capacitor للعبة الموجودة في `games/friends-home`. عدّل اللعبة هناك ثم:

- `npm install && npm run sync`: ينسخ اللعبة إلى المشروعين
- أندرويد: `cd android && ./gradlew bundleRelease` (يحتاج Android SDK 36، و`upload.jks` مع `keystore.properties` للتوقيع)
- iOS: يحتاج جهاز Mac مع Xcode 26 أو أحدث، ثم `npx cap open ios` واختيار فريق المطوّر
- `node art.mjs && npx capacitor-assets generate`: الأيقونات، و`node shots.mjs`: لقطات المتجر (يحتاجان Playwright)

قبل كل تحديث ارفع `versionCode` و`versionName` في `android/app/build.gradle`، و`CURRENT_PROJECT_VERSION` و`MARKETING_VERSION` في مشروع Xcode.
لا تحفظ `upload.jks` أو `keystore.properties` في المستودع.
