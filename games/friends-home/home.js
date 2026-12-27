// ===== العناية بالحيوان: الشارع والبيت والمتجر والأصدقاء =====
const pet = () => save.pets[save.cur];
const nameOf = id => (save.names[id] || '').trim() || byId[id].name;
const healedN = () => Object.values(save.pets).filter(p => p.healed).length;
const cleanOf = p => Math.round(100 - p.mud.reduce((a, v) => a + v, 0) * 20);
const wait = ms => new Promise(r => setTimeout(r, ms));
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
  view = v; setTool(null);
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
  const c = w.find(x => x.id === streetId) || w[0], f = c.f; streetId = c.id;
  $('stPet').innerHTML = petSvg(c.id, FRESH(), { street: 1 });
  $('stTitle').textContent = `${c.name} في الشارع!`;
  $('stText').textContent = f ? 'مريضة ومتعبة وضعيفة، وتحتاج إلى بيت دافئ.' : 'مريض ومتعب وضعيف، ويحتاج إلى بيت دافئ.';
  $('stLab').textContent = f ? 'اختر لها اسمًا' : 'اختر له اسمًا'; $('stName').value = save.names[c.id] || '';
  const poor = save.pts < c.cost;
  $('stTake').disabled = poor; $('stTake').textContent = f ? 'خذها إلى البيت' : 'خذه إلى البيت';
  $('stCost').hidden = !c.cost; $('stCost').textContent = poor ? `تحتاج إلى ${num(c.cost)} نقطة لتجهيز مكان جديد. معك ${num(save.pts)}.` : `تجهيز المكان يكلف ${num(c.cost)} نقطة.`;
}
function turn(d) { const w = waiting(), i = w.findIndex(c => c.id === streetId); streetId = w[(i + d + w.length) % w.length].id; audio(); sfx.pop(); drawStreet(); }
$('stNext').onclick = () => turn(1); $('stPrev').onclick = () => turn(-1);
$('stName').oninput = e => { save.names[streetId] = e.target.value; store(); };
$('stTake').onclick = async () => {
  const c = byId[streetId]; if (busy || save.pets[c.id] || save.pts < c.cost) return;
  audio(); busy = true; document.activeElement?.blur(); gain(-c.cost); save.pets[c.id] = FRESH(); save.cur = c.id; store(); sfx.friend();
  await curtain(`إلى البيت يا ${nameOf(c.id)}!`, 1300, () => { busy = false; go('home'); });
};
async function curtain(text, ms, mid) {
  $('curT').textContent = text; $('curtain').hidden = false; await wait(30); $('curtain').className = 'on'; await wait(450); mid(); await wait(ms); $('curtain').className = ''; await wait(420); $('curtain').hidden = true;
}

