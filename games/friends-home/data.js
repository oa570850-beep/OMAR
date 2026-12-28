// ===== بيانات اللعبة: الشخصيات والمتجر والرسوم الصغيرة =====
const $ = id => document.getElementById(id);
const num = n => Math.round(n).toLocaleString(LOC);
let calm = matchMedia('(prefers-reduced-motion:reduce)').matches;

// eyes: مركزا العينين ونصف القطر، lid: لون الجفن، head: وسط الرأس وأعلاه وعرضه (للقبعات)، neck: موضع الوشاح، mid: وسط الوجه (للطين)
// صور webp بارتفاع ٤٤٠، والمرسومة بإحداثيات SVG الخاصة بها
const V = (eyes, lid, head = [110, 26, 180], neck = [110, 168, 96], mid) => ({ eyes, lid, head, neck, mid });
const E2 = (y, dx, r) => [[110 - dx, y], [110 + dx, y], r];
const CAST = [
  { id: 'panda', name: 'الباندا', w: 352, h: 84, cost: 0, fav: 'apple', pow: { shield: 1 }, ...V([[116, 175], [240, 172], 27], '#433a3c', [178, 20, 300], [178, 290, 210]) },
  { id: 'penguin', name: 'البطريقة', f: 1, w: 321, h: 84, cost: 0, fav: 'fish', pow: { magnet: 1 }, ...V([[97, 166], [223, 166], 25], '#fff', [160, 28, 270], [160, 258, 200]) },
  { id: 'cow', name: 'البقرة', f: 1, w: 428, h: 86, cost: 0, fav: 'carrot', pow: { shield: 1 }, ...V([[136, 171], [293, 169], 37], '#fffaf5', [214, 32, 260], [212, 290, 190]) },
  { id: 'chick', name: 'الكتكوت', w: 335, h: 80, cost: 0, fav: 'corn', pow: { hearts: 4 }, ...V([[99, 194], [236, 194], 26], '#fdd835', [167, 58, 300], [167, 290, 220]) },
  { id: 'rabbit', name: 'الأرنب', h: 100, cost: 80, fav: 'carrot', pow: { boost: 1 }, vb: [6, -62, 208, 318], ...V(E2(100, 42, 17), '#fff6f3', [112, 26, 120]) },
  { id: 'cat', name: 'القطة', f: 1, h: 84, cost: 100, fav: 'fish', pow: { magnet: 1 }, vb: [0, 6, 220, 250], ...V(E2(100, 42, 17), '#fffaf0') },
  { id: 'fox', name: 'الثعلب', h: 86, cost: 120, fav: 'honey', pow: { stars: 2 }, vb: [0, 0, 224, 256], ...V(E2(100, 42, 17), '#f47b35', [110, 28, 170]) },
  { id: 'frog', name: 'الضفدع', h: 82, cost: 140, fav: 'apple', pow: { stars: 2 }, vb: [4, 8, 212, 246], ...V([[62, 50], [158, 50], 23], '#6fd058', [110, 46, 110], [110, 170, 100], [110, 104]) },
  { id: 'koala', name: 'الكوالا', h: 86, cost: 160, fav: 'corn', pow: { hearts: 4 }, vb: [-20, 2, 260, 254], ...V(E2(98, 46, 17), '#a9b8cb') },
  { id: 'lion', name: 'الأسد', h: 92, cost: 180, fav: 'honey', pow: { shield: 1 }, vb: [-14, -14, 248, 272], ...V(E2(98, 36, 16), '#ffc74a', [110, 22, 190], [110, 184, 92]) },
  { id: 'elephant', name: 'الفيل', h: 86, cost: 200, fav: 'apple', pow: { hearts: 4 }, vb: [-32, -2, 284, 260], ...V(E2(98, 46, 17), '#8fc7f2', [110, 26, 180], [100, 182, 92]) },
  { id: 'dino', name: 'الديناصور', h: 92, cost: 240, fav: 'cake', pow: { boost: 1 }, vb: [6, -22, 214, 280], ...V(E2(84, 44, 17), '#3cc4b4', [110, 24, 160], [110, 170, 96]) },
];
for (const c of CAST) {
  if (c.vb) { // توحيد الإحداثيات على ارتفاع ٤٤٠
    const [x, y, w, h] = c.vb, k = 440 / h, P = p => [(p[0] - x) * k, (p[1] - y) * k];
    c.w = w * k; c.eyes = [P(c.eyes[0]), P(c.eyes[1]), c.eyes[2] * k];
    c.head = [...P(c.head), c.head[2] * k]; c.neck = [...P(c.neck), c.neck[2] * k]; if (c.mid) c.mid = P(c.mid);
    c.src = 'data:image/svg+xml,' + encodeURIComponent(ART[c.id]);
  } else c.src = `img/${c.id}.webp`;
  c.box = { w: c.w };
}
const byId = Object.fromEntries(CAST.map(c => [c.id, c]));

