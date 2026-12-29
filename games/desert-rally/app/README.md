# تطبيق رالي الكثبان

يغلّف النسخة الواقعية من اللعبة `../../desert-rally-واقعية/` (الملفان `index.html` و`art.js`) في تطبيقي أندرويد وآيفون بواسطة Capacitor، ويضمّ المكتبة والخطوط فيعمل دون إنترنت. عدّل اللعبة هناك ثم شغّل `npm run sync`.

    npm install

## أندرويد
يلزم Java 21 وحزمة Android SDK 36، مع ضبط `ANDROID_HOME`.

    npm run android:apk        # نسخة تجربة: android/app/build/outputs/apk/debug
    npm run android:release    # ملف Google Play: android/app/build/outputs/bundle/release

ملف المتجر يحتاج إلى مفتاح توقيع تنشئه مرة واحدة وتحتفظ بنسخة منه في مكان آمن:

    keytool -genkeypair -keystore android/release.jks -alias dune -keyalg RSA -keysize 2048 -validity 10000

ثم أنشئ `android/keystore.properties` (مستثنى من المستودع):

    storeFile=release.jks
    storePassword=...
    keyAlias=dune
    keyPassword=...

## آيفون
يلزم جهاز Mac عليه Xcode وحساب في Apple Developer Program.

    npm run ios

في Xcode اختر فريقك من Signing & Capabilities، ثم Product > Archive > Distribute App.

## قبل كل رفع
- ارفع رقم الإصدار: `versionCode` و`versionName` في `android/app/build.gradle`، و`CURRENT_PROJECT_VERSION` و`MARKETING_VERSION` في مشروع Xcode.
- معرّف التطبيق `com.dunerally.racing` لا يتغيّر بعد أول رفع. لتغييره قبل ذلك عدّله في `capacitor.config.json` و`android/app/build.gradle` ومشروع Xcode ومسار `MainActivity.java`.
- نصوص المتجر وصوره وسياسة الخصوصية في `store/`.
- الأيقونة وشاشة البداية: عدّل الصور في `assets/` ثم شغّل `npm run icons`.