// ----- البيت -----
function hint() {
  const p = pet();
  if (tool === 'rinse') return 'الآن اشطف الرغوة بالماء.';
  if (tool === 'wash') return 'افرك بقع الطين بالإسفنجة.';
  if (p.hp < 100) {
    if (cleanOf(p) < 60) return 'أحتاج إلى حمّام دافئ.';
    if (p.wound) return 'رأسي يؤلمني، أحتاج إلى ضمادة.';
    if (!p.done.syrup) return 'حان وقت الدواء.';
  }
  if (p.food < 60) return 'أشعر بالجوع.';
  if (cleanOf(p) < 60) return 'أريد حمّامًا دافئًا.';
  if (p.hp < 100) return 'الراحة تفيدني، أريد أن أنام.';
  if (p.joy < 60) return 'هيا نلعب معًا!';
  return 'أحبك! شكرًا لأنك أنقذتني.';
}
function drawHome() {
  const p = pet(), id = save.cur; if (!p) return go('street');
  $('pts').textContent = num(save.pts);
  $('nm').textContent = nameOf(id); $('dy').textContent = p.healed ? `اليوم ${num(p.day)}` : `اليوم ${num(p.day)} من العلاج`;
  $('meters').innerHTML = [['الصحة', p.hp, '#ff5d73'], ['الشبع', p.food, '#ff9f2e'], ['النظافة', cleanOf(p), '#35b6f0'], ['السعادة', p.joy, '#9b6bff']].map(([n, v, c]) => `<div role="meter" aria-label="${n}" aria-valuenow="${Math.round(v)}" aria-valuemin="0" aria-valuemax="100"><span>${n}</span><i><b style="width:${v}%;background:${c}"></b></i></div>`).join('');
  $('house').innerHTML = wrap(HOUSE[p.house] || HOUSE.box, '0 0 300 260');
  $('decor').innerHTML = Object.keys(save.decor).filter(k => ICON[k]).map(k => wrap(ICON[k], k === 'lights' ? '0 20 100 44' : '0 0 100 100', 'd-' + k)).join('');
  $('petBox').innerHTML = petSvg(id, p); $('petBox').style.setProperty('--ar', byId[id].w / 440);
  $('say').textContent = hint();
  $('petBox').classList.toggle('inTub', tool === 'wash' || tool === 'rinse'); $('tub').toggleAttribute('hidden', !(tool === 'wash' || tool === 'rinse'));
  $('home').classList.toggle('tall', !!tool && tool !== 'food' && tool !== 'med' || !!p.wear.hat);
  const need = p.hp < 100 ? (cleanOf(p) < 60 ? 'wash' : p.wound || !p.done.syrup ? 'med' : p.food < 60 ? 'food' : 'sleep') : p.food < 60 ? 'food' : cleanOf(p) < 60 ? 'wash' : p.joy < 60 ? 'jump' : '';
  for (const b of $('tools').children) { b.setAttribute('aria-pressed', b.dataset.t === (tool === 'rinse' ? 'wash' : tool)); b.classList.toggle('need', !tool && b.dataset.t === need); }
  drawTray();
}
function drawTray() {
  const p = pet(); let h = '';
  const it = (id, name, n, off) => `<button data-item="${id}" ${off ? 'disabled' : ''}>${wrap(ICON[id])}<span>${name}</span>${n === undefined ? '' : `<em>${n}</em>`}</button>`;
  if (tool === 'food') h = it('soup', 'حساء') + GOODS.filter(o => o.t === 'food' && save.food[o.id] > 0).map(o => it(o.id, o.name, num(save.food[o.id]))).join('') + `<button data-buy="food">${wrap(ICON.shop)}<span>اشترِ</span></button>`;
  if (tool === 'med') h = it('therm', 'الحرارة') + it('band', 'ضمادة', undefined, !p.wound) + it('syrup', 'الدواء', undefined, p.done.syrup || p.hp >= 100);
  if (tool === 'wash') h = it('sponge', 'إسفنجة'); if (tool === 'rinse') h = it('shower', 'ماء');
  $('tray').innerHTML = h; $('tray').hidden = !h; $('home').classList.toggle('open', !!h);
}
function setTool(t) { tool = t; $('ghost').hidden = true; }
$('tools').onclick = e => {
  const b = e.target.closest('button'); if (!b || busy) return; audio(); sfx.pop(); const t = b.dataset.t, p = pet();
  if (t === 'sleep') return sleep();
  if (t === 'jump') { if (p.hp < 100) return toast(`${nameOf(save.cur)} ما زال يحتاج إلى الراحة. تبدأ النزهة بعد الشفاء.`.replace('ما زال يحتاج', byId[save.cur].f ? 'ما زالت تحتاج' : 'ما زال يحتاج'), 2600); return outing(); }
  if (t === 'wash' && tool !== 'wash' && tool !== 'rinse') { if (p.foam.some(v => v > 0) && p.mud.every(v => v <= 0)) { setTool('rinse'); return drawHome(); } if (cleanOf(p) >= 99) return toast('نظيف ولامع! لا حاجة إلى حمّام الآن.'); }
  setTool(tool === t || (t === 'wash' && tool === 'rinse') ? null : t); drawHome();
};

