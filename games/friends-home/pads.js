// ===== ترتيب أزرار اللعب: يسحب اللاعب كل زر إلى حيث يريد، ويغيّر حجم الأزرار ووضوحها =====
// save.set.pads = {gp: {z: الحجم، o: الوضوح، l: [x, y]، …}, snow: {…}} والموضع نسبة من الشاشة، فيصلح لكل الأجهزة
const padSet = id => (save.set.pads ||= {})[id] ||= {};
const padIn = (v, a, b, or) => Number.isFinite(v) ? clamp(v, a, b) : or, padO = id => padIn(save.set.pads?.[id]?.o, .35, 1, 1);
function padAt(id, n, x, y, r) { const P = save.set.pads?.[id], a = P?.[n]; return [Array.isArray(a) ? padIn(a[0], .02, .98, .5) * VW : x, Array.isArray(a) ? padIn(a[1], .05, .97, .5) * VH : y, r * padIn(P?.z, .7, 1.4, 1)]; }
const padList = () => PLAY[G.id].pads0(); // [الاسم، x، y، نصف القطر]
let padEd = null; // {id, n: الزر المسحوب، dx, dy, back}
async function openPads(id = 'gp', back = '') {
  if (busy) return; back ||= padEd?.back || ''; const c = byId[save.cur || 'panda'], s = await spriteOf(c, pet()?.wear || {}).catch(() => null); if (!s) return; sprite = s; $('sets').hidden = $('net').hidden = true; const snd = save.sound; save.sound = false;
  startPlay({ ...c, pow: {} }, lvOf(lvAt(GAMES.findIndex(m => m.id === id), id === 'snow' ? 3 : 0, 1))); save.sound = snd; G.say = 0; padEd = { id, back }; playMode('pads'); drawPads();
}
function drawPads() {
  const P = padSet(padEd.id), row = (k, name, v) => `<div><b>${name}</b><button class="round" data-k="${k}" data-v="-1" aria-label="${name} −">−</button><i>${num(Math.round(v * 100))}%</i><button class="round" data-k="${k}" data-v="1" aria-label="${name} +">+</button></div>`;
  $('padEd').innerHTML = `<p>${_('اسحب أي زر إلى المكان الذي يناسبك.')}</p><div class="pTabs">${PADS.map(id => `<button data-g="${id}" aria-pressed="${id === padEd.id}">${GAMES.find(m => m.id === id).name}</button>`).join('')}</div><div class="pdR">${row('z', _('الحجم'), padIn(P.z, .7, 1.4, 1))}${row('o', _('الوضوح'), padO(padEd.id))}</div><div class="pdB"><button class="btn" data-k="flip">${_('بدّل الجهتين')}</button><button class="btn" data-k="reset">${_('أعد الترتيب')}</button><button class="btn go" data-k="ok">${_('حفظ')}</button></div>`;
}
function closePads() { const b = padEd.back; padEd = null; store(); playMode('off'); if (b === 'net') { ns.view = 'maps'; $('net').hidden = false; drawNet(); } else openSet(); }
$('padEd').onclick = e => {
  const b = e.target.closest('button'); if (!b || !padEd) return; const P = padSet(padEd.id), k = b.dataset.k; audio(); sfx.pop(); if (b.dataset.g) return void openPads(b.dataset.g); if (k === 'ok') return closePads();
  if (k === 'z') P.z = Math.round(clamp(padIn(P.z, .7, 1.4, 1) + b.dataset.v * .1, .7, 1.4) * 10) / 10; if (k === 'o') P.o = Math.round(clamp(padO(padEd.id) + b.dataset.v * .15, .4, 1) * 100) / 100; if (k === 'reset') save.set.pads[padEd.id] = {}; if (k === 'flip') { const l = padList().map(([n, x, y]) => [n, 1 - x / VW, y / VH]); if (padEd.id === 'gp') { const a = l.find(q => q[0] === 'l'), c = l.find(q => q[0] === 'r'); [a[1], c[1]] = [c[1], a[1]]; } for (const [n, x, y] of l) P[n] = [x, y]; } // اليسار يبقى يسارًا
  store(); drawPads();
};
cv.addEventListener('pointerdown', e => { if (mode !== 'pads') return; const [x, y] = spot(e); fingers.clear(); const l = padList().map(q => [...q, Math.hypot(q[1] - x, q[2] - y)]).sort((a, b) => a[4] - b[4])[0]; if (l[4] < l[3] + 18) { padEd.n = l[0]; padEd.dx = l[1] - x; padEd.dy = l[2] - y; } });
cv.addEventListener('pointermove', e => { if (mode !== 'pads' || !padEd?.n) return; const [x, y] = spot(e), r = padList().find(q => q[0] === padEd.n)[3]; padSet(padEd.id)[padEd.n] = [clamp(x + padEd.dx, r, VW - r) / VW, clamp(y + padEd.dy, r, VH - r) / VH]; });
for (const t of ['pointerup', 'pointercancel']) cv.addEventListener(t, () => { if (padEd?.n) { padEd.n = ''; store(); } });
function padMark() { g.setLineDash([9, 8]); g.lineDashOffset = -clock * 20; for (const [n, x, y, r] of padList()) { g.beginPath(); g.arc(x, y, r + 8, 0, 6.3); g.lineWidth = padEd?.n === n ? 7 : 4; g.strokeStyle = padEd?.n === n ? '#ffc928' : '#fff'; g.stroke(); } g.setLineDash([]); }
