// ===== العناية بالحيوان: الشارع والبيت والمتجر والأصدقاء =====
const pet = () => save.pets[save.cur];
const nameOf = id => (save.names[id] || '').trim() || byId[id].name;
const healedN = () => Object.values(save.pets).filter(p => p.healed).length;
const stageName = p => { const a = AGES[stageOf(p)]; return lang === 'ar' && byId[save.cur]?.f ? a[3] : _(a[2]); };
const ageOf = p => p.day === 1 ? _('سنة') : p.day === 2 ? _('سنتان') : p.day < 11 ? _('{0} سنوات', num(p.day)) : _('{0} سنة', num(p.day));
const cleanOf = p => Math.round(100 - p.mud.reduce((a, v) => a + v, 0) * 20);
const wait = ms => new Promise(r => setTimeout(r, ms));
// إيقاع اللعبة: كل المدد بالميلي ثانية، وpace يضربها كلها (أكبر = أبطأ)
let pace = .28, night = .55; // night للنوم وحده
const slow = ms => wait(ms * pace);
// الحمّام كله نحو خمس ثوانٍ من الفرك: [الطبقة، الأداة، الثواني]
const BATH = { wash: ['mud', 'sponge', 2.4], rinse: ['foam', 'shower', 1.6], dry: ['wet', 'towel', 1.4] };
const bathTip = () => ({ wash: _('ضع إصبعك على الطين وافركه بنفسك.'), rinse: _('مرّر الماء بإصبعك على الرغوة.'), dry: _('مرّر المنشفة بإصبعك على القطرات.') })[tool];
const isBath = () => !!BATH[tool];
let view = 'street', tool = null, busy = false, streetId = null, tab = 'house';

let toastT;
function toast(s, ms = 1900) { $('toast').textContent = s; $('toast').className = 'show'; clearTimeout(toastT); toastT = setTimeout(() => $('toast').className = '', ms); }
function gain(n) { save.pts += n; $('pts').textContent = num(save.pts); store(); if (n > 0) { const t = document.createElement('b'); t.className = 'plus'; t.textContent = '+' + num(n); $('ptsBox').append(t); setTimeout(() => t.remove(), 1000); } }
// كل عناية تُكافأ مرة واحدة في اليوم
function reward(key, n) { const p = pet(); if (p.done[key]) return; p.done[key] = 1; gain(n); }

const FX = { heart: `<path d="${HEART}" fill="#ff5d73" ${G5}/>`, bub: `<circle r="28" fill="#e6f8ff" stroke="#7cc3e8" stroke-width="6"/>`, drop: `<path d="M0 -34 q-30 44 0 54 q30 -10 0 -54Z" fill="#6cc4ff"/>`, star: `<path d="M0 -34 L10 -12 34 -9 17 8 21 32 0 21 -21 32 -17 8 -34 -9 -10 -12Z" fill="#ffc928" ${G5}/>`, crumb: `<circle r="16" fill="#ffb347" ${G5}/>` };
function fx(kind, x, y, n = 6) {
  if (calm) n = Math.min(n, 2);
  for (let i = 0; i < n; i++) {
    const d = document.createElement('div'); d.className = 'fx'; d.innerHTML = `<svg viewBox="-42 -42 84 84">${FX[kind]}</svg>`; d.style.left = x + 'px'; d.style.top = y + 'px'; document.body.append(d);
    const dx = rnd(-90, 90), dy = kind === 'drop' ? rnd(50, 140) : rnd(-150, -40);
    d.animate([{ transform: 'translate(-50%,-50%) scale(.4)', opacity: 1 }, { transform: `translate(calc(-50% + ${dx}px),calc(-50% + ${dy}px)) scale(${rnd(.7, 1.2)})`, opacity: 0 }], { duration: rnd(600, 1100), easing: 'cubic-bezier(.2,.7,.4,1)' }).onfinish = () => d.remove();
  }
}
const petMid = () => { const r = $('petBox').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height * .45]; };

// ----- التنقل -----
function go(v) {
  if (busy) return;
  view = v; $('start').hidden = true; setTool(null);
  for (const s of ['street', 'home', 'shop', 'album']) $(s).hidden = s !== v && !(s === 'home' && (v === 'shop' || v === 'album'));
  $('nav').hidden = !save.cur;
  for (const b of $('nav').children) b.setAttribute('aria-current', b.dataset.go === v);
  if (v === 'street') drawStreet(); if (v === 'home') drawHome(); if (v === 'shop') drawShop(); if (v === 'album') drawAlbum();
}
$('nav').onclick = e => { const b = e.target.closest('button'); if (b) { audio(); sfx.pop(); go(b.dataset.go); } };

// ----- الشارع -----
const waiting = () => CAST.filter(c => !save.pets[c.id]);
function drawStreet() {
  const w = waiting(); $('stEmpty').hidden = w.length > 0; $('stCard').hidden = !w.length; $('stPet').hidden = !w.length;
  if (!w.length) return;
  const c = w.find(x => x.id === streetId) || w[0], f = c.f, cost = costOf(c); streetId = c.id;
  $('stPet').innerHTML = petSvg(c.id, FRESH(), { street: 1 });
  $('stTitle').textContent = c.id === save.guest ? _('وصل صديق جديد: {0}', c.name) : _('{0} في الشارع!', c.name);
  $('stText').textContent = c.ill.st;
  $('stLab').textContent = _g(f, 'اختر له اسمًا', 'اختر لها اسمًا'); $('stName').value = save.names[c.id] || '';
  const poor = save.pts < cost;
  $('stTake').disabled = poor; $('stTake').textContent = _g(f, 'خذه إلى البيت', 'خذها إلى البيت');
  $('stCost').hidden = !cost; $('stCost').textContent = poor ? _('تحتاج إلى {0} نقطة لتجهيز مكان جديد، أو عالج صديقًا فيصل غيره مجانًا.', num(cost)) : _('تجهيز المكان يكلف {0} نقطة.', num(cost));
}
const costOf = c => c.id === save.guest ? 0 : c.cost;
function turn(d) { const w = waiting(), i = w.findIndex(c => c.id === streetId); streetId = w[(i + d + w.length) % w.length].id; audio(); cry(streetId, true) || sfx.pop(); drawStreet(); }
$('stNext').onclick = () => turn(1); $('stPrev').onclick = () => turn(-1);
$('stName').oninput = e => { save.names[streetId] = e.target.value; store(); };
$('stTake').onclick = async () => {
  const c = byId[streetId]; if (busy || save.pets[c.id] || save.pts < costOf(c)) return;
  audio(); busy = true; document.activeElement?.blur(); gain(-costOf(c)); if (save.guest === c.id) save.guest = null; save.pets[c.id] = FRESH(); save.cur = c.id; store(); sfx.friend(); snd('door', .4, 1, .5); setTimeout(cry, 1500, c.id);
  await curtain(_('إلى البيت يا {0}!', nameOf(c.id)), 700, () => { busy = false; go('home'); });
};
async function curtain(text, ms, mid) {
  $('curT').textContent = text; $('curtain').hidden = false; await wait(30); $('curtain').className = 'on'; await wait(450); mid(); await wait(ms); $('curtain').className = ''; await wait(420); $('curtain').hidden = true;
}