// ----- الاستحمام: فرك ثم شطف -----
function rub(i, amt, x, y) {
  const p = pet(), wash = tool === 'wash', arr = wash ? p.mud : p.foam; if (arr[i] <= 0) return;
  arr[i] = Math.max(0, arr[i] - amt); if (arr[i] < .08) arr[i] = 0;
  if (wash) p.foam[i] = Math.min(1, p.foam[i] + amt * 1.3);
  for (const [k, a] of [['mud', p.mud], ['foam', p.foam]]) $('petBox').querySelector(`[data-${k}="${i}"]`).setAttribute('opacity', a[i]);
  if (Math.random() < .3) { fx(wash ? 'bub' : 'drop', x, y, 1); wash ? tone(700, 1100, .06, 'sine', .04) : tone(1400, 700, .08, 'sine', .03); }
  if (!arr.some(v => v > 0)) {
    if (wash) { setTool('rinse'); sfx.pop(); }
    else { setTool(null); p.joy = Math.min(100, p.joy + 12); reward('bath', 10); sfx.friend(); fx('star', ...petMid(), 10); toast('صار نظيفًا ولامعًا!'); }
    store(); drawHome();
  }
}
let lastP = null, stroke = 0;
function overPet(x, y) {
  const s = $('petBox').firstElementChild, m = s?.getScreenCTM(); if (!m) return null;
  const q = new DOMPoint(x, y).matrixTransform(m.inverse()); return q.x > -30 && q.y > -30 && q.x < byId[save.cur].w + 30 && q.y < 470 ? q : null;
}
const scene = $('scene');
scene.addEventListener('pointerdown', e => { audio(); lastP = [e.clientX, e.clientY]; try { scene.setPointerCapture(e.pointerId); } catch { } move(e, 26); });
scene.addEventListener('pointermove', e => { if (tool === 'wash' || tool === 'rinse') ghost(tool === 'wash' ? 'sponge' : 'shower', e.clientX, e.clientY); if (lastP && (e.buttons || e.pointerType !== 'mouse')) move(e, 0); });
for (const t of ['pointerup', 'pointercancel', 'pointerleave']) scene.addEventListener(t, () => { lastP = null; if (t === 'pointerleave' && !drag) $('ghost').hidden = true; });
function move(e, base) {
  const d = Math.hypot(e.clientX - lastP[0], e.clientY - lastP[1]) + base; lastP = [e.clientX, e.clientY];
  if (busy) return; const q = overPet(e.clientX, e.clientY); if (!q) return;
  if (tool === 'wash' || tool === 'rinse') { mudAt(byId[save.cur]).forEach(([x, y], i) => { if (tool && Math.hypot(q.x - x, q.y - y) < 78) rub(i, d / 260, e.clientX, e.clientY); }); return; }
  if (tool) return;
  stroke += d; if (stroke > 160) { // المسح على الرأس
    stroke = 0; const p = pet(); fx('heart', e.clientX, e.clientY, 2); tone(620, 880, .12, 'sine', .07);
    if (p.joy < 100) { p.joy = Math.min(100, p.joy + 3); $('meters').lastElementChild.querySelector('b').style.width = p.joy + '%'; } reward('cuddle', 5); store();
  }
}
function ghost(id, x, y) { const h = $('ghost'); if (h.dataset.id !== id) { h.innerHTML = wrap(ICON[id]); h.dataset.id = id; } h.hidden = false; h.style.left = x + 'px'; h.style.top = y + 'px'; }

