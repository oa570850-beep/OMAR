// ===== خرائط القفز: لكل خريطة ألوانها وأشجارها وأرضها وطبعها =====
// لإضافة خريطة: أضف سطرًا هنا، وزِد RULES.levels في apps/friends-server/src/index.js بستين، ثم شغّل check.mjs وtest-levels.mjs
// sky: [أعلى وأسفل عند البداية، أعلى وأسفل عند النهاية]، hills: [بعيد، قريب]، land: [الأرض، نقطها]، plat: [الشكل، اللون، اللون المتحرك، القمة]
// الطبع يضرب الأصل: spring نوابض، move تحرك، weak هشة، foe خصوم، star نجوم، grav جاذبية. وslip انزلاق
const MAPS = [
  { name: 'الحديقة', sky: ['#4fc4ee', '#d5f5ff', '#4fb4ee', '#ffeec4'], hills: ['#9ddfa0', '#74cf7b'], land: ['#4fb85c', '#ffb3c4'], plat: ['puff', '#ffffff', '#bfe6ff'], deco: 'tree', float: 'cloud', sun: '#ffdf57' },
  { name: 'الشاطئ', sky: ['#29b6e8', '#bff3f5', '#8a7fe0', '#ffd0b0'], hills: ['#3fa9d8', '#f7dc9a'], land: ['#f2cd7c', '#ff8a76'], plat: ['block', '#f0c67a', '#ffb0a0', '#fff3cf'], deco: 'palm', float: 'cloud', sun: '#ffe25c', spring: 2.4 },
  { name: 'الغابة', sky: ['#5fb98a', '#d9f2b8', '#2f7a68', '#a9dca0'], hills: ['#4f9a68', '#2f7a4d'], land: ['#3b8a4a', '#ff6b6b'], plat: ['block', '#a8703f', '#c08a55', '#6bc95f'], deco: 'pine', float: 'leaf', move: 1.7 },
  { name: 'بلاد الثلج', sky: ['#8fc7f0', '#eef9ff', '#5a7fc4', '#cfe6fb'], hills: ['#c5e2f5', '#ffffff'], land: ['#eaf6ff', '#a8d4f2'], plat: ['block', '#8fd0f2', '#b9b4f5', '#ffffff'], deco: 'snowpine', float: 'snow', slip: true },
  { name: 'الصحراء', sky: ['#ffb648', '#ffedc0', '#e0628a', '#ffc27a'], hills: ['#e9a860', '#d98a45'], land: ['#e3a052', '#b56a35'], plat: ['block', '#c97a45', '#a85c6c', '#f3c777'], deco: 'cactus', float: 'cloud', sun: '#fff0a0', weak: 2 },
  { name: 'أعماق البحر', sky: ['#0f6fa8', '#1fb0c4', '#1a3f8a', '#1c86b8'], hills: ['#156a9c', '#0f527f'], land: ['#d9b778', '#ff8a9a'], plat: ['puff', '#ffb3c4', '#c9b3ff'], deco: 'weed', float: 'bubble', grav: .84 },
  { name: 'عالم الحلوى', sky: ['#ff9ec7', '#fff0d9', '#b68cf0', '#ffc9e3'], hills: ['#ffc4dd', '#c98cf0'], land: ['#8a5a3c', '#ffffff'], plat: ['block', '#d99a5b', '#7fd6c2', '#ff86b5'], deco: 'lolly', float: 'cloud', star: 1.9 },
  { name: 'البركان', sky: ['#4a2038', '#e0533a', '#1f1226', '#8a2b35'], hills: ['#5a2a38', '#2f1a24'], land: ['#3a2530', '#ff8a2b'], plat: ['block', '#6a4a55', '#8a5a4a', '#ff8a2b'], deco: 'volcano', float: 'ember', foe: 1.7 },
  { name: 'السماء', sky: ['#ff8f7a', '#ffd98a', '#5b3f9b', '#ff9d9a'], hills: ['#ffd0c0', '#fff3ea'], land: ['#ffffff', '#bfe6ff'], plat: ['puff', '#fff6d6', '#ffc4dd'], deco: 'balloon', float: 'cloud', sun: '#fff0a0', move: 1.4, spring: 1.6 },
  { name: 'الفضاء', sky: ['#1b2263', '#5a4bb0', '#0d0f38', '#27266e'], hills: ['#4a4a8a', '#8a86b8'], land: ['#a5a0c8', '#7a75a5'], plat: ['puff', '#cfc8f5', '#8fe0d8'], deco: 'crater', float: 'planet', night: true, grav: .8, foe: 1.3 },
];

