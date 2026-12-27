// الشخصيات المرسومة: كل شخصية نص SVG بالأسلوب نفسه (حد أسود سميك، رأس كبير، عيون لامعة، خدود وردية)
const K = '#120c10';
const el = (x, y, rx, ry, f, more = '') => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${f}" ${more}/>`;
const pa = (d, f = 'none', more = '') => `<path d="${d}" fill="${f}" ${more}/>`;
const NS = 'stroke="none"';
const flip = s => `<g transform="matrix(-1 0 0 1 220 0)">${s}</g>`;
const both = s => s + flip(s);
const eye = (x, y, r = 15) => el(x, y, r, r * 1.08, K, NS) + el(x + r * .32, y - r * .38, r * .36, r * .36, '#fff', NS) + el(x - r * .36, y + r * .42, r * .2, r * .2, '#fff', NS);
const eyes = (y = 100, dx = 42, r = 15) => eye(110 - dx, y, r) + eye(110 + dx, y, r);
const blush = (y = 124, dx = 64, c = '#ff9d9d') => both(el(110 - dx, y, 14, 9, c, NS + ' opacity=".8"'));
const mouth = (y = 124) => pa(`M96 ${y} q1 10 8 9 q6 -1 6 -9 q0 8 6 9 q7 1 8 -9`, 'none', 'stroke-width="5"');
const HEAD = 'M110 26 C168 26 200 62 200 104 C200 146 164 166 110 166 C56 166 20 146 20 104 C20 62 52 26 110 26Z';
const BODY = 'M72 150 C54 180 54 232 78 240 L142 240 C166 232 166 180 148 150Z';
// ما بين <!--b--> جسم جالس، وما بين <!--t--> ذيل: duo.js ينزعهما ليضع الرأس على جسم واقف يتحرك
const B_ = s => `<!--b-->${s}<!--/-->`, T_ = s => `<!--t-->${s}<!--/-->`;
const body = (c, b, arm = c) => B_(pa(BODY, c) + el(110, 208, 27, 31, b, NS)
  + both(el(70, 236, 24, 15, c)) + both(pa('M70 170 C46 180 42 208 56 214 C70 216 76 198 78 186', arm)));
const svg = (inner, [x, y, w, h]) =>
  `<svg xmlns="http://www.w3.org/2000/svg" width="${w * 2}" height="${h * 2}" viewBox="${x} ${y} ${w} ${h}"><g stroke="${K}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">${inner}</g></svg>`;

