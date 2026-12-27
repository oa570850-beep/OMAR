// لعبة القفز: نزهة صغيرة تُكسب نقاطًا. تستعمل CAST وsave وpetSvg من الملفات الأخرى
const rnd = (a, b) => a + Math.random() * (b - a);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

// ===== الصوت =====
let ac;
function audio() {
  try { ac ||= new (window.AudioContext || window.webkitAudioContext)(); if (ac.state === 'suspended') ac.resume().catch(() => { }); } catch { }
}
function tone(f0, f1, t, type = 'sine', vol = .13, wait = 0) {
  vol *= save.set.vol ?? 1; if (!save.sound || !ac || ac.state !== 'running') return;
  const o = ac.createOscillator(), g = ac.createGain(), s = ac.currentTime + wait;
  o.type = type; o.frequency.setValueAtTime(f0, s); o.frequency.exponentialRampToValueAtTime(f1, s + t);
  g.gain.setValueAtTime(vol, s); g.gain.exponentialRampToValueAtTime(.001, s + t);
  o.connect(g).connect(ac.destination); o.start(s); o.stop(s + t);
}
const sfx = {
  jump: () => tone(300, 620, .13, 'sine', .09),
  spring: () => tone(220, 1100, .3, 'triangle', .16),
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
const cv = $('cv'), g = cv.getContext('2d');
let S = 1, VW = 400, VH = 720, FW = 400, ox = 0; // FW عرض ساحة اللعب، ox إزاحتها عن حافة الشاشة
function resize() {
  const w = innerWidth || 400, h = innerHeight || 720, d = Math.min(devicePixelRatio || 1, 2), old = FW;
  const race = !!G?.race; // ساحة السباق بعرض واحد على كل الأجهزة
  S = Math.min(h / 720, w / (race ? 400 : 340)); VW = w / S; VH = h / S; FW = race ? 400 : clamp(VW, 340, 520); ox = (VW - FW) / 2;
  cv.width = w * d; cv.height = h * d; g.setTransform(S * d, 0, 0, S * d, 0, 0);
  if (G && old !== FW) { const k = FW / old; for (const l of [G.plats, G.items, G.foes, [G.p]]) for (const o of l) o.x *= k; }
}

// ===== حالة اللعب =====
const GRAV = 1500, JUMP = 800, INK = '#120c10';
let G = null, mode = 'off', keys = {}, aim = null, clock = 0;

function seeded(a) { return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function startJump(c, race, lv) { // lv مرحلة من levels.js. race: {t0, end, others} من online.js، والقدرات الخاصة ملغاة فيه ليتساوى الجميع
  const pow = race ? {} : c.pow, hearts = pow.hearts || 3, rand = lv ? seeded(lv.seed) : Math.random, rr = (a, b) => a + rand() * (b - a);
  if (race) { G = { race, plats: [], items: [], foes: [], p: {} }; resize(); }
  G = { c, pow, race, lv, rand, plats: [], items: [], foes: [], bits: [], hearts, max: hearts, stars: 0, nextHeart: 30, top: 0, cam: -VH * .72, gen: 0, foeAt: -2600, rocketAt: -rr(1800, 2800), giftAt: -1200, shieldAt: -rr(3200, 4500), t: 0, dead: false,
    p: { x: FW / 2, y: 0, vx: 0, vy: 0, boost: 0, inv: 0, shield: !!pow.shield, sq: 0 } };
  G.plats.push({ x: FW / 2, y: 0, w: FW * 1.2, k: 'ground' });
  spawn();
  G.p.vy = -JUMP * (pow.jump || 1);
  if (pow.launch) { G.p.boost = .9; toast(_('رشّة ماء!')); sfx.rocket(); }
  aim = null; jumpMode('play'); drawHud(); sfx.jump();
}

function spawn() { // كل عشوائية هنا من G.rand، حتى يرى المتسابقون الغيوم نفسها
  const rr = (a, b) => a + G.rand() * (b - a), T = G.lv?.map || {};
  while (G.gen > G.cam - 300) {
    if (G.lv && G.gen < -G.lv.goal * 10 - 700) return; const m = -G.gen / 10 + (G.lv?.hard || 0), hard = clamp(m / 1200, 0, 1);
    const y = G.gen -= rr(78, 100 + hard * 48), w = rr(84, 104) - hard * 24, x = rr(w / 2 + 6, FW - w / 2 - 6);
    const q = { x, x0: x, y, w, k: 'cloud', vx: 0 };
    if (m > 120 && G.rand() < (.12 + hard * .35) * (T.move || 1)) q.vx = rr(45, 80 + hard * 70) * (G.rand() < .5 ? -1 : 1);
    G.plats.push(q);
    // الغيوم الهشة زائدة دائمًا، فلا يعتمد الصعود عليها
    if (m > 60 && G.rand() < (.22 + hard * .15) * (T.weak || 1)) G.plats.push({ x: (x + FW / 2 + rr(-30, 30)) % (FW - 70) + 35, y: y - rr(30, 50), w: 74, k: 'weak', vx: 0 });
    let used = true;
    if (y < G.giftAt) { G.items.push({ k: 'gift', x, y: y - 36, r: 28, on: q }); G.giftAt = y - rr(1800, 2800); }
    else if (y < G.rocketAt) { G.items.push({ k: 'rocket', x, y: y - 34, r: 26, on: q }); G.rocketAt = y - rr(3600, 5600); }
    else if (y < G.shieldAt) { G.items.push({ k: 'shield', x, y: y - 34, r: 24, on: q }); G.shieldAt = y - rr(4200, 6500); }
    else if (G.rand() < .1 * (T.spring || 1)) q.spring = rr(-18, 18);
    else used = false;
    if (!used && G.rand() < .5) G.items.push({ k: 'star', x, y: y - 34, r: 20, on: q });
    else if (G.rand() < .28 * (T.star || 1)) { const sx = rr(50, FW - 50); for (let i = 0; i < 3; i++) G.items.push({ k: 'star', x: sx, y: y - 46 - i * 32, r: 20 }); }
    if (y < G.foeAt) { G.foes.push({ x: rr(60, FW - 60), y: y - 48, vx: rr(35, 60 + hard * 60) * (G.rand() < .5 ? -1 : 1), a: rr(0, 6) }); G.foeAt = y - rr(900, 1900 - hard * 700) / (T.foe || 1); }
  }
}

function burst(x, y, col, n = 10, v = 190) {
  if (calm) n = Math.min(n, 5);
  for (let i = 0; i < n; i++) { const a = rnd(0, 6.283), s = rnd(.3, 1) * v; G.bits.push({ x, y, vx: Math.cos(a) * s, vy: Math.sin(a) * s, c: Array.isArray(col) ? col[i % col.length] : col, r: rnd(3, 7), t: rnd(.35, .7) }); }
}

function hurt() {
  const p = G.p;
  if (p.inv > 0 || p.boost > 0) return;
  p.inv = 1.6; p.vy = Math.max(p.vy, -150); sfx.hit();
  if (p.shield) { p.shield = false; burst(p.x, p.y - 40, '#9be7ff', 16); toast(_('حماك الدرع!')); return; }
  burst(p.x, p.y - 40, '#ff5d73', 12); if (G.race) return; G.hearts--; drawHud();
  if (G.hearts <= 0) end();
}

function step(dt) {
  const p = G.p, W = G.pow, T = G.lv?.map || {}; G.t += dt; if (G.out > 0) { G.out -= dt; return; }
  const top = 480 * (W.speed || 1), dir = (keys.r ? 1 : 0) - (keys.l ? 1 : 0);
  let want = dir * top;
  if (!dir && aim !== null) want = clamp((aim - p.x) * 11, -top, top);
  p.vx += (want - p.vx) * Math.min(1, dt * (dir || aim !== null ? (T.slip ? 6.5 : 13) : T.slip ? 1.6 : 7));
  p.x += p.vx * dt;
  if (p.x < -24) p.x += FW + 48; if (p.x > FW + 24) p.x -= FW + 48;
  p.inv = Math.max(0, p.inv - dt); p.sq = Math.max(0, p.sq - dt * 5);
  const was = p.y;
  if (p.boost > 0) {
    p.boost -= dt; p.vy = -1150; if (p.boost <= 0) p.vy = -760;
    if (Math.random() < .5) G.bits.push({ x: p.x + rnd(-8, 8), y: p.y, vx: rnd(-40, 40), vy: rnd(60, 220), c: ['#ffc928', '#ff8a2b', '#fff'][Math.random() * 3 | 0], r: rnd(4, 9), t: .5 });
  } else p.vy = Math.min(p.vy + GRAV * (T.grav || 1) * (p.vy > 0 && W.glide || 1) * dt, W.glide ? 560 : 900);
  p.y += p.vy * dt;

  for (const q of G.plats) {
    if (q.vx && G.race) { const L = FW - q.w, u = ((q.x0 - q.w / 2 + q.vx * G.t) % (2 * L) + 2 * L) % (2 * L); q.x = q.w / 2 + (u > L ? 2 * L - u : u); } // موضعها من ساعة السباق وحدها
    else if (q.vx) { q.x += q.vx * dt; if (q.x < q.w / 2 || q.x > FW - q.w / 2) { q.vx = -q.vx; q.x = clamp(q.x, q.w / 2, FW - q.w / 2); } }
    if (q.fall) { q.fall += dt; q.y += 420 * q.fall * dt * 2; continue; }
    q.dip = Math.max(0, (q.dip || 0) - dt * 4);
    if (p.vy > 0 && was <= q.y && p.y >= q.y && Math.abs(p.x - q.x) < q.w / 2 + 17) {
      p.y = q.y; p.sq = 1; q.dip = 1;
      if (q.spring !== undefined && Math.abs(p.x - q.x - q.spring) < 36) { p.vy = -1250 * (W.spring || 1); q.sprung = .4; sfx.spring(); }
      else { p.vy = -JUMP * (W.jump || 1); sfx.jump(); }
      if (q.k === 'weak' && !W.light) { q.fall = .01; sfx.crack(); burst(q.x, q.y, '#e9d9c4', 7, 110); }
      break;
    }
  }
  const cy = p.y - 40;
  for (const i of G.items) {
    if (i.on) i.x = i.on.x;
    const dx = p.x - i.x, dy = cy - i.y, d = Math.hypot(dx, dy);
    if (i.k === 'star' && W.magnet && d < W.magnet) { i.on = null; i.x += dx / d * 520 * dt; i.y += dy / d * 520 * dt; }
    if (d > i.r + 32) continue;
    i.gone = true;
    if (i.k === 'star') {
      G.stars += W.stars || 1; sfx.star(); burst(i.x, i.y, '#ffc928', 5, 120);
      if (!G.race && G.stars >= G.nextHeart) { G.nextHeart += 30; if (G.hearts < 5) { G.hearts++; G.max = Math.max(G.max, G.hearts); toast(_('٣٠ نجمة! قلب إضافي')); sfx.friend(); } }
      drawHud();
    } else if (i.k === 'rocket') { p.boost = 1.5 * (W.rocket || 1); sfx.rocket(); toast(_('انطلق!')); }
    else if (i.k === 'shield') { p.shield = true; sfx.pop(); toast(_('معك درع الآن')); }
    else { G.stars += 10; drawHud(); sfx.friend(); burst(i.x, i.y, ['#ff5d73', '#ffc928', '#4fc3f7', '#fff'], 24, 280); toast(_('هدية! ١٠ نقاط')); }
  }
  for (const f of G.foes) {
    f.a += dt; f.x += f.vx * dt; if (f.x < 40 || f.x > FW - 40) { f.vx = -f.vx; f.x = clamp(f.x, 40, FW - 40); }
    if (Math.abs(p.x - f.x) > 54 || Math.abs(cy - f.y) > 52) continue;
    const stomp = p.vy > 0 && p.y < f.y + 6;
    if (stomp || p.boost > 0 || W.brave) { f.gone = true; burst(f.x, f.y, ['#7c86a8', '#fff'], 16); sfx.pop(); if (stomp) p.vy = -JUMP * 1.1; }
    else hurt();
    if (G.dead) return;
  }
  for (const b of G.bits) { b.t -= dt; b.vy += 420 * dt; b.x += b.vx * dt; b.y += b.vy * dt; }
  G.cam = Math.min(G.cam, p.y - VH * .5);
  if (-p.y / 10 > G.top) { G.top = -p.y / 10; if (G.lv && G.top >= G.lv.goal) { G.top = G.lv.goal; drawHud(); return G.race ? raceWon() : levelEnd(true); } $('hM').textContent = meters(); if (!G.race && !G.lv && save.best > 50 && G.top > save.best && !G.rec) { G.rec = 1; toast(_('رقم قياسي جديد!')); sfx.friend(); } }
  const low = G.cam + VH + 150;
  G.plats = G.plats.filter(q => q.y < low); G.items = G.items.filter(i => !i.gone && i.y < low); G.foes = G.foes.filter(f => !f.gone && f.y < low); G.bits = G.bits.filter(b => b.t > 0);
  spawn();
  if (p.y > G.cam + VH + 90) {
    sfx.hit(); if (G.race) G.out = .8; else { G.hearts--; drawHud(); if (G.hearts <= 0) return end(); }
    p.y = G.cam + VH + 40; p.vy = -1380; p.inv = 2; p.vx = 0; toast(_('حاول من جديد!'));
  }
}

const meters = () => num(G.top) + (G.lv ? '/' + num(G.lv.goal) : '');
function end() {
  if (G.lv) { G.dead = true; sfx.end(); return levelEnd(false); }
  G.dead = true; sfx.end();
  const m = Math.floor(G.top), rec = m > save.best;
  if (rec) save.best = m;
  $('oTitle').textContent = rec ? _('رقم قياسي جديد!') : _('نزهة جميلة!');
  $('oM').textContent = num(G.stars);
  $('oInfo').textContent = _('الارتفاع: {0}، وأفضل ارتفاع: {1} مترًا.', num(m), num(save.best));
  $('toast').className = ''; const got = G.stars; jumpMode('over'); jumpDone(got);
}

// ===== الرسم =====
const mix = (a, b, t) => 'rgb(' + [1, 3, 5].map(i => Math.round(parseInt(a.slice(i, i + 2), 16) * (1 - t) + parseInt(b.slice(i, i + 2), 16) * t)).join() + ')';
const SKY = [[0, '#4fc4ee', '#d5f5ff'], [250, '#4fb4ee', '#ffeec4'], [450, '#ff8f7a', '#ffd98a'], [700, '#5b3f9b', '#ff9d9a'], [950, '#1b2263', '#5a4bb0'], [1500, '#0d0f38', '#27266e']];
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
function drawSky(cam) {
  if (G?.lv) return drawMap(cam, G.lv.map, G.lv.goal);
  const m = Math.max(0, -(cam + VH * .72) / 10); let i = 0; while (i < SKY.length - 2 && m > SKY[i + 1][0]) i++;
  const a = SKY[i], b = SKY[i + 1], t = clamp((m - a[0]) / (b[0] - a[0]), 0, 1), gr = g.createLinearGradient(0, 0, 0, VH);
  gr.addColorStop(0, mix(a[1], b[1], t)); gr.addColorStop(1, mix(a[2], b[2], t)); g.fillStyle = gr; g.fillRect(0, 0, VW, VH);
  const night = clamp((m - 600) / 250, 0, 1), rise = -(cam + VH * .72);
  if (night) { g.globalAlpha = night; for (const s of FAR) disc(s.x * VW, (s.y * VH * 1.1 + rise * .05) % (VH * 1.1), s.r, '#fff'); g.globalAlpha = 1; }
  const sy = VH * .2 + rise * .035;
  g.globalAlpha = 1 - night; if (sy < VH + 90 && night < 1) { disc(VW * .8, sy, 74, '#fff3b055'); disc(VW * .8, sy, 50, '#ffdf57'); } g.globalAlpha = 1;
  if (night) { const y = VH * 1.0 - (m - 600) * .4; if (y > -90) { disc(VW * .24, y, 46, '#fff4cf'); disc(VW * .24 - 14, y - 10, 9, '#ecd9a0'); disc(VW * .24 + 15, y + 12, 12, '#ecd9a0'); } }
  if (m > 1100) { const y = ((m - 1100) * 1.1) % (VH + 700) - 120; g.save(); g.translate(VW * .76, y); disc(0, 0, 38, '#ff9d7a'); g.save(); g.clip(); g.fillStyle = '#f27a63'; g.fillRect(-40, -6, 80, 12); g.fillRect(-40, 18, 80, 8); g.restore(); g.rotate(-.3); g.beginPath(); g.ellipse(0, 0, 62, 13, 0, -.35, 3.5); g.lineWidth = 7; g.strokeStyle = '#ffe3a1'; g.stroke(); g.restore(); }
  g.globalAlpha = .55 - night * .42;
  for (let k = 0; k < 6; k++) puff((k * .37 % 1) * VW, (k * 173 + rise * .16) % (VH + 160) - 90, 90 + k * 17 % 60, '#fff', 0);
  g.globalAlpha = 1;
  if (rise * .3 < VH) hill(VH * .66 + rise * .3, 26, 95, .6, '#9ddfa0');
  if (rise * .5 < VH) hill(VH * .74 + rise * .5, 20, 70, 2.4, '#74cf7b');
}
function drawChar(x, y, k = 1, sx = 1, sy = 1, rot = 0, s = sprite) {
  if (!s) return;
  g.save(); g.translate(x, y); g.rotate(rot); g.scale(k * sx, k * sy); g.drawImage(s.im, -s.w / 2, -s.h + s.m, s.w, s.h); g.restore();
}
function drawPlat(q) {
  const y = q.y + (q.dip || 0) * 7, T = G?.lv?.map;
  if (q.k === 'ground') {
    g.fillStyle = T?.land[0] || '#4fb85c'; g.fillRect(-ox - 9, y, VW + 18, 500); g.lineWidth = 5; g.strokeStyle = INK; g.strokeRect(-ox - 9, y, VW + 18, 500);
    for (let i = 0; i < 9; i++) { const fx = -ox + VW * (i + .5) / 9, fy = y + 34 + i * 37 % 60; for (let a = 0; a < 5; a++) disc(fx + Math.cos(a * 1.257) * 5, fy + Math.sin(a * 1.257) * 5, 4, i % 2 ? '#fff' : T?.land[1] || '#ffb3c4'); disc(fx, fy, 3.5, '#ffc928'); }
    return;
  }
  if (q.spring !== undefined) {
    const x = q.x + q.spring, h = q.sprung > 0 ? 30 : 15; q.sprung = (q.sprung || 0) - 1 / 60;
    g.beginPath(); g.moveTo(x - 9, y + 5); for (let i = 1; i < 5; i++) g.lineTo(x + (i % 2 ? 9 : -9), y + 5 - h * i / 4); g.lineWidth = 4; g.strokeStyle = INK; g.stroke();
    g.beginPath(); g.roundRect(x - 17, y - h - 1, 34, 9, 4); g.fillStyle = '#ff5d73'; g.fill(); g.stroke();
  }
  if (q.k === 'weak') {
    g.globalAlpha = q.fall ? clamp(1 - q.fall, 0, 1) : 1; puff(q.x, y - 3, q.w, '#ead7bb');
    g.beginPath(); g.moveTo(q.x - 6, y + 4); g.lineTo(q.x + 3, y + 9); g.lineTo(q.x - 4, y + 14); g.lineTo(q.x + 4, y + 20); g.lineWidth = 3; g.stroke(); g.globalAlpha = 1; return;
  }
  if (T?.plat[0] === 'block') slab(q.x, y, q.w, T.plat[q.vx ? 2 : 1], T.plat[3]); else puff(q.x, y - 3, q.w, T ? T.plat[q.vx ? 2 : 1] : q.vx ? '#bfe6ff' : '#fff');
  disc(q.x - 9, y + 13, 2.6, INK); disc(q.x + 9, y + 13, 2.6, INK); g.beginPath(); g.arc(q.x, y + 14, 4, .3, 2.84); g.lineWidth = 2.4; g.stroke();
}
function drawItem(i) {
  const y = i.y + Math.sin(clock * 3 + i.x) * 3;
  if (i.k === 'star') return starAt(i.x, y, 15);
  if (i.k === 'gift') { g.lineWidth = 4; g.strokeStyle = INK; g.fillStyle = '#ff5d73'; g.beginPath(); g.roundRect(i.x - 19, y - 12, 38, 32, 5); g.fill(); g.stroke(); g.fillStyle = '#ffc928'; g.fillRect(i.x - 5, y - 11, 10, 30); g.fillStyle = '#ff8a9a'; g.beginPath(); g.roundRect(i.x - 23, y - 18, 46, 12, 4); g.fill(); g.stroke(); g.beginPath(); g.ellipse(i.x - 9, y - 25, 9, 6, .5, 0, 6.3); g.ellipse(i.x + 9, y - 25, 9, 6, -.5, 0, 6.3); g.fillStyle = '#ffc928'; g.fill(); g.stroke(); return; }
  if (i.k === 'shield') { disc(i.x, y, 21, '#7fdcff'); g.lineWidth = 4; g.strokeStyle = INK; g.stroke(); g.beginPath(); g.moveTo(i.x, y - 12); g.lineTo(i.x + 11, y - 7); g.quadraticCurveTo(i.x + 10, y + 8, i.x, y + 13); g.quadraticCurveTo(i.x - 10, y + 8, i.x - 11, y - 7); g.closePath(); g.fillStyle = '#fff'; g.fill(); g.lineWidth = 3; g.stroke(); return; }
  rocket(i.x, y);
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
function finishLine(y) { // شريط مربعات بين علمين
  const s = 20; for (let i = 0; i * s < FW; i++) for (const r of [0, 1]) { g.fillStyle = (i + r) % 2 ? '#fff' : INK; g.fillRect(i * s, y - 20 + r * s, s, s); }
  g.lineWidth = 4; g.strokeStyle = INK; g.strokeRect(-4, y - 20, FW + 8, 40);
  for (const x of [24, FW - 24]) { g.beginPath(); g.moveTo(x, y - 20); g.lineTo(x, y - 110); g.lineTo(x + (x < 99 ? 44 : -44), y - 92); g.lineTo(x, y - 74); g.fillStyle = '#ff5d73'; g.fill(); g.stroke(); }
}
function draw() {
  g.lineCap = g.lineJoin = 'round';
  const cam = G ? G.cam : -VH * .72;
  drawSky(cam);
  if (!G) { g.save(); g.translate(ox, VH * .72); drawPlat({ k: 'ground', y: 40 }); g.restore(); return; }
  const p = G.p;
  g.save(); g.translate(ox, -cam);
  if (G.lv && cam < -G.lv.goal * 10 + 200) finishLine(-G.lv.goal * 10);
  G.plats.forEach(drawPlat); G.items.forEach(drawItem); G.foes.forEach(drawFoe);
  if (G.race) drawRivals();
  for (const b of G.bits) { g.globalAlpha = clamp(b.t * 3, 0, 1); disc(b.x, b.y, b.r, b.c); } g.globalAlpha = 1;
  if (!(p.inv > 0 && Math.sin(clock * 30) > .3)) {
    const st = clamp(-p.vy / 6000, -.08, .12), q = p.sq * .2;
    if (p.boost > 0) { rocket(p.x - 24, p.y - 30); rocket(p.x + 24, p.y - 30); }
    drawChar(p.x, p.y + 3, 1, 1 - st + q, 1 + st - q, clamp(p.vx / 2400, -.22, .22));
  }
  if (G.race) tag(p.x, p.y, _('أنت'), G.race.col);
  if (p.shield) { disc(p.x, p.y - 40, 54, '#c9f4ff22'); g.lineWidth = 4; g.strokeStyle = '#d9f8ff'; g.stroke(); }
  g.restore();
  if (ox > 4) for (const s of [0, 1]) { // جدران من الغيوم على الشاشات العريضة
    g.save(); if (s) { g.translate(VW, 0); g.scale(-1, 1); }
    g.beginPath(); g.moveTo(-9, -90); g.lineTo(ox - 14, -90); const o = ((-cam) % 70 + 70) % 70;
    for (let y = -90 + o; y < VH + 90; y += 70) g.arc(ox - 14, y + 35, 36, -1.3, 1.3); g.lineTo(-9, VH + 90); g.closePath();
    g.fillStyle = '#fffaf0'; g.fill(); g.lineWidth = 5; g.strokeStyle = INK; g.stroke(); g.restore();
  }
}

// ===== الواجهة =====
function jumpMode(m) {
  mode = m; $('jump').hidden = m === 'off'; $('jump').classList.toggle('race', !!G?.race && m !== 'off'); $('jPause').hidden = m !== 'pause'; $('over').hidden = m !== 'over'; $('bPause').hidden = m !== 'play';
  if (m === 'off') G = null;
  if (m === 'play') { resize(); lag = 0; } else { keys = {}; aim = null; }
}
function drawHud() {
  $('hM').textContent = meters(); $('hS').textContent = num(G.stars);
  $('hH').innerHTML = Array.from({ length: G.max }, (_, i) => `<svg class="${i < G.hearts ? '' : 'gone'}" viewBox="0 0 24 24"><use href="#heart"/></svg>`).join('');
}
$('bPause').onclick = () => G?.race ? quitRace() : jumpMode('pause');
$('bResume').onclick = () => { audio(); jumpMode('play'); };

const toField = e => e.clientX / S - ox;
cv.addEventListener('pointerdown', e => { audio(); aim = toField(e); try { cv.setPointerCapture(e.pointerId); } catch { } });
cv.addEventListener('pointermove', e => { if (e.pointerType === 'mouse' || e.buttons) aim = toField(e); });
for (const t of ['pointerup', 'pointercancel']) cv.addEventListener(t, e => { if (e.pointerType !== 'mouse') aim = null; });
const KEYS = { ArrowLeft: 'l', KeyA: 'l', ArrowRight: 'r', KeyD: 'r' };
addEventListener('keydown', e => {
  if (KEYS[e.code] && mode === 'play') { keys[KEYS[e.code]] = 1; aim = null; e.preventDefault(); }
  if ((e.code === 'Escape' || e.code === 'KeyP') && !e.repeat) { if (mode === 'play') $('bPause').click(); else if (mode === 'pause') jumpMode('play'); }
});
addEventListener('keyup', e => { if (KEYS[e.code]) keys[KEYS[e.code]] = 0; });
addEventListener('blur', () => { keys = {}; });
document.addEventListener('visibilitychange', () => { if (document.hidden && mode === 'play' && !G.race) jumpMode('pause'); });
addEventListener('contextmenu', e => e.preventDefault());
addEventListener('resize', resize);

let last = 0, lag = 0;
function frame(t) {
  const dt = Math.min(.05, (t - last) / 1000 || 0); last = t;
  if (G?.race) raceTick(dt);
  if (mode === 'play' && !G.race?.hold) { clock += dt; lag += dt; while (lag >= 1 / 120 && mode === 'play') { step(1 / 120); lag -= 1 / 120; } }
  if (mode !== 'off') draw();
  requestAnimationFrame(frame);
}
resize(); requestAnimationFrame(frame);
