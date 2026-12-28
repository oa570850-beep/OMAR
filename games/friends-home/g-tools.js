// ===== أدوات سباق السيارات: يلتقطها اللاعب من صناديق الطريق، ويستعملها بالزر البنفسجي =====
// لإضافة أداة: سطر هنا فيه use للفعل وpic للصورة، ثم ضعها في FRONT أو BACK. وn رقمها في رسالة اللعب مع الأصدقاء (0 للكريمة)
const FRONT = ['banana', 'shield', 'nitro', 'jump', 'banana'], BACK = ['rocket', 'nitro', 'bolt', 'rocket', 'jump', 'nitro', 'shield']; // للمتقدم أدوات الدفاع، ولمن خلفه أدوات اللحاق
const TOOLS = {
  rocket: { n: 1, use(p) { const t = gpAhead(); G.rockets.push({ x: p.x, d: p.d + 60, t }); if (t?.i) hitSend(1, t.i); snd('rocket', .6) || sfx.rocket(); }, pic() { g.rotate(.7); shape(() => poly([[-9, 12], [-19, 24], [-5, 20]]), '#35b6f0', 3.5); shape(() => poly([[9, 12], [19, 24], [5, 20]]), '#35b6f0', 3.5); shape(() => { g.moveTo(0, -28); g.quadraticCurveTo(15, -10, 9, 20); g.lineTo(-9, 20); g.quadraticCurveTo(-15, -10, 0, -28); }, '#ff5d73', 4); disc(0, -6, 5, '#fff'); g.lineWidth = 3; g.stroke(); } },
  nitro: { use() { G.boost = 2; sfx.rocket(); }, pic() { shape(() => { g.moveTo(2, -27); g.quadraticCurveTo(24, -2, 16, 13); g.quadraticCurveTo(10, 26, 0, 25); g.quadraticCurveTo(-20, 24, -17, 5); g.quadraticCurveTo(-15, -5, -7, -10); g.quadraticCurveTo(-5, -3, -1, -3); g.quadraticCurveTo(5, -14, 2, -27); }, '#ff8a2b', 4); g.beginPath(); g.ellipse(0, 13, 7, 9, 0, 0, 6.3); g.fillStyle = '#ffd23c'; g.fill(); } },
  banana: { n: 3, use(p) { gpDrop(p.x, p.d - 90); if (G.race) hitSend(3); snd('plop', .6) || sfx.pop(); }, pic() { shape(() => { g.moveTo(-20, -16); g.quadraticCurveTo(-14, 26, 24, 12); g.quadraticCurveTo(0, 10, -10, -20); g.closePath(); }, '#ffd23c', 4); disc(-15, -19, 5, '#7a5a34'); } },
  bolt: { n: 2, use() { for (const b of G.bots) b.slow = 1.7; if (G.race) hitSend(2); G.flash = .5; snd('zap', .6) || tone(1400, 120, .4, 'sawtooth', .1); }, pic() { shape(() => poly([[6, -28], [-17, 4], [-3, 4], [-7, 27], [17, -7], [3, -7]]), '#ffd23c', 4); } },
  shield: { use() { G.shield = true; snd('magic', .6) || sfx.friend(); }, pic() { shape(() => { g.moveTo(0, -25); g.quadraticCurveTo(12, -17, 21, -18); g.quadraticCurveTo(22, 14, 0, 26); g.quadraticCurveTo(-22, 14, -21, -18); g.quadraticCurveTo(-12, -17, 0, -25); }, '#7fd8ff', 4); } },
  jump: { use(p) { gpJump(p, 760); }, pic() { shape(() => poly([[0, -27], [20, -5], [8, -5], [8, 8], [-8, 8], [-8, -5], [-20, -5]]), '#5cc46a', 4); g.beginPath(); g.moveTo(-13, 16); g.lineTo(13, 16); g.moveTo(-9, 25); g.lineTo(9, 25); g.lineWidth = 5; g.stroke(); } },
};
const gpBad = k => k === 'oil' || k === 'cone' || k === 'banana';
function gpAhead() { // أقرب سيارة أمامي: من الحيوانات أو من الأصدقاء
  const l = G.race ? [...G.race.others].map(([i, o]) => ({ i, o, get d() { return (o.d || 0) * GP.M; }, get x() { return o.x || 0; } })) : G.bots; return l.filter(b => b.d > G.p.d + 10).sort((a, b) => a.d - b.d)[0] || null;
}
function gpDrop(x, z) { const o = { k: 'banana', x, z }, i = G.road.findIndex(q => q.z > z); i < 0 ? G.road.push(o) : G.road.splice(i, 0, o); } // الطريق مرتّب بالمسافة
function gpJump(p, v) { if (p.jy > 0) return; p.jv = v; p.jy = 1; sfx.spring(); }
function gpBox() { sfx.star(); if (G.tool) return; const l = gpAhead() ? BACK : FRONT; G.tool = l[Math.random() * l.length | 0]; if (!G.told) { G.told = true; toast(_('معك أداة! اضغط الزر البنفسجي لتستعملها.'), 2400); } }
function gpUse() { const k = G.tool; if (!k || G.stun > 0) return; G.tool = ''; TOOLS[k].use(G.p); }
function gpHit(what) { if (G.p.jy > 20) return; PLAY.gp.spin(VW / 2 + G.p.x * .75); G.p.v *= .6; }
function gpTools(dt, p) { // كل لحظة: القفزة والصواريخ وما يفعله المنافسون
  if (p.jy > 0) { p.jy += p.jv * dt; p.jv -= 1900 * dt; if (p.jy <= 0) { p.jy = 0; sfx.bump(); } } G.flash = Math.max(0, G.flash - dt);
  if (G.inc > 0 && (G.inc -= dt) <= 0) gpHit(); // صاروخ صديق وصل. القفزة والدرع يحميان
  for (const r of G.rockets) {
    r.d += Math.max(2300, p.v + 1200) * dt; const t = r.t; if (t) r.x += clamp(t.x - r.x, -520 * dt, 520 * dt); for (const o of G.road) if (gpBad(o.k) && !o.gone && Math.abs(o.z - r.d) < 60 && Math.abs(o.x - r.x) < 50) o.gone = true;
    if (t && r.d >= t.d) { r.gone = true; if (!t.i) t.slow = 2; r.boom = 1; burst(VW / 2, VH * .5, ['#ff8a2b', '#ffd23c', '#fff'], 16, 260); snd('boom', .6) || sfx.crack(); } if (r.d > p.d + GP.see) r.gone = true;
  }
  G.rockets = G.rockets.filter(r => !r.gone);
  for (const b of G.bots) { for (const o of G.road) if (o.k === 'banana' && !o.gone && o.by !== b && Math.abs(o.z - b.d) < 40 && Math.abs(o.x - b.x) < 52) { o.gone = true; b.slow = 1.6; } if ((b.wait -= dt) <= 0) { b.wait = rr(7, 13) - G.lv.hard * 2; const gap = b.d - p.d; if (gap > 150 && gap < 1400 && G.rand() < .55) { gpDrop(b.x, b.d - 60); const o = G.road.find(o => o.k === 'banana' && o.z === b.d - 60); if (o) o.by = b; } else if (gap < 500) b.fast = 1.1; } b.fast = Math.max(0, (b.fast || 0) - dt); }
}
function gpToolDraw() {
  if (G.flash > 0) { g.globalAlpha = G.flash; g.fillStyle = '#fff'; g.fillRect(0, 0, VW, VH); g.globalAlpha = 1; } if (G.inc > 0 && Math.sin(clock * 22) > 0) { g.save(); g.translate(VW / 2, VH * .62); g.scale(1.3, 1.3); shape(() => poly([[0, -26], [28, 22], [-28, 22]]), '#ff5d73', 5); g.beginPath(); g.moveTo(0, -8); g.lineTo(0, 6); g.moveTo(0, 14); g.lineTo(0, 14.500); g.lineWidth = 6; g.strokeStyle = '#fff'; g.stroke(); g.restore(); }
  const [x, y, k] = PLAY.gp.toolAt(), on = !!G.tool; g.save(); g.translate(x, y); g.scale(k, k); if (on) { const s = 1 + Math.sin(clock * 9) * .05; g.scale(s, s); } g.globalAlpha = (on ? 1 : .5) * padO('gp'); shape(() => g.arc(0, 0, 43, 0, 6.3), '#a06bff', 5); if (on) TOOLS[G.tool].pic(); else { g.font = '800 40px "Baloo Bhaijaan 2",sans-serif'; g.textAlign = 'center'; g.fillStyle = '#fff'; g.fillText('?', 0, 14); } g.restore();
}