// ----- البيت -----
function hint() {
  const p = pet();
  if (tool === 'dry') return _('أشعر بالبرد، نشّفني بالمنشفة برفق.');
  if (tool === 'rinse') return _('الآن اشطف الرغوة بالماء على مهل.');
  if (tool === 'wash') return _('افرك الطين بهدوء، قليلًا قليلًا.');
  if (p.hp < 100) {
    if (cleanOf(p) < 60) return _('أحتاج إلى حمّام دافئ.');
    if (p.wound) return ill().say;
    if (aching(p)) return _('عندي جروح في جسمي.');
    if (!p.done.syrup) return _('حان وقت الدواء.');
  }
  if (p.food < 60) return _('أشعر بالجوع.');
  if (cleanOf(p) < 60) return _('أريد حمّامًا دافئًا.');
  if (!left(p).length) return p.hp < 100 ? _('حلّ المساء، والراحة تفيدني.') : _('حلّ المساء. أشعر بالنعاس.');
  if (!p.done.cuddle && p.hp < 100) return _('امسح على رأسي بحنان.');
  if (p.joy < 60) return _('هيا نلعب معًا!');
  return _('أحبك! شكرًا لأنك أنقذتني.');
}
function drawHome() {
  const p = pet(), id = save.cur; if (!p) return go('street');
  $('pts').textContent = num(save.pts);
  $('nm').textContent = nameOf(id); const ph = phase(p); $('dy').textContent = [stageName(p), ageOf(p), [_('الصباح'), _('الظهر'), _('المساء')][ph]].join(' · '); $('home').dataset.ph = ph;
  $('meters').innerHTML = [[_('الصحة'), p.hp, '#ff5d73'], [_('الشبع'), p.food, '#ff9f2e'], [_('النظافة'), cleanOf(p), '#35b6f0'], [_('السعادة'), p.joy, '#9b6bff']].map(([n, v, c]) => `<div role="meter" aria-label="${n}" aria-valuenow="${Math.round(v)}" aria-valuemin="0" aria-valuemax="100"><span>${n}</span><i><b style="width:${v}%;background:${c}"></b></i></div>`).join('');
  $('house').innerHTML = wrap(HOUSE[p.house] || HOUSE.box, '0 0 300 260');
  $('decor').innerHTML = Object.keys(save.decor).filter(k => ICON[k]).map(k => wrap(ICON[k], k === 'lights' ? '0 20 100 44' : '0 0 100 100', 'd-' + k)).join('');
  $('petBox').innerHTML = petSvg(id, isBath() ? { ...p, wear: {} } : p, { happy: isBath() }); $('petBox').style.setProperty('--ar', byId[id].w / 440); $('home').style.setProperty('--g', AGES[stageOf(p)][1]);
  $('say').textContent = hint();
  const inTub = tool === 'wash' || tool === 'rinse'; $('petBox').classList.toggle('inTub', inTub); $('tub').toggleAttribute('hidden', !inTub);
  $('home').classList.toggle('bathing', isBath()); $('home').classList.toggle('raining', tool === 'rinse');
  $('home').classList.toggle('tall', !!tool && tool !== 'food' && tool !== 'med' || !!p.wear.hat);
  const need = p.hp < 100 ? (cleanOf(p) < 60 ? 'wash' : aching(p) || !p.done.syrup ? 'med' : p.food < 60 ? 'food' : ph === 2 ? 'sleep' : '') : p.food < 60 ? 'food' : cleanOf(p) < 60 ? 'wash' : p.joy < 60 && !p.done.jump ? 'jump' : ph === 2 ? 'sleep' : '';
  for (const b of $('tools').children) { b.setAttribute('aria-pressed', b.dataset.t === (isBath() ? 'wash' : tool)); b.classList.toggle('need', !tool && b.dataset.t === need); }
  if (aching(p) && !tool && !busy) { // كبسة على كل مكان يؤلمه
    const c = byId[id], main = nextSore(p);
    for (const i of [...cutsLeft(c, p), ...(p.wound ? [-1] : [])]) {
      const { pos: [x, y, w], ill: I } = sore(c, p, i), b = document.createElement('button'), size = Math.max(i < 0 ? 54 : 40, w / 440 * $('petBox').offsetHeight * (i < 0 ? 1.35 : 1.1));
      b.className = 'spot'; if (i === main) b.id = 'spot'; b.dataset.i = i; b.style.cssText = `left:${x / c.w * 100}%;top:${y / 4.4}%;width:${size}px;height:${size}px`; b.setAttribute('aria-label', _('عالج {0}', I.part));
      if (i === main) { const l = document.createElement('span'); l.textContent = _('عالج {0}', I.part); b.append(l); }
      b.onpointerdown = e => e.stopPropagation(); b.onclick = () => { audio(); sfx.pop(); openClinic(i); }; $('petBox').append(b);
    }
  }
  const Q = $('quick').children; Q[1].classList.toggle('hot', aching(p) || (p.hp < 100 && !p.done.syrup)); Q[0].classList.toggle('hot', cleanOf(p) < 60);
  drawTray(); if (isBath()) bathDemo();
}
function drawTray() {
  const p = pet(); let h = '';
  const it = (id, name, n, off) => `<button data-item="${id}" ${off ? 'disabled' : ''}>${wrap(ICON[id])}<span>${name}</span>${n === undefined ? '' : `<em>${n}</em>`}</button>`;
  if (tool === 'food') h = it('soup', _('حساء')) + GOODS.filter(o => o.t === 'food' && save.food[o.id] > 0).map(o => it(o.id, o.name, num(save.food[o.id]))).join('') + `<button data-buy="food">${wrap(ICON.shop)}<span>${_('اشترِ')}</span></button>`;
  if (tool === 'med') h = it('therm', _('الحرارة')) + it('band', p.wound ? ill().part : _('الجروح'), undefined, !aching(p)) + it('syrup', _('الدواء'), undefined, p.done.syrup || p.hp >= 100) + GOODS.filter(o => o.t === 'med' && save.food[o.id] > 0).map(o => it(o.id, o.name, num(save.food[o.id]), p.hp >= 99)).join('') + `<button data-buy="med">${wrap(ICON.shop)}<span>${_('اشترِ')}</span></button>`;
  if (tool === 'wash') h = it('sponge', _('إسفنجة')) + it('brush', _('الأسنان')); if (tool === 'rinse') h = it('shower', _('ماء')); if (tool === 'dry') h = it('towel', _('منشفة'));
  $('tray').innerHTML = h; $('tray').hidden = !h; $('home').classList.toggle('open', !!h); $('tray').classList.toggle('fits', $('tray').scrollWidth <= $('tray').clientWidth + 1);
}
function setTool(t) { tool = t; $('ghost').hidden = true; }
$('tools').onclick = e => {
  const b = e.target.closest('button'); if (!b || busy) return; audio(); sfx.pop(); const t = b.dataset.t, p = pet();
  if (t === 'sleep') return sleep(e.detail === 0);
  if (t === 'jump') return openNet();
  if (t === 'wash' && !isBath()) { if (p.mud.every(v => v <= 0)) for (const k of ['rinse', 'dry']) if (p[BATH[k][0]].some(v => v > 0)) { setTool(k); return drawHome(); } if (cleanOf(p) >= 99) return toast(_('نظيف ولامع! لا حاجة إلى حمّام الآن.')); }
  setTool(tool === t || (t === 'wash' && isBath()) ? null : t); drawHome();
};

