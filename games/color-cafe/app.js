{
const $ = id => document.getElementById(id), I = { back: 'M9 5l7 7-7 7', bulb: 'M9 18h6M10 21h4M8 15c-5-5-1-12 4-12s9 7 4 12q-1 1-1 3H9q0-2-1-3Z', fit: 'M9 3v6H3M15 3v6h6M9 21v-6H3M15 21v-6h6', gear: 'M4 7h9M17 7h3M4 17h3M11 17h9M15 4.500v5M9 14.500v5', check: 'M5 13l5 5L20 6', cal: 'M4 6h16v14H4zM4 10h16M8 3v5M16 3v5M12 13v4M10 15h4', lib: 'M12 7q-4-3-9-2v13q5-1 9 2 4-3 9-2V5q-5-1-9 2zM12 7v13', heart: 'M12 20C-4 9 6 0 12 7c6-7 16 2 0 13Z', skip: 'M5 5l7 7-7 7zM12 5l7 7-7 7z' };
const ic = n => `<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="${I[n]}"/></svg>`, by = Object.fromEntries(PICS.map(p => [p.k, p]));

/* ---- الحفظ على هذا الجهاز ---- */
const S = Object.assign({ snd: true, mus: false, dark: null, hints: 3, seen: {} }, (() => { try { return JSON.parse(localStorage.getItem('colorcafe2') || '{}'); } catch (e) { return {}; } })()), keep = () => { try { localStorage.setItem('colorcafe2', JSON.stringify(S)); } catch (e) {} };
const mem = new Map(); let warned = false;
const dbP = new Promise(r => { try { const q = indexedDB.open('colorcafe-numbers', 1); q.onupgradeneeded = () => q.result.createObjectStore('p', { keyPath: 'k' }); q.onsuccess = () => r(q.result); q.onerror = () => r(null); } catch (e) { r(null); } });
const tx = async (m, f) => { const d = await dbP; if (!d) throw 0; return new Promise((r, no) => { const q = f(d.transaction('p', m).objectStore('p')); q.onsuccess = () => r(q.result); q.onerror = () => no(q.error); }); };
const put = async v => { mem.set(v.k, v); try { await tx('readwrite', s => s.put(v)); } catch (e) { if (!warned) { warned = true; tip('تعذّر الحفظ على هذا الجهاز'); } } };

/* ---- المكتبة ---- */
const at = { v: 'lib', cat: 'all', f: 'all', k: null, y: 0 };
const inBook = () => LIVE.filter(p => p.b === at.cat && (at.f === 'all' || p.type === at.f));
const LIVE = PICS.filter(p => !p.old), BK = Object.fromEntries(PAINT.map(b => [b.id, b])), KIND = [['all', 'الكل'], ['ln', 'رسومات'], ['px', 'مربعات']];
// الرئيسية رفّ كتب، وكل كتاب يفتح صفحته الخاصة
const shelf = () => { $('books').innerHTML = PAINT.map(b => { const d = LIVE.filter(p => p.b === b.id && mem.has(p.k) && mem.get(p.k).done).length; return `<button data-c="${b.id}"><img alt="" src="paint/cover-${b.id}.webp"><b>${b.t}</b><small>${b.p.length} ${b.p.length > 10 ? 'رسمة' : 'رسومات'}${d ? `، أكملت ${d}` : ''}</small></button>`; }).join(''); };
for (const [k, i] of [['daily', 'cal'], ['lib', 'lib'], ['mine', 'heart']]) document.querySelector(`[data-n=${k}] span`).innerHTML = ic(i);
// ترتيب «الكل»: الأقسام متداخلة، وكل رسمة بجانبها نسخة المربعات
const mixAll = (() => { const q = PAINT.map(b => LIVE.filter(p => p.b === b.id)), r = q.map(a => a.length), o = [], at = q.map(() => 0), n = LIVE.length; while (o.length < n) { let b = 0; for (let i = 1; i < q.length; i++) if (at[i] / r[i] < at[b] / r[b]) b = i; o.push(...q[b].slice(at[b], at[b] + 2)); at[b] += 2; } return o; })();
const day = (n = 0) => { const d = new Date(); d.setDate(d.getDate() - n); return { d, i: Math.round(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5) }; }, dailyPic = i => mixAll[(i * 37) % mixAll.length];
const thumb = p => { const m = mem.get(p.k); return m ? m.th : p.type === 'px' ? Play.thumbPx(p.k) : p.src ? p.src + '-t.webp' : Art.url(p.d, false, 360, 420); };
const io = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; io.unobserve(e.target); const i = e.target.querySelector('img'); i.onload = () => i.classList.add('on'); i.src = thumb(by[e.target.dataset.k]); }), { root: $('scr'), rootMargin: '300px' });
const card = (p, tag) => { const m = mem.get(p.k); return `<button class="c" data-k="${p.k}" aria-label="${p.t}"><img alt="" ${p.type === 'px' ? 'class="px"' : ''}>${m ? m.done ? `<i>${ic('check')}</i>` : `<u style="--p:${Math.max(4, m.pr * 100)}%"></u>` : ''}${tag ? `<em>${tag}</em>` : ''}</button>`; };
let list = [], shown = 0; const more = () => { const h = document.createElement('div'); h.innerHTML = list.slice(shown, shown + 36).map(([p, t]) => card(p, t)).join(''); shown += 36; for (const c of [...h.children]) { $('grid').append(c); io.observe(c); } };
const mo = new IntersectionObserver(e => e[0].isIntersecting && shown < list.length && more(), { root: $('scr'), rootMargin: '600px' }); mo.observe($('more'));
function lib(v = at.v, cat = at.cat) {
  if (!BK[cat]) cat = 'all'; const book = v === 'lib' && cat !== 'all', home = v === 'lib' && !book;
  at.v = v; at.cat = cat; $('lib').hidden = false; $('play').hidden = true; for (const b of document.querySelectorAll('[data-n]')) b.setAttribute('aria-pressed', b.dataset.n === v); $('ban').hidden = $('books').hidden = !home; $('tabs').hidden = !book; $('grid').hidden = home;
  if (home) { list = []; shelf(); banner(); }
  if (book) { $('tabs').innerHTML = `<button id="bk" aria-label="العودة إلى الكتب">${ic('back')}</button><h2>${BK[cat].t}</h2><span>${KIND.map(([k, n]) => `<button data-f="${k}" aria-pressed="${k === at.f}">${n}</button>`).join('')}</span>`; list = inBook().map(p => [p]); }
  if (v === 'daily') list = Array.from({ length: 30 }, (_, n) => { const { d, i } = day(n); return [dailyPic(i), n ? d.toLocaleDateString('ar', { day: 'numeric', month: 'long', numberingSystem: 'latn' }) : 'اليوم']; });
  if (v === 'mine') list = [...mem.values()].sort((a, b) => b.t - a.t).filter(m => by[m.k]).map(m => [by[m.k]]);
  $('none').hidden = home || list.length > 0; $('none').textContent = 'لم تبدأ أي لوحة بعد. افتح أحد الكتب واختر واحدة، وستجدها هنا.'; $('grid').textContent = ''; shown = 0; more();
}
function banner() {
  const go = [...mem.values()].filter(m => !m.done && by[m.k]).sort((a, b) => b.t - a.t)[0], fresh = mixAll.filter(p => !mem.has(p.k)), items = [go && [by[go.k], 'أكمل لوحتك'], [dailyPic(day().i), 'لوحة اليوم'], fresh.length && [fresh[day().i * 7 % fresh.length], 'قد يعجبك'], fresh.length && [fresh[day().i * 11 % fresh.length], 'جرّب هذه']].filter(Boolean);
  $('ban').innerHTML = items.map(([p, t]) => `<article data-k="${p.k}"><img alt="" ${p.type === 'px' ? 'class="px"' : ''} src="${thumb(p)}"><div><b>${t}</b><button class="go" aria-label="فتح ${p.t}">فتح</button></div></article>`).join('');
}
$('scr').addEventListener('click', e => { const b = e.target.closest('[data-k]'); if (b) tapPic(b.dataset.k); });
$('books').onclick = e => { const b = e.target.closest('button'); if (b) { at.f = 'all'; at.h = $('scr').scrollTop; lib('lib', b.dataset.c); $('scr').scrollTop = 0; } };
const shut = () => { lib('lib', 'all'); $('scr').scrollTop = at.h || 0; };
$('tabs').onclick = e => { const b = e.target.closest('button'); if (!b) return; if (b.id === 'bk') return shut(); at.f = b.dataset.f; lib(); $('scr').scrollTop = 0; };
document.querySelector('#lib nav').onclick = e => { const b = e.target.closest('button'); if (b) { lib(b.dataset.n, 'all'); $('scr').scrollTop = 0; } };
let ask; function tapPic(k) { const m = mem.get(k); if (!m) return start(k); ask = k; $('aI').src = m.th; $('aI').className = by[k].type === 'px' ? 'px' : ''; $('aT').textContent = by[k].t; $('aGo').textContent = m.done ? 'مشاهدة' : 'متابعة'; $('ask').hidden = false; }
$('aGo').onclick = () => { $('ask').hidden = true; start(ask); }; $('aNew').onclick = async () => { $('ask').hidden = true; mem.delete(ask); try { await tx('readwrite', s => s.delete(ask)); } catch (e) {} start(ask); }; $('ask').onclick = e => { if (e.target === $('ask')) $('ask').hidden = true; };

