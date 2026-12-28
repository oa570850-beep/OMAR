// يجهّز اللعبة كموقع يفتحه أي شخص من الرابط: النسخة نفسها التي في التطبيق، وتتصل بالخادم الذي فُتحت منه
// كل الملفات تُحزم داخل الخادم في src/site.gen.js، والسكربتات والأنماط تُجمع في ملفين لتقل الطلبات
import '../friends-home/build-www.mjs';
import { readFileSync, readdirSync, writeFileSync } from 'node:fs'; import { createHash } from 'node:crypto';
const src = new URL('../friends-home/www/', import.meta.url), read = f => readFileSync(new URL(f, src)), MIME = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json', svg: 'image/svg+xml' }, BIN = { png: 'image/png', webp: 'image/webp', jpg: 'image/jpeg', woff2: 'font/woff2', mp3: 'audio/mpeg' };
let html = read('index.html').toString(); const out = {}, hash = s => createHash('sha256').update(s).digest('hex').slice(0, 12);
const join = (re, name, sep, tag) => { const l = [...html.matchAll(re)]; if (!l.length) throw Error('لا ملفات: ' + name); const s = l.map(m => read(m[1]).toString()).join(sep), f = name.replace('.', `-${hash(s)}.`); out['/' + f] = { t: MIME[name.split('.')[1]], s, keep: true }; const at = l.at(-1).index; html = html.slice(0, at) + tag(f) + html.slice(at); html = html.replace(re, ''); };
join(/<link rel="stylesheet" href="([^"]+)">\n?/g, 'site.css', '\n', f => `<link  rel="stylesheet" href="${f}">\n`);
join(/<script src="([^"]+)"><\/script>\n?/g, 'game.js', '\n;', f => `<script>window.GAME_SERVER = location.origin</script>\n<script  src="${f}"></script>\n`);
// بصمات السكربتات المكتوبة داخل الصفحة: لا يعمل فيها غيرها (site.js)
out['/'] = { t: MIME.html, s: html, in: [...html.matchAll(/<script>([^]*?)<\/script>/g)].map(m => `'sha256-${createHash('sha256').update(m[1]).digest('base64')}'`).join(' ') };
for (const d of ['lang/', 'img/', 'fonts/', 'snd/']) for (const f of readdirSync(new URL(d, src))) { const e = f.split('.').pop(), b = read(d + f); if (MIME[e]) out['/' + d + f] = { t: MIME[e], s: b.toString() }; else if (BIN[e]) out['/' + d + f] = { t: BIN[e], b: b.toString('base64') }; else throw Error('نوع غير معروف: ' + f); }
for (const k in out) out[k].e = hash(out[k].s ?? out[k].b);
writeFileSync(new URL('./src/site.gen.js', import.meta.url), 'export const SITE = ' + JSON.stringify(out) + ';\n'); console.log('site جاهز', Object.keys(out).length, 'ملفًا');
