// ===== سباق السيارات: طريق بمنعطفات وخط نهاية. وحدك تنافس ثلاثة حيوانات، ومع الأصدقاء تنافسهم =====
// d المسافة وx الموضع عرضًا. ٤٥ وحدة مترًا. نصف عرض الطريق GP.W
const GP = { M: 45, W: 196, F: 300, see: 2600 };
PLAY.gp = {
  start(p) {
    const w = [rr(0, 6), rr(0, 6)], h = G.lv.hard; G.bend = d => { const k = clamp(d / 1500, 0, 1); return k * (Math.sin(d / 1500 + w[0]) * (240 + h * 200) + Math.sin(d / 610 + w[1]) * (34 + h * 46)); };
    Object.assign(p, { d: 0, x: G.race ? (G.race.mine - (G.race.seats.length - 1) / 2) * 96 : 60, v: 0, vx: 0 }); G.road = []; G.next = 1300; G.prizeAt = 4200; G.bots = []; G.place = 0;
    if (!G.race) { const l = CAST.filter(c => c.id !== G.c.id); for (let i = 0; i < 3; i++) { const c = l.splice(Math.floor(G.rand() * l.length), 1)[0], b = { c, x: [-120, -40, 130][i], d: 90 + i * 55, v: 0, k: .955 + i * .02, s: G.rand() * 6, col: COLS[i + 1] }; G.bots.push(b); this.face(c).then(sp => { b.sp = sp; }); } } this.fill();
  },
  sprites: {}, face(c) { return this.sprites[c.id] ||= spriteOf(c, {}).catch(() => null); },
  top: () => 800 + hardNow() * 260,
  fill() {
    const h = hardNow(); while (G.next < G.p.d + GP.see) {
      const z = G.next, xs = [-125, 0, 125].sort(() => 0), a = Math.floor(G.rand() * 3), x = xs[a], r = G.rand(), add = (k, x, dz = 0) => G.road.push({ k, x, z: z + dz });
      if (z > G.prizeAt) { add(G.rand() < .5 ? 'gift' : 'shield', x); G.prizeAt = z + rr(4000, 6500); } else if (r < .2) add('pad', x); else if (r < .58 + h * .12) { add('oil', x); if (G.rand() < h) add('cone', xs[(a + 1) % 3], 60); } else for (let i = 0; i < 4; i++) add('star', x + (G.rand() - .5) * 10, i * 95);
      G.next += rr(430, 640) - h * 90;
    }
  },
  spin(x) { G.stun = 1; sfx.hit(); burst(x, VH * .8, ['#7a6a9a', '#fff'], 10); if (G.shield) { G.shield = false; G.stun = 0; toast(_('حماك الدرع!')); } else if (G.lv.free) { G.hearts--; drawHud(); if (G.hearts <= 0) G.dead = true; } },
  // الأزرار: اليسار واليمين في جهة الشاشة اليسرى، والأمام والخلف في اليمنى. كل نصف يستجيب كله، فلا يحتاج الإصبع إلى دقة
  btns: () => [['l', 54, VH - 74], ['r', 146, VH - 74], ['u', VW - 60, VH - 166], ['d', VW - 60, VH - 70]],
  held() { const h = { l: !!keys.l, r: !!keys.r, u: !!keys.u, d: !!keys.d }; for (const f of fingers.values()) h[f.x < VW / 2 ? f.x < 100 ? 'l' : 'r' : f.y < VH - 118 ? 'u' : 'd'] = true; return h; },
  step(dt, p) {
    const B = G.btn = this.held(), dir = B.r - B.l; G.gas = B.u && !B.d; const max = this.top() * (G.stun > 0 ? .42 : 1) * (Math.abs(p.x) > GP.W - 26 ? .6 : 1) * (G.boost > 0 ? 1.55 : 1);
    if (G.boost > 0 || G.gas || p.v > max) p.v += (max - p.v) * Math.min(1, dt * (max > p.v ? 1.35 + (G.boost > 0 ? 3 : 0) : 3.2)); else if (B.d) p.v = Math.max(-190, p.v - (p.v > 0 ? 950 : 320) * dt); else p.v -= Math.sign(p.v) * Math.min(Math.abs(p.v), 230 * dt); if (p.d <= 0 && p.v < 0) p.v = 0; const bend = (G.bend(p.d + 60) - 2 * G.bend(p.d) + G.bend(p.d - 60)) / 3600; p.vx += (dir * 430 * Math.min(1, Math.abs(p.v) / 260) - p.vx) * Math.min(1, dt * (G.T.slip ? 5 : 11)); p.x = clamp(p.x + (p.vx - bend * p.v * p.v * .62) * dt, -GP.W - 40, GP.W + 40); p.d += p.v * dt; G.aux = p.x; p.dir = dir;
    for (const o of G.road) {
      const dz = o.z - p.d; if (dz > 60) break; if (o.gone || dz < -34) continue; const dx = Math.abs(o.x - p.x), X = VW / 2 + p.x * .75; if (dx > (o.k === 'star' && G.pow.magnet ? 150 : o.k === 'pad' ? 62 : 54)) continue; o.gone = o.k !== 'pad';
      if (o.k === 'pad') { if (!o.hit) { o.hit = true; G.boost = 1.1; sfx.rocket(); } } else if (o.k === 'oil' || o.k === 'cone') { if (G.boost <= 0) { this.spin(X); p.v *= .75; } else sfx.bump(); } else take(o.k, X, VH * .74);
    }
    for (const b of G.bots) { // المنافسون: سرعاتهم متقاربة، ومن يسبق كثيرًا يهدأ قليلًا
      const gap = (b.d - p.d) / GP.M, want = this.top() * (b.k + G.lv.hard * .05 + Math.sin(G.t * .7 + b.s) * .07 + (gap > 14 ? -.1 : gap < -16 ? .07 : 0)) * (b.slow > 0 ? .5 : 1); b.slow = Math.max(0, (b.slow || 0) - dt); b.v += (want - b.v) * Math.min(1, dt * 1.3); b.d += b.v * dt;
      const block = G.road.find(o => (o.k === 'oil' || o.k === 'cone') && !o.gone && o.z > b.d && o.z < b.d + 420 && Math.abs(o.x - b.x) < 75); b.to = block ? (block.x > 0 ? -60 : 60) + Math.sin(b.s) * 60 : Math.sin(G.t * .5 + b.s) * 120; b.x += clamp(b.to - b.x, -170 * dt, 170 * dt);
      if (Math.abs(b.d - p.d) < 74 && Math.abs(b.x - p.x) < 74) { const s = Math.sign(p.x - b.x) || 1; p.x += s * 190 * dt; b.x -= s * 190 * dt; if (!b.hit) { b.hit = 1; sfx.bump(); if (G.boost > 0) { b.slow = 1.2; burst(VW / 2, VH * .7, '#ffc928', 10); } else if (b.d > p.d) p.v *= .88; } } else if (Math.abs(b.d - p.d) > 130) b.hit = 0;
    }
    while (G.road[0]?.z < p.d - 200) G.road.shift(); this.fill(); const pl = 1 + G.bots.filter(b => b.d > p.d).length; if (G.pos && pl < G.pos) sfx.star(); G.pos = pl; progress(p.d / GP.M); if (G.won) G.place = pl;
  },
  kart(col, sp, lean = 0) { // سيارة من الخلف وسائقها
    disc(0, 0, 0); g.beginPath(); g.ellipse(0, 3, 62, 11, 0, 0, 6.3); g.fillStyle = '#00000040'; g.fill(); g.save(); g.rotate(lean * .05); drawChar(lean * 4, -18, .86, 1, 1, lean * .08, sp); shape(() => { g.moveTo(-44, -10); g.lineTo(-38, -38); g.quadraticCurveTo(0, -46, 38, -38); g.lineTo(44, -10); g.closePath(); }, col, 4.5); shape(() => g.roundRect(-50, -56, 100, 11, 5), col, 4);
    for (const x of [-38, 38]) { shape(() => g.rect(x * .9 - 3, -46, 6, 9), '#fff', 2.5); } for (const x of [-52, 52]) shape(() => g.roundRect(x - 12, -34, 24, 38, 9), '#3a3340', 4.5); shape(() => g.roundRect(-18, -30, 36, 15, 5), '#fffaf0', 3); for (const x of [-29, 29]) { disc(x, -24, 5.5, '#ffe08a'); g.lineWidth = 2.5; g.stroke(); } g.restore();
  },
  draw(p, T) {
    const hy = VH * .38, by = VH * .82, slope = (G.bend(p.d + 40) - G.bend(p.d)) / 40, b0 = G.bend(p.d), at = z => { const s = GP.F / Math.max(40, z + GP.F), c = z > 0 ? G.bend(p.d + z) - b0 - slope * z : 0; return { s, y: hy + (by - hy) * s, x: X => VW / 2 - p.x * .25 * s + (X - p.x * .0 + c) * s }; };
    drawBack(T, 600 + b0 * 1.4 + p.d * .02, hy - 6, clamp(G.top / (G.lv.free ? 1500 : G.goal), 0, 1)); g.fillStyle = T.land[0]; g.fillRect(0, hy, VW, VH - hy);
    const light = mix(T.land[0], '#ffffff', .16), road = '#59606f', seg = 110, zs = []; for (let z = GP.see; z > -260; z -= seg) zs.push(z - p.d % seg);
    for (let i = 0; i < zs.length - 1; i++) { const a = at(zs[i]), b = at(zs[i + 1]), odd = Math.round((zs[i] + p.d) / seg) % 2, q = (l, r, c) => { g.beginPath(); g.moveTo(a.x(l), a.y); g.lineTo(a.x(r), a.y); g.lineTo(b.x(r), b.y + 1); g.lineTo(b.x(l), b.y + 1); g.fillStyle = c; g.fill(); }; if (odd) { g.fillStyle = light; g.fillRect(0, a.y, VW, b.y - a.y + 1); } q(-GP.W - 22, GP.W + 22, odd ? '#ff5d73' : '#fff'); q(-GP.W, GP.W, odd ? road : '#535a69'); if (odd) for (const x of [-64, 64]) q(x - 4, x + 4, '#ffffffd0'); }
    const L = [], push = (z, X, f) => { if (z > -150 && z < GP.see - 150) L.push({ z, X, f }); };
    for (let i = Math.floor((p.d + GP.see) / 260); i * 260 > p.d - 150; i--) for (const s of [-1, 1]) push(i * 260 - p.d, s * (GP.W + 110 + i * 37 % 70), () => { g.scale(1.5, 1.5); DECO[T.deco]((i + (s > 0 ? 4 : 0)) % 9); });
    for (const o of G.road) if (!o.gone) push(o.z - p.d, o.x, () => this.thing(o)); if (!G.lv.free) push(G.goal * GP.M - p.d, 0, () => flags(-GP.W - 12, GP.W + 12, 0, 230));
    for (const b of G.bots) push(b.d - p.d, b.x, () => { this.kart(b.col, b.sp, clamp((b.to - b.x) / 60, -1, 1)); }); rivals((o, n) => push(o.d * GP.M - p.d, o.x, () => { g.globalAlpha = .8; this.kart(o.col, o.sp); g.globalAlpha = 1; tag(0, 6, n, o.col); }));
    L.push({ z: 0, X: p.x, f: () => { if (G.boost > 0) for (const x of [-26, 26]) { g.beginPath(); g.moveTo(x - 9, -6); g.lineTo(x, 22 + Math.random() * 18); g.lineTo(x + 9, -6); g.fillStyle = '#ffb02e'; g.fill(); } const spin = G.stun > 0 && !G.boost ? Math.sin(G.stun * 14) * .3 : 0; g.rotate(spin); this.kart(G.race?.col || '#ff5d73', sprite, p.dir || 0); if (G.race) tag(0, 6, _('أنت'), G.race.col); if (G.shield) { disc(0, -44, 70, '#c9f4ff33'); g.lineWidth = 4; g.strokeStyle = '#d9f8ff'; g.stroke(); } } });
    for (const o of L.sort((a, b) => b.z - a.z)) { const a = at(o.z); g.save(); g.translate(a.x(o.X), a.y); g.scale(a.s, a.s); o.f(); g.restore(); } drawBits();
    if (G.bots.length && !G.lv.free) { const s = `${num(G.pos || 4)}/${num(4)}`; g.font = '800 54px "Baloo Bhaijaan 2",sans-serif'; g.textAlign = 'center'; g.lineWidth = 10; g.strokeStyle = INK; g.strokeText(s, VW - 62, VH * .27); g.fillStyle = G.pos === 1 ? '#ffc928' : '#fff'; g.fillText(s, VW - 62, VH * .27); }
    for (const [k, x, y] of this.btns()) { const on = G.btn?.[k], a = { l: Math.PI, r: 0, u: -Math.PI / 2, d: Math.PI / 2 }[k]; g.save(); g.translate(x, y + (on ? 4 : 0)); g.globalAlpha = on ? 1 : .82; shape(() => g.arc(0, 0, 41, 0, 6.3), k === 'u' ? '#5cc46a' : k === 'd' ? '#ff8a76' : on ? '#ffc928' : '#fffaf0', 5); g.rotate(a); g.beginPath(); g.moveTo(-8, -15); g.lineTo(10, 0); g.lineTo(-8, 15); g.lineWidth = 9; g.strokeStyle = k === 'u' || k === 'd' ? '#fff' : INK; g.stroke(); g.restore(); }
  },
  thing(o) {
    if (o.k === 'oil') { shape(() => g.ellipse(0, 0, 58, 17, 0, 0, 6.3), '#3c3450', 4); g.beginPath(); g.ellipse(-14, -4, 18, 4, 0, 0, 6.3); g.fillStyle = '#9a86d8'; g.fill(); return; }
    if (o.k === 'cone') { shape(() => g.roundRect(-30, -8, 60, 11, 4), '#ff8a2b', 4); shape(() => poly([[-20, -8], [-6, -66], [6, -66], [20, -8]]), '#ff8a2b', 4); shape(() => poly([[-14, -32], [-10, -48], [10, -48], [14, -32]]), '#fff', 3); return; }
    if (o.k === 'pad') { shape(() => poly([[-62, 12], [-50, -16], [50, -16], [62, 12]]), '#35b6f0', 4); g.beginPath(); for (const y of [-6, 6]) { g.moveTo(-24, y + 5); g.lineTo(0, y - 6); g.lineTo(24, y + 5); } g.lineWidth = 6; g.strokeStyle = '#fff'; g.stroke(); return; } g.scale(1.5, 1.5); drawItem({ k: o.k, x: 0, y: -24 });
  },
};