/* ---- اللعب ---- */
let tt; const tip = (t, ms = 2600) => { $('tip').textContent = t; $('tip').classList.add('on'); clearTimeout(tt); tt = setTimeout(() => $('tip').classList.remove('on'), ms); };
const ink = h => { const [r, g, b] = [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16)); return r * .3 + g * .59 + b * .11 > 150 ? '#2b1b24' : '#fff'; };
let seq = 0, saveT, skipper = null;
async function start(k) {
  const my = ++seq, p = by[k], m = mem.get(k); if (!$('lib').hidden) at.y = $('scr').scrollTop; at.k = k; $('lib').hidden = true; $('play').hidden = false; $('end').hidden = true; $('set').hidden = true; $('load').hidden = false; $('pal').textContent = ''; $('hn').textContent = S.hints; $('hint').hidden = false; $('prog').firstChild.style.width = 0; skipper = null;
  await new Promise(r => setTimeout(r, 30)); const g = await Play.open(p, m && m.o); if (my !== seq) return Play.g === g && at.k !== k ? Play.close() : 0; $('load').hidden = true;
  $('pal').innerHTML = g.pal.map((c, i) => g.left[i] ? `<button data-i="${i}" aria-label="اللون ${i + 1}" style="--c:#${c};--t:${ink(c)}">${i + 1}</button>` : '').join(''); prog(); if (g.fillN === g.total) return finish(); pick(+$('pal').firstChild.dataset.i);
  if (!S.seen[p.type]) tip(p.type === 'px' ? 'اضغط اللوحة لتقترب، ثم لوّن المربعات الرمادية' : 'اختر رقمًا، ثم اضغط المساحات الرمادية', 5200);
}
const btn = i => $('pal').querySelector(`[data-i="${i}"]:not(.bye)`);
function pick(i) { Play.select(i); for (const b of $('pal').children) b.setAttribute('aria-pressed', +b.dataset.i === i); const b = btn(i); if (b) { const s = $('pal'); s.scrollTo({ left: b.offsetLeft - s.offsetLeft - s.clientWidth / 2 + 27, behavior: 'smooth' }); } }
$('pal').onclick = e => { const b = e.target.closest('button'); if (b && !b.classList.contains('bye')) { pick(+b.dataset.i); snd(5, .05); } };
function prog(i) { const g = Play.g; $('prog').firstChild.style.width = g.fillN / g.total * 100 + '%'; for (const n of i == null ? g.pal.keys() : [i]) { const b = btn(n); if (b) b.style.setProperty('--p', (1 - g.left[n] / g.sum[n]) * 100 + '%'); } }
let run = 0, last = 0;
Play.on.fill = (i, n) => { const g = Play.g, t = performance.now(); run = t - last < 500 ? run + 1 : 0; last = t; snd(run % 8, .1); try { navigator.vibrate && S.snd && navigator.vibrate(6); } catch (e) {} prog(n); const ty = g.type; if (!S.seen[ty]) { S.seen[ty] = 1; keep(); }
  if (!g.left[n]) { const b = btn(n); if (b) { let nx = b.nextElementSibling; while (nx && nx.classList.contains('bye')) nx = nx.nextElementSibling; if (!nx) nx = $('pal').querySelector('button:not(.bye):not([data-i="' + n + '"])'); b.classList.add('bye'); setTimeout(() => b.remove(), 480); chord(); if (S.hints < 9) { S.hints++; keep(); $('hn').textContent = S.hints; } if (nx) pick(+nx.dataset.i); } }
  clearTimeout(saveT); saveT = setTimeout(save, 500); };
