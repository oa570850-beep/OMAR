// ===== أمسك العابس: يطل العابسون من الحفر ونلمسهم بسرعة، ولا نلمس الأصدقاء =====
PLAY.tap = {
  start() { G.holes = Array.from({ length: 12 }, (x, i) => ({ i, k: '', t: 0, life: 1, up: 0 })); G.wait = .5; G.row = 0; G.pals = CAST.filter(c => c.id !== G.c.id).slice(0, 5); G.palIm = G.pals.map(c => { const i = new Image(); i.src = c.src; return i; }); },
  at(i) { const top = 210, h = Math.min(150, (VH - top - 60) / 4); return [70 + i % 3 * 130, top + (i / 3 | 0) * h + h * .5]; },
  step(dt) {
    const h = hardNow(), life = 1.55 - h * .6; G.wait -= dt; G.aux = 0;
    if (G.wait <= 0) { G.wait += (rr(.5, .8) - h * .3); const free = G.holes.filter(o => !o.k), a = G.rand(), b = G.rand(), m = Math.floor(G.rand() * 5); if (free.length > 3) { const o = free[Math.floor(b * free.length)]; o.k = a < .17 + h * .12 ? 'pal' : a < .3 + h * .12 ? 'gold' : 'foe'; o.m = m; o.t = 0; o.life = o.k === 'gold' ? life * .7 : life; o.hit = 0; } }
    for (const o of G.holes) if (o.k) { o.t += dt; if (o.hit) o.hit -= dt * 4; const u = o.t / o.life; o.up = o.hit ? Math.max(0, o.up - dt * 5) : clamp(Math.min(u * 6, (1 - u) * 6), 0, 1); if (u >= 1 || o.hit && o.up <= 0) { if (!o.hit && o.k === 'foe') G.row = 0; o.k = ''; o.up = 0; o.hit = 0; } }
  },
  down(x, y) {
    if (G.stun > 0) return; let best = null, d = 74; for (const o of G.holes) if (o.k && !o.hit && o.up > .2) { const [a, b] = this.at(o.i), q = Math.hypot(a + ox - x, b - 24 - y); if (q < d) { d = q; best = o; } } if (!best) return void tone(240, 200, .05, 'sine', .05);
    const [a, b] = this.at(best.i); best.hit = 1; if (best.k === 'pal') { G.row = 0; return void hurt(a + ox, b - 30); } G.row++; const n = best.k === 'gold' ? 3 : 1; best.k === 'gold' && snd('coin', .5); snd('pop', .65, .85 + Math.min(12, G.row) * .05) || tone(420 + Math.min(12, G.row) * 45, 900 + Math.min(12, G.row) * 60, .09, 'sine', .15); burst(a + ox, b - 30, best.k === 'gold' ? ['#ffc928', '#fff'] : [G.T.plat[2], '#fff'], 9, 190); progress(G.top + n); if (G.row % 6 === 0 || best.k === 'gold') take('star', a + ox, b - 50); if (G.row === 25) take('shield', a + ox, b);
  },
  draw(p, T) {
    drawBack(T, 260, 175, clamp(G.top / (G.lv.free ? 150 : G.goal), 0, 1)); g.fillStyle = T.land[0]; g.fillRect(-9, 176, VW + 18, VH); g.fillStyle = mix(T.land[0], '#ffffff', .1); { const h = Math.min(150, (VH - 270) / 4); for (let i = 0; i < 8; i += 2) g.fillRect(-9, 210 + i * h, VW + 18, h); } raceHaze(T, 176); g.beginPath(); g.moveTo(-9, 176); g.lineTo(VW + 9, 176); g.lineWidth = 5; g.strokeStyle = INK; g.stroke();
    for (let i = 0; i < VW / 65 * 5; i++) { const n = Math.ceil(VW / 130), q = this.at((i / n | 0) * 3)[1]; if ((i / n | 0) > 3) break; g.save(); g.translate(ox % 130 + 5 + i % n * 130, q + 58); g.scale(.7, .7); tuft(i * 5 % 12, T); g.restore(); } g.translate(ox, 0);
    for (const o of G.holes) {
      const [x, y] = this.at(o.i); shape(() => g.ellipse(x, y + 20, 56, 19, 0, 0, 6.3), '#2f2430', 5); if (o.up > 0) { g.save(); g.beginPath(); g.rect(x - 70, y - 120, 140, 140); g.ellipse(x, y + 20, 54, 17, 0, 0, Math.PI); g.clip(); const Y = y + 26 + (1 - o.up) * 92, s = o.hit ? 1.12 : 1; g.translate(x, Y); g.scale(s, 2 - s);
        if (o.k === 'pal') { const im = G.palIm[o.m]; if (im.complete && im.naturalWidth) { const k = 88 / 440; g.drawImage(im, -G.pals[o.m].w * k / 2, -88, G.pals[o.m].w * k, 88); } } else grump(0, 0, 72, 78, o.k === 'gold' ? { plat: ['', '#fff', '#ffc928', '#fff3b0'] } : T); g.restore(); }
      g.beginPath(); g.ellipse(x, y + 20, 56, 19, 0, .25, Math.PI - .25); g.lineWidth = 9; g.strokeStyle = mix(T.land[0], '#ffffff', .3); g.stroke();
    }
    if (G.row > 2) { g.font = '800 34px "Baloo Bhaijaan 2",sans-serif'; g.textAlign = 'center'; g.lineWidth = 8; g.strokeStyle = INK; const s = '×' + num(G.row); g.strokeText(s, FW / 2, 168); g.fillStyle = '#ffc928'; g.fillText(s, FW / 2, 168); } if (G.stun > 0) { g.fillStyle = '#ffffff55'; g.fillRect(-ox, 176, VW, VH); } g.translate(-ox, 0); drawChar(ox + 50, 178, .8); if (G.shield) { disc(ox + 50, 142, 44, '#c9f4ff33'); g.lineWidth = 4; g.strokeStyle = '#d9f8ff'; g.stroke(); } if (G.race) tag(ox + 50, 190, _('أنت'), G.race.col); drawBits();
  },
};
