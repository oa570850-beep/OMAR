// محرك مدينة الألعاب: الأصوات والرسم والأزرار وما تشترك فيه الألعاب. كل لعبة في ملفها: g-run.js وg-car.js وg-fly.js وg-catch.js وg-pop.js
const rnd = (a, b) => a + Math.random() * (b - a);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

// ===== الصوت =====
let ac, woke = 0; // woke آخر محاولة تشغيل: أول صوت بعد أول لمسة لا يضيع
function audio() {
  try { ac ||= new (window.AudioContext || window.webkitAudioContext)(); if (ac.state !== 'running') { woke = performance.now(); ac.resume().catch(() => { }); } } catch { }
}
function tone(f0, f1, t, type = 'sine', vol = .13, wait = 0) {
  vol *= save.set.vol ?? 1; if (!save.sound || !ac || ac.state !== 'running' && performance.now() - woke > 400) return;
  const o = ac.createOscillator(), g = ac.createGain(), s = ac.currentTime + wait;
  o.type = type; o.frequency.setValueAtTime(f0, s); o.frequency.exponentialRampToValueAtTime(f1, s + t);
  g.gain.setValueAtTime(vol, s); g.gain.exponentialRampToValueAtTime(.001, s + t);
  o.connect(g).connect(ac.destination); o.start(s); o.stop(s + t);
}
const sfx = {
  jump: () => tone(300, 620, .13, 'sine', .09),
  spring: () => tone(220, 1100, .3, 'triangle', .16),
  bump: () => tone(200, 120, .09, 'triangle', .12),
  star: () => { tone(990, 990, .07, 'triangle', .1); tone(1480, 1480, .14, 'triangle', .1, .06); },
  crack: () => tone(180, 60, .16, 'square', .06),
  hit: () => tone(420, 90, .32, 'sawtooth', .1),
  pop: () => tone(500, 1300, .1, 'sine', .15),
  rocket: () => tone(120, 900, 1.100, 'sawtooth', .07),
  friend: () => [523, 659, 784, 1047].forEach((f, i) => tone(f, f, .2, 'triangle', .15, i * .09)),
  end: () => [523, 440, 349].forEach((f, i) => tone(f, f * .97, .25, 'triangle', .14, i * .16)),
};

// ===== صورة القافز: تُرسم مرة عند بدء النزهة مع ملابسه وحافة بيضاء كالملصق =====
let sprite = null;
const load = src => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = src; });
const makeSprite = async (c, wear) => { sprite = await spriteOf(c, wear); };
async function spriteOf(c, wear) {
  const b = c.box, h = c.h * 2.5, k = h / 440, m = 60, w = b.w * k, layers = [];
  const full = inner => `data:image/svg+xml,` + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${w + m * 2}" height="${h + m * 2}" viewBox="${-m / k} ${-m / k} ${b.w + m * 2 / k} ${440 + m * 2 / k}">${inner}</svg>`);
  const [back, im, front] = await Promise.all([load(full(wearSvg(c, wear, true))), load(c.src), load(full(wearSvg(c, wear, false)))]);
  const mk = () => { const e = document.createElement('canvas'); e.width = w + m * 2; e.height = h + m * 2; return e; };
  const a = mk(), s = mk(), o = mk(), x = a.getContext('2d'), y = s.getContext('2d'), z = o.getContext('2d');
  x.drawImage(back, 0, 0); x.drawImage(im, m, m, w, h); x.drawImage(front, 0, 0);
  y.drawImage(a, 0, 0); y.globalCompositeOperation = 'source-in'; y.fillStyle = '#fff'; y.fillRect(0, 0, s.width, s.height);
  for (let i = 0; i < 24; i++) z.drawImage(s, Math.cos(i / 24 * 6.283) * 6, Math.sin(i / 24 * 6.283) * 6);
  z.drawImage(a, 0, 0);
  return { im: o, w: o.width / 2.5, h: o.height / 2.5, m: m / 2.5 };
}

