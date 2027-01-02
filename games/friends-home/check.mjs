// فحص سريع بلا متصفح بعد كل تعديل: node check.mjs
// يتأكد من سلامة الملفات، وعدم تكرار الأسماء بينها، ووجود ترجمة لكل نص
import { readFileSync, readdirSync, existsSync } from 'node:fs'; import vm from 'node:vm';
const at = f => new URL(f, import.meta.url), read = f => readFileSync(at(f), 'utf8'), AR = /[\u0621-\u064a]/, bad = [], html = read('index.html');
const files = [...html.matchAll(/<script src="([^"]+)"/g)].map(m => m[1]), seen = {}, need = new Set(['الحيوانات اللطيفة']), add = s => AR.test(s) && need.add(s);
for (const f of files) {
  const s = read(f); try { new vm.Script(s, { filename: f }); } catch (e) { bad.push(`${f}: ${e.message}`); }
  for (const [, n] of s.matchAll(/^(?:const|let|(?:async )?function) (\w+)/gm)) { if (seen[n]) bad.push(`الاسم ${n} مكرر في ${seen[n]} و${f}`); seen[n] = f; }
}
try { new vm.Script(files.map(f => read(f)).join('\n;')); } catch (e) { bad.push('الملفات معًا: ' + e.message); } // يلتقط كل اسم مكرر، ومنها ما بعد الفاصلة
for (const m of html.slice(html.indexOf('<body')).matchAll(/>([^<>]*)<|(?:aria-label|placeholder)="([^"]*)"/g)) add((m[1] || m[2] || '').trim());
const code = f => read(f).replace(/(^|\s)\/\/.*$/gm, '');
for (const f of ['home.js', 'play.js', 'sounds.js', 'talk.js', 'g-run.js', 'g-car.js', 'g-fly.js', 'g-catch.js', 'g-pop.js', 'g-scene.js', 'g-tools.js', 'g-gp.js', 'g-stack.js', 'g-tap.js', 'g-snow.js', 'g-snow-draw.js', 'online.js', 'levels.js', 'maps.js', 'settings.js', 'music.js', 'pals.js', 'visit.js', 'account.js', 'duo.js', 'chat.js', 'pads.js', 'start.js']) {
  let s = code(f); const fem = new Set([...s.matchAll(/_g\((?:[^()']|\([^()]*\))*?'[^']*', '([^']*)'/g)].map(m => m[1]));
  for (const [, q] of s.matchAll(/'([^'\n]*)'/g)) if (!fem.has(q)) add(q);
  s = s.replace(/_g\((?:[^()']|\([^()]*\))*?'[^']*', '[^']*'/g, '').replace(/_\('[^']*'/g, '');
  for (const l of s.split('\n')) if (!l.startsWith('  { name: ') && AR.test(l.replace(/\['(?:[^']*)'[^\]]*\]\[/g, ''))) bad.push(`${f}: نص بلا _('…'): ${l.trim().slice(0, 90)}`);
}
for (const f of ['data.js', 'ills.js']) for (const [, q] of code(f).matchAll(/'([^'\n]*)'/g)) add(q);
for (const [, w] of code('data.js').matchAll(/\[\d+, [\d.]+, '[^']+', '([^']+)'\]/g)) need.delete(w); // صيغة المؤنث للعربية وحدها
{ // كل صوت مستعمل موجود في جدول sounds.js، والملفان موجودان
  const s = read('sounds.js'), have = new Set([...s.slice(0, s.indexOf('const sound =')).matchAll(/(\w+): \[/g)].map(m => m[1])), used = new Set(); for (const f of files) for (const [, l] of code(f).matchAll(/\b(?:snd|hold)\(([^;]*)/g)) for (const [, k] of (l.match(/^'\w+'/) ? l.slice(0, l.indexOf(',') < 0 ? undefined : l.indexOf(',')) : '').matchAll(/'(\w+)'/g)) used.add(k);
  for (const k of used) if (!have.has(k)) bad.push('صوت غير موجود في sounds.js: ' + k); for (const c of code('data.js').matchAll(/id: '(\w+)', name: '[^']+', f:/g)) for (const p of ['h_', 's_']) if (!have.has(p + c[1])) bad.push('لا صوت للحيوان ' + p + c[1]); for (const f of ['snd/fx.mp3', 'snd/loop.mp3']) if (!existsSync(at(f))) bad.push('لا يوجد ' + f);
}
const box = { LANG: {} }; vm.createContext(box); const holes = s => (s.match(/\{\d\}/g) || []).sort().join();
const listed = [...read('i18n.js').match(/const LANGS = \{(.*)\}/)[1].matchAll(/(\w+): '/g)].map(m => m[1]).filter(l => l !== 'ar');
for (const l of listed) {
  if (!existsSync(at(`lang/${l}.js`))) { bad.push(`لا يوجد lang/${l}.js`); continue; }
  vm.runInContext(read(`lang/${l}.js`), box); const T = box.LANG[l];
  for (const s of need) if (!T[s]) bad.push(`${l}: بلا ترجمة: ${s}`); else if (holes(s) !== holes(T[s])) bad.push(`${l}: الرموز {0} لا تطابق الأصل: ${s}`);
  for (const s in T) if (!need.has(s)) bad.push(`${l}: ترجمة لم تعد مستخدمة: ${s}`);
}
for (const f of readdirSync(at('lang/'))) if (!listed.includes(f.replace('.js', ''))) bad.push(`lang/${f} غير مذكور في i18n.js`);
{ // الخادم واللعبة يتفقان على عدد المراحل ومدة السباق
  const v = code('../../apps/friends-server/src/index.js'), b = { }; vm.createContext(b); vm.runInContext(code('maps.js') + code('levels.js').split('const lvDone')[0] + v.match(/export (const RULES.*)/)[1] + v.match(/export (const raceTime.*)/)[1] + v.match(/export (const okLevel.*)/)[1] + ';this.r = GAMES.length === RULES.games && MAPS.length === RULES.maps && PER === RULES.perMap && SPAN === RULES.span && [1, 30, 60, 6001, 42960, 48960].every(n => isLv(n) && okLevel(n) && lvOf(n).time === raceTime(n)) && ![0, 961, 6000, 54001].some(n => isLv(n) || okLevel(n))', b); if (!b.r) bad.push('عدد الألعاب أو الخرائط أو مدة السباق في الخادم لا يطابق levels.js');
}
{ // العبارات والتعبيرات والحركات: العدد نفسه في الخادم، وفحص الأسماء يعمل
  const R = vm.runInNewContext(code('../../apps/friends-server/src/index.js').match(/export const RULES = (\{[^}]*\})/)[1].replace(/^/, '(') + ')'), n = (f, re) => (code(f).match(re)[1].match(/'[^']+'/g) || []).length;
  if (n('chat.js', /const PHRASES = \(\) => \[(.*)\];/) !== R.phrases || !code('chat.js').includes(`p: Array(${R.phrases})`) || n('visit.js', /const EMOTES = \[([^\]]*)\]/) !== R.emotes || n('duo.js', /const ACTS = \[([^\]]*)\]/) !== R.acts) bad.push('عدد العبارات أو التعبيرات أو الحركات في الخادم لا يطابق اللعبة');
  if (/<(input|textarea)/.test(code('chat.js'))) bad.push('chat.js: لا مكان للكتابة في المحادثة'); await import('./names.js'); const is = (want, l) => { for (const s of l) if (nameBad(s) !== want) bad.push(`names.js: «${s}» نتيجته «${nameBad(s)}» بدل «${want}»`); };
  is('', ['نجم', 'سما', 'Ali2015', 'Monique', 'Nicole', 'نيكول', 'Dickens', 'Ishita', 'Nazim', 'Cassandra', 'Essex', 'Peacock', 'طاهر', 'كسرى', 'زبيدة', 'Ayşe', 'Сергей', 'さくら', '민지', 'प्रिया']);
  is('bad', ['fuck', 'F.u.c.k', 'fuuuck', 'sh1t', 'B1tch', 'شَرموط', 'كس امك', 'ابن الكلب', 'OROSPU', 'хуй', 'сука', '씨발', '傻逼', 'मادرचोद'.replace('ادر', 'ादर'), 'مادرچود', 'puta']); is('num', ['0551234567', '05a51b23', '٠٥٥١٢٣٤٥', '۰۵۵۱۲۳', '５５５１２３', 'www.x.com', 'a@b.co']);
}
console.log(bad.length ? bad.join('\n') : `سليم: ${files.length} ملفات، ${need.size} نصًا، ${listed.length + 1} لغة`); process.exit(bad.length ? 1 : 0);
