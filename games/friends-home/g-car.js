// ===== سيارة التلال: يمين الشاشة للسرعة ويسارها للإبطاء، والوقود يُجمع في الطريق =====
const CAR = { M: 40, G: 950, R: 17 };
PLAY.car = {
  start(p) { G.wave = [rr(0, 6), rr(0, 6), rr(0, 6)]; G.items = []; G.next = 500; G.fuelAt = 1500; G.prizeAt = 3000; G.fuel = 1; G.camY = 0; Object.assign(p, { x: 0, y: this.at(0), v: 0, vx: 0, vy: 0, a: 0, av: 0, air: false, roll: 0 }); },
  at(x) { const h = G.lv.hard, k = clamp((x - 150) / 700, 0, 1), [a, b, c] = G.wave; return -k * ((30 + h * 42) * Math.sin(x / 205 + a) + (7 + h * 13) * Math.sin(x / 74 + b) + 46 * Math.sin(x / 640 + c)); }, // ارتفاع الأرض
  slope(x) { return Math.atan2(this.at(x + 9) - this.at(x - 9), 18); },
  fill() {
    while (G.next < G.p.x + VW + 500) {
      const x = G.next; if (x > G.fuelAt) { G.items.push({ k: 'fuel', x, y: this.at(x) - 42 }); G.fuelAt = x + 1750 + G.lv.hard * 500; } else if (x > G.prizeAt) { G.items.push({ k: prize(), x, y: this.at(x) - 46 }); G.prizeAt = x + rr(3200, 5000); }
      else if (G.rand() < .6 * (G.T.star || 1)) { const up = G.rand() < .4 ? 50 : 0; for (let i = 0; i < 4; i++) G.items.push({ k: 'star', x: x + i * 44, y: this.at(x + i * 44) - 40 - up }); }
      G.next += rr(300, 420);
    }
  },
  step(dt, p) {
    let gas = !!(keys.r || keys.u), slow = !!(keys.l || keys.d); for (const f of fingers.values()) if (f.x > VW / 2) gas = true; else slow = true; if (G.stun > 0 || G.fuel <= 0) gas = false; G.gas = gas; G.slow = slow;
    const T = G.T, grav = CAR.G * (T.grav || 1), max = (430 + hardNow() * 110) * (G.boost > 0 ? 1.7 : 1); if (G.boost > 0) gas = true;
    if (!p.air) {
      const a = this.slope(p.x); p.v += (gas ? 1000 * (T.slip ? .82 : 1) * (1 - Math.max(0, p.v) / max) : 0) * dt + grav * .8 * Math.sin(a) * dt; if (slow) p.v += (p.v > 0 ? -900 : p.x > 60 ? -260 : 0) * dt; else if (!gas) p.v -= p.v * .6 * dt; p.v = clamp(p.v, -160, max * 1.5);
      const vx = p.v * Math.cos(a), vy = p.v * Math.sin(a), x = p.x + vx * dt, y = this.at(x), fall = p.y + vy * dt + grav * dt * dt; if (x < 0) { p.v = 0; p.x = 0; } else p.x = x;
      if (y > fall + .03) { p.air = true; p.vx = vx; p.vy = vy; p.y = fall; p.av = 0; p.t = 0; } else { p.y = y; p.a += (this.slope(p.x) - p.a) * Math.min(1, dt * 22); }
    } else {
      p.t += dt; p.vy += grav * dt; p.x = Math.max(0, p.x + p.vx * dt); p.y += p.vy * dt; const a = this.slope(p.x); if (p.t > .12) p.av += ((gas ? -4.2 : 0) + (slow ? 4.2 : 0)) * dt; if (!gas && !slow) p.av += (a - p.a) * 9 * dt; p.av -= p.av * 1.2 * dt; p.a += p.av * dt;
      if (p.y >= this.at(p.x)) { p.y = this.at(p.x); p.air = false; const d = Math.abs(Math.atan2(Math.sin(p.a - a), Math.cos(p.a - a))); p.v = p.vx * Math.cos(a) + p.vy * Math.sin(a) * .8; if (p.t > .3) { p.sq = 1; sfx.bump(); } if (d > 1.05) { p.a = a; p.v *= .2; snd('skid', .5); hurt(...this.pos(), _('انقلبت السيارة!')); } }
    }
    p.roll += p.v / CAR.R * dt; p.sq = Math.max(0, (p.sq || 0) - dt * 5);
    G.fuel = Math.max(0, G.fuel - dt / (17 - hardNow() * 4)); if (!G.fuel && Math.abs(p.v) < 60 && !p.air) { G.inv = G.boost = 0; hurt(...this.pos(), _('نفد الوقود!')); G.fuel = 1; }
    for (const i of G.items) { const dx = i.x - p.x, dy = i.y - (p.y - 34); if (Math.abs(dx) < (i.k === 'star' && G.pow.magnet ? 130 : 52) && Math.abs(dy) < (G.pow.magnet ? 130 : 58)) { i.gone = true; const [x, y] = this.pos(); if (i.k === 'fuel') { G.fuel = 1; snd('coin', .55) || sfx.friend(); burst(x, y, '#5cc46a', 14); } else take(i.k, x, y); } }
    if (G.items.some(i => i.gone || i.x < p.x - 400)) G.items = G.items.filter(i => !i.gone && i.x > p.x - 400);
    G.camY += (p.y - G.camY) * Math.min(1, dt * 4); G.aux = clamp(this.at(p.x) - p.y, 0, 900); this.fill(); progress(p.x / CAR.M);
  },
  pos: () => [VW * .3, VH * .56 + G.p.y - G.camY - 30],
  car(col, sp, roll, sq = 0) { // السيارة وسائقها عند الأصل
    drawChar(-2, -14 + sq * 4, .8, 1 + sq * .06, 1 - sq * .08, 0, sp); shape(() => { g.moveTo(-46, -34); g.lineTo(-30, -34); g.quadraticCurveTo(-22, -22, 0, -22); g.quadraticCurveTo(16, -22, 22, -34); g.lineTo(40, -32); g.quadraticCurveTo(54, -28, 52, -12); g.lineTo(-48, -12); g.closePath(); }, col, 4.5);
    disc(47, -23, 5, '#fff3b0'); g.lineWidth = 3; g.stroke(); shape(() => { g.moveTo(-40, -21); g.lineTo(38, -21); }, null, 7); g.lineWidth = 3.5; g.strokeStyle = '#ffffffcc'; g.stroke();
    for (const x of [-28, 30]) { disc(x, -CAR.R + 4, CAR.R, '#3a3340'); g.lineWidth = 4.5; g.strokeStyle = INK; g.stroke(); disc(x, -CAR.R + 4, 7.5, '#e8e4ee'); g.beginPath(); for (let i = 0; i < 3; i++) { const a = roll + i * 2.09; g.moveTo(x, -CAR.R + 4); g.lineTo(x + Math.cos(a) * 12, -CAR.R + 4 + Math.sin(a) * 12); } g.lineWidth = 3; g.stroke(); }
  },
  draw(p, T) {
    const X = VW * .3 - p.x, Y = VH * .56 - G.camY; drawBack(T, p.x, VH * .5, clamp(G.top / (G.lv.free ? 900 : G.goal), 0, 1));
    const land = (dy, c) => { g.beginPath(); g.moveTo(-9, VH + 9); for (let x = -12; x <= VW + 24; x += 12) g.lineTo(x, this.at(x - X) + Y + dy); g.lineTo(VW + 24, VH + 9); g.closePath(); g.fillStyle = c; g.fill(); };
    land(0, mix(T.land[0], '#ffffff', .4)); g.lineWidth = 5; g.strokeStyle = INK; g.stroke(); { const gr = g.createLinearGradient(0, VH * .5, 0, VH); gr.addColorStop(0, T.land[0]); gr.addColorStop(1, mix(T.land[0], '#000000', .2)); land(15, gr); } for (let i = Math.floor(-X / 150); i * 150 + X < VW + 30; i++) { const x = i * 150 + 40; g.save(); g.translate(x + X, this.at(x) + Y + 2); g.rotate(this.slope(x)); g.scale(.75, .75); tuft((i % 12 + 12) % 12, T); g.restore(); } for (let i = Math.floor(-X / 90); i * 90 + X < VW + 20; i++) { const x = i * 90; disc(x + X, this.at(x) + Y + 48 + (i * 37 % 60 + 60) % 60, 6, T.land[1] + 'aa'); }
    if (!G.lv.free) { const x = G.goal * CAR.M; if (x + X < VW + 200) flags(x + X - 50, x + X + 50, Math.max(this.at(x - 50), this.at(x + 50)) + Y, 190); }
    for (const i of G.items) if (!i.gone && i.x + X < VW + 60) drawItem({ k: i.k, x: i.x + X, y: i.y + Y });
    rivals((o, n) => { const x = o.d * CAR.M; if (x + X < -80 || x + X > VW + 80) return; g.save(); g.translate(x + X, this.at(x) + Y - o.x); g.globalAlpha = .72; g.save(); g.rotate(o.x > 3 ? 0 : this.slope(x)); this.car(o.col, o.sp, x / CAR.R); g.restore(); g.globalAlpha = 1; tag(0, 0, n, o.col); g.restore(); });
    const [x] = this.pos(), y = p.y + Y; if (G.boost > 0) { g.save(); g.translate(x - 62, y - 24); g.rotate(1.57 + p.a); rocket(0, 0); g.restore(); } if (!blink()) { g.save(); g.translate(x, y); g.rotate(p.a); this.car(G.race?.col || '#ff5d73', sprite, p.roll, p.sq); g.restore(); } bubble(x, y - 40); if (G.race) tag(x, y, _('أنت'), G.race.col); drawBits();
    // عدّاد الوقود والدواستان
    const w = 150, fx = VW / 2 - w / 2, fy = VH - 142; shape(() => g.roundRect(fx, fy, w, 20, 10), '#fffaf0', 4); if (G.fuel > .04) { g.beginPath(); g.roundRect(fx + 3, fy + 3, (w - 6) * G.fuel, 14, 7); g.fillStyle = G.fuel < .3 ? '#ff5d73' : '#5cc46a'; g.fill(); } g.save(); g.translate(fx - 16, fy + 10); g.scale(.72, .72); drawItem({ k: 'fuel', x: 0, y: -Math.sin(clock * 3) * 3 }); g.restore();
    for (const [px, on, c, s] of [[74, G.slow, '#ff8a76', -1], [VW - 74, G.gas, '#5cc46a', 1]]) { const d = on ? 5 : 0; shape(() => g.roundRect(px - 48, VH - 104 + d, 96, 78, 22), c, 5); g.beginPath(); for (const q of s > 0 ? [-12, 10] : [0]) { g.moveTo(px + q - 9 * s, VH - 82 + d); g.lineTo(px + q + 9 * s, VH - 65 + d); g.lineTo(px + q - 9 * s, VH - 48 + d); } g.lineWidth = 9; g.strokeStyle = '#fff'; g.stroke(); }
  },
};