// ===== الشاشة =====
const cv = $('cv'), g = cv.getContext('2d'), FW = 400, INK = '#120c10';
let S = 1, VW = 400, VH = 720, ox = 0; // كل القياسات بوحدة واحدة: عرض الهاتف ٤٠٠. FW ساحة السلة والفقاعات، وox إزاحتها عن الحافة
// سباق السيارات بالعرض دائمًا: إن كان الهاتف قائمًا أدرنا اللعبة كلها ربع دورة، فلا حاجة إلى إذن من النظام ولا إلى فتح قفل الدوران
let turned = false;
const spot = e => turned ? [e.clientY / S, (innerWidth - e.clientX) / S] : [e.clientX / S, e.clientY / S];
function resize() {
  let w = innerWidth || 400, h = innerHeight || 720; turned = G?.id === 'gp' && h > w && matchMedia('(any-pointer:coarse)').matches; const P = $('play'); P.classList.toggle('turn', turned); if (turned) [w, h] = [h, w]; P.style.width = turned ? w + 'px' : ''; P.style.height = turned ? h + 'px' : '';
  const d = Math.min(devicePixelRatio || 1, 2);
  S = Math.min(h / 720, w / FW); VW = w / S; VH = h / S; ox = (VW - FW) / 2; cv.width = w * d; cv.height = h * d; g.setTransform(S * d, 0, 0, S * d, 0, 0);
}

