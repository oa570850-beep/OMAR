// إصدار تحديث جديد بأمر واحد: npm run release -- 1.1
// يفحص اللعبة، ويرفع رقم الإصدار في أندرويد وiOS، ويبني ملفي أندرويد في مجلد dist
import { execSync } from 'node:child_process'; import { readFileSync, writeFileSync, copyFileSync, mkdirSync, existsSync } from 'node:fs';
const here = new URL('./', import.meta.url).pathname, v = process.argv[2]; process.chdir(here);
if (!/^\d+\.\d+(\.\d+)?$/.test(v || '')) { console.log('اكتب رقم الإصدار، مثلًا: npm run release -- 1.1'); process.exit(1); }
if (!existsSync('keystore.properties') || !existsSync('upload.jks')) { console.log('ضع upload.jks وkeystore.properties في هذا المجلد أولًا'); process.exit(1); }
const run = (c, cwd = here) => execSync(c, { stdio: 'inherit', cwd }); run('npm run -s sync');
const G = 'android/app/build.gradle', X = 'ios/App/App.xcodeproj/project.pbxproj', g0 = readFileSync(G, 'utf8'), x0 = readFileSync(X, 'utf8'), code = +g0.match(/versionCode (\d+)/)[1] + 1;
writeFileSync(G, g0.replace(/versionCode \d+/, `versionCode ${code}`).replace(/versionName "[^"]*"/, `versionName "${v}"`));
writeFileSync(X, x0.replace(/CURRENT_PROJECT_VERSION = \d+;/g, `CURRENT_PROJECT_VERSION = ${code};`).replace(/MARKETING_VERSION = [^;]+;/g, `MARKETING_VERSION = ${v};`));
try { run('./gradlew --no-daemon -q bundleRelease assembleRelease', here + 'android'); } catch { writeFileSync(G, g0); writeFileSync(X, x0); console.log('فشل البناء، وبقي رقم الإصدار كما كان'); process.exit(1); }
mkdirSync('dist', { recursive: true });
for (const [d, e] of [['bundle', 'aab'], ['apk', 'apk']]) copyFileSync(`android/app/build/outputs/${d}/release/app-release.${e}`, `dist/al-hayawanat-al-latifa-${v}.${e}`);
console.log(`جاهز: dist/al-hayawanat-al-latifa-${v}.aab (الإصدار ${v}، الرقم الداخلي ${code})`);