// ----- صينية الطعام والدواء: سحب أو نقر -----
let drag = null;
$('tray').addEventListener('pointerdown', e => {
  const b = e.target.closest('button'); if (!b || b.disabled || busy || !b.dataset.item) return;
  audio(); drag = { id: b.dataset.item, x: e.clientX, y: e.clientY, far: false };
});
addEventListener('pointermove', e => {
  if (!drag) return; if (Math.hypot(e.clientX - drag.x, e.clientY - drag.y) > 12) drag.far = true; if (!drag.far) return;
  ghost(drag.id, e.clientX, e.clientY);
  if (tool === 'wash' || tool === 'rinse') { lastP ||= [e.clientX, e.clientY]; move(e, 0); }
});
let dropped = false;
addEventListener('pointerup', e => { if (!drag) return; const d = drag; drag = null; lastP = null; $('ghost').hidden = true; if (d.far) { dropped = true; setTimeout(() => dropped = false, 50); if (tool !== 'wash' && tool !== 'rinse' && overPet(e.clientX, e.clientY)) use(d.id, true); } });
addEventListener('pointercancel', () => { drag = null; $('ghost').hidden = true; });
$('tray').onclick = e => {
  const b = e.target.closest('button'); if (!b || b.disabled || busy || dropped) return;
  if (b.dataset.buy) { tab = 'food'; return go('shop'); }
  const id = b.dataset.item;
  if (id === 'sponge' || id === 'shower') { const p = pet(), i = (id === 'sponge' ? p.mud : p.foam).findIndex(v => v > 0), r = $('petBox').querySelector(`[data-mud="${i}"]`)?.getBoundingClientRect(); if (r) rub(i, .5, r.left + r.width / 2, r.top + r.height / 2); return; }
  use(id, false);
};
async function use(id, near) {
  const p = pet(), o = good[id]; if (busy) return;
  if ((id === 'soup' || o) && p.food >= 96) return toast('الشبع كامل الآن!');
  if (o && !(save.food[id] > 0)) return;
  if (id === 'syrup' && p.wound) return toast('ضع الضمادة أولًا.');
  busy = true; const [x, y] = petMid();
  if (!near && !calm) { const b = $('tray').querySelector(`[data-item="${id}"]`).getBoundingClientRect(); ghost(id, b.left + b.width / 2, b.top + b.height / 2); await $('ghost').animate([{}, { left: x + 'px', top: y + 'px' }], { duration: 380, easing: 'ease-in-out' }).finished; $('ghost').hidden = true; }
  if (id === 'therm') { const t = p.hp < 40 ? '٣٩٫٥' : p.hp < 80 ? '٣٨٫٢' : '٣٧'; toast(`الحرارة ${t} درجة. ${p.hp < 40 ? 'مرتفعة جدًا!' : p.hp < 80 ? 'بدأت تنخفض.' : 'ممتازة!'}`, 2600); reward('therm', 3); tone(1200, 1200, .12, 'square', .04); }
  else if (id === 'band') { p.wound = false; reward('band', 8); sfx.star(); fx('heart', x, y - 40, 4); toast('خفّ الألم.'); }
  else if (id === 'syrup') { reward('syrup', 12); p.hp = Math.min(99, p.hp + 6); sfx.star(); fx('star', x, y, 6); toast('دواء اليوم اكتمل.'); }
  else {
    if (o) save.food[id]--; const fav = byId[save.cur].fav === id; p.food = Math.min(100, p.food + (o ? o.fill : 25)); p.joy = Math.min(100, p.joy + (fav ? 14 : o ? 6 : 2));
    fx('crumb', x, y, 7); for (let i = 0; i < 3; i++) tone(240, 150, .07, 'square', .05, i * .13); if (fav) { fx('heart', x, y - 40, 5); toast('هذا طعامي المفضل!'); }
    if (p.food >= 60) reward('fed', 8);
  }
  if (!calm) $('petBox').animate([{ transform: 'scale(1)' }, { transform: 'scale(1.06,.94)' }, { transform: 'scale(.97,1.04)' }, { transform: 'scale(1)' }], { duration: 420 });
  store(); busy = false; if (view === 'home') { if (id === 'syrup') setTool(null); drawHome(); }
}

// ----- النوم: يمر يوم، وتتحسن الصحة بقدر العناية -----
async function sleep() {
  const p = pet(); if (busy) return; busy = true; setTool(null); drawHome(); $('petBox').innerHTML = petSvg(save.cur, p, { sleep: 1 }); $('say').textContent = 'تصبح على خير…';
  [392, 330, 262].forEach((f, i) => tone(f, f, .4, 'sine', .1, i * .3)); await wait(calm ? 300 : 1100);
  let msg, up = 0, was = p.hp;
  if (p.hp < 100) up = (p.done.syrup ? 12 : 0) + (p.wound ? 0 : 5) + (p.food >= 60 ? 8 : 0) + (cleanOf(p) >= 60 ? 7 : 0);
  p.hp = Math.min(100, p.hp + up); const heal = p.hp >= 100 && !p.healed; if (heal) { p.healed = true; p.wound = false; }
  if (up || was >= 100) gain(5);
  p.day++; p.done = {}; p.food = Math.max(5, p.food - 45); p.joy = Math.max(5, p.joy - 12);
  p.foam = [0, 0, 0, 0, 0]; for (let n = 0; n < 2; n++) { const i = Math.random() * 5 | 0; p.mud[i] = Math.min(1, p.mud[i] + .8); }
  store(); msg = up >= 25 ? 'نوم عميق، والصحة تتحسن كثيرًا.' : up ? 'تحسّن قليل. لا تنسَ الدواء والطعام والحمّام.' : was >= 100 ? 'نوم هانئ!' : 'لم تتحسن الصحة. العناية قبل النوم مهمة.';
  await curtain(`اليوم ${num(p.day)}`, 900, () => { busy = false; drawHome(); });
  if (heal) cheer(); else toast(msg, 2800);
}
function cheer() {
  gain(50); sfx.friend(); setTimeout(sfx.friend, 500); const f = byId[save.cur].f, n = nameOf(save.cur);
  $('chImg').innerHTML = petSvg(save.cur, { ...pet(), mud: [0, 0, 0, 0, 0] }); $('chT').textContent = f ? `شُفيت ${n}!` : `شُفي ${n}!`;
  $('chP').textContent = 'كسبت ٥٠ نقطة، وصار بإمكانك الخروج في نزهة القفز.' + (healedN() < 3 ? ' وفُتحت أشياء جديدة في المتجر.' : ''); $('cheer').hidden = false; $('chOk').focus();
  for (let i = 0; i < 5; i++) setTimeout(() => fx(i % 2 ? 'heart' : 'star', innerWidth * rnd(.15, .85), innerHeight * rnd(.2, .6), 7), i * 260);
}
$('chOk').onclick = () => { $('cheer').hidden = true; };