// ----- الاستحمام: فرك ثم شطف -----
function rub(i, amt, x, y) {
  const p = pet(), [key] = BATH[tool], arr = p[key]; if (arr[i] <= 0) return;
  arr[i] = Math.max(0, arr[i] - amt); if (arr[i] < .03) arr[i] = 0;
  const next = { mud: 'foam', foam: 'wet' }[key]; if (next) p[next][i] = Math.min(1, p[next][i] + amt * 1.15);
  for (const k of ['mud', 'foam', 'wet']) $('petBox').querySelector(`[data-${k}="${i}"]`).setAttribute('opacity', p[k][i]);
  $('meters').children[2].querySelector('b').style.width = cleanOf(p) + '%';
  $('petBox').querySelector('[data-crown]')?.setAttribute('opacity', Math.min(1, p.foam.reduce((q, v) => q + v, 0) / 5 * 1.6));
  if (Math.random() < .16) fx(key === 'mud' ? 'bub' : key === 'foam' ? 'drop' : 'star', x, y, key === 'wet' ? 1 : 2);
  hold({ mud: 'scrub', foam: 'shower', wet: 'towel' }[key], key === 'foam' ? .45 : .4);
  if (performance.now() > noteT) { noteT = performance.now() + 260; const n = [523, 587, 659, 784, 880, 784, 659, 587][noteI++ % 8]; tone(n, n, .16, 'triangle', sound.loop ? .02 : .045); } // لحن صغير مع الفرك
  if (arr.some(v => v > 0)) return;
  if (key === 'mud') { setTool('rinse'); snd('bath', .5) || sfx.pop(); toast(_('الآن اشطف الرغوة بالماء!')); } else if (key === 'foam') { setTool('dry'); sfx.pop(); }
  else { setTool(null); p.joy = Math.min(100, p.joy + 12); reward('bath', 10); sfx.friend(); setTimeout(cry, 800, save.cur); for (let q = 0; q < 4; q++) setTimeout(() => fx(q % 2 ? 'heart' : 'star', ...petMid(), 7), q * 350); toast(_('حمّام دافئ! صار نظيفًا وجافًا.'), 2600); }
  store(); drawHome();
}
// مثال فقط: الأداة تتحرك فوق بقعة ولا تنظف شيئًا حتى يبدأ اللاعب بيده
let bathT = 0, showing = false;
async function bathDemo() {
  if (showing) return; showing = true; let n = 0;
  while (isBath() && view === 'home') {
    if (!busy && !lastP && !drag && $('nameDlg').hidden && performance.now() - bathT > 1300) {
      const [key, icon] = BATH[tool], i = pet()[key].findIndex(v => v > 0);
      if (i >= 0) { const [x, y] = toScreen(mudAt(byId[save.cur])[i]); n++; ghost(icon, x + Math.sin(n / 9) * 26, y + Math.cos(n / 9) * 12); $('ghost').classList.add('demo'); }
    }
    await wait(40);
  }
  showing = false; $('ghost').classList.remove('demo'); if (!busy) $('ghost').hidden = true;
}
// لوحة المفاتيح وحدها (بلا إصبع أو فأرة): Enter على الأداة يكمل الحمّام
async function autoRub() {
  if (busy) return; busy = true; let n = 0;
  while (isBath() && view === 'home') {
    const [key, icon, sec] = BATH[tool], i = pet()[key].findIndex(v => v > 0); if (i < 0) break;
    const [x, y] = toScreen(mudAt(byId[save.cur])[i]); n++; const gx = x + Math.cos(n / 5) * 20, gy = y + Math.sin(n / 5) * 14;
    ghost(icon, gx, gy); rub(i, .2 / sec, gx, gy); await wait(40);
  }
  busy = false; $('ghost').hidden = true; store(); drawHome();
}
// ----- الأزرار السريعة: نظّف، العلاج، الأسنان -----
$('quick').onclick = e => {
  const b = e.target.closest('button'); if (!b || busy) return; audio(); sfx.pop(); const p = pet(), q = b.dataset.q;
  if (q === 'menu') return cureMenu();
  if (q === 'teeth') return brushTeeth();
  if (q === 'clean') {
    if (!isBath()) { const k = Object.keys(BATH).find(t => p[BATH[t][0]].some(v => v > 0)); if (!k) return toast(_('نظيف ولامع! لا حاجة إلى حمّام الآن.')); setTool(k); drawHome(); }
    return toast(bathTip(), 2400);
  }
};
function toScreen([x, y]) { const q = new DOMPoint(x, y).matrixTransform($('petBox').firstElementChild.getScreenCTM()); return [q.x, q.y]; }
let rubT = 0, noteT = 0, noteI = 0;
let lastP = null, stroke = 0;
function overPet(x, y) {
  const s = $('petBox').firstElementChild, m = s?.getScreenCTM(); if (!m) return null;
  const q = new DOMPoint(x, y).matrixTransform(m.inverse()); return q.x > -30 && q.y > -30 && q.x < byId[save.cur].w + 30 && q.y < 470 ? q : null;
}
const scene = $('scene');
scene.addEventListener('pointerdown', e => { audio(); bathT = performance.now(); $('ghost').classList.remove('demo'); if (isBath() && !busy) ghost(BATH[tool][1], e.clientX, e.clientY); lastP = [e.clientX, e.clientY]; try { scene.setPointerCapture(e.pointerId); } catch { } move(e, 26); });
scene.addEventListener('pointermove', e => { if (isBath() && !busy) { bathT = performance.now(); $('ghost').classList.remove('demo'); ghost(BATH[tool][1], e.clientX, e.clientY); } if (lastP && (e.buttons || e.pointerType !== 'mouse')) move(e, 0); });
for (const t of ['pointerup', 'pointercancel', 'pointerleave']) scene.addEventListener(t, () => { lastP = null; if (t === 'pointerleave' && !drag && !busy) $('ghost').hidden = true; });
function move(e, base) {
  const [px, py] = lastP, d = Math.hypot(e.clientX - px, e.clientY - py) + base; lastP = [e.clientX, e.clientY];
  if (busy) return; const q = overPet(e.clientX, e.clientY); if (!q) return;
  if (isBath()) { // الفرك محدود بالزمن: سرعة اليد تساعد قليلًا ولا تنهيه في لحظة
    const now = performance.now(), dt = Math.min(.12, (now - rubT) / 1000), t = tool, [key, , sec] = BATH[t], hit = new Set(), n = Math.min(12, Math.ceil(d / 25)) || 1; rubT = now;
    for (let k = 1; k <= n; k++) { const o = overPet(px + (e.clientX - px) * k / n, py + (e.clientY - py) * k / n); if (o) mudAt(byId[save.cur]).forEach(([x, y], i) => { if (pet()[key][i] > 0 && Math.hypot(o.x - x, o.y - y) < 95) hit.add(i); }); } // كل ما مرّت عليه اليد، ولو كانت سريعة
    const most = Math.min(5 * dt / sec, d / 40) * (hit.size > 1 ? 1.6 / hit.size : 1); for (const i of hit) if (tool === t) rub(i, most, e.clientX, e.clientY); return;
  }
  if (tool) return;
  stroke += d; if (stroke > 160) { // المسح على الرأس
    stroke = 0; const p = pet(); fx('heart', e.clientX, e.clientY, 2); cry(save.cur) || tone(620, 880, .12, 'sine', .07);
    if (p.joy < 100) { p.joy = Math.min(100, p.joy + 3); $('meters').lastElementChild.querySelector('b').style.width = p.joy + '%'; } if (!p.done.cuddle && (p.cud = (p.cud || 0) + 1) >= 8) { p.cud = 0; reward('cuddle', 5); toast(_('شكرًا على حنانك!')); drawHome(); } store();
  }
}
function ghost(id, x, y) { const h = $('ghost'); if (h.dataset.id !== id) { h.innerHTML = wrap(ICON[id]); h.dataset.id = id; } h.hidden = false; h.style.left = x + 'px'; h.style.top = y + 'px'; }