Play.on.pick = n => { pick(n); snd(5, .06); }; Play.on.view = z => { $('fit').hidden = !z || !!(Play.g && Play.g.replay); }; Play.on.done = () => { if (!Play.g.replay) finish(true); };
async function save() { clearTimeout(saveT); saveT = null; const g = Play.g; if (!g || !g.fillN || g.replay) return; await put({ k: at.k, o: [...g.order], pr: g.fillN / g.total, done: g.fillN === g.total, t: Date.now(), th: g.type === 'px' ? Play.shot(g.W).toDataURL() : Play.shot(360).toDataURL('image/jpeg', .85) }); }
async function leave() { seq++; if (saveT) await save(); Play.close(); lib(); while (shown < list.length && $('scr').scrollHeight < at.y + $('scr').clientHeight) more(); $('scr').scrollTop = at.y; }
$('back').onclick = leave; $('hm').onclick = leave; $('fit').onclick = Play.fit;
$('hint').onclick = () => { if (!S.hints) return tip('أكمل لونًا كاملًا لتحصل على تلميح'); if (Play.hint()) { S.hints--; keep(); $('hn').textContent = S.hints; } };
async function finish(now) { if (now) { await save(); chord(true); } $('hint').hidden = $('fit').hidden = true; $('tip').classList.remove('on'); $('et').textContent = by[at.k].t; show(); }
function show() { $('end').hidden = false; $('ed').hidden = true; $('skip').hidden = false; skipper = Play.replay(150, () => { $('skip').hidden = true; $('ed').hidden = false; Play.draw(); }); }
$('skip').innerHTML = ic('skip'); $('skip').setAttribute('aria-label', 'تخطّي العرض'); $('skip').onclick = () => skipper && skipper(); $('rp').onclick = show;
$('nx').onclick = () => { const c = by[at.k], l = at.v === 'lib' && at.cat !== 'all' ? inBook() : mixAll, i = l.indexOf(c); for (let n = 1; n <= l.length; n++) { const p = l[(i + n) % l.length]; if (!mem.has(p.k)) return start(p.k); } leave(); };
let dl = null; if (window.claude && claude.use) claude.use('downloads').then(d => { dl = d; $('sv').hidden = !d; }).catch(() => {});
$('sv').onclick = () => Play.shot(Play.g.type === 'px' ? Play.g.W * 20 : 2400).toBlob(async b => { try { await dl.save({ filename: `coloring-${at.k}.png`, data: b }); } catch (e) { tip('لم تُحفظ الصورة'); } }, 'image/png');
addEventListener('visibilitychange', () => { if (document.hidden && saveT) save(); });