// ----- الاسم -----
$('ren').onclick = () => { $('nmIn').value = save.names[save.cur] || ''; $('nmIn').placeholder = byId[save.cur].name; $('nameDlg').hidden = false; $('nmIn').focus(); };
$('nmForm').onsubmit = e => { e.preventDefault(); save.names[save.cur] = $('nmIn').value.trim(); store(); $('nameDlg').hidden = true; drawHome(); sfx.star(); };

// ----- المتجر -----
const TABS = [['house', 'بيوت'], ['food', 'طعام'], ['wear', 'ملابس'], ['decor', 'زينة']];
function wearIcon(id) {
  const [slot, , , d] = WEAR[id];
  if (slot === 'eyes') return `<svg viewBox="0 0 200 100" aria-hidden="true">${wearSvg({ head: [0, 0, 0], neck: [0, 0, 0], eyes: [[55, 48], [145, 48], 24] }, { eyes: id }, false)}</svg>`;
  if (slot === 'back') return wrap(pa('M34 14 C22 40 14 70 10 88 Q50 100 90 88 C86 70 78 40 66 14 Q50 24 34 14Z', '#e2364a'));
  return wrap(d, id === 'flower' ? '-66 -38 72 72' : slot === 'hat' ? '-62 -100 124 124' : '-66 -44 132 116');
}
function drawShop() {
  const p = pet(), H = healedN(); $('shT').textContent = `متجر ${nameOf(save.cur)}`;
  $('tabs').innerHTML = TABS.map(([k, n]) => `<button role="tab" data-tab="${k}" aria-selected="${k === tab}">${n}</button>`).join('');
  const list = GOODS.filter(o => o.t === tab); if (tab === 'house') list.unshift({ id: 'box', t: 'house', name: 'صندوق', cost: 0 });
  $('goods').innerHTML = list.map(o => {
    const own = o.id === 'box' || save.own[o.id], lock = !own && (o.need || 0) > H, on = o.t === 'house' ? p.house === o.id : o.t === 'wear' ? p.wear[WEAR[o.id][0]] === o.id : o.t === 'decor' ? save.decor[o.id] : false;
    const pic = o.t === 'house' ? wrap(HOUSE[o.id], '0 0 300 260') : o.t === 'wear' ? wearIcon(o.id) : wrap(ICON[o.id]);
    const act = lock ? `بعد شفاء ${o.need === 1 ? 'صديق' : 'صديقين'}` : o.t === 'food' || !own ? `<svg viewBox="0 0 24 24"><use href="#star"/></svg>${num(o.cost)}` : on ? (o.id === 'box' || o.t === 'house' ? 'بيته الآن'.replace('بيته', byId[save.cur].f ? 'بيتها' : 'بيته') : 'انزع') : o.t === 'wear' ? 'البس' : 'ضع';
    return `<button data-g="${o.id}" class="${on ? 'on' : ''}" ${lock ? 'disabled' : ''}>${pic}<span>${o.name}${o.t === 'food' && save.food[o.id] ? ` (${num(save.food[o.id])})` : ''}</span><em class="${!lock && (o.t === 'food' || !own) ? 'price' : ''}">${act}</em></button>`;
  }).join('');
}
$('tabs').onclick = e => { const b = e.target.closest('button'); if (b) { tab = b.dataset.tab; sfx.pop(); drawShop(); } };
$('goods').onclick = e => {
  const b = e.target.closest('button'); if (!b) return; audio(); const id = b.dataset.g, o = good[id] || { t: 'house', cost: 0 }, p = pet(), own = id === 'box' || save.own[id];
  if (o.t === 'food' || !own) { if (save.pts < o.cost) { sfx.crack(); return toast(`ينقصك ${num(o.cost - save.pts)} نقطة.`); } gain(-o.cost); sfx.friend(); }
  if (o.t === 'food') save.food[id] = (save.food[id] || 0) + 1;
  else {
    save.own[id] = 1; sfx.pop();
    if (o.t === 'house') p.house = id; if (o.t === 'decor') { if (save.decor[id]) delete save.decor[id]; else save.decor[id] = 1; }
    if (o.t === 'wear') { const s = WEAR[id][0]; if (p.wear[s] === id) delete p.wear[s]; else p.wear[s] = id; }
    if (!own) { p.joy = Math.min(100, p.joy + 15); toast(`مبارك! ${o.name}`); }
  }
  store(); drawHome(); drawShop();
};

