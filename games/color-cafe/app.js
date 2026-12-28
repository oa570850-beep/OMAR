{
const $ = id => document.getElementById(id), ar = n => n.toLocaleString('ar-EG'), P = Paint, o = P.o;
const I = { back: 'M9 5l7 7-7 7', undo: 'M9 7H15a5 5 0 0 1 0 10H8M9 7l3-3M9 7l3 3', redo: 'M15 7H9a5 5 0 0 0 0 10h7M15 7l-3-3M15 7l-3 3', peek: 'M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12ZM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6', opts: 'M4 7h9M17 7h3M4 17h3M11 17h9M15 4.500v5M9 14.500v5', x: 'M6 6l12 12M18 6L6 18', plus: 'M12 5v14M5 12h14', minus: 'M5 12h14', fit: 'M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5', music: 'M9 18V6l10-2v12M9 18a2.500 2.500 0 1 1-5 0 2.500 2.500 0 0 1 5 0M19 16a2.500 2.500 0 1 1-5 0 2.500 2.500 0 0 1 5 0',
  marker: 'M9 14l-4 6h6l2-3M9 14l8-11 4 3-8 11zM9 14l4 3', brush: 'M13 13L20 4M8 13c3-2 6 1 4 4-2 4-7 3-9 3 2-1 2-5 5-7', crayon: 'M7 21h10V10l-3-7h-4l-3 7zM7 12h10M7 17h10', fill: 'M5 12l7-8 7 7-7 7q-2 1-4-1zM5 12h14M20 15q3 4 0 5-3-1 0-5', blend: 'M9 4a6 6 0 1 0 0 12A6 6 0 0 0 9 4M15 8a6 6 0 1 0 0 12 6 6 0 0 0 0-12', glitter: 'M11 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2zM19 16v5M16.500 18.500h5', erase: 'M8 20l-5-5L14 4l6 6-10 10zM8 9l7 7M10 20h10', pick: 'M13 6l5 5M15 9l-9 9-3 3 1-4 9-9M14 5l2-2q3-1 5 2 1 2-1 4l-2 1z' };
const ic = n => `<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="${I[n]}"/></svg>`;
const TOOLS = [['marker', 'قلم'], ['brush', 'فرشاة'], ['crayon', 'شمع'], ['fill', 'تعبئة'], ['blend', 'دمج'], ['glitter', 'بريق'], ['erase', 'ممحاة'], ['pick', 'قطّارة']];
const PALS = [['أيام المقهى', '#f2857c #fbb968 #ffe08a #9fd39a #76c7b7 #86c5e8 #b8a4e3 #f7aac6 #c98a56 #8a5236 #fbe3c8 #2b1b24'], ['توت وكريمة', '#5e1f3d #93305a #c94f7c #e8829f #f6b3c2 #fde2e4 #fff4ec #d7c0e8 #a88bc9 #6f5a9e #433a6b #8fb07a'], ['خريف', '#7a2e1d #b5482a #dd7230 #f0a03c #f7c95c #fbe7b2 #a6b35a #6d8745 #3f5b3a #8c6a4a #5a3f2e #d9b38c'], ['بحر', '#0f3d5c #1f6a8c #3a9bb5 #6cc5d3 #a8e3e4 #dff6f2 #f8dfa4 #f2b97a #f2857c #c9566b #5b8f8b #2b5f5c'], ['حلوى', '#ff8fab #ffb3c6 #ffd6e0 #ffe5a5 #ffc78a #c7f0bd #9be3d0 #a5dbff #b9c6ff #d9bfff #f7a8f0 #ffffff'], ['غابة', '#243d2c #3c6343 #5b8c55 #86b56f #b9d892 #e6f0c2 #8a6240 #b98a5e #dcbb8c #c4513f #e88a5a #f5d06b'], ['ليل', '#1c1f45 #333a73 #555fa8 #8189cf #b3b6e8 #e4e0f8 #ffe08a #ffb86b #ef7f86 #a5508c #5f3475 #2a1b3f'], ['ألوان زاهية', '#e63946 #ff7b1c #ffc800 #7ac943 #1fa66a #16b5c9 #1f7ae0 #4b3fd1 #9a3fd1 #ff4fa0 #7a4a2b #000000'], ['بشرة وشعر', '#fde4d3 #f8cdb0 #eab08a #d1905f #ad6c43 #84492c #5a2f1e #2b1b17 #f3d27a #c98236 #a3432a #8d8790'], ['بيت قديم', '#e9d8c4 #d6b99a #b98f73 #96694f #c77d6a #e0a58f #a7b59a #7b8f7a #8aa3ab #5f7884 #c9a7ab #6b5058'], ['شتاء', '#0f2f57 #2b5c94 #5f95c9 #9cc7e8 #d3e9f7 #ffffff #c8d3dc #8e9dab #c8323f #8f1f35 #2f6b4d #e8c46a'], ['رماديات دافئة', '#1f1a1c #3d3538 #5d5357 #7d7276 #9d9296 #bdb3b6 #d8d0d2 #ece7e8 #fff8f0 #e7d9c9 #c7b29c #94806b']].map(([n, c]) => ({ n, c: c.split(' ') }));

/* ---- الحفظ على هذا الجهاز ---- */
const S = Object.assign({ pal: 0, mine: [], color: '#f2857c', size: { marker: 44, brush: 60, crayon: 40, blend: 60, glitter: 60, erase: 50 }, op: 1, lines: true, stab: .3, nib: 'round', pat: 'solid', pen: false, dark: null, music: false, tool: 'marker' }, (() => { try { return JSON.parse(localStorage.getItem('colorcafe') || '{}'); } catch (e) { return {}; } })());
const keep = () => { try { localStorage.setItem('colorcafe', JSON.stringify(S)); } catch (e) {} };
const mem = new Map(); let warned = false;
const dbP = new Promise(r => { try { const q = indexedDB.open('colorcafe', 1); q.onupgradeneeded = () => q.result.createObjectStore('pages', { keyPath: 'id' }); q.onsuccess = () => r(q.result); q.onerror = () => r(null); } catch (e) { r(null); } });
const tx = async (m, f) => { const d = await dbP; if (!d) return null; return new Promise((r, no) => { const q = f(d.transaction('pages', m).objectStore('pages')); q.onsuccess = () => r(q.result); q.onerror = () => no(q.error); }); };
const put = async v => { mem.set(v.id, v); try { if (await tx('readwrite', s => s.put(v)) == null) throw 0; } catch (e) { if (!warned) { warned = true; toast('تعذّر الحفظ على هذا الجهاز، فستبقى الرسمة حتى تغلق الصفحة فقط.'); } } };
const all = async () => { try { for (const v of await tx('readonly', s => s.getAll()) || []) if (!mem.has(v.id)) mem.set(v.id, v); } catch (e) {} return mem; };

let tt; const toast = t => { $('toast').textContent = t; $('toast').classList.add('on'); clearTimeout(tt); tt = setTimeout(() => $('toast').classList.remove('on'), 2600); };
const at = { v: 'home', b: 0, p: 0 };
const show = v => { at.v = v; for (const k of ['home', 'book', 'edit']) $(k).hidden = k !== v; $('setP').hidden = true; $('opts').setAttribute('aria-expanded', false); };
const pid = (b, p) => BOOKS[b].id + '-' + p;

/* ---- الرفّ والكتاب ---- */
$('mascot').innerHTML = Art.head('cat', { hat: 'bow' });
$('shelf').innerHTML = BOOKS.map((b, i) => `<button class="bk" data-b="${i}"><span class="cov" style="--c:${b.col}"><img alt="" loading="lazy" src="${Art.url(b.p[0][1], true, 480, 560)}"><b>${b.t}</b></span><small></small></button>`).join('');
const counts = () => document.querySelectorAll('.bk').forEach((e, i) => { const b = BOOKS[i], n = b.p.filter((_, j) => mem.has(pid(i, j))).length; e.querySelector('small').textContent = n ? `لوّنت ${ar(n)} من ${ar(b.p.length)}` : `${ar(b.p.length)} ${b.p.length > 10 ? 'رسمة' : 'رسومات'}`; });
const card = (b, p) => { const m = mem.get(pid(b, p)); return `<button class="pg" data-b="${b}" data-p="${p}"><i><img alt="" loading="lazy" src="${m && m.th ? m.th : Art.url(BOOKS[b].p[p][1], false, 360, 420)}">${m && m.done ? '<em>مكتملة</em>' : ''}</i><span>${BOOKS[b].p[p][0]}</span></button>`; };
function openBook(b) { at.b = b; const k = BOOKS[b]; $('bTitle').textContent = k.t; $('bCount').textContent = ar(k.p.length) + (k.p.length > 10 ? ' رسمة' : ' رسومات'); $('pages').innerHTML = k.p.map((_, p) => card(b, p)).join(''); show('book'); $('book').scrollTop = 0; }
function home(mine) {
  show('home'); counts(); $('shelf').hidden = !!mine; $('mine').hidden = !mine; $('tabShelf').setAttribute('aria-pressed', !mine); $('tabMine').setAttribute('aria-pressed', !!mine); if (!mine) return;
  const l = [...mem.values()].sort((a, b) => b.t - a.t).map(m => { const i = m.id.lastIndexOf('-'), b = BOOKS.findIndex(k => k.id === m.id.slice(0, i)); return b < 0 ? '' : card(b, +m.id.slice(i + 1)); }).join('');
  $('mine').className = l ? 'grid' : 'none'; $('mine').innerHTML = l || Art.head('bear', { sleep: 1 }) + 'لا رسومات هنا بعد. افتح أي كتاب ولوّن صفحة، وستجدها هنا.';
}
document.body.addEventListener('click', e => { const b = e.target.closest('.bk'), p = e.target.closest('.pg'); if (b) openBook(+b.dataset.b); if (p) openPage(+p.dataset.b, +p.dataset.p); });
$('tabShelf').onclick = () => home(); $('tabMine').onclick = () => home(true); $('bBack').onclick = () => home();

/* ---- الصفحة ---- */
let saveT, dirty = false, fresh = false, seq = 0;
async function openPage(b, p) {
  const my = ++seq; at.b = b; at.p = p; show('edit'); $('eTitle').textContent = BOOKS[b].p[p][0]; $('load').hidden = false; $('sample').hidden = true; $('peek').setAttribute('aria-pressed', false); dirty = false;
  await new Promise(r => setTimeout(r, 40)); const m = mem.get(pid(b, p)); await P.load(BOOKS[b].p[p][1], m && m.blob); if (my !== seq) return; $('load').hidden = true; hist();
}
const hist = () => { const [u, r] = P.can(); $('undo').disabled = !u; $('redo').disabled = !r; };
P.change = () => { hist(); dirty = true; clearTimeout(saveT); saveT = setTimeout(save, 700); };
async function save(done) {
  clearTimeout(saveT); if (!dirty && !done) return; dirty = false; const id = pid(at.b, at.p), old = mem.get(id) || {}, th = P.compose(360).toDataURL('image/jpeg', .85), v = { id, t: Date.now(), done: done || old.done || false, th };
  v.blob = await P.blob(); await put(v);
}
$('eBack').onclick = async () => { const t = seq; await save(); if (t === seq) { P.fit(); openBook(at.b); } };
addEventListener('visibilitychange', () => { if (document.hidden && at.v === 'edit') save(); });
$('undo').onclick = P.undo; $('redo').onclick = P.redo; $('zIn').onclick = () => P.zoom(1.4); $('zOut').onclick = () => P.zoom(1 / 1.4); $('zFit').onclick = P.fit;
$('peek').onclick = () => { const s = $('sample'), on = s.hidden; if (on) s.src = Art.url(BOOKS[at.b].p[at.p][1], true, 480, 560); s.hidden = !on; $('peek').setAttribute('aria-pressed', on); };

/* ---- الأدوات ---- */
$('tools').innerHTML = TOOLS.map(([k, n]) => `<button data-t="${k}">${ic(k)}${n}</button>`).join('');
let prev = 'marker';
function tool(t) {
  if (t === 'pick') prev = o.tool === 'pick' ? prev : o.tool; o.tool = t; if (t !== 'pick') { S.tool = t; keep(); }
  for (const b of $('tools').children) b.setAttribute('aria-pressed', b.dataset.t === t); $('pats').hidden = t !== 'fill';
  $('size').disabled = !S.size[t]; if (S.size[t]) $('size').value = o.size = S.size[t]; $('opL').textContent = t === 'blend' ? 'القوة' : 'الكثافة'; $('opac').disabled = t === 'pick';
}
$('tools').onclick = e => { const b = e.target.closest('button'); if (b) tool(b.dataset.t); };
$('size').oninput = e => { o.size = S.size[o.tool] = +e.target.value; keep(); }; $('opac').oninput = e => { o.op = S.op = e.target.value / 100; keep(); };
const pats = () => { $('pats').innerHTML = Object.entries(P.PATS).map(([k, n]) => `<button data-k="${k}" aria-label="${n}" aria-pressed="${k === o.pat}" style="background-image:${P.patCss(k, o.color)}"></button>`).join(''); };
$('pats').onclick = e => { const b = e.target.closest('button'); if (b) { o.pat = S.pat = b.dataset.k; keep(); pats(); } };
const pal = () => S.pal < PALS.length ? PALS[S.pal] : S.mine[S.pal - PALS.length] || PALS[S.pal = 0];
function swatches() { $('sw').innerHTML = pal().c.map(c => `<button data-c="${c}" aria-label="${c}" aria-pressed="${c === o.color}" style="background:${c}"></button>`).join(''); }
function color(c, from) { o.color = S.color = c; keep(); $('cur').style.background = c; for (const b of $('sw').children) b.setAttribute('aria-pressed', b.dataset.c === c); pats(); if (from !== 'mix') mixFrom(c); if (o.tool === 'pick') tool(prev); else if (o.tool === 'erase' || o.tool === 'blend') tool('marker'); }
$('sw').onclick = e => { const b = e.target.closest('button'); if (b) color(b.dataset.c); };
o.onPick = c => { color(c); toast('أُخذ اللون من الرسمة'); };

/* ---- خلط الألوان واللوحات ---- */
const hsv2 = (h, s, v) => { const f = n => { const k = (n + h / 60) % 6; return v - v * s * Math.max(0, Math.min(k, 4 - k, 1)); }; return '#' + [f(5), f(3), f(1)].map(x => Math.round(x * 255).toString(16).padStart(2, '0')).join(''); };
let mh = 0, ms = .5, mv = .9;
function mixFrom(c) { const [r, g, b] = [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16) / 255), M = Math.max(r, g, b), d = M - Math.min(r, g, b); mv = M; ms = M ? d / M : 0; if (d) mh = 60 * (M === r ? ((g - b) / d + 6) % 6 : M === g ? (b - r) / d + 2 : (r - g) / d + 4); mixUI(c); }
function mixUI(c) { $('cH').value = mh; $('cS').value = ms * 100; $('cV').value = mv * 100; $('big').style.background = c; if (document.activeElement !== $('hex')) $('hex').value = c;
  $('cH').style.background = 'linear-gradient(to left,' + [0, 60, 120, 180, 240, 300, 360].map(h => hsv2(h % 360, .75, .95)) + ')'; $('cS').style.background = `linear-gradient(to left,${hsv2(mh, 0, mv)},${hsv2(mh, 1, mv)})`; $('cV').style.background = `linear-gradient(to left,#000,${hsv2(mh, ms, 1)})`; }
