// ===== سباق الجري: ثلاثة طرق، نبدّل بينها ونقفز فوق الحواجز =====
// الأشياء في G.run: {z المسافة، x موضعها عرضًا، k نوعها، h ارتفاعها}. ٤٥ وحدة مترًا
const RUN = { M: 45, LANE: 108, F: 300, see: 2300 };
PLAY.run = {
  start(p) { Object.assign(p, { lane: 1, x: 0, y: 0, vy: 0, d: 0 }); G.run = []; G.next = 1000; G.prizeAt = 3200; this.fill(); },
  // صف جديد من العوائق، ويبقى فيه دائمًا طريق يمر منه اللاعب
  fill() {
    const h = hardNow(), T = G.T, L = RUN.LANE;
    while (G.next < G.p.d + RUN.see) {
      const z = G.next, lanes = [0, 1, 2].sort((a, b) => a - b); for (let i = 2; i > 0; i--) { const j = Math.floor(G.rand() * (i + 1)); [lanes[i], lanes[j]] = [lanes[j], lanes[i]]; } const at = l => (l - 1) * L, add = (k, l, dz = 0, y = 0) => G.run.push({ k, x: at(l), z: z + dz, h: y });
      if (G.rand() < (.05 + h * .12) * (T.foe || 1)) G.run.push({ k: 'foe', x: 0, z, h: 0, s: G.rand() * 6 }); // غيمة غاضبة تتمايل بين الطرق
      else {
        const n = G.rand() < .25 + h * .6 ? 2 : 1; for (let i = 0; i < n; i++) add(G.rand() < .55 ? 'block' : 'bar', lanes[i]); if (n === 2 && G.rand() < h * .7) add('bar', lanes[2]);
        if (G.rand() < .6 * (T.star || 1)) { const bar = G.run.at(-1).k === 'bar' && n === 1; for (let i = 0; i < 3; i++) add('star', bar ? lanes[0] : lanes[2], bar ? (i - 1) * 85 : 110 + i * 60, bar ? 95 - Math.abs(i - 1) * 22 : 0); }
      }
      if (z > G.prizeAt) { add(prize(), lanes[2], -150); G.prizeAt = z + rr(3200, 5200); }
      G.next += rr(400, 500) + h * 50;
    }
  },
  go(d) { const l = clamp(G.p.lane + d, 0, 2); if (l !== G.p.lane) { G.p.lane = l; snd('throw', .3, 1.2) || tone(420, 560, .07, 'sine', .06); } },
  hop() { if (G.p.y <= 0) { G.p.vy = 790; sfx.jump(); } },
  step(dt, p) {
    const h = hardNow(), v = (430 + h * 290) * (G.stun > 0 ? .4 : 1) * (G.boost > 0 ? 1.8 : 1); p.d += v * dt; p.x += (((p.lane - 1) * RUN.LANE) - p.x) * Math.min(1, dt * (G.T.slip ? 9 : 15)); G.aux = p.x;
    if (p.y > 0 || p.vy > 0) { p.vy -= 2300 * (G.T.grav || 1) * dt; p.y = Math.max(0, p.y + p.vy * dt); if (!p.y) { p.vy = 0; p.sq = 1; } } p.sq = Math.max(0, (p.sq || 0) - dt * 5);
    for (const o of G.run) {
      const dz = o.z - p.d; if (dz > 400) break; if (o.k === 'foe') o.x = Math.sin(dz / 260 + o.s) * RUN.LANE; if (dz > 34 || dz < -34 || o.gone) continue; const dx = Math.abs(o.x - p.x), Y = VH * .8;
      if (o.k === 'block' || o.k === 'bar' || o.k === 'foe') { if (dx < 60 && (o.k !== 'bar' || p.y < 34)) { o.gone = true; if (G.boost > 0) { sfx.pop(); burst(VW / 2 + p.x, Y - 50, [G.T.plat[2], '#fff'], 14); } else hurt(VW / 2 + p.x, Y - 50); } }
      else if (dx < (o.k === 'star' && G.pow.magnet ? 170 : 56) && (Math.abs(o.h - p.y) < 75 || G.pow.magnet)) { o.gone = true; take(o.k, VW / 2 + p.x, Y - 50 - p.y); }
    }
    while (G.run[0]?.z < p.d - 260) G.run.shift(); this.fill(); progress(p.d / RUN.M);
  },
  down() { }, move(x, y, f) { if (!f || f.done) return; const dx = x - f.x0, dy = y - f.y0; if (Math.abs(dx) > (f.used ? 95 : 24) && Math.abs(dx) > Math.abs(dy)) { f.x0 = x; f.y0 = y; f.used = true; this.go(Math.sign(dx)); } else if (dy < (f.used ? -70 : -24)) { f.x0 = x; f.y0 = y; f.used = true; this.hop(); } else if (dy > 24) f.y0 = y; },
  up(x, y, f) { if (f.used) return; const at = VW / 2 + G.p.x; if (x < at - 70) this.go(-1); else if (x > at + 70) this.go(1); else this.hop(); }, // لمسة سريعة بلا سحب
  key(k) { if (k === 'l') this.go(-1); if (k === 'r') this.go(1); if (k === 'u') this.hop(); },
  draw(p, T) {
    const hy = VH * .4, by = VH * .8, mid = VW / 2 - p.x * .25, at = z => { const s = RUN.F / Math.max(30, z + RUN.F); return { s, y: hy + (by - hy) * s, x: X => mid + X * s }; }, L = RUN.LANE;
    drawBack(T, 400 + p.x * .5, hy - 8, clamp(G.top / (G.lv.free ? 900 : G.goal), 0, 1)); g.fillStyle = T.land[0]; g.fillRect(0, hy, VW, VH - hy); g.fillStyle = mix(T.land[0], '#ffffff', .12); for (let z = RUN.see - p.d % 220; z > -300; z -= 220) { const a = at(z), b = at(Math.max(-240, z - 110)); if (b.y > a.y) g.fillRect(0, a.y, VW, b.y - a.y); } raceHaze(T, hy);
    const near = at(-150), far = at(RUN.see), road = (a, b, c) => { g.beginPath(); g.moveTo(far.x(a), far.y); g.lineTo(far.x(b), far.y); g.lineTo(near.x(b), near.y); g.lineTo(near.x(a), near.y); g.closePath(); g.fillStyle = c; g.fill(); };
    road(-L * 1.62, L * 1.62, INK); road(-L * 1.56, L * 1.56, parseInt(T.land[0].slice(1, 3), 16) > 225 && T.land[0] > '#e8' ? mix(T.land[0], '#5a7fc4', .24) : mix(T.land[0], '#ffffff', .38)); // الطريق وخطوطه تتحرك مع الجري
    for (let z = -(p.d % 180) - 60; z < RUN.see; z += 180) for (const X of [-L / 2, L / 2]) { const a = at(z), b = at(z + 80); g.beginPath(); g.moveTo(a.x(X - 3), a.y); g.lineTo(a.x(X + 3), a.y); g.lineTo(b.x(X + 3), b.y); g.lineTo(b.x(X - 3), b.y); g.fillStyle = '#ffffffcc'; g.fill(); }
    for (let i = Math.floor((p.d + 1500) / 210); i * 210 > p.d - 120; i--) for (const side of [-1, 1]) { const a = at(i * 210 - p.d); g.save(); g.translate(a.x(side * (L * 2.15 + i * 37 % 60)), a.y); g.scale(a.s * 1.25, a.s * 1.25); const k = i * 2 + (side > 0 ? 1 : 0); if (i % 8 === (side > 0 ? 3 : 7)) { g.translate(side * 60, 0); g.scale(.8, .8); stand(i); } else if (i % 4 === 2) { g.scale(.85, .85); SIDE[2 + k % 2](k); } else DECO[T.deco]((i + (side > 0 ? 4 : 0)) % 9); g.restore(); const c = at(i * 210 + 105 - p.d); if (VW > 500) for (const q of [4, 6.4]) { g.save(); g.translate(c.x(side * (L * q + i * 53 % 90)), c.y); g.scale(c.s * 1.25, c.s * 1.25); DECO[T.deco]((k + q | 0) % 9); g.restore(); } g.save(); g.translate(c.x(side * L * 1.86), c.y); g.scale(c.s, c.s); tuft(k % 12, T); g.restore(); }
    if (!G.lv.free) { const z = G.goal * RUN.M - p.d; if (z < RUN.see && z > -200) { const a = at(z); g.save(); g.translate(a.x(0), a.y); g.scale(a.s, a.s); flags(-L * 1.6, L * 1.6, 0, 210); g.restore(); } }
    const me = () => { // اللاعب في مكانه
      disc(mid + p.x, by + 4, 0); g.beginPath(); g.ellipse(mid + p.x, by + 4, 34 - p.y * .08, 9, 0, 0, 6.3); g.fillStyle = '#00000033'; g.fill(); if (blink()) return; const run = p.y ? 0 : Math.abs(Math.sin(p.d / 38)), q = p.sq * .16;
      if (G.boost > 0) { rocket(mid + p.x - 30, by - 40); rocket(mid + p.x + 30, by - 40); } drawChar(mid + p.x, by + 3 - p.y - run * 8, 1.12, 1 + q, 1 - q + run * .04, clamp(((p.lane - 1) * L - p.x) / 260, -.25, .25) + (p.y ? 0 : Math.sin(p.d / 38) * .06)); bubble(mid + p.x, by - 48 - p.y); if (G.race) tag(mid + p.x, by - p.y, _('أنت'), G.race.col);
    }, L2 = [...G.run.filter(o => !o.gone).map(o => ({ z: o.z - p.d, f: () => this.thing(o, T) , X: o.x }))]; L2.push({ z: 0, me });
    rivals((o, n) => { const z = o.d * RUN.M - p.d; if (z > -120 && z < RUN.see) L2.push({ z: z + .1, X: o.x, f: () => { g.globalAlpha = .75; drawChar(0, 3, 1.05, 1, 1, Math.sin(o.d) * .06, o.sp); g.globalAlpha = 1; tag(0, 0, n, o.col); } }); });
    for (const o of L2.sort((a, b) => b.z - a.z)) { if (o.me) { o.me(); continue; } const a = at(o.z); g.save(); g.translate(a.x(o.X), a.y); g.scale(a.s, a.s); o.f(); g.restore(); }
    drawBits();
  },
  thing(o, T) {
    if (o.k === 'block') return grump(0, 0, 86, 96, T); if (o.k === 'foe') return drawFoe({ x: 0, y: -48, a: clock });
    if (o.k === 'bar') { for (const x of [-38, 38]) shape(() => g.roundRect(x - 5, -44, 10, 46, 3), '#fff', 3.5); shape(() => g.roundRect(-46, -46, 92, 20, 6), '#fff', 4); g.save(); g.beginPath(); g.roundRect(-46, -46, 92, 20, 6); g.clip(); for (let i = -3; i < 4; i++) { g.beginPath(); g.moveTo(i * 26 - 6, -24); g.lineTo(i * 26 + 6, -48); g.lineWidth = 11; g.strokeStyle = '#ff5d73'; g.stroke(); } g.restore(); return shape(() => g.roundRect(-46, -46, 92, 20, 6), null, 4); }
    g.scale(1.25, 1.25); drawItem({ k: o.k, x: 0, y: -26 - o.h * .8 });
  },
};