// ----- صينية الطعام والدواء: سحب أو نقر -----
let drag = null, dropped = false;
$('tray').addEventListener('pointerdown', e => {
  const b = e.target.closest('button'); if (!b || b.disabled || busy || !b.dataset.item || b.dataset.item === 'brush') return;
  audio(); drag = { id: b.dataset.item, x: e.clientX, y: e.clientY, far: false };
});
addEventListener('pointermove', e => {
  if (!drag) return; if (Math.hypot(e.clientX - drag.x, e.clientY - drag.y) > 12) drag.far = true; if (!drag.far) return; bathT = performance.now(); $('ghost').classList.remove('demo');
  if (!isBath() && drag.id !== 'band') { const d = drag; drag = null; dropped = true; setTimeout(() => dropped = false, 400); return use(d.id, false, [e.clientX, e.clientY]); }
  ghost(drag.id, e.clientX, e.clientY);
  if (isBath()) { lastP ||= [e.clientX, e.clientY]; move(e, 0); }
});
addEventListener('pointerup', e => { if (!drag) return; const d = drag; drag = null; lastP = null; $('ghost').hidden = true; if (d.far) { dropped = true; setTimeout(() => dropped = false, 50); if (!isBath() && overPet(e.clientX, e.clientY)) openClinic(); } });
addEventListener('pointercancel', () => { drag = null; $('ghost').hidden = true; });
$('tray').onclick = e => {
  const b = e.target.closest('button'); if (!b || b.disabled || busy || dropped) return;
  if (b.dataset.buy) { tab = b.dataset.buy; return go('shop'); }
  const id = b.dataset.item; if (id === 'brush') return brushTeeth();
  if (isBath()) return e.detail === 0 ? autoRub() : toast(bathTip(), 2400);
  if (id === 'band') return openClinic();
  use(id, e.detail === 0);
};
// شريط يبيّن النشاط الجاري، ويحل محل الصينية حتى ينتهي
function act(text, ms) {
  $('tray').hidden = true; $('act').hidden = !text; $('home').classList.toggle('busy', !!text); if (!text) return;
  $('actT').textContent = text; $('actB').getAnimations().forEach(a => a.cancel()); $('actB').animate([{ width: '0%' }, { width: '100%' }], { duration: ms * pace, fill: 'forwards' });
}
function mouthAt() { const c = byId[save.cur], [a, b] = c.eyes, d = Math.min(b[0] - a[0], 170), [x, y] = c.mid || [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; return toScreen([x, y + d * .5]); }
const squish = (n = 1) => { if (!calm) $('petBox').animate([{ transform: 'scale(1)' }, { transform: 'scale(1.025,.975)' }, { transform: 'scale(1)' }], { duration: 420 * pace, iterations: n }); };
const glide = async (x, y, ms) => { const h = $('ghost'); await h.animate([{ left: h.style.left, top: h.style.top }, { left: x + 'px', top: y + 'px' }], { duration: Math.max(1, ms * pace), easing: 'ease-in-out' }).finished; h.style.left = x + 'px'; h.style.top = y + 'px'; };
const setMeter = (i, v) => { $('meters').children[i].querySelector('b').style.width = v + '%'; };
// حافة مقضومة تنزل مع كل لقمة
function bitten(k) { let s = ''; for (let x = 0; x <= 100; x += 5) s += `${x}% ${k <= 0 ? 0 : k * 100 - Math.abs(Math.sin(x / 32 * Math.PI)) * 9}%,`; return `polygon(${s}100% 100%,0% 100%)`; }

// الطعام: ينقر عليه اللاعب فيأكل الحيوان وحده. والدواء والحرارة بيد اللاعب: يمسك الشيء ويقرّبه من الفم، وإذا أبعده أو رفع إصبعه يتوقف كل شيء
let feed = null;
async function use(id, auto, at) { // auto بلا سحب، للطعام وللوحة المفاتيح، و at موضع الإصبع إذا بدأ بالسحب من الصينية
  const p = pet(), o = good[id], n = nameOf(save.cur), f = byId[save.cur].f, med = id === 'syrup' || o?.t === 'med', eat = id === 'soup' || o?.t === 'food'; if (busy) return;
  if (eat && p.food >= 96) return toast(_('الشبع كامل الآن!'));
  if (o && !(save.food[id] > 0)) return;
  if (o?.t === 'med' && p.hp >= 99) return toast(_('الصحة ممتازة، لا حاجة إلى دواء.'));
  if (med && aching(p)) return toast(p.wound ? _('عالج أولًا: {0}.', ill().part) : _('عالج كل الجروح أولًا.'));
  if (eat) { auto = true; at = null; }
  busy = true; $('toast').className = ''; const b = $('tray').querySelector(`[data-item="${id}"]`).getBoundingClientRect();
  feed = { id, auto, on: !!at, x: at?.[0], y: at?.[1], t: 0, bite: false }; ghost(id, ...(at || [b.left + b.width / 2, b.top + b.height / 2]));
  act(id === 'therm' ? _g(f, 'أمسك الميزان وضعه عند فمه.', 'أمسك الميزان وضعه عند فمها.') : med ? _g(f, 'أمسك الدواء وقرّبه من فمه.', 'أمسك الدواء وقرّبه من فمها.') : _g(f, '{0} يأكل الآن.', '{0} تأكل الآن.', n), 1); $('actB').getAnimations().forEach(a => a.cancel()); $('actB').style.width = 0; $('actX').hidden = false;
  if (id === 'therm') await measure(p); else if (med) await dose(p, o); else await meal(p, id, o);
  feed = null; $('ghost').hidden = true; $('ghost').classList.remove('demo'); $('ghost').firstElementChild.style.cssText = ''; $('ghost').dataset.id = ''; $('actX').hidden = true; act();
  store(); busy = false; if (id === 'syrup' && p.done.syrup) setTool(null); drawHome();
}
// يكرر step ما دام الشيء عند الفم. يعيد عدد المرات التي اكتملت
async function feeding(N, step) {
  const me = feed; let i = 0, n = 0;
  while (feed === me && i < N) {
    const [mx, my] = mouthAt(), R = Math.max(56, $('petBox').offsetHeight * .22);
    if (me.auto || (me.on && Math.hypot(me.x - mx, me.y - my - 14) < R)) {
      me.bite = true; $('ghost').classList.remove('demo'); await step(++i, mx, my); me.bite = false; $('actB').style.width = i / N * 100 + '%';
      if (me.on && feed === me) ghost(me.id, me.x, me.y); me.t = performance.now(); continue;
    }
    if (!me.on && performance.now() - me.t > 1300) { n++; const k = (1 - Math.cos(n / 14)) / 2; ghost(me.id, mx + 70 - 52 * k, my + 120 - 90 * k); $('ghost').classList.add('demo'); } // مثال فقط
    await wait(40);
  }
  return i;
}
const feedAt = (e, on) => { if (!feed || feed.auto) return; feed.on = on; feed.x = e.clientX; feed.y = e.clientY; feed.t = performance.now(); if (on && !feed.bite) { $('ghost').classList.remove('demo'); ghost(feed.id, e.clientX, e.clientY); } };
addEventListener('pointerdown', e => { if (!e.target.closest('button')) feedAt(e, true); });
addEventListener('pointermove', e => { if (feed?.on) feedAt(e, true); });
for (const t of ['pointerup', 'pointercancel']) addEventListener(t, e => { if (feed?.on) feedAt(e, false); });
$('actX').onclick = () => { sfx.pop(); feed = tuck = null; };

// الأكل: ست لقمات، وبعد كل لقمة مضغ
async function meal(p, id, o) {
  const N = 6, fill = (o ? o.fill : 25) / N, fav = byId[save.cur].fav === id; let mx = 0, my = 0;
  const ate = await feeding(N, async (i, x, y) => {
    mx = x; my = y; if (i === 1) { if (o) save.food[id]--; $('say').textContent = fav ? _('ممم! هذا طعامي المفضل.') : _('ممم… لذيذ.'); }
    await glide(mx, my + 34, 380); snd('crunch', .55, .95 + Math.random() * .15) || tone(230, 150, .09, 'square', .05); fx('crumb', mx, my + 20, 2);
    if (o) $('ghost').firstElementChild.style.clipPath = bitten(i / N);
    await glide(mx, my + 62, 380); squish(3); // مضغ
    for (let k = 0; k < 3; k++) { snd('crunch', .13, .75 + k * .05) || tone(170, 130, .05, 'square', .02); await slow(420); }
    p.food = Math.min(100, p.food + fill); setMeter(1, p.food); store(); await slow(230);
  });
  if (ate && p.food >= 60) reward('fed', 8); if (ate < N) return; snd('gulp', .5); setTimeout(cry, 500, save.cur);
  p.joy = Math.min(100, p.joy + (fav ? 14 : o ? 6 : 2)); if (fav) fx('heart', mx, my - 40, 5);
  toast(p.food >= 96 ? _('شبعت تمامًا! شكرًا لك.') : _('كان لذيذًا!'));
}
async function dose(p, o) { // o دواء من المتجر، وبدونه دواء اليوم المجاني
  const N = 4, was = p.hp; let mx = 0, my = 0;
  const sips = await feeding(N, async (i, x, y) => {
    mx = x; my = y; if (i === 1 && o) save.food[o.id]--; if (i === 1) $('say').textContent = _('طعمه مرّ قليلًا، لكنني سأشربه.');
    await glide(mx + 26, my + 16, 500); snd('drink', .5) || tone(420, 260, .22, 'sine', .07); $('ghost').firstElementChild.style.transform = 'rotate(-35deg)'; await slow(700);
    $('ghost').firstElementChild.style.transform = ''; await glide(mx + 46, my + 44, 400); squish(1); if (o) { p.hp = Math.min(99, was + o.hp * i / N); store(); } setMeter(0, o ? p.hp : Math.min(99, p.hp + i * 2)); await slow(700);
  });
  if (sips < N) return;
  if (o) { p.hp = Math.round(p.hp); sfx.star(); fx('heart', mx, my, 5); return toast(_('أحسنت! تحسّنت الصحة كثيرًا.')); }
  p.hp = Math.min(99, p.hp + N * 2); reward('syrup', 12); sfx.star(); fx('star', mx, my, 6); toast(_('بطل! اكتمل دواء اليوم.'));
}
async function measure(p) {
  const hot = p.hp < 40, T = hot ? 39.5 : p.hp < 80 ? 38.2 : 37, N = 13;
  const n = await feeding(N, async (i, mx, my) => {
    await glide(mx + 18, my + 34, i === 1 ? 400 : 1); $('say').textContent = _('{0} درجة', (35 + (T - 35) * (i - 1) / 12).toLocaleString(LOC, { minimumFractionDigits: 1, maximumFractionDigits: 1 })); snd('beep', .07, 1.6) || tone(900, 900, .04, 'sine', .03); await slow(460);
  });
  if (n < N) return;
  snd('beep', .25, 1.3) || tone(1200, 1200, .3, 'square', .04); reward('therm', 3); toast(hot ? _('الحرارة مرتفعة جدًا. الدواء والراحة ضروريان.') : p.hp < 80 ? _('الحرارة بدأت تنخفض.') : _('الحرارة ممتازة!'), 3000);
}

// ----- العلاج: نقرّب المشهد على مكان الألم، ثم ثلاث خطوات خاصة بكل حيوان (ills.js) -----
let cl = null;
const ill = () => byId[save.cur].ill;
const aching = p => hurtOf(byId[save.cur], p);
const nextSore = p => p.wound ? -1 : cutsLeft(byId[save.cur], p)[0];
const now = () => sore(byId[save.cur], pet(), cl.s); // الجرح المفتوح الآن في مشهد العلاج
const nearBox = ([x, y, w]) => { const R = clamp(w * 1.6, 80, 215); return [x - R, y - R, R * 2, R * 2]; };
const clArt = () => { $('clZoom').innerHTML = petSvg(save.cur, { ...pet(), mud: [0, 0, 0, 0, 0] }, { open: cl.s < 0, teeth: cl.s === 't' }); };
const cureStep = v => Math.min(2, v.findIndex(x => x < 1) < 0 ? 2 : v.findIndex(x => x < 1));
async function zoom(from, to, ms) { // تحريك viewBox هو التقريب نفسه
  const s = $('clZoom').firstElementChild, t0 = performance.now();
  for (; ;) { const k = calm ? 1 : Math.min(1, (performance.now() - t0) / (ms * pace)), e = k * k * (3 - 2 * k); s.setAttribute('viewBox', from.map((v, i) => v + (to[i] - v) * e).join(' ')); if (k >= 1) return; await new Promise(requestAnimationFrame); }
}
// تنظيف الأسنان: مشهد العلاج نفسه مقرّبًا على الفم، ومتاح في أي وقت
function brushTeeth() { const p = pet(); if (busy) return; p.teeth = [0, 0, 0]; openClinic('t'); }
async function openClinic(i = nextSore(pet())) {
  if (busy || i === undefined) return; const c = byId[save.cur];
  busy = true; $('toast').className = ''; setTool(null); drawHome();
  cl = { s: i, full: [-60, -60, c.w + 120, 560], near: nearBox(sore(c, pet(), i).pos), ready: false, auto: false }; clArt(); $('clinic').hidden = false; $('clinic').classList.remove('in'); drawClinic(); $('clSay').textContent = now().ill.say;
  await zoom(cl.full, cl.near, 1900); $('clinic').classList.add('in'); cl.ready = true; busy = false; drawClinic(); clT = 0; demo();
}
function drawClinic() {
  const { v, ill: I } = now(), k = cureStep(v), S = I.steps; $('clT').textContent = S[k][2] + ' ' + (cl.s === 't' ? _('حرّك إصبعك على الأسنان.') : _('حرّك إصبعك على الجرح.')); $('clSay').textContent = S[k][4];
  $('clSteps').innerHTML = S.map((s, i) => `<button data-c="${i}" class="${i < k ? 'ok' : ''}" ${i === k && cl.ready ? '' : 'disabled'}>${wrap(ICON[s[0]])}<span>${s[1]}${i < k ? ' ✓' : ''}</span></button>`).join(''); clBar();
}
function clBar() { const h = Math.round(pet().hp); $('clH').hidden = cl.s === 't'; $('clHb').style.width = h + '%'; $('clHn').textContent = num(h); const v = now().v; $('clB').style.width = v[cureStep(v)] * 100 + '%'; }
// تنظيف الأسنان عشر ثوانٍ في كل السرعات، فلا يتبع pace
const HEAL = { wound: 9, cut: 3 }; // كم تزيد الصحة بعد علاج المكان كله، وتوزَّع على خطواته الثلاث أثناء العلاج
function cure(dt, x, y) {
  if (!cl?.ready) return; const p = pet(), { v, ill: I } = now(), k = cureStep(v), s = I.steps[k], was = v[k];
  v[k] += dt / s[3] / (cl.s === 't' ? .28 : pace); if (v[k] > .985) v[k] = 1;
  if (cl.s !== 't' && p.hp < 99) p.hp = Math.min(99, p.hp + (v[k] - was) / 3 * (cl.s < 0 ? HEAL.wound : HEAL.cut));
  $('clZoom').querySelector(`[data-s="${cl.s}"]`).outerHTML = soreSvg(byId[save.cur], p, cl.s, true); clBar();
  const loud = { brush: 'brush', paste: 'brush', cotton: 'towel', cloth: 'towel', cream: 'scrub', powder: 'towel' }[s[0]]; if (loud) hold(loud, .35); else if (performance.now() > (cl.nx || 0)) { cl.nx = performance.now() + 700; snd({ spray: 'spray', steam: 'spray', ice: 'scoop', drops: 'plop', glass: 'drink' }[s[0]] || (k === 2 ? 'tape' : 'tap'), .4); }
  if (Math.random() < .08) { fx({ ice: 'drop', drops: 'drop', cotton: 'drop', cloth: 'drop', glass: 'drop', spray: 'drop', brush: 'bub', paste: 'bub', cream: 'bub', powder: 'bub', steam: 'bub' }[s[0]] || (k === 2 ? 'heart' : 'star'), x, y, 1); sound.fx || tone([520, 640, 360][k], [420, 760, 300][k], .1, 'sine', .035); }
  if (v[k] < 1) return;
  if (k === 2) return cured(p);
  cl.auto = false; $('ghost').hidden = true; sfx.star(); store(); drawClinic();
}
async function cured(p) {
  cl.ready = cl.auto = false; busy = true; $('ghost').hidden = true; $('ghost').classList.remove('demo'); const I = now().ill, c = byId[save.cur]; p.hp = Math.round(p.hp); if (cl.s < 0) { p.wound = false; reward('band', 15); } else if (cl.s === 't') { reward('teeth', 8); p.joy = Math.min(100, p.joy + 8); } else gain(4); store(); cl.s < 0 ? sfx.friend() : sfx.star();
  $('clT').textContent = _('أحسنت! {0}', I.done); $('clSay').textContent = cl.s === 't' ? _('أسناني بيضاء ولامعة!') : _('شكرًا لك، لم تعد تؤلمني.'); setTimeout(cry, 700, save.cur); $('clSteps').querySelectorAll('button').forEach(b => { b.disabled = true; b.className = 'ok'; });
  const r = $('clZoom').getBoundingClientRect(); fx('heart', r.left + r.width / 2, r.top + r.height / 2, 8); await slow(cl.s < 0 ? 2200 : 1300);
  const next = cl.s === 't' ? undefined : nextSore(p); if (next !== undefined) { // ينتقل المشهد وحده إلى الجرح التالي، والعلاج بيد اللاعب
    const from = cl.near; cl.s = next; cl.near = nearBox(sore(c, p, next).pos); clArt(); drawClinic(); $('clSay').textContent = now().ill.say; await zoom(from, cl.near, 1700); cl.ready = true; busy = false; clT = 0; drawClinic(); return;
  }
  $('clinic').classList.remove('in');
  await zoom(cl.near, cl.full, 1500); await slow(300); closeClinic();
}
function closeClinic() { $('clinic').hidden = true; $('ghost').hidden = true; $('ghost').classList.remove('demo'); if (cl) cl.auto = cl.ready = false; cl = null; busy = false; store(); drawHome(); }
$('clX').onclick = () => { if (!busy) closeClinic(); };
let clT = 0, clOn = false;
const clZ = $('clZoom');
const clMove = e => {
  if (!cl?.ready || cl.auto) return; $('ghost').classList.remove('demo'); const { v, ill: I, pos: [x, y, w] } = now(); ghost(I.steps[cureStep(v)][0], e.clientX, e.clientY);
  const t = performance.now(), dt = Math.min(.12, (t - clT) / 1000); clT = t; if (!clOn) return;
  const m = clZ.firstElementChild.getScreenCTM(), q = new DOMPoint(e.clientX, e.clientY).matrixTransform(m.inverse());
  if (Math.hypot(q.x - x, q.y - y) < w * 1.1) cure(dt, e.clientX, e.clientY);
};
clZ.addEventListener('pointerdown', e => { audio(); clOn = true; clT = performance.now(); try { clZ.setPointerCapture(e.pointerId); } catch { } clMove(e); });
clZ.addEventListener('pointermove', clMove);
for (const t of ['pointerup', 'pointercancel', 'pointerleave']) clZ.addEventListener(t, () => { clOn = false; if (!cl?.auto) $('ghost').hidden = true; });
// العلاج بيد اللاعب: الأداة تتحرك فوق الجرح وحدها كمثال فقط، حتى يبدأ هو
async function demo() {
  const me = cl; if (!me || me.demo) return; me.demo = true; let n = 0;
  while (cl === me) {
    if (me.ready && !me.auto && !clOn && performance.now() - clT > 1300) { const r = clZ.getBoundingClientRect(); n++; ghost(now().ill.steps[cureStep(now().v)][0], r.left + r.width / 2 + 18 + Math.sin(n / 9) * 40, r.top + r.height / 2 + 14 + Math.cos(n / 9) * 16); $('ghost').classList.add('demo'); }
    await wait(40);
  }
}
// لوحة المفاتيح وحدها (بلا إصبع أو فأرة): Enter على زر الخطوة يكملها
async function autoCure() {
  if (!cl?.ready || cl.auto) return; const me = cl, icon = now().ill.steps[cureStep(now().v)][0]; me.auto = true;
  while (cl === me && me.auto && me.ready) { const r = clZ.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2; ghost(icon, x, y); cure(.05, x, y); await slow(50); }
}
$('clSteps').onclick = e => { const b = e.target.closest('button'); if (!b || b.disabled) return; audio(); if (e.detail === 0) return autoCure(); clT = 0; toast(cl.s === 't' ? _('حرّك إصبعك على الأسنان.') : _('ضع إصبعك على الجرح وحرّكه بنفسك.')); };

// ----- قائمة العلاج -----
function cureMenu() {
  const p = pet(), c = byId[save.cur], bad = aching(p); setTool(null); drawHome();
  const row = (id, pic, name, note, ok, off) => `<button data-m="${id}" class="${ok ? 'ok' : ''}" ${ok || off ? 'disabled' : ''}><i>${pic}</i><span><b>${name}</b><small>${note}</small></span><em>${ok ? '✓' : off ? '' : _('عالج')}</em></button>`;
  const art = petSvg(save.cur, { ...p, mud: [0, 0, 0, 0, 0], foam: [0, 0, 0, 0, 0], wet: [0, 0, 0, 0, 0] }), all = [-1, 0, 1, 2, 3].filter(i => i < 0 || c.cuts[i]);
  $('cmT').textContent = _('علاج {0}', nameOf(save.cur));
  $('cmList').innerHTML = all.map(i => { const { ill: I, v, pos: [x, y, w] } = sore(c, p, i), ok = i < 0 ? !p.wound : v[2] >= 1, R = clamp(w * 1.3, 60, 190); return row(i, art.replace(/viewBox="[^"]+"/, `viewBox="${x - R} ${y - R} ${R * 2} ${R * 2}"`), I.part, ok ? _('اكتمل العلاج') : I.steps.map(s => s[1]).join(' · '), ok); }).join('')
    + row('t', wrap(ICON.brush), _('الأسنان'), TEETH.steps.map(s => s[1]).join(' · '), false)
    + row('therm', wrap(ICON.therm), _('الحرارة'), p.done.therm ? _('قيست اليوم') : _('قِس الحرارة بالميزان'), p.done.therm)
    + row('syrup', wrap(ICON.syrup), _('دواء اليوم'), p.hp >= 100 ? _('لا حاجة إليه') : p.done.syrup ? _('اكتمل دواء اليوم') : bad ? _('بعد علاج كل الجروح') : _('أربع رشفات'), p.done.syrup || p.hp >= 100, bad);
  $('cureMenu').hidden = false;
}
$('cmX').onclick = () => { sfx.pop(); $('cureMenu').hidden = true; };
$('cmList').onclick = e => {
  const b = e.target.closest('button'); if (!b || b.disabled || busy) return; audio(); sfx.pop(); $('cureMenu').hidden = true;
  if (b.dataset.m === 't') return brushTeeth(); if (!isNaN(b.dataset.m)) return openClinic(+b.dataset.m); setTool('med'); drawHome(); use(b.dataset.m, e.detail === 0);
};
// + و− يغيّران التقريب حول مكان الألم
function clScale(f) {
  if (!cl?.ready) return; const [x, y] = now().pos, R = clamp(cl.near[2] / 2 * f, 55, 330); cl.near = [x - R, y - R, R * 2, R * 2];
  $('clZoom').firstElementChild.setAttribute('viewBox', cl.near.join(' ')); sfx.pop();
}
$('clIn').onclick = () => clScale(.78); $('clOut').onclick = () => clScale(1.28);

// ----- اليوم: صباح ثم ظهر ثم مساء بحسب ما اكتمل من العناية، والنوم في المساء فقط -----
function left(p) {
  const l = []; if (cleanOf(p) < 60 || p.foam.some(v => v > 0) || p.wet.some(v => v > 0)) l.push(_('الحمّام'));
  if (p.hp < 100) { if (p.wound) l.push(_('علاج {0}', ill().part)); if (cutsLeft(byId[save.cur], p).length) l.push(_('علاج الجروح')); if (!p.done.syrup) l.push(_('الدواء')); }
  if (p.food < 60) l.push(_('الطعام')); if (!p.done.cuddle && !p.done.jump) l.push(p.hp < 100 ? _('مسح الرأس بحنان') : _('مسح الرأس أو النزهة')); return l;
}
const phase = p => { const n = left(p).length; return n === 0 ? 2 : n <= 2 && Object.keys(p.done).length ? 1 : 0; };
// النوم بيد اللاعب: يحمل الحيوان إلى السرير، ثم يشد البطانية، ثم يمسح على رأسه حتى يغفو
let tuck = null;
const blanket = k => $('blk').setAttribute('transform', `translate(0 ${72 * (1 - k)})`);
const petAt = (x, y, s) => { $('petBox').style.transform = s === 1 ? '' : `translate(${x}px,${y}px) scale(${s})`; };
const bedPt = (x, y) => { const r = $('stage').getBoundingClientRect(), P = $('stage').offsetHeight; return [r.left + x * P, r.bottom - y * P]; }; // نقطة على السرير بنسبة من حجم الحيوان
function tuckStep(k) {
  const me = tuck, f = byId[save.cur].f, box = $('petBox'); me.step = k; me.v = 0; me.on = false; me.t = performance.now();
  $('actT').textContent = [_g(f, 'احمل {0} وضعه في السرير.', 'احمل {0} وضعها في السرير.', nameOf(save.cur)), _('اسحب البطانية إلى الأعلى.'), _g(f, 'امسح على رأسه حتى يغفو.', 'امسح على رأسها حتى تغفو.'), ''][k];
  $('say').textContent = [_('احملني إلى سريري.'), _('أشعر بالبرد، غطّني.'), _('امسح على رأسي…'), _('تصبح على خير…')][k]; $('actB').style.width = k / 3 * 100 + '%';
  box.classList.toggle('lift', k === 0); if (k === 1) { box.classList.add('snap'); petAt(0, 0, 1); sfx.pop(); const [x, y] = bedPt(0, .7); fx('star', x, y, 4); } if (k > 1) sfx.star();
}
async function tuckIn() {
  const me = tuck = { step: 0 }; let n = 0; const P = $('stage').offsetHeight; me.side = innerHeight <= 520 ? .46 : -.46; me.home = [P * me.side, P * .04]; // والهاتف بالعرض يبدأ الحيوان من اليمين بعيدًا عن الشريط
  me.p = [...me.home]; petAt(...me.p, .62); blanket(0); act(' ', 1); $('actB').getAnimations().forEach(a => a.cancel()); $('actX').hidden = false; tuckStep(0);
  while (tuck === me && me.step < 3) {
    if (!me.on && performance.now() - me.t > 1100) { // مثال فقط: يد تبيّن الحركة
      n++; const k = (1 - Math.cos(n / 15)) / 2, [a, b] = [[bedPt(me.side, .3), bedPt(0, .62)], [bedPt(.2, 0), bedPt(.2, .42)], [bedPt(-.22, .86), bedPt(.22, .86)]][me.step]; ghost('hand', lerp(a[0], b[0], k), lerp(a[1], b[1], k) + 26); $('ghost').classList.add('demo');
    }
    await wait(40);
  }
  $('ghost').hidden = true; $('ghost').classList.remove('demo'); $('actX').hidden = true; $('petBox').classList.remove('lift'); petAt(0, 0, 1); blanket(1); const ok = tuck === me; tuck = null; return ok;
}
addEventListener('pointerdown', e => {
  if (!tuck || e.target.closest('button')) return; const r = $('petBox').getBoundingClientRect(), x = e.clientX, y = e.clientY, m = 36;
  if (tuck.step === 0 && !(x > r.left - m && x < r.right + m && y > r.top - m && y < r.bottom + m)) return;
  tuck.on = true; tuck.last = [x, y]; tuck.t = performance.now(); $('petBox').classList.remove('snap'); $('ghost').hidden = true; $('ghost').classList.remove('demo');
});
addEventListener('pointermove', e => {
  const me = tuck; if (!me?.on) return; const P = $('stage').offsetHeight, dx = e.clientX - me.last[0], dy = e.clientY - me.last[1], t = performance.now(), dt = Math.min(.12, (t - me.t) / 1000); me.last = [e.clientX, e.clientY]; me.t = t;
  if (me.step === 0) { me.p[0] += dx; me.p[1] += dy; petAt(...me.p, .62); if (Math.abs(me.p[0]) < P * .17 && me.p[1] < P * .12 && me.p[1] > -P * .75) tuckStep(1); return; }
  if (me.step === 1) { me.v = clamp(me.v - dy / (P * .4), 0, 1); blanket(me.v); if (me.v >= 1) tuckStep(2); }
  else if (me.step === 2) {
    const q = overPet(e.clientX, e.clientY); if (!q || q.y > 270 || Math.hypot(dx, dy) < 1) return; me.v += dt / 2.2;
    if (t > (me.n || 0)) { me.n = t + 380; const f = [392, 330, 294, 330][(me.i = (me.i || 0) + 1) % 4]; tone(f, f, .4, 'sine', .05); fx('heart', e.clientX, e.clientY, 1); }
    if (me.v >= 1) return tuckStep(3);
  }
  $('actB').style.width = (me.step + me.v) / 3 * 100 + '%';
});
for (const t of ['pointerup', 'pointercancel']) addEventListener(t, () => { const me = tuck; if (!me?.on) return; me.on = false; me.t = performance.now(); if (me.step === 0) { me.p = [...me.home]; $('petBox').classList.add('snap'); petAt(...me.p, .62); } });

async function sleep(auto) {
  const p = pet(), rest = left(p); if (busy) return;
  if (rest.length) return toast(_('لم يحن وقت النوم بعد. بقي: {0}.', rest.join(' · ')), 3200);
  busy = true; setTool(null); drawHome(); $('toast').className = '';
  const cap = o => { $('petBox').innerHTML = petSvg(save.cur, { ...p, wear: { hat: 'night' } }, o); }; cap({}); $('home').classList.add('inBed', 'tall');
  if (!auto && !await tuckIn()) { act(); $('home').classList.remove('inBed'); busy = false; return drawHome(); }
  cap({ sleep: 1 }); snd('yawn', .5); await slow(auto ? 1400 : 700); $('say').textContent = _('تصبح على خير…');
  const L = 14000 * night / pace; $('night').hidden = false; await wait(30); $('night').className = 'on'; $('moonN').animate([{ left: '88%', top: '34%' }, { left: '50%', top: '16%' }, { left: '10%', top: '34%' }], { duration: L * pace, fill: 'forwards' });
  act(_g(byId[save.cur].f, '{0} نائم بهدوء…', '{0} نائمة بهدوء…', nameOf(save.cur)), L);
  const song = [392, 330, 392, 330, 294, 330, 262]; // تهويدة قصيرة
  const heal0 = p.hp, up = p.hp < 100 ? 15 : 0;
  for (let i = 0; i < 7; i++) { tone(song[i], song[i], 1.300, 'sine', .06); const [x, y] = toScreen([byId[save.cur].w * .8, 60]); zzz(x, y); if (i > 1) $('say').textContent = 'Zzz…'; p.hp = Math.min(100, heal0 + up * (i + 1) / 7); setMeter(0, p.hp); await slow(L / 7); }
  const heal = p.hp >= 100 && !p.healed; if (heal) p.healed = true;
  const young = stageOf(p); gain(5); p.day++; p.done = {}; p.food = Math.max(5, p.food - 45); p.joy = Math.max(5, p.joy - 12);
  for (let n = 0; n < 2; n++) { const i = Math.random() * 5 | 0; p.mud[i] = Math.min(1, p.mud[i] + .8); }
  store();
  const grew = stageOf(p) > young;
  await curtain(grew ? _g(byId[save.cur].f, 'كبر {0}! العمر الآن: {1}', 'كبرت {0}! العمر الآن: {1}', nameOf(save.cur), ageOf(p)) : _('صباح الخير! العمر الآن: {0}', ageOf(p)), 1800 * night, () => { act(); $('night').className = ''; $('night').hidden = true; $('home').classList.remove('inBed'); busy = false; drawHome(); });
  if (grew) { gain(20); snd('magic', .6); sfx.friend(); for (let i = 0; i < 4; i++) setTimeout(() => fx(i % 2 ? 'heart' : 'star', ...petMid(), 7), i * 260); $('petBox').animate([{ scale: AGES[young][1] / AGES[young + 1][1] }, { scale: 1.08, offset: .7 }, { scale: 1 }], { duration: calm ? 1 : 1100, easing: 'ease-out' }); }
  if (heal) cheer(); else toast(grew ? _g(byId[save.cur].f, 'صار {0} الآن: {1}!', 'صارت {0} الآن: {1}!', nameOf(save.cur), stageName(p)) : heal0 < 100 ? _('نوم عميق، والصحة تتحسن قليلًا قليلًا.') : _('نوم هانئ!'), 2800);
}
function zzz(x, y) { const d = document.createElement('b'); d.className = 'zz'; d.textContent = 'Z'; d.style.left = x + 'px'; d.style.top = y + 'px'; document.body.append(d); d.animate([{ transform: 'scale(.5)', opacity: 0 }, { opacity: 1, offset: .3 }, { transform: 'translate(46px,-90px) scale(1.300)', opacity: 0 }], { duration: 2600 * night }).onfinish = () => d.remove(); }
function cheer() {
  gain(50); sfx.friend(); setTimeout(sfx.friend, 500); snd('cheer', .45, 1, .8); const f = byId[save.cur].f, n = nameOf(save.cur);
  $('chImg').innerHTML = petSvg(save.cur, { ...pet(), mud: [0, 0, 0, 0, 0] }); $('chT').textContent = _g(f, 'شُفي {0}!', 'شُفيت {0}!', n);
  $('chP').textContent = _('كسبت ٥٠ نقطة، وصار بإمكانك الذهاب إلى مدينة الألعاب.'); 
  save.guest = waiting()[0]?.id || null; $('chNew').hidden = !save.guest; if (save.guest) { $('chP').textContent += ' ' + _('ووصل حيوان مريض جديد ينتظر مساعدتك.'); streetId = save.guest; } store(); $('cheer').hidden = false;
  for (let i = 0; i < 5; i++) setTimeout(() => fx(i % 2 ? 'heart' : 'star', innerWidth * rnd(.15, .85), innerHeight * rnd(.2, .6), 7), i * 260);
}
$('chOk').onclick = () => { $('cheer').hidden = true; };
$('chNew').onclick = async () => { $('cheer').hidden = true; if (busy) return; busy = true; sfx.friend(); await curtain(_('هناك من يحتاج إليك…'), 700, () => { busy = false; streetId = save.guest || streetId; go('street'); }); };

// ----- الاسم -----
$('ren').onclick = () => { if (busy) return; $('nmIn').value = save.names[save.cur] || ''; $('nmIn').placeholder = byId[save.cur].name; $('nameDlg').hidden = false; $('nmIn').focus(); };
$('nmForm').onsubmit = e => { e.preventDefault(); save.names[save.cur] = $('nmIn').value.trim(); store(); $('nameDlg').hidden = true; drawHome(); sfx.star(); };

// ----- المتجر -----
const TABS = [['house', () => _('بيوت')], ['food', () => _('طعام')], ['med', () => _('دواء')], ['wear', () => _('ملابس')], ['decor', () => _('زينة')]];
function wearIcon(id) {
  const [slot, , , d] = WEAR[id];
  if (slot === 'eyes') return `<svg viewBox="0 0 200 100" aria-hidden="true">${wearSvg({ head: [0, 0, 0], neck: [0, 0, 0], eyes: [[55, 48], [145, 48], 24] }, { eyes: id }, false)}</svg>`;
  if (slot === 'back') return wrap(pa('M34 14 C22 40 14 70 10 88 Q50 100 90 88 C86 70 78 40 66 14 Q50 24 34 14Z', '#e2364a'));
  return wrap(d, id === 'flower' ? '-66 -38 72 72' : slot === 'hat' ? '-62 -100 124 124' : '-66 -44 132 116');
}
const one = o => o.t === 'food' || o.t === 'med'; // يُشترى بالعدد
function drawShop() {
  const p = pet(), H = healedN(); $('shT').textContent = _('متجر {0}', nameOf(save.cur));
  $('tabs').innerHTML = TABS.map(([k, n]) => `<button role="tab" data-tab="${k}" aria-selected="${k === tab}">${n()}</button>`).join('');
  const list = GOODS.filter(o => o.t === tab); if (tab === 'house') list.unshift({ id: 'box', t: 'house', name: _('صندوق'), cost: 0 });
  $('goods').innerHTML = list.map(o => {
    const own = o.id === 'box' || save.own[o.id], lock = !own && (o.need || 0) > H, on = o.t === 'house' ? p.house === o.id : o.t === 'wear' ? p.wear[WEAR[o.id][0]] === o.id : o.t === 'decor' ? save.decor[o.id] : false;
    const pic = o.t === 'house' ? wrap(HOUSE[o.id], '0 0 300 260') : o.t === 'wear' ? wearIcon(o.id) : wrap(ICON[o.id]);
    const act = lock ? (o.need === 1 ? _('بعد شفاء صديق') : _('بعد شفاء صديقين')) : one(o) || !own ? `<svg viewBox="0 0 24 24"><use href="#star"/></svg>${num(o.cost)}` : on ? (o.id === 'box' || o.t === 'house' ? _g(byId[save.cur].f, 'بيته الآن', 'بيتها الآن') : _('انزع')) : o.t === 'wear' ? _('البس') : _('ضع');
    return `<button data-g="${o.id}" class="${on ? 'on' : ''}" ${lock ? 'disabled' : ''}>${pic}<span>${o.name}${one(o) && save.food[o.id] ? ` (${num(save.food[o.id])})` : ''}</span><em class="${!lock && (one(o) || !own) ? 'price' : ''}">${act}</em></button>`;
  }).join('');
}
$('tabs').onclick = e => { const b = e.target.closest('button'); if (b) { tab = b.dataset.tab; sfx.pop(); drawShop(); } };
$('goods').onclick = e => {
  const b = e.target.closest('button'); if (!b) return; audio(); const id = b.dataset.g, o = good[id] || { t: 'house', cost: 0 }, p = pet(), own = id === 'box' || save.own[id];
  if (one(o) || !own) { if (save.pts < o.cost) { sfx.crack(); return toast(_('ينقصك {0} نقطة.', num(o.cost - save.pts))); } gain(-o.cost); snd('buy', .55) || sfx.friend(); }
  if (one(o)) save.food[id] = (save.food[id] || 0) + 1;
  else {
    save.own[id] = 1; sfx.pop();
    if (o.t === 'house') p.house = id; if (o.t === 'decor') { if (save.decor[id]) delete save.decor[id]; else save.decor[id] = 1; }
    if (o.t === 'wear') { const s = WEAR[id][0]; if (p.wear[s] === id) delete p.wear[s]; else p.wear[s] = id; }
    if (!own) { p.joy = Math.min(100, p.joy + 15); toast(_('مبارك! {0}', o.name)); }
  }
  store(); drawHome(); drawShop();
};

// ----- ألبوم الأصدقاء: خانة اسم لكل شخصية -----
function drawAlbum() {
  $('pals').innerHTML = CAST.map(c => {
    const p = save.pets[c.id];
    return `<div class="pal ${p ? '' : 'out'}" style="--g:${p ? AGES[stageOf(p)][1] : 1}"><button data-pal="${c.id}" aria-label="${p ? _('اذهب إلى {0}', c.name) : _('أنقذ {0}', c.name)}">${p ? petSvg(c.id, p) : `<img src="${c.src}" alt="">`}</button><input id="n-${c.id}" maxlength="14" placeholder="${c.name}" aria-label="${_('اسم {0}', c.name)}" autocomplete="off"><small>${p ? ageOf(p) + ' · ' + (p.healed ? _('بصحة جيدة') : _('الصحة {0}٪', num(p.hp))) : _('في الشارع')}</small></div>`;
  }).join('');
  for (const c of CAST) $('n-' + c.id).value = save.names[c.id] || '';
}
$('pals').oninput = e => { save.names[e.target.id.slice(2)] = e.target.value; store(); };
$('pals').onclick = e => { const b = e.target.closest('button'); if (!b) return; sfx.pop(); const id = b.dataset.pal; if (save.pets[id]) { save.cur = id; store(); go('home'); } else { streetId = id; go('street'); } };
for (const b of document.querySelectorAll('[data-close]')) b.onclick = () => { sfx.pop(); go('home'); };

// ----- النزهة إلى مدينة الألعاب: لعب حر مع الحيوان الذي في البيت -----
async function outing() {
  pet().done.jump = 1; const lv = freeLv(ns?.gi || 0);
  if (busy) return; busy = true; const c = byId[save.cur];
  try { await makeSprite(c, pet().wear); setTool(null); $('net').hidden = true; startPlay(c, lv); toast(lv.game.how, 3200); } catch { toast(_('تعذر بدء النزهة، حاول مرة أخرى.')); } busy = false;
}
function outDone(n) { const p = pet(); p.joy = Math.min(100, p.joy + 35); p.food = Math.max(5, p.food - 6); gain(n); $('oImg').innerHTML = petSvg(save.cur, { ...p, mud: [0, 0, 0, 0, 0] }); store(); }
$('bAgain').onclick = () => { audio(); outing(); };
$('bQuit').onclick = () => { playMode('off'); openNet(); };
$('bHome').onclick = () => { playMode('off'); go('home'); };


// ----- الإقلاع -----
for (const b of document.querySelectorAll('[data-ic]')) b.insertAdjacentHTML('afterbegin', wrap(ICON[b.dataset.ic]));
function boot(d) { if (d?.pets) adopt(d); applySet(); $('pts').textContent = num(save.pts); if (save.guest) streetId = save.guest; go(save.cur ? 'home' : 'street'); if (location.hash !== '#play') openStart(); } // #play يتخطى الواجهة، وتستعمله التجارب
window.claude?.hot?.snapshot?.(() => save);
// اختيار اللغة
const openLangs = () => { audio(); sfx.pop(); $('lgList').innerHTML = Object.entries(LANGS).map(([k, n]) => `<button lang="${k}" data-l="${k}" aria-pressed="${k === lang}">${n}</button>`).join(''); $('langs').hidden = false; };
$('lgX').onclick = () => { sfx.pop(); $('langs').hidden = true; };
$('lgList').onclick = async e => {
  const l = e.target.closest('button')?.dataset.l; if (!l) return; sfx.pop();
  if (!await loadLang(l)) return toast(_('تعذر تحميل اللغة، حاول مرة أخرى.')); try { localStorage.setItem(LKEY, l); } catch { }
  const up = startUp(); setLang(l); $('langs').hidden = true; if (pet()) drawHome(); go(view); if (up) openStart(); if (!$('sets').hidden) drawSet();
};
const start = d => loadLang(pickLang()).then(ok => { setLang(ok ? pickLang() : 'ar'); boot(d); });
if (window.claude?.hot?.ready) window.claude.hot.ready(start); else start();