// ----- ألبوم الأصدقاء: خانة اسم لكل شخصية -----
function drawAlbum() {
  $('pals').innerHTML = CAST.map(c => {
    const p = save.pets[c.id];
    return `<div class="pal ${p ? '' : 'out'}"><button data-pal="${c.id}" aria-label="${p ? 'اذهب إلى ' : 'أنقذ '}${c.name}">${p ? petSvg(c.id, p) : `<img src="${c.src}" alt="">`}</button><input id="n-${c.id}" maxlength="14" placeholder="${c.name}" aria-label="اسم ${c.name}" autocomplete="off"><small>${p ? (p.healed ? 'بصحة جيدة' : `الصحة ${num(p.hp)}٪`) : 'في الشارع'}</small></div>`;
  }).join('');
  for (const c of CAST) $('n-' + c.id).value = save.names[c.id] || '';
}
$('pals').oninput = e => { save.names[e.target.id.slice(2)] = e.target.value; store(); };
$('pals').onclick = e => { const b = e.target.closest('button'); if (!b) return; sfx.pop(); const id = b.dataset.pal; if (save.pets[id]) { save.cur = id; store(); go('home'); } else { streetId = id; go('street'); } };
for (const b of document.querySelectorAll('[data-close]')) b.onclick = () => { sfx.pop(); go('home'); };

// ----- نزهة القفز -----
async function outing() {
  if (busy) return; busy = true; const c = byId[save.cur];
  try { await makeSprite(c, pet().wear); setTool(null); startJump(c); } catch { toast('تعذر بدء النزهة، حاول مرة أخرى.'); } busy = false;
}
function jumpDone(n) { const p = pet(); p.joy = Math.min(100, p.joy + 35); p.food = Math.max(5, p.food - 6); gain(n); $('oImg').innerHTML = petSvg(save.cur, { ...p, mud: [0, 0, 0, 0, 0] }); store(); }
$('bAgain').onclick = () => { audio(); outing(); };
$('bHome').onclick = $('bQuit').onclick = () => { jumpMode('off'); go('home'); };

const sndUi = () => { $('bSnd').setAttribute('aria-pressed', save.sound); };
$('bSnd').onclick = () => { save.sound = !save.sound; store(); sndUi(); audio(); sfx.pop(); };

// ----- الإقلاع -----
for (const b of document.querySelectorAll('[data-ic]')) b.insertAdjacentHTML('afterbegin', wrap(ICON[b.dataset.ic]));
function boot(d) { if (d?.pets) adopt(d); sndUi(); $('pts').textContent = num(save.pts); go(save.cur ? 'home' : 'street'); }
window.claude?.hot?.snapshot?.(() => save);
if (window.claude?.hot?.ready) window.claude.hot.ready(boot); else boot();
