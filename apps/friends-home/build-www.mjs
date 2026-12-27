// ينسخ اللعبة من games/friends-home إلى www بنسخة تعمل بلا إنترنت: خطوط داخلية وهوامش للشاشات ذات الحافة
import { cpSync, rmSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { buildSync } from 'esbuild';
const SERVER = 'https://cute-animals.cute-animals-gam.workers.dev'; // خادم الأصدقاء (apps/friends-server). '' يبني نسخة بلا لعب جماعي
const src = new URL('../../games/friends-home/', import.meta.url), out = new URL('./www/', import.meta.url);
rmSync(out, { recursive: true, force: true }); cpSync(src, out, { recursive: true, filter: f => !/\.(mjs|md)$|\/shots$/.test(f) }); mkdirSync(new URL('fonts/', out));
let css = '';
for (const [pkg, family, file, weights] of [['baloo-bhaijaan-2', 'Baloo Bhaijaan 2', 'baloo-bhaijaan-2', [600, 800]], ['lalezar', 'Lalezar', 'lalezar', [400]]])
  for (const w of weights) for (const [set, range] of [['arabic', 'U+0600-06FF,U+0750-077F,U+0870-08FF,U+200C-200E,U+2010-2011,U+204F,U+2E41,U+FB50-FDFF,U+FE70-FEFC'], ['latin-ext', 'U+0100-02FF,U+1E00-1EFF,U+20A0-20AB,U+20AD-20C0'], ['latin', 'U+0000-00FF,U+2000-200B,U+2012-206F,U+20AC,U+2122']]) {
    const f = `${file}-${set}-${w}-normal.woff2`; cpSync(new URL(`./node_modules/@fontsource/${pkg}/files/${f}`, import.meta.url), new URL(`fonts/${f}`, out));
    css += `@font-face{font-family:"${family}";font-weight:${w};font-display:block;src:url(fonts/${f}) format("woff2");unicode-range:${range}}\n`;
  }
writeFileSync(new URL('fonts.css', out), css);
let html = readFileSync(new URL('index.html', out), 'utf8');
const swap = (a, b) => { if (!a.test(html)) throw Error('لم يوجد في index.html: ' + a); html = html.replace(a, b); };
swap(/<link[^>]+fonts\.googleapis[^>]+>/, '<link rel="stylesheet" href="fonts.css">');
swap(/<meta name="claude:search"[^>]*>\n?/, '');
swap(/(name="viewport" content="[^"]*)"/, '$1,viewport-fit=cover"');
swap(/<link rel="stylesheet" href="style.css">/, '<link rel="stylesheet" href="style.css">\n<link rel="stylesheet" href="app.css">');
swap(/<\/body>/, '<script src="app.js"></script>\n</body>');
if (/https?:\/\/(?!www\.w3\.org)/.test(html)) throw Error('بقي رابط خارجي في الصفحة');
swap(/<script src="i18n.js">/, `<script>window.GAME_SERVER='${SERVER}';window.STORE=true</script>\n<script src="i18n.js">`); writeFileSync(new URL('index.html', out), html); cpSync(new URL('./src/app.css', import.meta.url), new URL('app.css', out));
buildSync({ entryPoints: [new URL('./src/app.js', import.meta.url).pathname], outfile: new URL('app.js', out).pathname, bundle: true, minify: true, format: 'iife', target: 'es2020' });
// اسم التطبيق على شاشة أندرويد بكل لغة، من ملفات اللغات
const res = new URL('./android/app/src/main/res/', import.meta.url);
for (const f of readdirSync(new URL('lang/', src))) {
  const l = f.replace('.js', ''), name = readFileSync(new URL('lang/' + f, src), 'utf8').match(/"الحيوانات اللطيفة": "(.*)"/)[1].replace(/'/g, "\\'").replace(/&/g, '&amp;'), dir = new URL(`values-${l === 'id' ? 'in' : l}/`, res);
  mkdirSync(dir, { recursive: true }); writeFileSync(new URL('strings.xml', dir), `<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <string name="app_name">${name}</string>\n    <string name="title_activity_main">${name}</string>\n</resources>\n`);
}
console.log('www جاهز');