/* ---- الصوت ---- */
let ac, mg, mt, beat = 0; const ctxA = () => { try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); if (ac.state !== 'running') ac.resume(); } catch (e) {} return ac; };
function tone(f, t, v, l, out, type = 'sine') { const s = ac.createOscillator(), g = ac.createGain(); s.type = type; s.frequency.setValueAtTime(f * 1.5, t); s.frequency.exponentialRampToValueAtTime(f, t + .02); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + .004); g.gain.exponentialRampToValueAtTime(.0001, t + l); s.connect(g).connect(out || ac.destination); s.start(t); s.stop(t + l); }
const SC = [0, 2, 4, 7, 9, 12, 14, 16]; let lastS = 0;
function snd(n, v) { if (!S.snd || !ctxA() || performance.now() - lastS < 28) return; lastS = performance.now(); tone(620 * 2 ** (SC[n] / 12), ac.currentTime, v, .07, null, 'triangle'); }
function chord(big) { if (!S.snd || !ctxA()) return; (big ? [0, 4, 7, 12, 16, 19] : [7, 12, 16]).forEach((n, i) => tone(523 * 2 ** (n / 12), ac.currentTime + i * .08, .1, .5)); }
const CH = [[0, 4, 7, 11], [-3, 0, 4, 7], [-7, -3, 0, 4], [-5, -1, 2, 5]];
function music(on) { S.mus = on; keep(); $('oMus').checked = on; clearInterval(mt); if (!on) { if (mg) mg.gain.setTargetAtTime(0, ac.currentTime, .2); return; } if (!ctxA()) return; mg = ac.createGain(); mg.gain.value = .5; mg.connect(ac.destination); let nx = ac.currentTime + .1; mt = setInterval(() => { if (document.hidden) { nx = ac.currentTime + .1; return; } while (nx < ac.currentTime + .4) { const c = CH[(beat >> 3) % 4], p = n => 261.6 * 2 ** (n / 12); if (beat % 8 === 0) tone(p(c[0] - 12), nx, .15, 4, mg); if (beat % 2 === 0 || Math.random() > .6) tone(p(c[beat * 3 % 4] + (Math.random() > .7 ? 12 : 0)), nx, .08, 2.2, mg); beat++; nx += .42; } }, 120); }
if (S.mus) addEventListener('pointerdown', () => S.mus && music(true), { once: true });