for (const k of ['cH', 'cS', 'cV']) $(k).oninput = () => { mh = +$('cH').value % 360; ms = $('cS').value / 100; mv = $('cV').value / 100; const c = hsv2(mh, ms, mv); mixUI(c); color(c, 'mix'); };
$('hex').oninput = e => { let v = e.target.value.trim(); if (v[0] !== '#') v = '#' + v; if (/^#[0-9a-f]{6}$/i.test(v)) color(v.toLowerCase()); };
$('addC').onclick = () => { let i = S.pal - PALS.length; if (i < 0) { if (!S.mine.length) S.mine.push({ n: 'لوحتي ' + ar(1), c: [] }); i = S.mine.length - 1; } const m = S.mine[i]; if (!m.c.includes(o.color)) m.c.push(o.color); keep(); pals(); swatches(); toast('أُضيف إلى ' + m.n); };
function pals() {
  const row = (p, i, my) => `<div class="pal"><div><b>${p.n}</b>${my ? `<button data-del="${i}">حذف اللوحة</button>${p.c.length ? `<button data-pop="${i}">إزالة آخر لون</button>` : ''}` : ''}<button data-use="${i}" aria-pressed="${S.pal === i}" ${S.pal === i ? 'class="go"' : ''}>${S.pal === i ? 'مختارة' : 'اختيار'}</button></div><div class="d" data-use="${i}">${p.c.map(c => `<i style="background:${c}"></i>`).join('') || 'أضف ألوانك من الأعلى.'}</div></div>`;
  $('pals').innerHTML = S.mine.map((p, i) => row(p, PALS.length + i, 1)).join('') + '<div class="pal"><button data-new="1">لوحة جديدة</button></div>' + PALS.map((p, i) => row(p, i)).join('');
}
$('pals').onclick = e => { const b = e.target.closest('[data-use],[data-del],[data-pop],[data-new]'); if (!b) return; const d = b.dataset;
  if (d.use) S.pal = +d.use; if (d.new) { S.mine.push({ n: 'لوحتي ' + ar(1 + S.mine.reduce((a, m) => Math.max(a, m.k || 1), 0)), k: 1 + S.mine.reduce((a, m) => Math.max(a, m.k || 1), 0), c: [] }); S.pal = PALS.length + S.mine.length - 1; }
  if (d.pop) S.mine[d.pop - PALS.length].c.pop(); if (d.del) { S.mine.splice(d.del - PALS.length, 1); if (S.pal >= PALS.length) S.pal = 0; } keep(); pals(); swatches(); };
$('cur').onclick = () => { mixFrom(o.color); pals(); $('palP').hidden = false; }; $('palX').onclick = () => $('palP').hidden = true;
for (const k of ['palP', 'fin']) $(k).addEventListener('click', e => { if (e.target === $(k)) $(k).hidden = true; });

/* ---- الإعدادات ---- */
$('opts').onclick = () => { const h = $('setP').hidden; $('setP').hidden = !h; $('opts').setAttribute('aria-expanded', h); };
$('stage').addEventListener('pointerdown', () => { $('setP').hidden = true; $('opts').setAttribute('aria-expanded', false); }, true);
$('oLines').onchange = e => { o.lines = S.lines = e.target.checked; keep(); }; $('oPen').onchange = e => { o.penOnly = S.pen = e.target.checked; keep(); }; $('oStab').oninput = e => { S.stab = e.target.value / 100; o.stab = S.stab; keep(); };
$('nib').onclick = e => { const b = e.target.closest('button'); if (b) { o.nib = S.nib = b.dataset.n; keep(); nib(); } }; const nib = () => { for (const b of $('nib').children) b.setAttribute('aria-pressed', b.dataset.n === o.nib); };
const isDark = () => S.dark ?? (document.documentElement.dataset.theme ? document.documentElement.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme:dark)').matches);
$('oDark').onchange = e => { S.dark = e.target.checked; keep(); document.documentElement.dataset.theme = S.dark ? 'dark' : 'light'; };
let ct; $('clear').onclick = () => { const b = $('clear'); if (ct) { clearTimeout(ct); ct = null; b.textContent = 'مسح ألوان الصفحة'; P.clear(); toast('مُسحت الألوان، ويمكنك التراجع'); } else { b.textContent = 'اضغط مرة أخرى للتأكيد'; ct = setTimeout(() => { ct = null; b.textContent = 'مسح ألوان الصفحة'; }, 3000); } };

/* ---- موسيقى صندوق هادئة ---- */
let ac, mg, mt, beat = 0;
const CH = [[0, 4, 7, 11], [-3, 0, 4, 7], [-7, -3, 0, 4], [-5, -1, 2, 5]];
function pluck(n, t, v, l) { const f = 261.6 * 2 ** (n / 12); for (const [k, a] of [[1, 1], [2, .25], [4, .06]]) { const s = ac.createOscillator(), g = ac.createGain(); s.type = 'sine'; s.frequency.value = f * k; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v * a, t + .012); g.gain.exponentialRampToValueAtTime(.0001, t + l / k ** .5); s.connect(g).connect(mg); s.start(t); s.stop(t + l); } }
function music(on) {
  S.music = on; keep(); $('oMusic').checked = on; $('hMusic').setAttribute('aria-pressed', on); clearInterval(mt); if (!on) { if (mg) mg.gain.setTargetAtTime(0, ac.currentTime, .2); return; }
  try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); ac.resume(); mg = ac.createGain(); mg.gain.value = .55; mg.connect(ac.destination); } catch (e) { return; }
  let next = ac.currentTime + .1; mt = setInterval(() => { if (document.hidden) { next = ac.currentTime + .1; return; } while (next < ac.currentTime + .4) { const c = CH[(beat >> 3) % 4]; if (beat % 8 === 0) pluck(c[0] - 12, next, .16, 4); if (beat % 2 === 0 || Math.random() > .6) pluck(c[beat * 3 % 4] + (Math.random() > .7 ? 12 : 0), next, .09, 2.2); beat++; next += .42; } }, 120);
}
$('oMusic').onchange = e => music(e.target.checked); $('hMusic').onclick = () => music(!S.music);
if (S.music) addEventListener('pointerdown', () => S.music && music(true), { once: true });