// ===== حالة اللعب. كل لعبة تسجّل نفسها هنا: start وstep وdraw، ومعها down وmove وup وkey عند الحاجة =====
const PLAY = {}, fingers = new Map();
let G = null, mode = 'off', keys = {}, clock = 0;
function seeded(a) { return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const rr = (a, b) => a + G.rand() * (b - a); // عشوائية ثابتة لكل مرحلة، حتى يرى المتسابقون الطريق نفسه
const hardNow = () => clamp(G.lv.hard + (G.lv.free ? G.t / 150 : 0), 0, 1);
function startPlay(c, lv, race = null) { // lv من levels.js. race: {t0, end, others} من online.js، والقدرات الخاصة ملغاة فيه ليتساوى الجميع
  const pow = race ? {} : c.pow, hearts = pow.hearts || 3, field = lv.game.id === 'catch' || ['pop', 'stack', 'tap', 'gp'].includes(lv.game.id);
  G = { id: lv.game.id, c, pow, race, lv, T: lv.map, rand: seeded(lv.seed), hearts, max: hearts, stars: 0, nextHeart: 30, top: 0, goal: lv.free ? Infinity : lv.goal, t: 0, inv: 0, stun: 0, boost: pow.boost && !field ? 1.6 : 0, shield: !!pow.shield || !!pow.boost && field, bits: [], aux: 0, p: {} };
  resize(); fingers.clear(); keys = {}; PLAY[G.id].start(G.p); if (G.boost) sfx.rocket(); playMode('play'); drawHud(); sfx.jump();
}
function burst(x, y, col, n = 10, v = 190) {
  if (calm) n = Math.min(n, 5);
  for (let i = 0; i < n; i++) { const a = rnd(0, 6.283), s = rnd(.3, 1) * v; G.bits.push({ x, y, vx: Math.cos(a) * s, vy: Math.sin(a) * s, c: Array.isArray(col) ? col[i % col.length] : col, r: rnd(3, 7), t: rnd(.35, .7) }); }
}

// ضربة: الدرع يحمي مرة، وفي السباق يبطؤ اللاعب ولا يخسر قلبًا
function hurt(x, y, say) {
  if (G.inv > 0 || G.boost > 0) return false; G.inv = 1.6; sfx.hit();
  if (G.shield) { G.shield = false; burst(x, y, '#9be7ff', 16); toast(_('حماك الدرع!')); return false; }
  burst(x, y, '#ff5d73', 12); if (say) toast(say); if (G.race) { G.stun = 1; return true; } G.hearts--; drawHud(); if (G.hearts <= 0) G.dead = true; return true;
}
// ما يلتقطه اللاعب: نجمة، هدية، درع، صاروخ
function take(k, x, y) {
  if (k === 'star') {
    G.stars += G.pow.stars || 1; sfx.star(); if (G.race) hitCharge(); burst(x, y, '#ffc928', 5, 120);
    if (!G.race && G.stars >= G.nextHeart) { G.nextHeart += 30; if (G.hearts < 5) { G.hearts++; G.max = Math.max(G.max, G.hearts); toast(_('٣٠ نجمة! قلب إضافي')); sfx.friend(); } } drawHud();
  } else if (k === 'rocket') { G.boost = 1.7; sfx.rocket(); toast(_('انطلق!')); }
  else if (k === 'shield') { G.shield = true; sfx.pop(); toast(_('معك درع الآن')); }
  else { G.stars += 10; drawHud(); sfx.friend(); burst(x, y, ['#ff5d73', '#ffc928', '#4fc3f7', '#fff'], 24, 280); toast(_('هدية! ١٠ نقاط')); }
}
// هدية أو درع أو صاروخ من حين إلى حين
const prize = () => { const r = G.rand(); return r < .4 ? 'gift' : r < .7 ? 'shield' : 'rocket'; };
function progress(v) { if (v <= G.top) return; const old = Math.floor(G.top); G.top = Math.min(v, G.goal); if (Math.floor(G.top) !== old) $('hM').textContent = score(); if (G.top >= G.goal) G.won = true; }
function step(dt) {
  G.t += dt; for (const k of ['inv', 'stun', 'boost', 'splat']) G[k] = Math.max(0, G[k] - dt); PLAY[G.id].step(dt, G.p);
  for (const b of G.bits) { b.t -= dt; b.vy += 420 * dt; b.x += b.vx * dt; b.y += b.vy * dt; } if (G.bits.some(b => b.t <= 0)) G.bits = G.bits.filter(b => b.t > 0);
  if (G.dead) return end(); if (G.won) { G.won = false; G.race ? raceWon() : levelEnd(true); }
}
const score = () => num(Math.floor(G.top)) + (G.lv.free ? '' : '/' + num(G.goal));
function end() {
  sfx.end(); if (!G.lv.free) return levelEnd(false);
  save.hi ||= {}; const m = Math.floor(G.top), old = save.hi[G.id] || 0, got = G.stars; save.hi[G.id] = Math.max(m, old);
  $('oTitle').textContent = m > old && old ? _('رقم قياسي جديد!') : _('نزهة جميلة!'); $('oM').textContent = num(got); $('oInfo').textContent = _('النتيجة: {0}، وأفضل نتيجة: {1}.', num(m), num(save.hi[G.id]));
  $('toast').className = ''; playMode('over'); outDone(got);
}

// ===== الرسم =====
const mix = (a, b, t) => 'rgb(' + [1, 3, 5].map(i => Math.round(parseInt(a.slice(i, i + 2), 16) * (1 - t) + parseInt(b.slice(i, i + 2), 16) * t)).join() + ')';
const FAR = Array.from({ length: 46 }, (_, i) => ({ x: (i * .6180339) % 1, y: (i * .754877) % 1, r: 1 + i * 7 % 3 }));
const disc = (x, y, r, f) => { g.beginPath(); g.arc(x, y, r, 0, 6.2832); if (f) { g.fillStyle = f; g.fill(); } };
function puff(x, y, w, f, line = 4) { // سحابة، قمتها عند y
  const h = w * .3;
  g.beginPath(); g.moveTo(x - w * .4, y + h);
  g.arc(x - w * .38, y + h * .62, h * .4, 1.6, 4.4); g.arc(x - w * .17, y + h * .42, h * .44, 3.5, 5.3); g.arc(x + w * .14, y + h * .4, h * .42, 4.1, 6); g.arc(x + w * .38, y + h * .62, h * .4, 5, 7.85);
  g.closePath(); g.fillStyle = f; g.fill(); if (line) { g.lineWidth = line; g.strokeStyle = INK; g.stroke(); }
}
function starAt(x, y, r) {
  g.beginPath(); for (let i = 0; i < 10; i++) { const a = i * .6283 - 1.5708, q = i % 2 ? r * .52 : r; g.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q); }
  g.closePath(); g.fillStyle = '#ffc928'; g.strokeStyle = INK; g.lineWidth = 4; g.stroke(); g.fill();
}
function hill(base, amp, len, off, f) {
  g.beginPath(); g.moveTo(0, VH + 5); for (let x = 0; x <= VW + 12; x += 12) g.lineTo(x, base - Math.sin((x - VW / 2) / len + off) * amp); g.lineTo(VW + 12, VH + 5); g.fillStyle = f; g.fill();
}
// الخلفية: سماء وتلال وأشجار تتحرك مع المسافة. base ارتفاع التل القريب، وu من ٠ إلى ١ يغيّر لون السماء
function drawBack(T, sx, base, u = 0) {
  const gr = g.createLinearGradient(0, 0, 0, base); gr.addColorStop(0, mix(T.sky[0], T.sky[2], u)); gr.addColorStop(1, mix(T.sky[1], T.sky[3], u)); g.fillStyle = gr; g.fillRect(0, 0, VW, VH);
  if (T.night) for (const s of FAR) disc(s.x * VW, s.y * base, s.r, '#fff');
  if (T.sun) { disc(VW * .8, base * .28, 62, T.sun + '55'); disc(VW * .8, base * .28, 42, T.sun); }
  const W = VW + 240; for (let k = 0; k < 7; k++) { g.save(); FLOAT[T.float]((((k * .37 % 1) * W - sx * .08) % W + W) % W - 120, 30 + k * 173 % (base * .72), k); g.restore(); }
  hill(base - 52, 26, 95, .6 + sx * .12 / 95, T.hills[0]); const m = sx * .3; hill(base, 20, 70, 2.4 + m / 70, T.hills[1]);
  for (let i = Math.floor((m - 90) / 105); i * 105 - m < VW + 90; i++) { const x = i * 105 - m; g.save(); g.translate(x, base - Math.sin((x - VW / 2 + m) / 70 + 2.4) * 20 + 8); DECO[T.deco]((i % 9 + 9) % 9); g.restore(); }
}
function drawChar(x, y, k = 1, sx = 1, sy = 1, rot = 0, s = sprite) {
  if (!s) return;
  g.save(); g.translate(x, y); g.rotate(rot); g.scale(k * sx, k * sy); g.drawImage(s.im, -s.w / 2, -s.h + s.m, s.w, s.h); g.restore();
}
function drawItem(i) {
  const y = i.y + Math.sin(clock * 3 + i.x) * 3;
  if (i.k === 'star') return starAt(i.x, y, 15);
  if (i.k === 'gift') { g.lineWidth = 4; g.strokeStyle = INK; g.fillStyle = '#ff5d73'; g.beginPath(); g.roundRect(i.x - 19, y - 12, 38, 32, 5); g.fill(); g.stroke(); g.fillStyle = '#ffc928'; g.fillRect(i.x - 5, y - 11, 10, 30); g.fillStyle = '#ff8a9a'; g.beginPath(); g.roundRect(i.x - 23, y - 18, 46, 12, 4); g.fill(); g.stroke(); g.beginPath(); g.ellipse(i.x - 9, y - 25, 9, 6, .5, 0, 6.3); g.ellipse(i.x + 9, y - 25, 9, 6, -.5, 0, 6.3); g.fillStyle = '#ffc928'; g.fill(); g.stroke(); return; }
  if (i.k === 'shield') { disc(i.x, y, 21, '#7fdcff'); g.lineWidth = 4; g.strokeStyle = INK; g.stroke(); g.beginPath(); g.moveTo(i.x, y - 12); g.lineTo(i.x + 11, y - 7); g.quadraticCurveTo(i.x + 10, y + 8, i.x, y + 13); g.quadraticCurveTo(i.x - 10, y + 8, i.x - 11, y - 7); g.closePath(); g.fillStyle = '#fff'; g.fill(); g.lineWidth = 3; g.stroke(); return; }
  if (i.k === 'rocket') return rocket(i.x, y);
  shape(() => g.roundRect(i.x - 15, y - 17, 30, 36, 6), '#5cc46a'); shape(() => g.roundRect(i.x - 5, y - 26, 16, 10, 3), '#fff'); shape(() => { g.moveTo(i.x, y - 8); g.quadraticCurveTo(i.x + 13, y + 8, i.x, y + 13); g.quadraticCurveTo(i.x - 13, y + 8, i.x, y - 8); }, '#ffc928', 2.5); // وقود
}
function rocket(x, y) {
  g.save(); g.translate(x, y); g.lineWidth = 4; g.strokeStyle = INK; g.lineJoin = 'round';
  g.fillStyle = '#ffb02e'; g.beginPath(); g.moveTo(-7, 20); g.lineTo(0, 34); g.lineTo(7, 20); g.fill(); g.stroke();
  g.fillStyle = '#4b7bff'; g.beginPath(); g.moveTo(-10, 4); g.lineTo(-21, 22); g.lineTo(21, 22); g.lineTo(10, 4); g.fill(); g.stroke();
  g.fillStyle = '#ff5d73'; g.beginPath(); g.moveTo(0, -30); g.quadraticCurveTo(18, -8, 11, 21); g.lineTo(-11, 21); g.quadraticCurveTo(-18, -8, 0, -30); g.fill(); g.stroke();
  disc(0, -4, 6, '#d6f4ff'); g.lineWidth = 3; g.stroke(); g.restore();
}
function drawFoe(f) {
  const y = f.y + Math.sin(f.a * 3) * 5, x = f.x;
  g.fillStyle = '#ffd83d'; g.strokeStyle = INK; g.lineWidth = 3; g.lineJoin = 'round';
  for (const s of [-17, 15]) { g.beginPath(); g.moveTo(x + s, y + 9); g.lineTo(x + s - 8, y + 25); g.lineTo(x + s, y + 24); g.lineTo(x + s - 4, y + 38); g.lineTo(x + s + 10, y + 19); g.lineTo(x + s + 2, y + 19); g.lineTo(x + s + 9, y + 9); g.closePath(); g.fill(); g.stroke(); }
  puff(x, y - 18, 100, '#76809f');
  disc(x - 13, y + 1, 5, '#fff'); disc(x + 13, y + 1, 5, '#fff'); disc(x - 12, y + 2, 2.8, INK); disc(x + 12, y + 2, 2.8, INK);
  g.beginPath(); g.moveTo(x - 21, y - 8); g.lineTo(x - 7, y - 3); g.moveTo(x + 21, y - 8); g.lineTo(x + 7, y - 3); g.moveTo(x - 6, y + 11); g.quadraticCurveTo(x, y + 6, x + 6, y + 11); g.lineWidth = 3.5; g.stroke();
}
// عائق له وجه عابس بلون الخريطة: x وy أسفل منتصفه
function grump(x, y, w, h, T) {
  shape(() => g.roundRect(x - w / 2, y - h, w, h, 13), T.plat[2], 4.5); g.save(); g.beginPath(); g.roundRect(x - w / 2, y - h, w, h, 13); g.clip(); g.fillStyle = T.plat[3] || T.plat[1]; g.fillRect(x - w / 2, y - h, w, h * .2); g.fillStyle = '#00000018'; g.fillRect(x + w * .24, y - h, w * .3, h); g.restore();
  shape(() => g.roundRect(x - w / 2, y - h, w, h, 13), null, 4.5); const e = y - h * .5; disc(x - 14, e, 7.5, '#fff'); disc(x + 14, e, 7.5, '#fff'); disc(x - 12, e + 1, 3.6, INK); disc(x + 12, e + 1, 3.6, INK);
  g.beginPath(); g.moveTo(x - 25, e - 13); g.lineTo(x - 6, e - 6); g.moveTo(x + 25, e - 13); g.lineTo(x + 6, e - 6); g.moveTo(x - 9, e + 20); g.quadraticCurveTo(x, e + 11, x + 9, e + 20); g.lineWidth = 4.5; g.stroke();
}
function flags(x0, x1, y, h) { // خط النهاية: علمان وشريط مربعات
  const n = 10, s = (x1 - x0) / n; for (let i = 0; i < n; i++) for (const r of [0, 1]) { g.fillStyle = (i + r) % 2 ? '#fff' : INK; g.fillRect(x0 + i * s, y - h + r * s / 2, s + .5, s / 2); }
  g.lineWidth = 5; g.strokeStyle = INK; g.strokeRect(x0, y - h, x1 - x0, s); g.beginPath(); g.moveTo(x0, y); g.lineTo(x0, y - h - 14); g.moveTo(x1, y); g.lineTo(x1, y - h - 14); g.lineWidth = 8; g.stroke();
}
const bubble = (x, y) => { if (!G.shield) return; disc(x, y, 58, '#c9f4ff33'); g.lineWidth = 4; g.strokeStyle = '#d9f8ff'; g.stroke(); };
const blink = () => G.inv > 0 && Math.sin(clock * 30) > .3;
const drawBits = () => { for (const b of G.bits) { g.globalAlpha = clamp(b.t * 3, 0, 1); disc(b.x, b.y, b.r, b.c); } g.globalAlpha = 1; };
// المتسابقون: f ترسم كلًا منهم في لعبته
const rivals = f => { if (G.race) for (const o of G.race.others.values()) f({ x: 0, d: 0, ...o }, byId[o.a].name); };
function draw() { g.lineCap = g.lineJoin = 'round'; if (G) { g.save(); PLAY[G.id].draw(G.p, G.T); g.restore(); drawSplat(); } else { g.fillStyle = '#4fc4ee'; g.fillRect(0, 0, VW, VH); } }

