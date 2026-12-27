// ===== فرقعة الفقاعات: نصوّب ونترك، وثلاث من لون واحد تنفجر =====
// G.rows من الأعلى إلى الأسفل: {o إزاحة الصف، c: تسع خانات فيها رقم اللون أو -1، s: خانة فيها نجمة}
const POP = { R: 20.6, N: 9, H: 36, TOP: 84, COL: ['#ff5d73', '#ffc928', '#35b6f0', '#5cc46a', '#b07bff', '#ff9d3d'] };
PLAY.pop = {
  start(p) { G.rows = []; G.odd = 0; G.shots = 0; G.drop = 0; G.kinds = G.lv.hard > .7 ? 6 : G.lv.hard > .3 ? 5 : 4; for (let i = 0; i < 6; i++) this.row(); G.drop = 0; Object.assign(p, { a: -1.57, now: this.pick(), next: this.pick(), ball: null, falls: [], aim: false }); },
  row() { const c = []; for (let i = 0; i < POP.N; i++) c.push(i && G.rand() < .5 ? c[i - 1] : Math.floor(G.rand() * G.kinds)); G.rows.unshift({ o: G.odd ^= 1, c, s: G.rand() < .45 * (G.T.star || 1) ? Math.floor(G.rand() * POP.N) : -1 }); G.drop = 1; },
  pick() { const on = [...new Set(G.rows.flatMap(r => r.c).filter(c => c >= 0))]; return on.length ? on[Math.random() * on.length | 0] : 0; },
  xy: (r, i) => [POP.R + 5 + i * POP.R * 2 + G.rows[r].o * POP.R - 2, POP.TOP + r * POP.H], gun: () => [FW / 2, VH - 92], line: () => VH - 190,
  near(r, i) { const o = G.rows[r].o ? 0 : -1; return [[r, i - 1], [r, i + 1], [r - 1, i + o], [r - 1, i + o + 1], [r + 1, i + o], [r + 1, i + o + 1]].filter(([a, b]) => G.rows[a] && b >= 0 && b < POP.N); },
  shoot() { const p = G.p; if (p.ball || G.stun > 0) return; const [x, y] = this.gun(); p.ball = { x, y, vx: Math.cos(p.a) * 980, vy: Math.sin(p.a) * 980, c: p.now }; p.now = p.next; p.next = this.pick(); sfx.jump(); },
  kill(r, i, fall) { const R = G.rows[r], [x, y] = this.xy(r, i); if (fall) G.p.falls.push({ x, y, vx: rnd(-60, 60), vy: rnd(-120, 0), c: R.c[i] }); else burst(x + ox, y, POP.COL[R.c[i]], 6, 150); R.c[i] = -1; if (R.s === i) { R.s = -1; take('star', x + ox, y); } },
  land(b) { // تلتصق في أقرب خانة فارغة، ثم ينفجر ما يشبهها ويسقط ما لم يعد معلقًا
    G.p.ball = null; if (!G.rows.length) this.row(); while (POP.TOP + G.rows.length * POP.H < b.y + POP.H) G.rows.push({ o: G.rows.at(-1).o ^ 1, c: Array(POP.N).fill(-1), s: -1 });
    let best = null, d = 1e9; G.rows.forEach((R, r) => R.c.forEach((c, i) => { if (c >= 0) return; const [x, y] = this.xy(r, i), q = Math.hypot(x - b.x, y - b.y); if (q < d && (!r || this.near(r, i).some(([a, e]) => G.rows[a].c[e] >= 0))) { d = q; best = [r, i]; } })); if (!best) return;
    G.rows[best[0]].c[best[1]] = b.c; const set = new Set([best.join()]), go = [best]; for (const [r, i] of go) for (const n of this.near(r, i)) if (G.rows[n[0]].c[n[1]] === b.c && !set.has(n.join())) { set.add(n.join()); go.push(n); }
    let n = 0; if (go.length > 2) { for (const [r, i] of go) this.kill(r, i); n = go.length + this.loose(); [0, 1, 2].slice(0, n > 5 ? 3 : 1).forEach(k => tone(500 + k * 160, 1300 + k * 200, .1, 'sine', .13, k * .07)); if (n > 7) take('star', b.x + ox, b.y); } else { sfx.bump(); }
    if (++G.shots >= 7 - Math.round(hardNow() * 3)) { G.shots = 0; this.row(); } this.trim(); while (G.rows.length < 5) this.row(); this.full(); progress(G.top + n);
  },
  loose() { const ok = new Set(), go = []; G.rows[0].c.forEach((c, i) => { if (c >= 0) { ok.add('0,' + i); go.push([0, i]); } }); for (const [r, i] of go) for (const n of this.near(r, i)) if (G.rows[n[0]].c[n[1]] >= 0 && !ok.has(n.join())) { ok.add(n.join()); go.push(n); } let n = 0; G.rows.forEach((R, r) => R.c.forEach((c, i) => { if (c >= 0 && !ok.has(r + ',' + i)) { this.kill(r, i, true); n++; } })); return n; },
  trim() { while (G.rows.length && G.rows.at(-1).c.every(c => c < 0)) G.rows.pop(); },
  full() { if (POP.TOP + (G.rows.length - 1) * POP.H <= this.line() - POP.R) return; for (let k = 0; k < 5 && G.rows.length; k++) { const r = G.rows.length - 1; G.rows[r].c.forEach((c, i) => { if (c >= 0) { G.p.falls.push({ x: this.xy(r, i)[0], y: this.xy(r, i)[1], vx: rnd(-60, 60), vy: 0, c }); } }); G.rows.pop(); } G.inv = 0; hurt(FW / 2 + ox, this.line() - 30); },
  step(dt, p) {
    if (keys.l) p.a -= dt * 1.4; if (keys.r) p.a += dt * 1.4; p.a = clamp(p.a, -2.97, -.17); G.drop = Math.max(0, G.drop - dt * 6); G.aux = 0; const b = p.ball;
    if (b) { b.x += b.vx * dt; b.y += b.vy * dt; if (b.x < POP.R) { b.x = POP.R; b.vx = -b.vx; } if (b.x > FW - POP.R) { b.x = FW - POP.R; b.vx = -b.vx; } if (b.y < POP.TOP || G.rows.some((R, r) => Math.abs(POP.TOP + r * POP.H - b.y) < 40 && R.c.some((c, i) => { if (c < 0) return false; const [x, y] = this.xy(r, i); return Math.hypot(x - b.x, y - b.y) < POP.R * 1.72; }))) this.land(b); }
    for (const f of p.falls) { f.vy += 1200 * dt; f.x += f.vx * dt; f.y += f.vy * dt; } if (p.falls.some(f => f.y > VH + 40)) p.falls = p.falls.filter(f => f.y <= VH + 40);
  },
  point(x, y) { const [gx, gy] = this.gun(); G.p.a = clamp(Math.atan2(Math.min(-12, y - gy), x - ox - gx), -2.97, -.17); },
  down(x, y, f) { f.low = y > this.gun()[1] + 14; if (!f.low) { this.point(x, y); G.p.aim = true; } }, move(x, y, f) { if (!f?.low) { this.point(x, y); G.p.aim = true; } },
  up(x, y, f) { const p = G.p; if (f.low) { if (!p.ball) { [p.now, p.next] = [p.next, p.now]; sfx.pop(); } } else this.shoot(); }, key(k) { if (k === 'u') { G.p.aim = true; this.shoot(); } if (k === 'd') [G.p.now, G.p.next] = [G.p.next, G.p.now]; },
  ball(x, y, c, r = POP.R, star) { // لكل لون رمز، حتى يميّزها من لا يميّز الألوان
    disc(x, y, r - 1, POP.COL[c]); g.lineWidth = 3.4; g.strokeStyle = INK; g.stroke(); if (star) return starAt(x, y, r * .62); g.fillStyle = '#ffffffd9'; g.beginPath(); const k = r * .4;
    if (c === 0) { g.moveTo(x, y + k); g.bezierCurveTo(x - k * 2, y - k * .3, x - k * .8, y - k * 1.5, x, y - k * .4); g.bezierCurveTo(x + k * .8, y - k * 1.5, x + k * 2, y - k * .3, x, y + k); } else if (c === 1) g.arc(x, y, k * .85, 0, 6.3); else if (c === 2) { g.moveTo(x, y - k * 1.2); g.quadraticCurveTo(x + k * 1.5, y + k, x, y + k); g.quadraticCurveTo(x - k * 1.5, y + k, x, y - k * 1.2); } else if (c === 3) { g.moveTo(x, y - k); g.lineTo(x + k, y + k * .8); g.lineTo(x - k, y + k * .8); } else if (c === 4) g.rect(x - k * .8, y - k * .8, k * 1.6, k * 1.6); else { g.moveTo(x, y - k * 1.2); g.lineTo(x + k * 1.1, y); g.lineTo(x, y + k * 1.2); g.lineTo(x - k * 1.1, y); }
    g.closePath(); g.fill(); g.beginPath(); g.arc(x, y, r * .72, 3.5, 4.5); g.lineWidth = 3; g.strokeStyle = '#ffffff99'; g.stroke();
  },
  draw(p, T) {
    const [gx, gy] = this.gun(), base = VH - 60; drawBack(T, 90, base - 70, clamp(G.top / (G.lv.free ? 300 : G.goal), 0, 1)); g.fillStyle = T.land[0]; g.fillRect(-9, base, VW + 18, 200); g.lineWidth = 5; g.strokeStyle = INK; g.strokeRect(-9, base, VW + 18, 200);
    g.translate(ox, 0); g.fillStyle = '#ffffff30'; g.fillRect(0, 0, FW, this.line()); for (const x of ox > 3 ? [0, FW] : []) { g.beginPath(); g.moveTo(x, -9); g.lineTo(x, this.line()); g.lineWidth = 7; g.strokeStyle = INK; g.stroke(); }
    g.setLineDash([12, 12]); g.beginPath(); g.moveTo(0, this.line()); g.lineTo(FW, this.line()); g.lineWidth = 4; g.strokeStyle = '#ff5d73'; g.stroke(); g.setLineDash([]);
    if (p.aim && !p.ball) { let x = gx, y = gy, vx = Math.cos(p.a), vy = Math.sin(p.a); for (let i = 0; i < 34; i++) { x += vx * 19; y += vy * 19; if (x < POP.R || x > FW - POP.R) { vx = -vx; x = clamp(x, POP.R, FW - POP.R); } if (y < POP.TOP || G.rows.some((R, r) => Math.abs(POP.TOP + r * POP.H - y) < 30 && R.c.some((c, i) => c >= 0 && Math.hypot(this.xy(r, i)[0] - x, this.xy(r, i)[1] - y) < 34))) break; if (i > 1) { disc(x, y, 5, '#fff'); g.lineWidth = 2; g.strokeStyle = INK; g.stroke(); } } }
    g.save(); g.translate(0, -G.drop * POP.H); G.rows.forEach((R, r) => R.c.forEach((c, i) => { if (c >= 0) this.ball(...this.xy(r, i), c, POP.R, R.s === i); })); g.restore();
    for (const f of p.falls) this.ball(f.x, f.y, f.c); if (p.ball) this.ball(p.ball.x, p.ball.y, p.ball.c);
    drawChar(gx - 92, base + 6, .95, 1, 1, Math.sin(clock * 3) * .04); if (G.race) tag(gx - 92, base, _('أنت'), G.race.col); if (G.shield) bubble(gx - 92, base - 44);
    g.save(); g.translate(gx, gy); g.rotate(p.a + 1.57); shape(() => g.roundRect(-17, -46, 34, 40, 8), '#8a7fd0', 4.5); g.restore(); shape(() => g.arc(gx, gy, 29, 0, 6.3), '#fffaf0', 4.5); g.globalAlpha = G.stun > 0 ? .4 : 1; this.ball(gx, gy, p.now, 22); this.ball(gx + 66, gy + 14, p.next, 16); g.globalAlpha = 1;
    g.translate(-ox, 0); drawBits();
  },
};