/* ---- النهاية ---- */
let dl = null; if (window.claude && claude.use) claude.use('downloads').then(d => { dl = d; $('fSave').hidden = !d; }).catch(() => {});
$('done').onclick = async () => { $('finI').src = P.compose(900).toDataURL('image/jpeg', .92); $('finN').textContent = BOOKS[at.b].p[at.p][0]; $('fin').hidden = false; confetti(); await save(true); };
$('fMore').onclick = () => $('fin').hidden = true;
$('fNext').onclick = async () => { await save(); $('fin').hidden = true; P.fit(); const n = at.p + 1; n < BOOKS[at.b].p.length ? openPage(at.b, n) : openBook(at.b); };
$('fSave').onclick = () => P.compose(2400).toBlob(async b => { try { await dl.save({ filename: `coloring-${pid(at.b, at.p)}.png`, data: b }); } catch (e) { toast('لم تُحفظ الصورة'); } }, 'image/png');
function confetti() { if (matchMedia('(prefers-reduced-motion:reduce)').matches) return; const c = $('conf'), x = c.getContext('2d'); c.width = innerWidth; c.height = innerHeight; const f = Array.from({ length: 90 }, (_, i) => ({ x: Math.random() * c.width, y: -Math.random() * c.height * .7, v: 2.5 + Math.random() * 3.500, r: 5 + Math.random() * 7, c: PALS[0].c[i % 9], a: Math.random() * 6 })); let n = 0; (function go() { x.clearRect(0, 0, c.width, c.height); if (n++ > 260 || $('fin').hidden) return; for (const p of f) { p.y += p.v; p.a += .06; x.fillStyle = p.c; x.save(); x.translate(p.x + Math.sin(p.a) * 14, p.y); x.rotate(p.a); x.fillRect(-p.r, -p.r / 2, p.r * 2, p.r); x.restore(); } requestAnimationFrame(go); })(); }

