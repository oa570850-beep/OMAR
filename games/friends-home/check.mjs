// فحص سريع بلا متصفح بعد كل تعديل: node check.mjs
// يتأكد من سلامة الملفات، وعدم تكرار الأسماء بينها، ووجود ترجمة لكل نص
import { readFileSync, readdirSync, existsSync } from 'node:fs'; import vm from 'node:vm';
const at = f => new URL(f, import.meta.url), read = f => readFileSync(at(f), 'utf8'), AR = /[\u0621-\u064a]/, bad = [], html = read('index.html');
const files = [...html.matchAll(/<script src="([^"]+)"/g)].map(m => m[1]), seen = {}, need = new Set(['الحيوانات اللطيفة']), add = s => AR.test(s) && need.add(s);
for (const f of files) {
  const s = read(f); try { new vm.Script(s, { filename: f }); } catch (e) { bad.push(`${f}: ${e.message}`); }
  for (const [, n] of s.matchAll(/^(?:const|let|(?:async )?function) (\w+)/gm)) { if (seen[n]) bad.push(`الاسم ${n} مكرر في ${seen[n]} و${f}`); seen[n] = f; }
}
for (const m of html.slice(html.indexOf('<body')).matchAll(/>([^<>]*)<|(?:aria-label|placeholder)="([^"]*)"/g)) add((m[1] || m[2] || '').trim());
const code = f => read(f).replace(/(^|\s)\/\/.*$/gm, '');
for (const f of ['home.js', 'jump.js', 'online.js', 'levels.js', 'settings.js']) {
  let s = code(f); const fem = new Set([...s.matchAll(/_g\((?:[^()']|\([^()]*\))*?'[^']*', '([^']*)'/g)].map(m => m[1]));
  for (const [, q] of s.matchAll(/'([^'\n]*)'/g)) if (!fem.has(q)) add(q);
  s = s.replace(/_g\((?:[^()']|\([^()]*\))*?'[^']*', '[^']*'/g, '').replace(/_\('[^']*'/g, '');
  for (const l of s.split('\n')) if (!l.startsWith('const WORLDS') && AR.test(l.replace(/\['(?:[^']*)'[^\]]*\]\[/g, ''))) bad.push(`${f}: نص بلا _('…'): ${l.trim().slice(0, 90)}`);
}
for (const f of ['data.js', 'ills.js']) for (const [, q] of code(f).matchAll(/'([^'\n]*)'/g)) add(q);
for (const [, w] of code('data.js').matchAll(/\[\d+, [\d.]+, '[^']+', '([^']+)'\]/g)) need.delete(w); // صيغة المؤنث للعربية وحدها
const box = { LANG: {} }; vm.createContext(box); const holes = s => (s.match(/\{\d\}/g) || []).sort().join();
const listed = [...read('i18n.js').match(/const LANGS = \{(.*)\}/)[1].matchAll(/(\w+): '/g)].map(m => m[1]).filter(l => l !== 'ar');
for (const l of listed) {
  if (!existsSync(at(`lang/${l}.js`))) { bad.push(`لا يوجد lang/${l}.js`); continue; }
  vm.runInContext(read(`lang/${l}.js`), box); const T = box.LANG[l];
  for (const s of need) if (!T[s]) bad.push(`${l}: بلا ترجمة: ${s}`); else if (holes(s) !== holes(T[s])) bad.push(`${l}: الرموز {0} لا تطابق الأصل: ${s}`);
  for (const s in T) if (!need.has(s)) bad.push(`${l}: ترجمة لم تعد مستخدمة: ${s}`);
}
for (const f of readdirSync(at('lang/'))) if (!listed.includes(f.replace('.js', ''))) bad.push(`lang/${f} غير مذكور في i18n.js`);
console.log(bad.length ? bad.join('\n') : `سليم: ${files.length} ملفات، ${need.size} نصًا، ${listed.length + 1} لغة`); process.exit(bad.length ? 1 : 0);