/* ---- الإعدادات والبداية ---- */
$('gear').innerHTML = ic('gear'); $('back').innerHTML = ic('back'); $('fit').innerHTML = ic('fit'); $('hint').insertAdjacentHTML('afterbegin', ic('bulb'));
$('gear').onclick = e => { e.stopPropagation(); const h = $('set').hidden; $('set').hidden = !h; $('gear').setAttribute('aria-expanded', h); }; document.addEventListener('click', e => { if (!e.target.closest('#set')) { $('set').hidden = true; $('gear').setAttribute('aria-expanded', false); } });
$('oSnd').checked = S.snd; $('oMus').checked = S.mus; $('oSnd').onchange = e => { S.snd = e.target.checked; keep(); }; $('oMus').onchange = e => music(e.target.checked);
if (S.dark != null) document.documentElement.dataset.theme = S.dark ? 'dark' : 'light'; $('oDark').checked = S.dark ?? (document.documentElement.dataset.theme ? document.documentElement.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme:dark)').matches); $('oDark').onchange = e => { S.dark = e.target.checked; keep(); document.documentElement.dataset.theme = S.dark ? 'dark' : 'light'; };
addEventListener('keydown', e => { if (e.key === 'Escape') { if (!$('ask').hidden) $('ask').hidden = true; else if (!$('play').hidden) leave(); else if (!$('tabs').hidden) shut(); } });
const hot = window.claude && claude.hot; if (hot) hot.snapshot(() => ({ v: at.v, cat: at.cat, f: at.f, k: $('play').hidden ? null : at.k }));
const boot = d => { if (d && d.v) { at.v = d.v; at.cat = d.cat || 'all'; at.f = d.f || 'all'; } lib(); if (d && d.k && by[d.k]) start(d.k); };
tx('readonly', s => s.getAll()).then(a => a.forEach(v => mem.set(v.k, v))).catch(() => {}).then(() => hot && hot.ready ? hot.ready(boot) : boot(hot && hot.data));
}