// ----- أشياء على التلال: x وy موضع القاعدة، وs الحجم -----
const shape = (f, fill, w = 3) => { g.beginPath(); f(); if (fill) { g.fillStyle = fill; g.fill(); } if (w) { g.lineWidth = w; g.strokeStyle = INK; g.stroke(); } };
const poly = p => { p.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath(); };
const pineTree = (a, b) => { shape(() => g.rect(-5, -14, 10, 16), '#8a5a3c'); for (let i = 0; i < 3; i++) shape(() => poly([[-32 + i * 7, -12 - i * 22], [32 - i * 7, -12 - i * 22], [0, -50 - i * 22]]), a); if (b) for (let i = 0; i < 3; i++) shape(() => poly([[-12 + i * 2, -36 - i * 22], [12 - i * 2, -36 - i * 22], [0, -50 - i * 22]]), b, 0); };
const DECO = {
  tree: k => { shape(() => g.rect(-6, -34, 12, 36), '#a8703f'); shape(() => g.arc(0, -56, 30, 0, 6.3), k % 2 ? '#5cc46a' : '#86d66b'); for (const [x, y] of [[-12, -62], [10, -48], [8, -70]]) disc(x, y, 4.5, '#ff5d73'); },
  palm: () => { shape(() => { g.moveTo(-6, 2); g.quadraticCurveTo(0, -40, 10, -74); g.lineTo(18, -72); g.quadraticCurveTo(10, -40, 7, 2); g.closePath(); }, '#c08a55'); for (const [x, y] of [[-34, -66], [-24, -92], [16, -104], [50, -90], [54, -62]]) shape(() => { g.moveTo(14, -74); g.quadraticCurveTo((x + 14) / 2, y - 16, x, y); g.quadraticCurveTo((x + 14) / 2 + 4, y + 6, 14, -74); }, '#3fae5a'); disc(8, -68, 5, '#7a4a2c'); disc(19, -66, 5, '#7a4a2c'); },
  pine: () => pineTree('#3f9a5a'), snowpine: () => pineTree('#4f9aa8', '#fff'),
  cactus: () => { for (const p of [[[-20, -34], [-20, -52]], [[20, -26], [20, -46]]]) { g.beginPath(); g.moveTo(0, p[0][1] + 6); g.lineTo(...p[0]); g.lineTo(...p[1]); g.lineWidth = 17; g.strokeStyle = INK; g.stroke(); g.lineWidth = 11; g.strokeStyle = '#4fae62'; g.stroke(); } shape(() => g.roundRect(-10, -72, 20, 74, 10), '#4fae62'); disc(0, -74, 6, '#ff7aa8'); },
  weed: k => { for (const x of [-14, 0, 14]) { const w = Math.sin(clock * 1.6 + k + x) * 8; g.beginPath(); g.moveTo(x, 4); g.bezierCurveTo(x - 14, -26, x + 14 + w, -50, x + w, -84 + Math.abs(x)); g.lineWidth = 12; g.strokeStyle = INK; g.stroke(); g.lineWidth = 7; g.strokeStyle = k % 2 ? '#3fc48a' : '#ff7a9a'; g.stroke(); } },
  lolly: k => { shape(() => g.rect(-3.5, -52, 7, 54), '#fff'); shape(() => g.arc(0, -70, 26, 0, 6.3), k % 2 ? '#ff5d8a' : '#5cc9e8'); g.beginPath(); for (let a = 0; a < 14; a += .4) g.lineTo(Math.cos(a) * a * 1.6, -70 + Math.sin(a) * a * 1.6); g.lineWidth = 5; g.strokeStyle = '#fff'; g.stroke(); },
  volcano: k => { if (k % 3) return shape(() => poly([[-26, 4], [-14, -30], [4, -44], [18, -22], [28, 4]]), '#4a2f3c'); shape(() => poly([[-70, 4], [-22, -84], [22, -84], [70, 4]]), '#5a3442'); shape(() => poly([[-22, -84], [22, -84], [14, -58], [6, -66], [0, -42], [-8, -62], [-15, -56]]), '#ff7a2b'); },
  balloon: k => { shape(() => { g.moveTo(-9, -36); g.lineTo(-20, -64); g.moveTo(9, -36); g.lineTo(20, -64); }, null, 2); shape(() => g.arc(0, -84, 30, 0, 6.3), ['#ff5d73', '#35b6f0', '#ffc928'][k % 3]); shape(() => g.ellipse(0, -84, 11, 30, 0, 0, 6.3), '#fff'); shape(() => g.roundRect(-10, -38, 20, 16, 4), '#c08a55'); },
  crater: k => { if (k % 3 === 1) { shape(() => g.rect(-2, -56, 4, 58), '#fff', 2); return shape(() => poly([[2, -56], [34, -46], [2, -34]]), '#ff5d73'); } shape(() => g.ellipse(0, -2, 30, 10, 0, 0, 6.3), '#6d6898'); shape(() => g.ellipse(0, 1, 20, 5, 0, 0, 6.3), '#57527f', 0); },
};
// ----- أشياء تسبح في الخلفية: k رقمها، وs حجمها -----
const FLOAT = {
  cloud: (x, y, k) => { g.globalAlpha = .5; puff(x, y, 90 + k * 17 % 60, '#fff', 0); },
  leaf: (x, y, k) => { g.globalAlpha = .6; g.translate(x + Math.sin(clock + k) * 16, y); g.rotate(clock * .5 + k); shape(() => { g.moveTo(-14, 0); g.quadraticCurveTo(0, -13, 14, 0); g.quadraticCurveTo(0, 13, -14, 0); }, k % 2 ? '#ffb347' : '#8fd66b', 0); },
  snow: (x, y, k) => { g.globalAlpha = .85; for (let i = 0; i < 4; i++) disc((x + i * 97 + Math.sin(clock + k + i) * 14) % (VW + 20) - 10, y + i * 23, 3 + (k + i) % 4, '#fff'); },
  bubble: (x, y, k) => { g.globalAlpha = .5; for (let i = 0; i < 2; i++) { disc(x + i * 34 + Math.sin(clock * 1.3 + k) * 8, y - i * 30, 8 + k * 5 % 14 - i * 4, '#ffffff33'); g.lineWidth = 2.5; g.strokeStyle = '#fff'; g.stroke(); } if (k % 3 === 0) { g.globalAlpha = .7; g.translate(x + 80 + Math.sin(clock * .7 + k) * 40, y + 50); shape(() => { g.ellipse(0, 0, 20, 12, 0, 0, 6.3); g.moveTo(-18, 0); g.lineTo(-32, -10); g.lineTo(-32, 10); g.closePath(); }, '#ffc04d', 0); disc(10, -3, 2.5, INK); } },
  ember: (x, y, k) => { g.globalAlpha = .75; for (let i = 0; i < 3; i++) disc((x + i * 71 + Math.sin(clock * 2 + k + i) * 12) % VW, y - i * 31, 2 + (k + i) % 3, i % 2 ? '#ffc04d' : '#ff6a2b'); },
  planet: (x, y, k) => { if (k % 3) return; g.globalAlpha = .9; g.translate(x, y); disc(0, 0, 20 + k * 3, ['#ff9d7a', '#7fd6c2', '#ffd36b'][k / 3 % 3]); g.rotate(-.3); g.beginPath(); g.ellipse(0, 0, 34 + k * 4, 8, 0, -.35, 3.5); g.lineWidth = 5; g.strokeStyle = '#ffffffcc'; g.stroke(); },
};
function drawMap(cam, T, goal) {
  const rise = Math.max(0, -(cam + VH * .72)), u = clamp(rise / (goal * 10), 0, 1), gr = g.createLinearGradient(0, 0, 0, VH);
  gr.addColorStop(0, mix(T.sky[0], T.sky[2], u)); gr.addColorStop(1, mix(T.sky[1], T.sky[3], u)); g.fillStyle = gr; g.fillRect(0, 0, VW, VH);
  if (T.night) for (const s of FAR) disc(s.x * VW, (s.y * VH * 1.1 + rise * .05) % (VH * 1.1), s.r, '#fff');
  const sy = VH * .2 + rise * .035; if (T.sun && sy < VH + 90) { disc(VW * .8, sy, 74, T.sun + '55'); disc(VW * .8, sy, 50, T.sun); }
  for (let k = 0; k < 9; k++) { g.save(); FLOAT[T.float]((k * .37 % 1) * VW, (k * 173 + rise * .16) % (VH + 220) - 110, k); g.restore(); }
  if (rise * .3 < VH) hill(VH * .66 + rise * .3, 26, 95, .6, T.hills[0]);
  const base = VH * .74 + rise * .5; if (base > VH + 130) return;
  hill(base, 20, 70, 2.4, T.hills[1]); const n = Math.max(4, Math.round(VW / 100));
  for (let k = 0; k < n; k++) { const x = VW * (k + .5) / n; g.save(); g.translate(x, base - Math.sin((x - VW / 2) / 70 + 2.4) * 20 + 8); g.scale(.95, .95); DECO[T.deco](k); g.restore(); }
}
// منصة مستطيلة لها قمة تسيل على جانبها
function slab(x, y, w, body, top) {
  shape(() => g.roundRect(x - w / 2, y, w, 26, 11), body, 4); g.save(); g.beginPath(); g.roundRect(x - w / 2, y, w, 26, 11); g.clip();
  g.beginPath(); g.moveTo(x - w / 2, y); g.lineTo(x - w / 2, y + 9); const n = Math.round(w / 16); for (let i = 0; i < n; i++) g.arc(x - w / 2 + w * (i + .5) / n, y + 9, w / n / 2, Math.PI, 0, true); g.lineTo(x + w / 2, y); g.closePath(); g.fillStyle = top; g.fill(); g.restore();
  g.beginPath(); g.roundRect(x - w / 2, y, w, 26, 11); g.lineWidth = 4; g.strokeStyle = INK; g.stroke();
}