const ART = {
  rabbit: svg(
    pa('M62 46 C38 -8 40 -54 62 -56 C86 -56 94 -10 92 38Z', '#fff6f3') + pa('M69 26 C56 -8 56 -36 64 -38 C76 -36 80 -4 80 24Z', '#ffa9b8', NS)
    + pa('M128 38 C130 -8 146 -50 172 -44 C200 -34 206 -4 190 10 C182 16 172 6 172 -4 C164 12 160 28 158 46Z', '#fff6f3') + pa('M142 26 C146 0 154 -22 168 -24 C160 -10 154 8 150 28Z', '#ffa9b8', NS)
    + body('#fff6f3', '#ffe1e1') + pa(HEAD, '#fff6f3') + blush() + eyes()
    + pa('M102 114 q8 -5 16 0 q-2 8 -8 9 q-6 -1 -8 -9Z', '#ff8fa3', 'stroke-width="4"') + pa('M104 133 h12 v9 q-6 4 -12 0Z', '#fff', 'stroke-width="4"') + mouth(124)
    + B_(pa('M132 176 C140 172 152 178 152 186 L120 222 C116 224 112 220 114 216Z', '#ff8a2b', 'stroke-width="5"') + pa('M144 178 q2 -16 12 -20 M147 180 q10 -10 20 -8', 'none', 'stroke="#2f9e44" stroke-width="7"') + pa('M128 194 l7 6 M122 205 l5 4', 'none', 'stroke-width="4"')
    + pa('M166 184 C160 194 146 200 138 194', 'none', 'stroke-width="7"')),
    [6, -62, 208, 318]),

  cat: svg(
    T_(pa('M150 226 C196 236 214 206 196 178 C190 168 176 176 182 188 C188 204 172 210 152 204Z', '#ffa24a'))
    + body('#fffaf0', '#ffe9c9')
    + both(pa('M26 88 C20 48 24 18 34 14 C46 12 70 28 84 42Z', '#fffaf0')) + pa('M194 88 C200 48 196 18 186 14 C174 12 150 28 136 42Z', '#ffa24a') + both(pa('M38 62 C36 44 36 34 40 32 C46 32 56 40 64 48Z', '#ffb3b3', NS))
    + `<clipPath id="h"><path d="${HEAD}"/></clipPath>` + pa(HEAD, '#fffaf0')
    + `<g clip-path="url(#h)">` + pa('M124 20 C112 62 134 88 164 92 C184 96 196 112 204 116 L214 20Z', '#ffa24a', NS) + pa('M14 40 C32 36 62 44 70 24 L10 10Z', '#594a4e', NS) + '</g>' + pa(HEAD)
    + pa('M146 34 l-3 16 M162 42 l-6 14', 'none', 'stroke="#d8741c" stroke-width="6"')
    + blush() + eyes() + pa('M102 114 h16 l-8 9Z', '#ff8fa3', 'stroke-width="4"') + mouth()
    + both(pa('M8 108 L32 112 M8 128 L32 125', 'none', 'stroke-width="4"')) + B_(both(pa('M62 232 v8 M76 232 v8', 'none', 'stroke-width="4"'))),
    [0, 6, 220, 250]),

  fox: svg(
    T_(pa('M146 232 C200 246 232 204 212 156 C196 172 170 176 156 204Z', '#f47b35') + pa('M212 156 C200 168 190 172 182 178 C194 180 204 190 215 186 C218 176 216 166 212 156Z', '#fff7ea'))
    + body('#f47b35', '#fff7ea', '#4a3236')
    + both(pa('M24 92 C10 48 14 10 26 6 C44 6 72 26 86 44Z', '#f47b35') + pa('M22 34 C20 18 22 8 26 6 C36 6 46 12 56 20Z', '#4a3236'))
    + pa('M110 28 C166 28 204 66 208 108 C196 116 194 136 176 146 C156 160 132 168 110 168 C88 168 64 160 44 146 C26 136 24 116 12 108 C16 66 54 28 110 28Z', '#f47b35')
    + both(pa('M16 110 C40 104 58 116 74 118 C92 120 104 118 111 112 L111 164 C88 164 66 156 47 143 C30 133 28 116 16 110Z', '#fff7ea', NS))
    + blush(134, 58) + eyes(100, 42) + el(110, 119, 10, 7, K, NS) + mouth(127) + pa('M98 44 q12 -8 24 0', 'none', 'stroke="#ffb07c" stroke-width="6"'),
    [0, 0, 224, 256]),

  frog: svg(
    B_(both(pa('M78 214 C44 196 26 214 36 236 C44 246 76 244 84 238Z', '#58b947')) + pa(BODY, '#6fd058') + el(110, 206, 30, 32, '#e9fbb9', NS)
    + both(pa('M70 172 C48 184 50 218 58 236 C50 238 48 246 56 246 L80 246 C86 244 82 236 76 236 C74 216 78 200 82 188', '#6fd058')))
    + both(el(62, 48, 32, 32, '#6fd058'))
    + pa('M110 44 C172 44 206 74 206 110 C206 148 166 168 110 168 C54 168 14 148 14 110 C14 74 48 44 110 44Z', '#6fd058') + both(el(62, 48, 28.6, 28.6, '#6fd058', NS) + pa('M44 62 L92 50 L96 70 L46 76Z', '#6fd058', NS))
    + both(el(62, 50, 21, 22, '#fff', 'stroke-width="5"')) + eye(65, 52, 14) + eye(155, 52, 14)
    + pa('M54 108 C76 142 144 142 166 108', 'none', 'stroke-width="6"') + pa('M88 129 q22 26 44 0 q-22 7 -44 0Z', '#ff7d8b', 'stroke-width="5"')
    + both(el(103, 92, 3, 3, K, NS)) + blush(116, 74) + both(el(84, 66, 5, 4, '#4da63d', NS)),
    [4, 8, 212, 246]),

  koala: svg(
    body('#a9b8cb', '#eef3f8')
    + both(pa('M52 40 C36 8 -4 14 -4 46 C-18 58 -8 84 8 84 C14 100 36 98 46 88Z', '#a9b8cb') + pa('M40 50 C28 32 10 38 12 54 C8 66 20 76 36 74Z', '#ffc4cf', NS))
    + pa(HEAD, '#a9b8cb') + pa('M96 26 q2 -16 14 -18 q-2 8 4 8 q8 -2 10 4 q-2 6 -4 8', '#a9b8cb')
    + blush(130) + eyes(98, 46) + pa('M110 78 C126 78 130 96 128 112 C126 126 118 130 110 130 C102 130 94 126 92 112 C90 96 94 78 110 78Z', '#3b3540', 'stroke-width="5"') + el(104, 92, 5, 7, '#8b8394', NS)
    + pa('M96 140 q14 11 28 0', 'none', 'stroke-width="5"')
    + B_(pa('M136 168 C152 150 184 152 190 164 C178 180 156 184 138 178Z', '#66b856', 'stroke-width="5"') + pa('M142 173 q20 -4 34 -8', 'none', 'stroke="#3c8a35" stroke-width="4"')),
    [-20, 2, 260, 254]),

  lion: svg(
    T_(pa('M150 230 C186 236 200 214 190 192', 'none', 'stroke-width="17"') + pa('M150 230 C186 236 200 214 190 192', 'none', 'stroke="#ffc74a" stroke-width="6"') + pa('M190 198 C172 190 176 168 192 160 C208 170 208 192 190 198Z', '#c9622a'))
    + body('#ffc74a', '#fff0c2')
    + pa(Array.from({ length: 13 }, (_, i) => {
      const p = a => [110 + 98 * Math.sin(a), 96 - 86 * Math.cos(a)].map(v => v.toFixed(1)).join(' '), s = Math.PI * 2 / 13;
      return (i ? '' : 'M' + p(0)) + `A25 25 0 0 1 ${p((i + 1) * s)}`;
    }).join('') + 'Z', '#c9622a')
    + both(el(48, 46, 17, 17, '#ffc74a') + el(50, 48, 8, 8, '#ffa9a0', NS))
    + pa('M110 40 C156 40 180 70 180 104 C180 140 152 158 110 158 C68 158 40 140 40 104 C40 70 64 40 110 40Z', '#ffc74a')
    + both(el(98, 128, 16, 13, '#fff6dc', NS)) + blush(121, 48) + eyes(98, 36, 14) + pa('M100 113 h20 q-2 9 -10 10 q-8 -1 -10 -10Z', '#8a3b26', 'stroke-width="4"') + mouth(125) + pa('M100 52 v10 M110 49 v14 M120 52 v10', 'none', 'stroke="#e39a22" stroke-width="5"'),
    [-14, -14, 248, 272]),

  elephant: svg(
    body('#8fc7f2', '#d6edff') + B_(both(pa('M56 240 q4 -7 8 0 M70 242 q4 -7 8 0', '#fff', 'stroke-width="3"')))
    + both(pa('M52 48 C22 20 -22 34 -24 80 C-26 124 6 150 40 140Z', '#8fc7f2') + pa('M40 62 C20 46 -6 56 -8 84 C-8 112 12 126 34 120Z', '#ffbccb', NS))
    + pa(HEAD, '#8fc7f2') + pa('M104 28 q-4 -14 -14 -14 M112 27 q0 -14 6 -18', 'none', 'stroke-width="6"')
    + blush(128, 62) + eyes(98, 46)
    + pa('M90 104 C90 88 130 88 130 104 C130 128 128 150 142 154 C152 156 156 148 154 140 C160 132 172 134 174 142 C176 164 158 180 138 178 C108 176 92 146 90 104Z', '#8fc7f2') + pa('M96 118 q8 5 16 2 M99 134 q8 4 15 0 M107 150 q7 2 12 -4', 'none', 'stroke="#4c8fc4" stroke-width="4"')
    + both(pa('M78 138 q-4 14 8 16 q5 -4 6 -12', '#fffaf0', 'stroke-width="4"')),
    [-32, -2, 284, 260]),

  dino: svg(
    T_(pa('M148 200 C176 206 196 196 206 170 C222 206 196 246 144 240Z', '#3cc4b4') + pa('M176 202 l14 -16 6 20Z M192 190 l20 -8 -5 20Z', '#ffb02e', 'stroke-width="5"'))
    + body('#3cc4b4', '#fff3bf')
    + pa('M66 38 L56 6 L88 20Z M94 24 L110 -14 L128 24Z M134 20 L164 6 L154 38Z', '#ffb02e')
    + pa('M110 24 C164 24 192 56 194 94 C206 108 206 140 184 154 C164 166 136 168 110 168 C84 168 56 166 36 154 C14 140 14 108 26 94 C28 56 56 24 110 24Z', '#3cc4b4')
    + pa('M110 112 C150 106 182 112 188 128 C188 142 180 150 170 154 C150 161 130 162 110 162 C90 162 70 161 50 154 C40 150 32 142 32 128 C38 112 70 106 110 112Z', '#b9f0e2', NS)
    + eyes(84, 44) + both(el(99, 118, 4, 5, K, NS)) + pa('M72 134 Q110 158 148 134', 'none', 'stroke-width="6"') + both(pa('M88 142 l5 9 6 -6Z', '#fff', 'stroke-width="3"'))
    + blush(118, 72) + el(150, 48, 7, 5, '#23988b', NS) + el(166, 60, 5, 4, '#23988b', NS) + el(62, 50, 6, 5, '#23988b', NS)
    + B_(both(pa('M56 242 q4 -7 8 0 M70 244 q4 -7 8 0', '#fff', 'stroke-width="3"'))),
    [6, -22, 214, 280]),
};