addEventListener('keydown', e => { if (e.target.matches('input[type=text]')) return; if (e.key === 'Escape') { $('palP').hidden = $('fin').hidden = $('setP').hidden = true; } if (at.v !== 'edit' || !$('palP').hidden) return;
  if ((e.ctrlKey || e.metaKey) && e.code === 'KeyZ') { e.preventDefault(); e.shiftKey ? P.redo() : P.undo(); } else if ((e.ctrlKey || e.metaKey) && e.code === 'KeyY') { e.preventDefault(); P.redo(); } else if (e.key === '[' || e.key === ']') { $('size').value = +$('size').value + (e.key === ']' ? 8 : -8); $('size').oninput({ target: $('size') }); } else if (/^Digit[1-8]$/.test(e.code) && !e.ctrlKey && !e.metaKey) tool(TOOLS[e.code[5] - 1][0]); });

/* ---- البداية ---- */
for (const [k, n] of [['bBack', 'back'], ['eBack', 'back'], ['undo', 'undo'], ['redo', 'redo'], ['peek', 'peek'], ['opts', 'opts'], ['palX', 'x'], ['zIn', 'plus'], ['zOut', 'minus'], ['zFit', 'fit'], ['hMusic', 'music']]) $(k).innerHTML = ic(n);
Object.assign(o, { op: S.op, lines: S.lines, stab: S.stab, nib: S.nib, pat: S.pat, penOnly: S.pen, color: S.color }); $('opac').value = S.op * 100; $('oLines').checked = S.lines; $('oPen').checked = S.pen; $('oStab').value = S.stab * 100;
if (S.dark != null) document.documentElement.dataset.theme = S.dark ? 'dark' : 'light'; $('oDark').checked = isDark(); nib(); swatches(); tool(S.tool); $('cur').style.background = o.color; mixFrom(o.color); pats();
const hot = window.claude && claude.hot; if (hot) hot.snapshot(() => ({ ...at }));
all().then(() => { counts(); const go = d => { if (d && d.v === 'edit') openPage(d.b, d.p); else if (d && d.v === 'book') openBook(d.b); }; hot && hot.ready ? hot.ready(go) : go(hot && hot.data); });
}