// ===== الواجهة =====
function playMode(m) {
  mode = m; $('play').hidden = m === 'off'; $('play').classList.toggle('free', !!G?.lv.free); $('play').classList.toggle('race', !!G?.race && m !== 'off'); $('jPause').hidden = m !== 'pause'; $('over').hidden = m !== 'over'; $('bPause').hidden = m !== 'play';
  if (G) $('play').dataset.g = G.id; hitDraw(); if (m !== 'play') $('toast').className = ''; if (m === 'pause') $('jHow').textContent = G.lv.game.how; if (m === 'off') { G = null; resize(); } if (m === 'play') { resize(); lag = 0; } else { keys = {}; fingers.clear(); }
}
function drawHud() { $('hM').textContent = score(); $('hS').textContent = num(G.stars); $('hH').innerHTML = Array.from({ length: G.max }, (_, i) => `<svg class="${i < G.hearts ? '' : 'gone'}" viewBox="0 0 24 24"><use href="#heart"/></svg>`).join(''); }
$('bPause').onclick = () => G?.race ? quitRace() : playMode('pause');
$('bResume').onclick = () => { audio(); playMode('play'); };

const live = () => mode === 'play' && G && !G.race?.hold, tell = (k, ...a) => { if (live()) PLAY[G.id][k]?.(...a); };
cv.addEventListener('pointerdown', e => { audio(); const [x, y] = spot(e); fingers.set(e.pointerId, { x, y, x0: x, y0: y }); tell('down', x, y, fingers.get(e.pointerId)); try { cv.setPointerCapture(e.pointerId); } catch { } });
cv.addEventListener('pointermove', e => { const [x, y] = spot(e), f = fingers.get(e.pointerId); if (f) { f.x = x; f.y = y; } if (f || e.pointerType === 'mouse') tell('move', x, y, f); });
for (const t of ['pointerup', 'pointercancel']) cv.addEventListener(t, e => { const f = fingers.get(e.pointerId); if (!f) return; fingers.delete(e.pointerId); if (t === 'pointerup') tell('up', f.x, f.y, f); });
const KEYS = { ArrowLeft: 'l', KeyA: 'l', ArrowRight: 'r', KeyD: 'r', ArrowUp: 'u', KeyW: 'u', Space: 'u', ArrowDown: 'd', KeyS: 'd', KeyE: 'e' };
addEventListener('keydown', e => {
  const k = KEYS[e.code]; if (k && mode === 'play') { keys[k] = 1; if (!e.repeat) tell('key', k); e.preventDefault(); }
  if ((e.code === 'Escape' || e.code === 'KeyP') && !e.repeat) { if (mode === 'play') $('bPause').click(); else if (mode === 'pause') playMode('play'); }
});
addEventListener('keyup', e => { if (KEYS[e.code]) keys[KEYS[e.code]] = 0; });
addEventListener('blur', () => { keys = {}; fingers.clear(); });
document.addEventListener('visibilitychange', () => { if (document.hidden && mode === 'play' && !G.race) playMode('pause'); });
addEventListener('contextmenu', e => e.preventDefault());
addEventListener('resize', resize);

let last = 0, lag = 0;
function frame(t) {
  const dt = Math.min(.05, (t - last) / 1000 || 0); last = t;
  if (G?.race) raceTick(dt);
  if (live()) { clock += dt; lag += dt; while (lag >= 1 / 120 && live()) { step(1 / 120); lag -= 1 / 120; } }
  if (mode !== 'off') draw();
  requestAnimationFrame(frame);
}
resize(); requestAnimationFrame(frame);
