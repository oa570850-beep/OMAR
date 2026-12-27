// ===== برج الكعك: طبقة تتحرك، ونلمس الشاشة لتسقط فوق البرج. ما زاد عن الحافة ينكسر =====
const CAKE = { H: 38, W: 168, COL: [['#ff9db5', '#fff0f4'], ['#ffd36b', '#fff6d6'], ['#8a5a3c', '#ffe0b0'], ['#8fe0c8', '#f0fff9'], ['#b79bff', '#f3edff'], ['#ff8a76', '#ffe9e2']] };
PLAY.stack = {
  start(p) { G.tower = [{ x: FW / 2, w: CAKE.W, c: 0 }]; Object.assign(p, { w: CAKE.W, x: 60, dir: 1, n: 1, y: 0, fall: null, cam: 0, bitsOf: [] }); G.row = 0; },
  base: () => VH - 120,
  speed: () => 175 + hardNow() * 170 + Math.min(110, G.tower.length * 4),
  drop() { const p = G.p; if (p.fall || G.stun > 0) return; p.fall = { x: p.x, w: p.w, y: 150, v: 0 }; sfx.jump(); },
  step(dt, p) {
    const t = G.tower.at(-1), top = this.base() - G.tower.length * CAKE.H + p.cam; p.cam += (Math.max(0, (G.tower.length - 6) * CAKE.H) - p.cam) * Math.min(1, dt * 6); G.aux = 0;
    if (!p.fall) { p.x += p.dir * this.speed() * dt * (G.T.move ? 1.08 : 1); if (p.x > FW - p.w / 2 - 4) { p.x = FW - p.w / 2 - 4; p.dir = -1; } if (p.x < p.w / 2 + 4) { p.x = p.w / 2 + 4; p.dir = 1; } }
    else { const f = p.fall; f.v += 3600 * dt; f.y += f.v * dt; if (f.y >= top) this.land(f, t, top); }
    for (const b of p.bitsOf) { b.v += 1500 * dt; b.y += b.v * dt; b.x += b.s * 70 * dt; } p.bitsOf = p.bitsOf.filter(b => b.y < VH + 60); p.sq = Math.max(0, (p.sq || 0) - dt * 5);
  },
  land(f, t, y) {
    const p = G.p, d = f.x - t.x, over = f.w - Math.abs(d); p.fall = null; const c = G.tower.length % CAKE.COL.length;
    if (over < 14) { p.bitsOf.push({ x: f.x, w: f.w, y, v: 200, s: Math.sign(d), c }); G.row = 0; p.w = Math.max(p.w, 104); t.w = Math.max(t.w, 104); t.x = clamp(t.x, t.w / 2 + 4, FW - t.w / 2 - 4); hurt(f.x + ox, y); return; }
    if (Math.abs(d) < 8) { G.row++; G.tower.push({ x: t.x, w: Math.min(CAKE.W, t.w + (G.row > 1 ? 10 : 0)), c }); p.w = G.tower.at(-1).w; tone(520 + G.row * 60, 780 + G.row * 80, .16, 'triangle', .14); burst(t.x + ox, y, ['#ffc928', '#fff'], 12, 200); take('star', t.x + ox, y); if (G.row === 5) take('gift', t.x + ox, y); }
    else { G.row = 0; const x = t.x + d / 2, s = Math.sign(d), cut = f.w - over; G.tower.push({ x, w: over, c }); p.w = over; p.bitsOf.push({ x: x + s * (over + cut) / 2, w: cut, y, v: 0, s, c }); sfx.bump(); } p.sq = 1; p.x = p.dir > 0 ? p.w / 2 + 5 : FW - p.w / 2 - 5; p.dir *= 1; progress(G.tower.length - 1);
  },
  down() { this.drop(); }, key(k) { if (k === 'u' || k === 'd') this.drop(); },
  slice(x, y, w, c) { const [a, b] = CAKE.COL[c]; shape(() => g.roundRect(x - w / 2, y, w, CAKE.H, 7), b, 4.5); if (w > 12) { g.save(); g.beginPath(); g.roundRect(x - w / 2, y, w, CAKE.H, 7); g.clip(); g.beginPath(); g.moveTo(x - w / 2, y); g.lineTo(x - w / 2, y + 14); for (let i = -w / 2; i < w / 2; i += 17) g.arc(x + i + 8.5, y + 14, 8.5, Math.PI, 0, true); g.lineTo(x + w / 2 + 9, y); g.closePath(); g.fillStyle = a; g.fill(); g.restore(); } shape(() => g.roundRect(x - w / 2, y, w, CAKE.H, 7), null, 4.5); },
  draw(p, T) {
    const b = this.base(), gy = b + p.cam; drawBack(T, 150, Math.min(VH + 90, gy - 70 - p.cam * .6), clamp(G.top / (G.lv.free ? 60 : G.goal), 0, 1)); g.fillStyle = T.land[0]; g.fillRect(-9, gy, VW + 18, VH + 400); g.lineWidth = 5; g.strokeStyle = INK; g.strokeRect(-9, gy, VW + 18, VH + 400); g.translate(ox, 0); shape(() => g.roundRect(FW / 2 - 108, gy - 8, 216, 18, 9), '#fff', 4.5);
    if (!G.lv.free) { const y = b - (G.goal + 1) * CAKE.H + p.cam; if (y > 60) { g.setLineDash([14, 12]); g.beginPath(); g.moveTo(0, y); g.lineTo(FW, y); g.lineWidth = 5; g.strokeStyle = '#ff5d73'; g.stroke(); g.setLineDash([]); } }
    G.tower.forEach((t, i) => { const y = b - (i + 1) * CAKE.H + p.cam - 8; if (y < VH + 40) this.slice(t.x, y, t.w, t.c); }); for (const q of p.bitsOf) this.slice(q.x, q.y - 8, q.w, q.c);
    const n = G.tower.length % CAKE.COL.length, f = p.fall, x = f ? f.x : p.x, y = f ? f.y : 150; if (f) { this.slice(x, y - 8, f.w, n); drawChar(x, 150 - 6 - Math.sin(Math.min(1, f.y / VH) * 3) * 22, .9, 1, 1, 0); } else { g.globalAlpha = G.stun > 0 ? .5 : 1; this.slice(x, y - 8, p.w, n); drawChar(x, y - 6, .9, 1, 1, p.dir * .06); g.globalAlpha = 1; } if (G.shield) { disc(x, 100, 50, '#c9f4ff33'); g.lineWidth = 4; g.strokeStyle = '#d9f8ff'; g.stroke(); } if (G.race) tag(x, y + 76, _('أنت'), G.race.col); g.translate(-ox, 0); drawBits();
  },
};
