// ===== معركة الثلج: ساحة يمشي فيها اللاعبون بحرية، يجمعون الثلج ويرمونه، ويتدحرجون، ويبنون رجال ثلج. الرسم في g-snow-draw.js =====
// الساحة ٤٠٠ × ٥٢٠ وحدة عند الجميع مهما كانت الشاشة. لاعبان: واحد ضد واحد، ثلاثة: الكل ضد الكل، أربعة: فريقان
// كل ما يحدث يصل إلى الآخرين برقم الرمية (hitSend): ١٠–٨٩ زاوية رمية، ٤ إصابة، ٥ دحرجة، ٦ طبقة من رجل الثلج، ٧ رجل ثلج جديد، ٨ التقطتُ الكرة العملاقة
// من رمى الكرة هو من يحكم بالإصابة، فلا يختلف جهازان على النقطة
const SNOW = { W: 400, H: 520, V: 345, LIFE: .92, HIT: 25, MAX: 5, MAN: 3, FREE: 90, DIRS: 80 };
PLAY.snow = {
  start(p) {
    const R = G.race, n = R ? R.seats.length : G.lv.free || G.lv.k % 2 === 0 ? 4 : 2, home = t => n === 3 ? [[70, 440], [330, 440], [200, 80]][t] : null, seat = s => { const t = n === 3 ? s : s % 2, h = home(t) || [n === 2 ? 200 : s < 2 ? 130 : 270, t ? 80 : 440]; return { seat: s, t, x: h[0], y: h[1], hx: 0, hy: t ? 1 : -1, vx: 0, vy: 0, n: 3, sc: 0, cd: 0, st: 0, iv: 0, sl: 0, sr: 0, th: 0, work: 0, big: false, step: 0 }; };
    G.teams = n === 3 ? 3 : 2; G.ppl = []; G.balls = []; G.men = []; G.float = []; G.feet = []; G.q = []; G.qt = 0; G.bigAt = 11; G.gift = null; G.top = 0; if (R) G.goal = Infinity;
    for (let s = 0; s < n; s++) {
      const f = seat(s); if (R ? s === R.mine : s === 0) { Object.assign(p, f, { c: G.c }); G.ppl.push(p); continue; }
      if (R) { f.net = R.others.get(R.seats[s]); if (!f.net) continue; f.c = byId[f.net.a]; f.sp = f.net.sp; } else { f.bot = { cd: 1 + s * .5, go: 0, x: f.x, y: f.y, build: 9 + s * 5, make: 0 }; const l = CAST.filter(c => !G.ppl.some(o => o.c.id === c.id) && c.id !== G.c.id); f.c = l[Math.floor(G.rand() * l.length)]; PLAY.gp.face(f.c).then(sp => { f.sp = sp; }); }
      G.ppl.push(f);
    }
    G.rocks = []; for (let i = 0; i < 30 && G.rocks.length < 5; i++) { const x = rr(60, 340), y = rr(150, 370), r = rr(17, 24); if (G.rocks.every(o => Math.hypot(o.x - x, o.y - y) > 95)) G.rocks.push({ x, y, r, k: G.rocks.length % 2 }); } G.ice = { x: rr(130, 270), y: rr(210, 310), a: rr(70, 95), b: rr(38, 52) };
    G.say = 2.6; G.sign = n === 4 ? _('فريق ضد فريق!') : n === 3 ? _('كل لاعب ضد الجميع!') : _('واحد ضد واحد!'); this.aux(p);
  },
  aux(p) { G.aux = p.x * 5 - 1000; G.auy = Math.round(p.y); },
  col: f => G.teams === 3 ? COLS[f.seat] : f.t === G.p.t ? COLS[1] : COLS[0], // فريقي أزرق دائمًا والخصم أحمر
  total(t) { let s = 0; for (const f of G.ppl) if (f.t === t) s += f.net ? f.net.h || 0 : f.sc; return s; },
  mates: (a, b) => a.t === b.t,
  score(f, n) {
    f.sc += n; G.float.push({ x: f.x, y: f.y - 78, s: '+' + num(n), t: 1, c: this.col(f) }); if (f === G.p) { G.stars += n; drawHud(); sfx.star(); }
    if (G.race) return f === G.p && progress(f.sc); if (f.t === G.p.t) { G.hearts = G.max - (this.total(1) < G.goal * .4 ? 0 : this.total(1) < G.goal * .75 ? 1 : 2); progress(this.total(G.p.t)); } else if (this.total(f.t) >= G.goal) G.dead = true;
  },
  tell(kind, seat = 9) { if (G.race) G.q.push([kind, seat]); },
  flush(dt) { G.qt -= dt; if (G.q.length && G.qt <= 0) { const [k, s] = G.q.shift(), R = G.race; R.hits++; R.shot = R.hits * 1000 + k * 10 + s; G.qt = .09; R.send?.(); } }, // حدث واحد في كل رسالة، فلا يضيع شيء
  hear(o, kind, seat) {
    const f = G.ppl.find(f => f.net === o); if (!f) return; f.x = clamp((o.tx + 1000) / 5, 0, SNOW.W); f.y = clamp(o.f, 0, SNOW.H);
    if (kind >= 10) this.fly(f, (kind - 10) / SNOW.DIRS * 6.2832); else if (kind === 4) { const to = G.ppl.find(x => x.seat === seat); if (to) this.struck(to, f); } else if (kind === 5) f.sl = .42; else if (kind === 6 || kind === 7) this.pile(f, kind === 7); else if (kind === 8) { f.big = true; G.gift = null; }
  },
  // ----- الأفعال -----
  foe(f) { let b = null, d = 1e9; for (const o of G.ppl) if (!this.mates(o, f)) { const q = Math.hypot(o.x - f.x, o.y - f.y); if (q < d) { d = q; b = o; } } return [b, d]; },
  toss(f, off = 0) { // نحو أقرب خصم، وإن كان بعيدًا فإلى حيث ينظر اللاعب
    if (f.cd > 0 || f.st > 0 || f.sl > 0) return; if (!f.n && !f.big) { if (f === G.p && !(G.hint > G.t)) { G.hint = G.t + 3; toast(_('لا كرات معك! اجمع الثلج أولًا.')); } return; } f.cd = .38;
    const [o, d] = this.foe(f), m = G.men.find(m => m.t !== f.t && m.full && Math.hypot(m.x - f.x, m.y - f.y) < Math.min(d, 200) - 30), to = m || (d < 340 ? o : null), a = to ? Math.atan2(to.y - f.y, to.x - f.x) + off : Math.atan2(f.hy, f.hx), i = ((Math.round(a / 6.2832 * SNOW.DIRS) % SNOW.DIRS) + SNOW.DIRS) % SNOW.DIRS; if (f === G.p) this.tell(10 + i); this.fly(f, i / SNOW.DIRS * 6.2832);
  },
  fly(f, a) { const c = Math.cos(a), s = Math.sin(a), big = f.big; f.big = false; if (!big) f.n = Math.max(0, f.n - 1); f.th = .22; f.hx = c; f.hy = s; G.balls.push({ x: f.x + c * 16, y: f.y + s * 16, vx: c * SNOW.V, vy: s * SNOW.V, t: 0, f, big }); if (f === G.p || !f.bot) snd('throw', .55, big ? .7 : 1) || tone(260, 620, .11, 'sine', .08); },
  roll(f) { if (f.sr > 0 || f.sl > 0 || f.st > 0) return; f.sl = .42; f.sr = 1.3; const d = Math.hypot(f.vx, f.vy); if (d > 30) { f.hx = f.vx / d; f.hy = f.vy / d; } f.work = 0; if (f === G.p) { this.tell(5); snd('throw', .4, .6) || tone(500, 180, .3, 'sine', .08); } },
  pile(f, fresh) { // طبقة جديدة في رجل الثلج. موضعه من موضع صاحبه، فيتفق الجميع عليه
    let m = G.men.find(m => m.f === f && !m.full); if (fresh || !m) { G.men = G.men.filter(x => x !== m); const mine = G.men.filter(x => x.f === f); if (mine.length >= SNOW.MAN) G.men = G.men.filter(x => x !== mine[0]); m = { f, t: f.t, x: Math.round(clamp(f.x, 24, SNOW.W - 24)), y: Math.round(f.y > 60 ? f.y - 34 : f.y + 34), k: 0, hp: 3, pop: 0, full: false }; G.men.push(m); }
    m.k++; m.pop = 1; if (m.k === 3) { m.full = true; if (!f.net) this.score(f, 3); if (f === G.p) { sfx.friend(); toast(_('بنيت رجل ثلج! ٣ نقاط')); } } else if (f === G.p) snd('roll', .6) || sfx.pop();
  },
  build(f, dt) { // ثلاث طبقات، كل طبقة بكرة ثلج
    if (f.st > 0 || f.sl > 0) return; if (!f.n) { if (f === G.p && !(G.hint > G.t)) { G.hint = G.t + 3; toast(_('لا كرات معك! اجمع الثلج أولًا.')); } return; } f.work += dt; f.busy = 'build'; if (f.work < .7) return; f.work = 0; f.n--; const m = G.men.find(m => m.f === f && !m.full), fresh = !m || Math.hypot(m.x - f.x, m.y - f.y) > 62; if (f === G.p) this.tell(fresh ? 7 : 6); this.pile(f, fresh);
  },
  scoop(f, dt) { if (f.st > 0 || f.sl > 0 || f.n >= SNOW.MAX) return; f.busy = 'scoop'; f.work += dt; if (f.work < .3) return; f.work = 0; f.n++; if (f === G.p) { snd('scoop', .5, 1 + f.n * .04) || tone(340 + f.n * 70, 420 + f.n * 70, .07, 'triangle', .1); } this.puff(f.x, f.y, 5); },
  puff(x, y, n = 8) { const [X, Y] = this.at(x, y); burst(X, Y - 10, ['#ffffff', '#d3ebfb'], n, 130); },
  struck(o, by, big) { // أصيب o
    o.iv = 1.2; o.st = .6; o.work = 0; const d = Math.hypot(o.x - by.x, o.y - by.y) || 1; if (!o.net) { o.vx = (o.x - by.x) / d * (big ? 420 : 240); o.vy = (o.y - by.y) / d * (big ? 420 : 240); } this.puff(o.x, o.y - 30, 16); if (o === G.p) { snd('snowhit', .9) || sfx.crack(); sfx.hit(); G.shake = .3; } else if (by === G.p) snd('snowhit', .8) || sfx.crack();
  },
  // ----- الحركة -----
  move(f, dt) {
    if (f.sl > 0) { f.x += f.hx * 330 * dt; f.y += f.hy * 330 * dt; } else { f.x += f.vx * dt; f.y += f.vy * dt; } for (const o of [...G.rocks, ...G.men]) { const r = (o.r || 16) + 13, d = Math.hypot(f.x - o.x, f.y - o.y); if (d < r && !(o.f === f && !o.full)) { const q = d || 1; f.x = o.x + (f.x - o.x) / q * r; f.y = o.y + (f.y - o.y) / q * r; } }
    f.x = clamp(f.x, 25, SNOW.W - 25); f.y = clamp(f.y, 24, SNOW.H - 6);
  },
  walk(f, ax, ay, v, dt) { const i = G.ice, ice = ((f.x - i.x) / i.a) ** 2 + ((f.y - i.y) / i.b) ** 2 < 1, k = Math.min(1, dt * (f.st > 0 ? 4 : ice ? 1.8 : 12)); if (f.st > 0) ax = ay = 0; f.vx += (ax * v - f.vx) * k; f.vy += (ay * v - f.vy) * k; if ((ax || ay) && f.sl <= 0) { const d = Math.hypot(ax, ay); f.hx = ax / d; f.hy = ay / d; } },
  step(dt, p) {
    G.shake = Math.max(0, (G.shake || 0) - dt); G.say -= dt; if (G.race) G.ppl = G.ppl.filter(f => !f.net || [...G.race.others.values()].includes(f.net));
    for (const f of G.ppl) { for (const k of ['cd', 'st', 'iv', 'sl', 'sr', 'th']) f[k] = Math.max(0, f[k] - dt); f.busy = ''; const x = f.x, y = f.y; if (f === p) this.me(p, dt); else if (f.net) { if (f.net.tx !== undefined) { const k = 1 - Math.exp(-dt * 13); f.x += (clamp((f.net.tx + 1000) / 5, 0, SNOW.W) - f.x) * k; f.y += (clamp(f.net.f || 0, 0, SNOW.H) - f.y) * k; } } else this.think(f, dt); const d = Math.hypot(f.x - x, f.y - y); f.go = d / dt; f.step += d; f.trail = (f.trail || 0) + d; if (f.trail > 17) { f.trail = 0; f.foot = !f.foot; G.feet.push([f.x + (f.foot ? 5 : -5), f.y]); if (G.feet.length > 90) G.feet.shift(); } }
    this.aux(p); for (const b of G.balls) this.ball(b, dt); G.balls = G.balls.filter(b => !b.gone); G.men = G.men.filter(m => m.hp > 0); for (const m of G.men) m.pop = Math.max(0, m.pop - dt * 4); for (const o of G.float) { o.t -= dt; o.y -= 34 * dt; } G.float = G.float.filter(o => o.t > 0);
    if (!G.gift && G.t > G.bigAt) { G.gift = { x: rr(50, 350), y: rr(170, 350) }; G.bigAt = G.t + 15; } if (G.gift) for (const f of G.ppl) if (!f.net && G.gift && Math.hypot(f.x - G.gift.x, f.y - G.gift.y) < 32) { G.gift = null; f.big = true; if (f === p) { this.tell(8); sfx.friend(); toast(_('معك كرة عملاقة! ارمها الآن')); } }
    this.flush(dt); if (G.lv.free && G.t > SNOW.FREE) G.dead = true;
  },
  me(p, dt) {
    const h = this.held(), b = h.b; if (b.scoop) this.scoop(p, dt); else if (b.build) this.build(p, dt); if (!p.busy) p.work = 0; if (b.toss) this.toss(p); this.walk(p, p.busy ? 0 : h.x, p.busy ? 0 : h.y, 158, dt); this.move(p, dt);
  },
  think(f, dt) { // منافس آلي، أو زميل في فريقي
    const B = f.bot, h = f.t === G.p.t ? .3 : hardNow(), [o, d] = this.foe(f); if (!o) return; B.cd -= dt; B.build -= dt; B.go -= dt;
    if (f.st <= 0 && f.sr <= 0) { const b = G.balls.find(b => b.f.t !== f.t && !b.saw?.has(f) && Math.hypot(b.x - f.x, b.y - f.y) < 95); if (b) { (b.saw ||= new Set()).add(f); if (Math.random() < .1 + h * .5) { const s = Math.random() < .5 ? 1 : -1; f.vx = -b.vy * s; f.vy = b.vx * s; this.roll(f); } } }
    if (B.make > 0) { B.make -= dt; this.build(f, dt); this.walk(f, 0, 0, 0, dt); if (!f.n || G.men.find(m => m.f === f && m.k === 3 && m.pop > .9)) B.make = 0; return this.move(f, dt); }
    if (!f.n || B.fill) { B.fill = f.n < 3; this.scoop(f, dt * (.45 + h * .4)); this.walk(f, 0, 0, 0, dt); return this.move(f, dt); }
    if (B.build < 0 && d > 150 && f.n >= 3) { B.build = 26 - h * 8 + Math.random() * 8; B.make = 3; f.work = 0; return; }
    if (B.go < 0) { B.go = .6 + Math.random() * .9; const far = d > 240, a = Math.atan2(o.y - f.y, o.x - f.x) + (far ? (Math.random() - .5) : (Math.random() < .5 ? 1.7 : -1.7) + (d < 110 ? 1 : 0)); const g = G.gift && Math.random() < .25 + h * .4 ? Math.atan2(G.gift.y - f.y, G.gift.x - f.x) : a; B.x = Math.cos(g); B.y = Math.sin(g); }
    if (B.cd < 0 && d < 285) { B.cd = 2.2 - h * 1.25 + Math.random() * .7; this.toss(f, (Math.random() - .5) * (1 - h) * .9); } this.walk(f, B.x, B.y, 88 + h * 62, dt); this.move(f, dt);
  },
  ball(b, dt) {
    b.t += dt; b.x += b.vx * dt; b.y += b.vy * dt; const R = SNOW.HIT + (b.big ? 20 : 0), out = () => { b.gone = true; this.puff(b.x, b.y - 18, b.big ? 18 : 7); }; if (b.t > SNOW.LIFE) return out();
    for (const r of G.rocks) if (!b.big && Math.hypot(b.x - r.x, b.y - r.y) < r.r + 4) return out();
    for (const m of G.men) if (m.t !== b.f.t && m.hp > 0 && Math.hypot(b.x - m.x, b.y - m.y) < 20 + (b.big ? 14 : 0)) { m.hp -= b.big ? 3 : 1; m.pop = 1; if (m.hp <= 0) { this.puff(m.x, m.y - 24, 26); snd('splat', .5) || sfx.crack(); if (m.full && !b.f.net) this.score(b.f, 2); } return out(); }
    for (const o of G.ppl) if (o.t !== b.f.t && o.sl <= 0 && o.iv <= 0 && Math.hypot(b.x - o.x, b.y - o.y) < R) { if (!b.f.net) { this.struck(o, b.f, b.big); if (b.f === G.p) this.tell(4, o.seat); this.score(b.f, b.big ? 3 : 1); } return out(); }
  },
  // ----- الأزرار: عصا الحركة في أي مكان من اليسار، والأفعال في اليمين -----
  btns() { const k = PLAY.gp.big(); return [['toss', VW - 60 * k, VH - 70 * k, 44 * k], ['scoop', VW - 150 * k, VH - 54 * k, 35 * k], ['build', VW - 132 * k, VH - 134 * k, 33 * k], ['roll', VW - 46 * k, VH - 160 * k, 31 * k]].map(([n, x, y, r]) => [n, ...padAt('snow', n, x, y, r)]); }, stick() { const k = PLAY.gp.big(); return padAt('snow', 'stick', 78 * k, VH - 84 * k, 46 * k); }, pads0() { return [...this.btns(), ['stick', ...this.stick()]]; },
  down(x, y, f) { const b = this.btns().find(([, a, c, r]) => Math.hypot(x - a, y - c) < r + 7); if (!b) return; f.b = b[0]; if (f.b === 'roll') this.roll(G.p); },
  key(k) { if (k === 'x') this.roll(G.p); },
  held() {
    const b = { scoop: !!keys.f, build: !!keys.q, toss: !!keys.e }; let x = (keys.r || 0) - (keys.l || 0), y = (keys.d || 0) - (keys.u || 0); for (const f of fingers.values()) if (f.b) b[f.b] = true; else { const dx = f.x - f.x0, dy = f.y - f.y0, d = Math.hypot(dx, dy); if (d > 60) { f.x0 = f.x - dx / d * 60; f.y0 = f.y - dy / d * 60; } if (d > 9) { x = dx / Math.max(d, 38); y = dy / Math.max(d, 38); } }
    const d = Math.hypot(x, y); if (d > 1) { x /= d; y /= d; } return { x, y, b };
  },
};
// النتيجة مع الأصدقاء: نقاط الفريق معًا، فيفوز الزميلان معًا
function snowRank(rank, team) { const sum = {}; for (const p of rank) sum[team[p.i]] = (sum[team[p.i]] || 0) + p.h; const T = p => sum[team[p.i]]; return rank.map(p => ({ ...p, f: 0, r: 1 + Object.values(sum).filter(s => s > T(p)).length })).sort((a, b) => T(b) - T(a) || team[a.i] - team[b.i] || b.h - a.h); }
