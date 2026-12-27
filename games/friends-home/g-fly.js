// ===== الطائرة الصغيرة: نضغط فترتفع ونترك فتنزل، ونمر بين الأعمدة =====
const FLY = { M: 40, W: 64 };
PLAY.fly = {
  start(p) { Object.assign(p, { x: 0, y: VH * .42, vy: -60 }); G.cols = []; G.items = []; G.foes = []; G.next = 620; G.mid = .5; G.prizeAt = 2600; },
  low: () => VH - 74, // سطح الأرض
  fill() {
    const h = hardNow(), T = G.T; while (G.next < G.p.x + VW + 700) {
      const x = G.next; G.mid = clamp(G.mid + rr(-.42, .42), .06, .94); const gap = 262 - h * 78, c = { x, m: G.mid, gap, wave: G.rand() < (h * .5) * (T.move || .5) ? rr(18, 40) : 0, s: G.rand() * 6 }; G.cols.push(c); const dist = 350 - h * 30;
      if (x > G.prizeAt) { G.items.push({ k: prize(), x, c, dy: 0 }); G.prizeAt = x + rr(2800, 4400); } else if (G.rand() < .75 * (T.star || 1)) for (let i = 0; i < 3; i++) G.items.push({ k: 'star', x: x + (i - 1) * 46, c, dy: 0 });
      if (G.rand() < (h * .5) * (T.foe || 1)) G.foes.push({ x: x + dist / 2, m: clamp(G.mid + (G.rand() < .5 ? -.38 : .38), .05, .95), a: G.rand() * 6 }); G.next += dist;
    }
  },
  mid(c) { const a = 74 + c.gap / 2, b = this.low() - c.gap / 2 - 14; return a + (b - a) * c.m + (c.wave ? Math.sin(G.t * 1.6 + c.s) * c.wave : 0); },
  step(dt, p) {
    const h = hardNow(), up = fingers.size > 0 || keys.u, k = G.T.grav || 1; G.up = up; p.vy = clamp(p.vy + (up ? -1500 : 1150 * k) * dt, -340, 360 * k); p.y += p.vy * dt; if (p.y < 60) { p.y = 60; p.vy = 0; } if (p.y > this.low() - 26) { p.y = this.low() - 26; p.vy = -170; sfx.bump(); }
    p.x += (230 + h * 95) * (G.stun > 0 ? .4 : 1) * (G.boost > 0 ? 1.8 : 1) * dt; const X = VW * .28;
    for (const c of G.cols) { if (c.x - p.x > 90) break; if (c.hit || Math.abs(c.x - p.x) > FLY.W / 2 + 24) continue; const d = p.y - this.mid(c); if (Math.abs(d) > c.gap / 2 - 20) { if (G.boost > 0) { p.y -= Math.sign(d) * 500 * dt; continue; } if (G.inv > 0) continue; c.hit = true; hurt(X, p.y - 10); p.vy = -Math.sign(d) * 260; } }
    for (const f of G.foes) if (!f.gone) { f.y = 110 + (this.low() - 210) * f.m + Math.sin(G.t * 2 + f.a) * 22; if (Math.abs(f.x - p.x) < 58 && Math.abs(f.y - p.y) < 46) { f.gone = true; if (G.boost > 0) { sfx.pop(); burst(X, p.y, ['#7c86a8', '#fff'], 14); } else hurt(X, p.y); } }
    for (const i of G.items) { const dx = Math.abs(i.x - p.x); if (dx > 170) continue; const y = this.mid(i.c) + i.dy, m = i.k === 'star' && G.pow.magnet ? 130 : 50; if (dx < m && Math.abs(y - p.y) < m) { i.gone = true; take(i.k, X, p.y); } }
    const old = o => !o.gone && o.x > p.x - VW * .3 - 90; if (G.cols[0]?.x < p.x - VW * .3 - 90) G.cols.shift(); if (!G.items.every(old)) G.items = G.items.filter(old); if (!G.foes.every(old)) G.foes = G.foes.filter(old); G.aux = clamp(p.y / VH * 1000, 0, 1000); this.fill(); progress(p.x / FLY.M);
  },
  plane(col, sp) {
    shape(() => { g.moveTo(-50, -8); g.lineTo(-64, -34); g.lineTo(-44, -32); g.lineTo(-30, -10); }, '#ffc928', 4); drawChar(-4, 10, .68, 1, 1, 0, sp); shape(() => { g.moveTo(-56, -10); g.quadraticCurveTo(-30, 2, -20, -2); g.lineTo(18, -2); g.quadraticCurveTo(30, -14, 46, -8); g.quadraticCurveTo(52, 10, 34, 18); g.quadraticCurveTo(-10, 28, -56, -10); }, col, 4.5);
    shape(() => g.roundRect(-20, 6, 40, 12, 6), '#fff', 4); const r = Math.abs(Math.sin(clock * 32)) * 24 + 4; shape(() => g.ellipse(52, 0, 4, r, 0, 0, 6.3), '#ffffffcc', 3); disc(50, 0, 5.5, '#ffc928'); g.lineWidth = 3; g.stroke();
  },
  draw(p, T) {
    const X = VW * .28 - p.x, low = this.low(); drawBack(T, p.x, VH * .74, clamp(G.top / (G.lv.free ? 900 : G.goal), 0, 1));
    for (const c of G.cols) { const x = c.x + X; if (x > VW + 60) break; const m = this.mid(c), a = m - c.gap / 2, b = m + c.gap / 2, w = FLY.W; for (const [y0, y1, lip] of [[-20, a, a - 26], [b, low + 10, b]]) { shape(() => g.rect(x - w / 2, y0, w, y1 - y0), T.plat[1], 4.5); g.fillStyle = '#00000014'; g.fillRect(x + w * .12, y0, w * .3, y1 - y0); shape(() => g.roundRect(x - w / 2 - 8, lip, w + 16, 26, 9), T.plat[3] || T.plat[2], 4.5); } }
    if (!G.lv.free) { const x = G.goal * FLY.M + X; if (x < VW + 80) flags(x - 34, x + 34, low, low - 90); }
    g.fillStyle = T.land[0]; g.fillRect(-9, low, VW + 18, 200); g.lineWidth = 5; g.strokeStyle = INK; g.strokeRect(-9, low, VW + 18, 200); for (let i = Math.floor(-X / 70); i * 70 + X < VW + 20; i++) disc(i * 70 + X, low + 26 + (i * 31 % 24 + 24) % 24, 6, T.land[1] + 'cc');
    for (const i of G.items) if (!i.gone && i.x + X < VW + 60) drawItem({ k: i.k, x: i.x + X, y: this.mid(i.c) + i.dy }); for (const f of G.foes) if (!f.gone && f.x + X < VW + 80 && f.y) drawFoe({ x: f.x + X, y: f.y, a: f.a + clock });
    rivals((o, n) => { const x = o.d * FLY.M + X, y = o.x / 1000 * VH; if (x < -80 || x > VW + 80) return; g.save(); g.translate(x, y); g.globalAlpha = .72; this.plane(o.col, o.sp); g.globalAlpha = 1; tag(0, 40, n, o.col); g.restore(); });
    const x = VW * .28; if (G.boost > 0) { g.save(); g.translate(x - 74, p.y); g.rotate(1.57); rocket(0, 0); g.restore(); } if (!blink()) { g.save(); g.translate(x, p.y); g.rotate(clamp(p.vy / 1100, -.32, .32)); this.plane(G.race?.col || '#4b9bff', sprite); g.restore(); } bubble(x, p.y - 14); if (G.race) tag(x, p.y + 40, _('أنت'), G.race.col); drawBits();
  },
};