const wrap = (inner, vb = '0 0 100 100', cls = '') => `<svg class="${cls}" viewBox="${vb}" aria-hidden="true"><g stroke="${K}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">${inner}</g></svg>`;
const rc = (x, y, w, h, r, f, m = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" ${m}/>`;

const HEART = 'M0 34 C-44 6 -40 -30 -18 -30 Q0 -30 0 -10 Q0 -30 18 -30 C40 -30 44 6 0 34Z';
const ICON = {
  // طعام
  soup: pa('M12 48 H88 C88 74 72 86 50 86 C28 86 12 74 12 48Z', '#4fb4ee') + el(50, 48, 38, 11, '#ffb347') + el(40, 47, 6, 3, '#ff7a3d', NS) + el(60, 49, 7, 3, '#7ddc6f', NS) + pa('M36 30 q-6 -8 0 -16 M52 28 q-6 -8 0 -16 M66 30 q-6 -8 0 -16', 'none', 'stroke-width="4"'),
  apple: pa('M50 32 C70 18 92 32 88 58 C84 82 66 92 50 84 C34 92 16 82 12 58 C8 32 30 18 50 32Z', '#ff5d5d') + pa('M50 32 q-1 -12 5 -20') + pa('M56 20 q14 -12 24 -4 q-8 14 -24 4Z', '#62c462') + pa('M24 50 q2 -12 12 -14', 'none', 'stroke="#fff" stroke-width="6"'),
  carrot: pa('M34 32 C46 20 66 30 66 44 C62 66 38 84 18 90 C12 90 10 86 12 80 C18 58 24 42 34 32Z', '#ff8a2b') + pa('M58 32 C58 18 66 10 74 10 M62 36 C72 24 82 20 90 24 M64 42 q14 -4 22 0', 'none', 'stroke="#2f9e44" stroke-width="8"') + pa('M30 48 l12 7 M24 64 l9 5 M48 36 l8 8', 'none', 'stroke-width="4"'),
  fish: pa('M66 50 L92 28 Q86 50 92 74Z', '#4f9be0') + pa('M8 52 C22 22 56 24 74 50 C56 78 22 80 8 52Z', '#7cc3ff') + el(28, 46, 5, 5, K, NS) + pa('M44 36 q10 14 0 30 M56 42 q5 9 0 17', 'none', 'stroke-width="4"'),
  corn: pa('M50 8 C70 14 74 50 64 82 L36 82 C26 50 30 14 50 8Z', '#ffd43b') + pa('M36 30 h28 M34 46 h32 M35 62 h30 M44 14 v60 M56 14 v60', 'none', 'stroke="#e0a400" stroke-width="3"') + pa('M20 48 C36 56 44 74 48 92 C28 92 16 74 20 48Z', '#62c462') + pa('M80 48 C64 56 56 74 52 92 C72 92 84 74 80 48Z', '#62c462'),
  honey: pa('M20 38 H80 C90 50 88 90 72 92 H28 C12 90 10 50 20 38Z', '#ffb02e') + rc(16, 24, 68, 16, 7, '#fff0c2') + pa('M32 40 v12 q6 8 12 0 v-4 q5 6 10 0 v14 q7 8 14 0 v-22Z', '#ffe08a', 'stroke-width="3"') + rc(30, 66, 40, 16, 6, '#fff', 'stroke-width="3"'),
  cake: pa('M14 50 H86 V84 Q50 94 14 84Z', '#ffe0b0') + pa('M14 50 C14 28 86 28 86 50 C82 62 74 60 70 54 C64 66 54 64 50 54 C44 66 34 62 30 54 C26 60 16 62 14 50Z', '#ff9db5') + el(50, 26, 9, 9, '#ff4d5e') + pa('M50 17 q2 -9 10 -10'),
  // دواء
  therm: pa('M42 14 q8 -10 16 0 V58 A18 18 0 1 1 42 58Z', '#fff') + el(50, 73, 10, 10, '#ff4d5e', NS) + pa('M50 72 V34', 'none', 'stroke="#ff4d5e" stroke-width="8"') + pa('M66 24 h10 M66 36 h7 M66 48 h10', 'none', 'stroke-width="4"'),
  vita: rc(26, 10, 48, 18, 5, '#fff') + rc(22, 26, 56, 66, 12, '#ffb52e') + rc(22, 44, 56, 30, 0, '#fff', 'stroke-width="4"') + '<circle cx="39" cy="59" r="8" fill="#ff5d73"/><circle cx="61" cy="59" r="8" fill="#5cc46a"/>',
  herb: rc(39, 8, 22, 16, 4, '#fff') + pa('M37 24 H63 V36 C76 42 78 50 78 58 V84 Q78 92 70 92 H30 Q22 92 22 84 V58 C22 50 24 42 37 36Z', '#5cc46a') + pa('M34 76 C32 56 46 48 68 50 C68 70 56 82 34 76Z', '#c9f2a8') + pa('M34 78 Q46 66 58 59', 'none'),
  power: rc(38, 8, 24, 14, 4, '#ffc928') + pa('M38 22 H62 V36 L82 78 Q86 92 72 92 H28 Q14 92 18 78 L38 36Z', '#9b6bff') + pa('M50 46 L55 58 68 59 58 67 61 80 50 73 39 80 42 67 32 59 45 58Z', '#ffc928', 'stroke-width="4"'),
  syrup: rc(38, 8, 24, 16, 4, '#fff') + pa('M36 24 H64 V34 C76 38 78 46 78 54 V86 Q78 92 72 92 H28 Q22 92 22 86 V54 C22 46 24 38 36 34Z', '#ff7fa0') + rc(24, 52, 52, 26, 0, '#fff', 'stroke-width="4"') + `<path transform="translate(50 65) scale(.32)" d="${HEART}" fill="#ff4d5e"/>`,
  band: `<g transform="rotate(-35 50 50)">` + rc(8, 34, 84, 32, 16, '#ffd2a6') + rc(34, 34, 32, 32, 0, '#fff0de', 'stroke-width="4"') + el(43, 44, 2.5, 2.5, K, NS) + el(57, 44, 2.5, 2.5, K, NS) + el(43, 56, 2.5, 2.5, K, NS) + el(57, 56, 2.5, 2.5, K, NS) + '</g>',
  cotton: pa('M88 12 L48 56 M94 24 L56 64', 'none', 'stroke-width="9"') + pa('M88 12 L48 56 M94 24 L56 64', 'none', 'stroke="#c9d6df" stroke-width="3"') + pa('M20 62 q-6 -18 14 -20 q12 -10 22 4 q16 6 8 22 q2 18 -16 18 q-16 10 -24 -6 q-12 -6 -4 -18Z', '#fff'),
  cream: `<g transform="rotate(38 50 50)">` + pa('M30 6 H70 L64 70 H36Z', '#5cc9b0') + rc(26, 2, 48, 12, 4, '#fff') + rc(40, 70, 20, 16, 4, '#fff') + pa('M50 26 v20 M40 36 h20', 'none', 'stroke="#fff" stroke-width="8"') + '</g>',
  gauze: el(42, 46, 32, 32, '#fffdf6') + el(42, 46, 18, 18, '#fff', 'stroke-width="4"') + el(42, 46, 6, 6, '#d9cdb8', 'stroke-width="4"') + pa('M42 78 H92 V62 H70', '#fffdf6') + pa('M80 64 v12', 'none', 'stroke-width="3" stroke-dasharray="3 6"'),
  paste: pa('M20 18 L80 18 L70 74 H30Z', '#fff') + pa('M24 34 H76 L73 52 H27Z', '#4bc6a8', 'stroke-width="3"') + rc(36, 74, 28, 16, 4, '#ff5d73') + pa('M16 10 H84 V20 H16Z', '#4bc6a8'),
  brush: `<g transform="rotate(-35 50 50)">` + rc(4, 46, 92, 13, 6, '#4b9bff') + rc(62, 28, 30, 20, 4, '#fff') + pa('M69 30 v16 M77 30 v16 M85 30 v16', 'none', 'stroke-width="3"') + '</g>' + el(74, 14, 7, 7, '#cdefff', 'stroke-width="3"') + el(90, 24, 5, 5, '#cdefff', 'stroke-width="3"'),
  pick: pa('M12 88 L62 38 Q74 26 84 34 Q90 42 80 48', 'none', 'stroke-width="15"') + pa('M12 88 L62 38 Q74 26 84 34 Q90 42 80 48', 'none', 'stroke="#c9d6df" stroke-width="6"') + pa('M14 86 L36 64', 'none', 'stroke="#ff9db5" stroke-width="8"'),
  fill: pa('M20 34 C20 12 42 14 50 20 C58 14 80 12 80 34 C80 56 72 60 68 82 C66 92 58 90 56 78 C54 64 46 64 44 78 C42 90 34 92 32 82 C28 60 20 56 20 34Z', '#fff') + pa('M72 10 q2 12 14 14 q-12 2 -14 14 q-2 -12 -14 -14 q12 -2 14 -14Z', '#ffc928', 'stroke-width="3"'),
  ice: pa('M22 36 C8 60 18 90 50 90 C82 90 92 60 78 36 C64 28 36 28 22 36Z', '#9fdcff') + rc(34, 12, 32, 20, 6, '#4b9bff') + pa('M50 44 v34 M35 52 l30 18 M65 52 l-30 18', 'none', 'stroke="#fff" stroke-width="6"'),
  splint: rc(18, 8, 18, 84, 6, '#d9a05b') + rc(64, 8, 18, 84, 6, '#d9a05b') + rc(10, 24, 80, 13, 5, '#fff') + rc(10, 62, 80, 13, 5, '#fff'),
  cast: pa('M16 42 H84 L76 90 H24Z', '#7cb8e8') + pa('M12 42 C16 24 32 32 40 22 C52 10 66 22 70 30 C82 26 90 34 88 42 Q50 54 12 42Z', '#fff') + pa('M60 24 L84 4', 'none', 'stroke-width="9"'),
  drops: pa('M34 44 H66 V84 Q66 92 58 92 H42 Q34 92 34 84Z', '#8ad0ff') + rc(30, 32, 40, 14, 4, '#fff') + pa('M42 32 V20 Q42 6 50 6 Q58 6 58 20 V32Z', '#ff7fa0') + pa('M50 56 q-10 14 0 20 q10 -6 0 -20Z', '#fff', 'stroke-width="3"') + pa('M82 60 q-9 14 0 18 q9 -4 0 -18Z', '#6cc4ff', 'stroke-width="3"'),
  patch: pa('M6 26 L34 40 M94 22 L68 38', 'none', 'stroke-width="7"') + pa('M26 38 Q50 28 76 38 Q80 78 50 84 Q22 78 26 38Z', '#3a3f63') + pa('M50 70 C36 60 36 48 44 48 Q50 48 50 54 Q50 48 56 48 C64 48 64 60 50 70Z', '#ff5d73', 'stroke-width="3"'),
  tweeze: pa('M80 10 Q48 30 18 88 M90 20 Q70 52 18 88', 'none', 'stroke-width="13"') + pa('M80 10 Q48 30 18 88 M90 20 Q70 52 18 88', 'none', 'stroke="#c9d6df" stroke-width="5"') + el(85, 14, 9, 9, '#c9d6df'),
  steth: pa('M22 10 V34 Q22 56 40 56 Q58 56 58 34 V10 M40 56 V68 Q40 88 58 88 Q74 88 74 70', 'none', 'stroke-width="12"') + pa('M22 10 V34 Q22 56 40 56 Q58 56 58 34 V10 M40 56 V68 Q40 88 58 88 Q74 88 74 70', 'none', 'stroke="#ff7fa0" stroke-width="5"') + el(76, 58, 15, 15, '#c9d6df') + el(76, 58, 6, 6, '#fff', 'stroke-width="3"'),
  oil: pa('M30 40 H70 Q82 52 82 66 Q82 92 50 92 Q18 92 18 66 Q18 52 30 40Z', '#ffd35c') + rc(36, 14, 28, 26, 6, '#8a5a36') + pa('M50 52 q-13 18 0 26 q13 -8 0 -26Z', '#fff', 'stroke-width="3"'),
  bottle: rc(18, 28, 64, 64, 20, '#ff7d8b') + rc(38, 8, 24, 22, 5, '#fff') + pa('M50 76 C32 62 32 46 42 46 Q50 46 50 54 Q50 46 58 46 C68 46 68 62 50 76Z', '#fff', 'stroke-width="3"'),
  cloth: pa('M12 30 Q30 14 50 26 Q70 38 90 22 L86 74 Q68 88 50 76 Q32 64 14 82Z', '#8ad0ff') + pa('M26 44 q12 -8 24 0 M50 58 q12 8 24 0', 'none', 'stroke="#fff" stroke-width="5"') + pa('M30 84 v8 M70 84 v8', 'none', 'stroke="#2f9be0" stroke-width="6"'),
  powder: pa('M30 36 H70 L74 90 H26Z', '#ffb7d0') + pa('M30 36 Q30 14 50 14 Q70 14 70 36Z', '#fff') + el(42, 26, 2, 2, K, NS) + el(50, 22, 2, 2, K, NS) + el(58, 26, 2, 2, K, NS) + rc(36, 52, 28, 22, 5, '#fff', 'stroke-width="3"') + el(14, 20, 5, 5, '#fff', 'stroke-width="3"') + el(84, 14, 6, 6, '#fff', 'stroke-width="3"') + el(20, 40, 4, 4, '#fff', 'stroke-width="3"'),
  tissue: rc(12, 48, 76, 42, 8, '#7ac7f0') + pa('M32 50 Q30 26 44 10 Q50 24 62 14 Q74 30 68 50Z', '#fff') + pa('M28 50 h44') + el(32, 70, 6, 6, '#fff', NS) + el(52, 70, 6, 6, '#fff', NS) + el(72, 70, 6, 6, '#fff', NS),
  steam: pa('M16 50 H74 V72 Q74 90 56 90 H34 Q16 90 16 72Z', '#ff8a5c') + pa('M74 56 q18 0 14 14 q-4 10 -16 8') + pa('M30 40 q-8 -10 0 -18 q8 -8 0 -16 M46 40 q-8 -10 0 -18 q8 -8 0 -16 M62 40 q-8 -10 0 -18 q8 -8 0 -16', 'none', 'stroke="#8ec7ea" stroke-width="6"'),
  glass: pa('M22 12 H78 L70 90 H30Z', '#e6f8ff') + pa('M26 38 Q38 30 50 38 T74 38 L70 88 H31Z', '#6cc4ff', 'stroke-width="3"') + el(42, 58, 4, 4, '#fff', NS) + el(56, 70, 5, 5, '#fff', NS),
  spray: pa('M34 44 H70 V84 Q70 92 62 92 H42 Q34 92 34 84Z', '#5cc9b0') + pa('M40 44 V30 H66 V44 M40 30 H22 V20 H66 V30', '#fff') + pa('M12 14 l-6 -4 M10 25 h-7 M12 34 l-6 4', 'none', 'stroke="#2f9be0"') + pa('M52 56 v22 M41 67 h22', 'none', 'stroke="#fff" stroke-width="7"'),
  kit: rc(10, 28, 80, 58, 12, '#fff') + pa('M34 28 V18 Q34 10 42 10 H58 Q66 10 66 18 V28') + `<path transform="translate(50 58) scale(.62)" d="${HEART}" fill="#ff4d5e"/>`,
  // أدوات
  sponge: rc(12, 32, 76, 46, 14, '#ffd43b') + el(32, 48, 5, 4, '#e0a400', NS) + el(56, 60, 6, 5, '#e0a400', NS) + el(70, 45, 4, 4, '#e0a400', NS) + el(28, 28, 12, 12, '#fff', 'stroke-width="4"') + el(50, 22, 15, 15, '#fff', 'stroke-width="4"') + el(72, 28, 10, 10, '#fff', 'stroke-width="4"'),
  shower: pa('M78 90 V34 Q78 12 56 12 Q38 12 38 28', 'none', 'stroke-width="15"') + pa('M78 90 V34 Q78 12 56 12 Q38 12 38 28', 'none', 'stroke="#c9d6df" stroke-width="6"') + pa('M14 46 Q14 28 38 28 Q62 28 62 46Z', '#c9d6df') + pa('M22 58 v10 M38 58 v14 M54 58 v10 M30 78 v8 M46 78 v8', 'none', 'stroke="#2f9be0" stroke-width="6"'),
  towel: pa('M18 22 H82 V84 H18Z', '#ff9db5') + pa('M18 66 H82 M18 74 H82', 'none', 'stroke="#fff" stroke-width="5"') + pa('M26 84 v8 M38 84 v8 M50 84 v8 M62 84 v8 M74 84 v8', 'none', 'stroke-width="4"') + rc(8, 12, 84, 14, 7, '#fff'),
  tub: pa('M10 48 H90 C90 74 80 82 66 82 H34 C20 82 10 74 10 48Z', '#fff') + pa('M26 82 l-5 10 M74 82 l5 10') + el(28, 40, 11, 11, '#cdefff') + el(48, 34, 14, 14, '#cdefff') + el(70, 40, 11, 11, '#cdefff') + pa('M8 48 H92', 'none', 'stroke-width="7"'),
  hand: pa('M38 88 Q22 70 14 54 Q12 44 22 46 L34 58 V18 Q34 9 42 9 Q50 9 50 18 V42 Q52 36 59 38 Q65 39 65 46 Q68 41 74 44 Q79 46 79 52 Q88 50 88 60 V70 Q88 80 78 90Z', '#fffaf0'),
  moon: pa('M64 10 A42 42 0 1 0 90 62 A34 34 0 0 1 64 10Z', '#ffe27a') + pa('M66 28 h16 l-16 18 h16', 'none', 'stroke-width="6"'),
  jump: pa('M50 48 L28 94 M50 48 L72 94 M22 94 H78', 'none', 'stroke-width="7"') + el(50, 44, 35, 35, '#fff6dc') + pa('M50 9 V79 M15 44 H85 M25 19 L75 69 M75 19 L25 69', 'none', 'stroke-width="3.500"') + [[50, 9, '#ff5d73'], [85, 44, '#ffc928'], [50, 79, '#5cc46a'], [15, 44, '#4fb4ee'], [75, 19, '#b07bff'], [25, 69, '#b07bff'], [25, 19, '#ff9d3d'], [75, 69, '#ff9d3d']].map(([x, y, f]) => el(x, y, 8, 8, f, 'stroke-width="4"')).join('') + el(50, 44, 7, 7, '#ff5d73', 'stroke-width="4"'), // عجلة مدينة الألعاب
  shop: pa('M18 44 V88 H82 V44', '#fff0c2') + pa('M12 18 H88 L94 42 Q84 54 74 42 Q62 54 50 42 Q38 54 26 42 Q16 54 6 42Z', '#ff5d73') + pa('M30 19 L26 42 Q38 54 50 42 V19Z', '#fff', 'stroke-width="4"') + pa('M70 19 L74 42 Q84 52 92 42 L87 19Z', '#fff', 'stroke-width="4"') + rc(40, 60, 22, 28, 3, '#8ad0ff'),
  book: rc(16, 12, 68, 78, 10, '#7a5cff') + rc(28, 24, 44, 40, 8, '#fff', 'stroke-width="4"') + pa('M50 56 C36 46 36 34 44 34 Q50 34 50 40 Q50 34 56 34 C64 34 64 46 50 56Z', '#ff5d73', 'stroke-width="3"') + pa('M32 76 h36'),
  street: pa('M34 92 L44 12 H56 L66 92Z', '#7b8698') + pa('M50 22 v12 M50 46 v12 M50 72 v12', 'none', 'stroke="#fff" stroke-width="6"') + pa('M20 92 V58 M20 58 C6 58 4 36 20 32 C36 36 34 58 20 58Z', '#62c462') + pa('M74 92 V56 H94 V92Z', '#ffb347'),
  // زينة الغرفة
  plant: pa('M50 60 C48 34 30 22 14 24 C16 44 32 58 50 60 C46 34 50 14 62 6 C74 22 68 44 50 60 C60 44 76 36 90 40 C86 56 68 64 50 60Z', '#5cc46a') + pa('M28 60 H72 L66 92 H34Z', '#ff8a5c'),
  ball: el(50, 54, 36, 36, '#ff5d73') + pa('M16 46 Q50 66 84 46 M50 18 Q34 54 50 90', 'none') + pa('M24 36 q8 -12 18 -12', 'none', 'stroke="#fff" stroke-width="6"'),
  frame: rc(10, 16, 80, 68, 6, '#c98a4b') + rc(20, 26, 60, 48, 2, '#aee6ff', 'stroke-width="4"') + el(66, 40, 7, 7, '#ffd43b', NS) + pa('M22 72 L40 48 L54 66 L62 56 L78 72Z', '#62c462', 'stroke-width="3"'),
  lights: pa('M4 26 Q50 62 96 26') + pa('M16 36 l-4 16 14 -6Z', '#ff5d73') + pa('M36 42 l-2 17 13 -9Z', '#ffd43b') + pa('M58 43 l2 17 9 -13Z', '#5cc46a') + pa('M78 37 l8 15 5 -15Z', '#4b9bff'),
};

// بيوت الحيوان، إطارها ٣٠٠×٢٦٠ وأرضها عند ٢٥٠
const HOUSE = {
  box: pa('M50 150 L20 176 L60 190 M250 150 L280 176 L240 190', '#d9a566') + rc(50, 150, 200, 100, 4, '#d9a566') + pa('M50 150 H250 L234 172 H66Z', '#a87642') + pa('M120 206 q30 24 60 0', 'none', 'stroke="#a87642"'),
  wood: rc(48, 110, 204, 140, 6, '#d08a4a') + pa('M48 146 H252 M48 182 H252 M48 218 H252', 'none', 'stroke="#a5642e" stroke-width="4"') + pa('M150 16 L284 122 L262 142 L150 54 L38 142 L16 122Z', '#e2574c') + pa('M100 250 V178 A50 50 0 0 1 200 178 V250Z', '#5b3723') + el(150, 92, 15, 15, '#fff0c2'),
  color: rc(40, 108, 220, 142, 8, '#ffd8e4') + pa('M196 60 V18 H228 V84', '#ffb347') + pa('M150 12 L290 118 H10Z', '#7a5cff') + pa('M100 250 V178 A50 50 0 0 1 200 178 V250Z', '#46307f') + rc(52, 140, 36, 36, 6, '#aee6ff') + rc(212, 140, 36, 36, 6, '#aee6ff') + pa('M70 140 v36 M52 158 h36 M230 140 v36 M212 158 h36', 'none', 'stroke-width="4"') + pa('M150 98 C124 80 124 56 138 56 Q150 56 150 68 Q150 56 162 56 C176 56 176 80 150 98Z', '#ff5d73') + both(el(66, 184, 8, 8, '#ffd43b', 'stroke-width="3"')).replace('1 0 0 1 220 0', '1 0 0 1 300 0'),
  castle: pa('M150 40 V6 l34 12 -34 12', '#ff5d73') + rc(70, 84, 160, 166, 0, '#bfe0ff') + pa('M70 84 V62 H94 V74 H116 V62 H140 V74 H160 V62 H184 V74 H206 V62 H230 V84Z', '#bfe0ff') + pa('M12 250 V96 H78 V250Z M222 250 V96 H288 V250Z', '#d9ecff') + pa('M4 98 L45 30 L86 98Z M214 98 L255 30 L296 98Z', '#ff8fb3') + pa('M100 250 V178 A50 50 0 0 1 200 178 V250Z', '#3d4f8a') + rc(34, 124, 22, 34, 11, '#ffe27a') + rc(244, 124, 22, 34, 11, '#ffe27a') + el(150, 104, 14, 14, '#ffd43b'),
};

// الملابس، ترسم حول نقطة الأصل: القبعات عرضها ١٠٠ وقاعدتها عند ٠، والرقبة عرضها ١٠٠
const WEAR = {
  beanie: ['hat', 'قبعة صوف', 25, pa('M-50 -4 C-52 -66 52 -66 50 -4Z', '#4b9bff') + rc(-56, -18, 112, 26, 12, '#fff') + el(0, -60, 14, 14, '#fff') + pa('M-24 -22 v-20 M0 -22 v-26 M24 -22 v-20', 'none', 'stroke="#256fc4"')],
  party: ['hat', 'قبعة حفلة', 35, pa('M-34 2 L0 -84 L34 2 Q0 14 -34 2Z', '#ff5d73') + pa('M-24 -22 Q0 -12 25 -20 M-13 -50 Q0 -44 14 -48', 'none', 'stroke="#ffd43b" stroke-width="8"') + el(0, -84, 11, 11, '#ffd43b')],
  flower: ['hat', 'زهرة', 20, `<g transform="translate(-30 -2)">` + [0, 1, 2, 3, 4].map(i => el(Math.cos(i * 1.257) * 17, Math.sin(i * 1.257) * 17, 13, 13, '#ff9db5')).join('') + el(0, 0, 10, 10, '#ffd43b') + '</g>'],
  night: ['hat', '', 0, pa('M-46 -2 C-46 -52 6 -84 52 -50 C70 -36 76 -18 74 2 C62 -22 50 -28 46 -4Z', '#7a8cff') + pa('M-30 -34 l8 8 M0 -50 l4 10 M28 -48 l-2 10', 'none', 'stroke="#ffe27a" stroke-width="7"') + rc(-54, -14, 108, 22, 11, '#fff') + el(74, 8, 12, 12, '#fff')],
  crown: ['hat', 'تاج', 150, pa('M-42 4 L-50 -46 L-22 -22 L0 -58 L22 -22 L50 -46 L42 4 Q0 14 -42 4Z', '#ffd43b') + el(0, -8, 7, 8, '#ff4d5e', 'stroke-width="3"') + el(-26, -9, 5, 5, '#4b9bff', 'stroke-width="3"') + el(26, -9, 5, 5, '#4b9bff', 'stroke-width="3"')],
  scarf: ['neck', 'وشاح', 30, pa('M18 6 L40 58 L64 50 L48 2Z', '#e2574c') + pa('M-56 -10 Q0 14 56 -10 Q64 8 52 14 Q0 34 -52 14 Q-64 8 -56 -10Z', '#ff6b5e') + pa('M-26 2 v18 M4 6 v18 M32 0 v18', 'none', 'stroke="#fff" stroke-width="7"')],
  bow: ['neck', 'ربطة أنيقة', 30, pa('M0 8 L-38 -14 V30Z M0 8 L38 -14 V30Z', '#7a5cff') + el(0, 8, 11, 11, '#ffd43b')],
  bell: ['neck', 'طوق وجرس', 45, pa('M-54 -6 Q0 22 54 -6', 'none', 'stroke-width="17"') + pa('M-54 -6 Q0 22 54 -6', 'none', 'stroke="#ff5d73" stroke-width="9"') + el(0, 22, 15, 15, '#ffd43b') + pa('M-14 24 H14 M0 26 v8')],
  shades: ['eyes', 'نظارة شمسية', 60, 'shades'],
  hearts: ['eyes', 'نظارة قلوب', 80, 'hearts'],
  cape: ['back', 'عباءة البطل', 120, ''],
};
const GOODS = [
  { id: 'apple', t: 'food', name: 'تفاحة', cost: 4, fill: 25 }, { id: 'carrot', t: 'food', name: 'جزرة', cost: 4, fill: 25 }, { id: 'corn', t: 'food', name: 'ذرة', cost: 5, fill: 30 },
  { id: 'fish', t: 'food', name: 'سمكة', cost: 7, fill: 40 }, { id: 'honey', t: 'food', name: 'عسل', cost: 8, fill: 40 }, { id: 'cake', t: 'food', name: 'كعكة', cost: 12, fill: 55 },
  { id: 'vita', t: 'med', name: 'فيتامينات', cost: 10, hp: 10 }, { id: 'herb', t: 'med', name: 'شراب الأعشاب', cost: 18, hp: 20 }, { id: 'power', t: 'med', name: 'دواء القوة', cost: 35, hp: 40 }, // hp ما يزيده من الصحة
  { id: 'wood', t: 'house', name: 'بيت خشبي', cost: 60 }, { id: 'color', t: 'house', name: 'بيت ملوّن', cost: 160, need: 1 }, { id: 'castle', t: 'house', name: 'قلعة', cost: 350, need: 2 },
  ...Object.entries(WEAR).filter(([, w]) => w[2]).map(([id, w]) => ({ id, t: 'wear', name: w[1], cost: w[2], need: w[2] >= 120 ? 2 : 0 })),
  { id: 'plant', t: 'decor', name: 'نبتة', cost: 25 }, { id: 'ball', t: 'decor', name: 'كرة', cost: 30 }, { id: 'frame', t: 'decor', name: 'لوحة', cost: 40 }, { id: 'lights', t: 'decor', name: 'أعلام الزينة', cost: 70 },
];
const good = Object.fromEntries(GOODS.map(o => [o.id, o]));

const G5 = `stroke="${K}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"`;
const FXS = `<path d="M0 -34 L10 -12 34 -9 17 8 21 32 0 21 -21 32 -17 8 -34 -9 -10 -12Z" fill="#ffc928" stroke="${K}" stroke-width="8" stroke-linejoin="round"/>`;
function wearSvg(c, wear, behind) {
  let s = ''; const [hx, hy, hw] = c.head, [nx, ny, nw] = c.neck, [a, b, r] = c.eyes;
  if (behind) return wear.back ? `<g ${G5.replace('"6"', '"11"')}>${pa(`M${nx - nw * .42} ${ny - 20} C${nx - nw * .8} ${ny + 60} ${nx - nw * 1} 400 ${nx - nw * 1.05} 428 Q${nx} 462 ${nx + nw * 1.05} 428 C${nx + nw} 400 ${nx + nw * .8} ${ny + 60} ${nx + nw * .42} ${ny - 20}Z`, '#e2364a')}</g>` : '';
  if (wear.neck) s += `<g ${G5} transform="translate(${nx} ${ny}) scale(${nw / 112})">${WEAR[wear.neck][3]}</g>`;
  if (wear.eyes) {
    const d = b[0] - a[0], q = Math.min(d * .4, r * 1.65), my = (a[1] + b[1]) / 2;
    s += `<g ${G5.replace('"6"', '"9"')}><path d="M${a[0] + q} ${my} Q${(a[0] + b[0]) / 2} ${my - 12} ${b[0] - q} ${my}" fill="none"/>` + [a, b].map(e => wear.eyes === 'shades'
      ? `<path d="M${e[0] - q} ${e[1] - q * .7} H${e[0] + q} Q${e[0] + q} ${e[1] + q} ${e[0]} ${e[1] + q} Q${e[0] - q} ${e[1] + q} ${e[0] - q} ${e[1] - q * .7}Z" fill="#2c2f4a"/><path d="M${e[0] - q * .5} ${e[1] + q * .2} L${e[0]} ${e[1] - q * .4}" stroke="#fff"/>`
      : `<g transform="translate(${e[0]} ${e[1]}) scale(${q / 32})"><path d="${HEART}" fill="#ff5d73cc"/></g>`).join('') + '</g>';
  }
  if (wear.hat) s += `<g ${G5} transform="translate(${hx} ${hy + hw * .05}) scale(${hw * .0046})">${WEAR[wear.hat][3]}</g>`;
  return s;
}
// مواضع بقع الطين حول الوجه وعلى البطن
function mudAt(c) {
  const [a, b] = c.eyes, d = Math.min(b[0] - a[0], 170), [x, y] = c.mid || [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
  return [[x - d * .22, y - d * .6], [x + d * .72, y + d * .48], [x - d * .7, y + d * .56], [c.neck[0] + 22, 352], [c.neck[0] - 34, 392]];
}
const BLOB = 'M-30 -4 C-34 -26 -12 -30 -2 -22 C10 -34 34 -22 28 -4 C40 10 22 30 6 22 C-6 34 -32 22 -30 -4Z';
// رسم الحيوان كاملًا: حالته ومرضه وطينه ورغوته وملابسه
function petSvg(id, st, o = {}) {
  const c = byId[id], [a, b, r] = c.eyes, sick = st.hp < 40, weak = st.hp < 80, S = r * 1.12, wear = st.wear || {};
  const lid = (e, k, cls = '') => k >= 1
    ? `<g class="${cls}"><circle cx="${e[0]}" cy="${e[1]}" r="${S}" fill="${c.lid}"/><path d="M${e[0] - r * .8} ${e[1]} q${r * .8} ${r * .7} ${r * 1.6} 0" fill="none" stroke="${K}" stroke-width="8" stroke-linecap="round"/></g>`
    : (() => { // جفن مائل إلى الخارج: نظرة حزينة لا غاضبة
      const o = e === a ? -1 : 1, lo = (k - .1) * r * 1.1, hi = (k - 1.05) * r, X = y => Math.sqrt(S * S - y * y), p = `${e[0] + o * X(lo)} ${e[1] + lo}`, q = `${e[0] - o * X(hi)} ${e[1] + hi}`;
      return `<path d="M${p} A${S} ${S} 0 0 ${o < 0 ? 1 : 0} ${q}Z" fill="${c.lid}"/><path d="M${p} L${q}" stroke="${K}" stroke-width="8" stroke-linecap="round"/>`;
    })();
  const smile = e => `<circle cx="${e[0]}" cy="${e[1]}" r="${S}" fill="${c.lid}"/><path d="M${e[0] - r * .8} ${e[1] + r * .3} q${r * .8} ${-r * 1.1} ${r * 1.6} 0" fill="none" stroke="${K}" stroke-width="9" stroke-linecap="round"/>`;
  const lids = o.happy ? smile(a) + smile(b) : o.sleep ? lid(a, 1) + lid(b, 1) : sick ? lid(a, .62) + lid(b, .62) : weak ? lid(a, .22) + lid(b, .22) : lid(a, 1, 'blink') + lid(b, 1, 'blink');
  const by = r * 1.75, brow = weak && !o.sleep && !o.happy && !wear.eyes ? `<path d="M${a[0] - r * .7} ${a[1] - by + 8} L${a[0] + r * .6} ${a[1] - by - r * .4} M${b[0] + r * .7} ${b[1] - by + 8} L${b[0] - r * .6} ${b[1] - by - r * .4}" stroke="${id === 'penguin' ? '#fff' : K}" stroke-width="9" stroke-linecap="round"/>` : '';
  const mud = mudAt(c).map(([x, y], i) => `<g data-mud="${i}" opacity="${st.mud[i]}" transform="translate(${x} ${y}) rotate(${i * 70})"><path d="${BLOB}" fill="#8a5a36" stroke="#5e3a20" stroke-width="5"/><circle cx="38" cy="22" r="6" fill="#8a5a36"/><circle cx="-6" cy="-6" r="5" fill="#a97549"/></g>`
    + `<g data-foam="${i}" opacity="${st.foam[i]}" transform="translate(${x} ${y})" stroke="#7cc3e8" stroke-width="4" fill="#fff"><circle cx="-22" cy="6" r="18"/><circle cx="20" cy="10" r="20"/><circle cx="0" cy="-12" r="24"/><circle cx="4" cy="16" r="15"/><circle cx="-30" cy="-10" r="11" fill="#ffe3f1"/><circle cx="26" cy="-14" r="12" fill="#e3f4ff"/><path d="M-6 -22 q6 -6 12 -2" stroke="#fff" fill="none"/></g>`
    + `<g data-wet="${i}" opacity="${st.wet[i]}" transform="translate(${x} ${y})" stroke="${K}" stroke-width="4" fill="#7cd0ff"><path d="M-24 -20 q-13 20 0 25 q13 -5 0 -25Z M14 -30 q-13 20 0 25 q13 -5 0 -25Z M4 6 q-13 20 0 25 q13 -5 0 -25Z"/></g>`).join('');
  // تاج من الرغوة يكبر مع الفرك
  const sum = st.foam.reduce((q, v) => q + v, 0) / 5, [fx0, fy0, fw0] = c.head, crown = o.happy ? `<g data-crown opacity="${Math.min(1, sum * 1.6)}" transform="translate(${fx0} ${fy0 + 6}) scale(${fw0 / 300})" fill="#fff" stroke="#7cc3e8" stroke-width="5"><circle cx="-62" cy="6" r="30"/><circle cx="62" cy="6" r="30"/><circle cx="-30" cy="-16" r="36"/><circle cx="32" cy="-16" r="36"/><circle cx="0" cy="-44" r="34" fill="#ffeaf5"/><circle cx="12" cy="-78" r="19"/><circle cx="0" cy="4" r="34" stroke="none"/></g>` : '';
  const [hx, hy, hw] = c.head, mx = (a[0] + b[0]) / 2;
  const wound = o.teeth || st.wound || st.hp < 100 ? illSvg(c, st, o.open, o.teeth) : '';
  const cold = sick && !o.sleep && !o.happy ? `<path class="drop" d="M${a[0] - r * 2.1} ${a[1] - 20} q-15 24 0 30 q15 -6 0 -30Z" fill="#7cd0ff" stroke="${K}" stroke-width="5"/>` : '';
  const pack = sick && !wear.hat && !o.street && !o.happy ? `<g ${G5} transform="translate(${hx} ${hy + 4}) scale(${hw / 330})">${rc(-52, -30, 104, 46, 22, '#9fdcff')}${rc(-16, -42, 32, 16, 5, '#4b9bff')}</g>` : '';
  return `<svg class="pet ${sick ? 'sick' : weak ? 'weak' : 'well'}" viewBox="0 0 ${c.w} 440" role="img" aria-label="${c.name}">${wearSvg(c, wear, true)}<g class="skin"><image href="${c.src}" width="${c.w}" height="440"/>${lids}</g>${mud}${wound}${brow}${wearSvg(c, wear, false)}${pack}${cold}${crown}</svg>`;
}

// ===== الحفظ =====
const KEY = 'friends-home-1';
const NEW = () => ({ pts: 0, best: 0, sound: true, pets: {}, cur: null, guest: null, own: {}, food: { apple: 2 }, decor: {}, names: {}, lv: {}, set: {} }), save = NEW();
// ===== العمر والنمو: كل يوم في اللعبة سنة، ومن كل مرحلة [العمر الذي تبدأ فيه، الحجم، الاسم، الاسم للمؤنث] =====
const AGES = [[1, .82, 'رضيع', 'رضيعة'], [3, .92, 'صغير', 'صغيرة'], [6, 1.02, 'شاب', 'شابة'], [10, 1.12, 'كبير', 'كبيرة']];
const stageOf = p => AGES.reduce((k, a, i) => p.day >= a[0] ? i : k, 0);
const FRESH = () => ({ day: 1, hp: 8, food: 15, joy: 10, mud: [1, 1, 1, 1, 1], foam: [0, 0, 0, 0, 0], wet: [0, 0, 0, 0, 0], wound: true, cure: [0, 0, 0], cuts: [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]], teeth: [0, 0, 0], done: {}, healed: false, house: 'box', wear: {} });
function adopt(d) {
  if (!d || typeof d !== 'object') return;
  for (const k of ['pts', 'best']) if (Number.isFinite(d[k])) save[k] = d[k];
  if (d.sound === false) save.sound = false;
  if (d.pal && typeof d.pal === 'object' && /^\d{8}$/.test(d.pal.id) && Array.isArray(d.pal.list)) save.pal = { reg: false, no: [], ...d.pal, list: d.pal.list.map(p => ({ ...p, on: false })) };
  for (const k of ['own', 'food', 'decor', 'names', 'lv', 'set']) if (d[k] && typeof d[k] === 'object') save[k] = d[k];
  save.pets = {}; for (const c of CAST) if (d.pets?.[c.id]) save.pets[c.id] = { ...FRESH(), ...d.pets[c.id] };
  for (const p of Object.values(save.pets)) if (!Array.isArray(p.cure) || p.cure.length !== 3) p.cure = [0, 0, 0];
  for (const p of Object.values(save.pets)) { if (!Array.isArray(p.cuts) || p.cuts.length !== 4 || p.cuts.some(v => !Array.isArray(v) || v.length !== 3)) p.cuts = FRESH().cuts; if (p.healed || p.hp >= 100) p.cuts = p.cuts.map(() => [1, 1, 1]); }
  if (byId[d.guest] && !save.pets[d.guest]) save.guest = d.guest;
  save.cur = save.pets[d.cur] ? d.cur : Object.keys(save.pets)[0] || null;
}
try { adopt(JSON.parse(localStorage.getItem(KEY))); } catch { }
const store = () => { try { localStorage.setItem(KEY, JSON.stringify(save)); } catch { } if (typeof accTouch === 'function') accTouch(); };
