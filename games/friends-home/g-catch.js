// ===== سلة الطعام: يسقط الطعام من السماء، ونلتقطه ونبتعد عن الأشواك =====
const MEALS = ['apple', 'carrot', 'fish', 'corn', 'honey', 'cake'], mealIm = {};
const mealPic = k => mealIm[k] ||= (() => { const i = new Image(); i.src = 'data:image/svg+xml,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 100 100"><g stroke="${INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">${ICON[k]}</g></svg>`); return i; })();
PLAY.catch = {
  start(p) { MEALS.forEach(mealPic); Object.assign(p, { x: FW / 2, vx: 0, to: null }); G.falls = []; G.wait = .5; G.row = 0; G.prizeAt = 12; },
  base: () => VH - 92,
  step(dt, p) {
    const h = hardNow(), T = G.T, dir = (keys.r ? 1 : 0) - (keys.l ? 1 : 0), want = dir ? dir * 560 : p.to !== null ? clamp((p.to - p.x) * 14, -900, 900) : 0; if (dir) p.to = null; p.vx += (want - p.vx) * Math.min(1, dt * (T.slip ? 7 : 20)); p.x = clamp(p.x + p.vx * dt, 34, FW - 34); G.aux = p.x;
    G.wait -= dt; if (G.wait <= 0) {
      G.wait += rr(.55, .8) - h * .3; const bad = .16 + h * .2 * (T.foe || 1), r = G.rand(), vy = rr(170, 220) + h * 170, x = rr(36, FW - 36); let k = 'food';
      if (G.t > G.prizeAt) { k = G.rand() < .6 ? 'gift' : 'shield'; G.prizeAt = G.t + rr(12, 18); } else if (r < bad) k = 'bad'; else if (r < bad + .12 * (T.star || 1)) k = 'star'; G.falls.push({ k, m: MEALS[Math.floor(G.rand() * MEALS.length)], x, x0: x, y: -40, vy, sway: G.rand() < h * .7 * (T.move || 1) ? rr(20, 55) : 0, s: G.rand() * 6 });
    }
    const top = this.base() - 122;
    for (const f of G.falls) {
      f.y += f.vy * Math.sqrt(T.grav || 1) * dt; if (f.sway) f.x = clamp(f.x0 + Math.sin(f.y / 90 + f.s) * f.sway, 28, FW - 28); const wide = f.k !== 'bad' && G.pow.magnet ? 78 : f.k === 'bad' ? 40 : 54;
      if (Math.abs(f.x - p.x) < wide && f.y > top - 14 && f.y < top + (f.k === 'bad' ? 80 : 34)) {
        if (f.k === 'bad') { f.gone = true; hurt(f.x + ox, f.y); G.row = 0; } else if (G.stun <= 0) { f.gone = true; p.sq = 1; if (f.k !== 'food') take(f.k, f.x + ox, f.y); else { const n = f.m === G.c.fav ? 2 : 1; sfx.pop(); burst(f.x + ox, f.y, ['#ffc928', '#fff'], 6, 120); progress(G.top + n); if (++G.row % 6 === 0) take('star', f.x + ox, f.y - 20); } }
      } else if (f.y > this.base() + 14) { f.gone = true; if (f.k === 'food') { G.row = 0; burst(f.x + ox, this.base() + 8, '#ffffffaa', 4, 80); } }
    }
    if (G.falls.some(f => f.gone)) G.falls = G.falls.filter(f => !f.gone); p.sq = Math.max(0, (p.sq || 0) - dt * 6);
  },
  down(x) { G.p.to = x - ox; }, move(x) { G.p.to = x - ox; },
  draw(p, T) {
    const y = this.base(); drawBack(T, 200, y - 60, clamp(G.top / (G.lv.free ? 200 : G.goal), 0, 1)); g.fillStyle = T.land[0]; g.fillRect(-9, y, VW + 18, 200); g.lineWidth = 5; g.strokeStyle = INK; g.strokeRect(-9, y, VW + 18, 200); for (let i = 0; i < VW / 60; i++) disc(i * 60 + 20, y + 30 + i * 31 % 34, 6, T.land[1] + 'cc');
    g.translate(ox, 0); for (const f of G.falls) { if (f.k === 'bad') this.thorn(f.x, f.y, f.y / 60); else if (f.k !== 'food') drawItem({ k: f.k, x: f.x, y: f.y }); else { if (f.m === G.c.fav) { disc(f.x, f.y, 33, '#fff6c988'); } const im = mealPic(f.m); if (im.complete && im.naturalWidth) { g.save(); g.translate(f.x, f.y); g.rotate(Math.sin(f.y / 70 + f.s) * .25); g.drawImage(im, -26, -26, 52, 52); g.restore(); } } }
    g.beginPath(); g.ellipse(p.x, y + 4, 36, 9, 0, 0, 6.3); g.fillStyle = '#00000033'; g.fill(); if (!blink()) { const q = p.sq * .12; drawChar(p.x, y + 4, 1, 1 + q, 1 - q, clamp(p.vx / 3000, -.2, .2)); }
    const b = y - 116 + (p.sq || 0) * 6; g.globalAlpha = G.stun > 0 ? .5 : 1; shape(() => { g.moveTo(p.x - 46, b); g.lineTo(p.x + 46, b); g.quadraticCurveTo(p.x + 40, b + 34, p.x + 26, b + 36); g.lineTo(p.x - 26, b + 36); g.quadraticCurveTo(p.x - 40, b + 34, p.x - 46, b); }, '#d99a4f', 4.5); g.beginPath(); for (const i of [-26, -9, 9, 26]) { g.moveTo(p.x + i, b + 6); g.lineTo(p.x + i * .7, b + 33); } g.moveTo(p.x - 40, b + 18); g.lineTo(p.x + 40, b + 18); g.lineWidth = 3; g.strokeStyle = '#8a5526'; g.stroke(); shape(() => g.roundRect(p.x - 51, b - 8, 102, 15, 7), '#f0bd74', 4.5); g.globalAlpha = 1; bubble(p.x, y - 52); if (G.race) tag(p.x, y - 6, _('أنت'), G.race.col);
    g.translate(-ox, 0); drawBits();
  },
  thorn(x, y, a) { g.save(); g.translate(x, y); g.save(); g.rotate(a); shape(() => { for (let i = 0; i < 20; i++) { const q = i * .314, r = i % 2 ? 18 : 31; g.lineTo(Math.cos(q) * r, Math.sin(q) * r); } g.closePath(); }, '#6b4a8a', 4); g.restore(); disc(-7, -2, 4.6, '#fff'); disc(7, -2, 4.6, '#fff'); disc(-6, -1, 2.4, INK); disc(6, -1, 2.4, INK); g.beginPath(); g.moveTo(-13, -9); g.lineTo(-3, -5); g.moveTo(13, -9); g.lineTo(3, -5); g.moveTo(-5, 10); g.quadraticCurveTo(0, 5, 5, 10); g.lineWidth = 3; g.strokeStyle = INK; g.stroke(); g.restore(); },
};
