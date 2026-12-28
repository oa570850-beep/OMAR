// تصاميم غلاف التطبيق وأيقونته بكل الحيوانات: node cover.mjs [a b c d]
import { createRequire } from 'node:module'; import { mkdirSync } from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright'), root = new URL('./', import.meta.url).pathname, INK = '#120c10';
export const HEART = 'M50 91 C18 66 3 48 3 29 C3 13 15 4 27 4 C37 4 46 10 50 20 C54 10 63 4 73 4 C85 4 97 13 97 29 C97 48 82 66 50 91Z';
const svg = (x, y, w, h, vb, body, st = '') => `<svg style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;overflow:visible;${st}" viewBox="${vb}">${body}</svg>`;
const heart = (cx, cy, w, fill = '#ff4d67', sw = 5, extra = '') => svg(cx - w / 2, cy - w * .47, w, w * .94, '0 0 100 94', `<path d="${HEART}" fill="${fill}" stroke="${INK}" stroke-width="${sw}" stroke-linejoin="round"/><path d="M15 31 Q15 17 28 15" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".75"/>${extra}`);
const band = (cx, cy, w, r) => svg(cx - w / 2, cy - w * .17, w, w * .34, '0 0 300 102', `<rect x="5" y="5" width="290" height="92" rx="46" fill="#ffc58f" stroke="${INK}" stroke-width="10"/><rect x="98" y="5" width="104" height="92" fill="#ffe6cc" stroke="${INK}" stroke-width="7"/><path d="M150 76 C126 58 118 48 118 38 C118 26 137 22 150 38 C163 22 182 26 182 38 C182 48 174 58 150 76Z" fill="#ff4d67"/><g fill="#c97b45">${[[42, 36], [66, 36], [42, 66], [66, 66], [234, 36], [258, 36], [234, 66], [258, 66]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="6"/>`).join('')}</g>`, `transform:rotate(${r}deg)`);
const pet = (id, x, base, h, r = 0) => `<div class="p" style="left:${x}px;top:${base - h}px;height:${h}px;transform:translateX(-50%) rotate(${r}deg)">{${id}}</div>`;
// ثلاثة صفوف: الخلفي مرتفع والأمامي قريب. u وحدة القياس، وcx وbase منتصف المجموعة وأسفلها
const crowd = (cx, base, u) => [['dino', -.02, 1.42, .98], ['lion', -.62, 1.36, .9, -4], ['elephant', .6, 1.36, .88, 4], ['fox', -1.13, 1.06, .8, -8], ['koala', 1.13, 1.06, .8, 8],
  ['rabbit', -.34, .88, .98, -2], ['cat', .34, .9, .84, 2], ['frog', -.93, .52, .8, -6], ['cow', .92, .5, .86, 5], ['chick', -.5, .06, .8, -3], ['penguin', .52, .06, .86, 3], ['panda', 0, 0, 1.02]].map(([id, x, y, h, r]) => pet(id, cx + x * u, base - y * u, h * u, r)).join('');
const row = (cx, base, u) => [['elephant', -2.05, .55, .95, -3], ['lion', -1.25, .72, .98, -2], ['dino', -.42, .8, 1.02], ['rabbit', .42, .74, 1.1], ['koala', 1.25, .7, .92, 2], ['fox', 2.05, .56, .92, 3],
  ['frog', -2.15, 0, .82, -3], ['cow', -1.32, -.02, .95, -2], ['chick', -.52, -.04, .84], ['penguin', .98, -.02, .92, 2], ['cat', 1.75, 0, .86, 2], ['panda', .22, -.06, 1.06]].map(([id, x, y, h, r]) => pet(id, cx + x * u, base - y * u, h * u, r)).join('');
const bg = s => `<div class="cbg" style="position:absolute;inset:-40px;background:${s}"></div>`, rays = (a, b, at) => bg(`repeating-conic-gradient(from 0deg at ${at},${a} 0 10deg,${b} 10deg 20deg)`);
const bubbles = l => l.map(([x, y, r]) => `<div style="position:absolute;left:${x - r}px;top:${y - r}px;width:${2 * r}px;height:${2 * r}px;border-radius:50%;background:radial-gradient(circle at 32% 28%,#fff 0 13%,#ffffff55 14% 60%,#ffffff99);border:${Math.max(3, r * .08)}px solid #fff;box-sizing:border-box"></div>`).join('');
const title = (x, y, w, s, c = '#fff', lines = ['الحيوانات', 'اللطيفة']) => `<h1 style="position:absolute;left:${x}px;top:${y}px;width:${w}px;margin:0;text-align:center;font:400 ${s}px Lalezar;color:${c};-webkit-text-stroke:${s * .16}px ${INK};paint-order:stroke fill;line-height:1.02;white-space:nowrap;direction:rtl;filter:drop-shadow(0 5px 0 #0004)">${lines[0]}${lines[1] ? `<br><span style="color:#ffd83d">${lines[1]}</span>` : ''}</h1>`;
const spark = l => l.map(([x, y, r, c = '#fff']) => svg(x - r, y - r, 2 * r, 2 * r, '-12 -12 24 24', `<path d="M0 -12 Q2 -2 12 0 Q2 2 0 12 Q-2 2 -12 0 Q-2 -2 0 -12Z" fill="${c}"/>`)).join('');
const glow = (x, y, r, c = '#ffffff99') => `<div class="cbg" style="position:absolute;left:${x - r}px;top:${y - r}px;width:${2 * r}px;height:${2 * r}px;background:radial-gradient(circle,${c},transparent 68%)"></div>`;
// الباندا كبير في الأمام والبقية يطلّون من خلفه
const hero = (cx, base, u) => [['dino', 0, 2.02, .98], ['lion', -.68, 1.86, .96, -8], ['elephant', .7, 1.86, .94, 8], ['rabbit', -1.13, 1.2, 1.1, -14], ['koala', 1.2, 1.3, .92, 14], ['fox', -1.2, .72, .9, -12], ['cat', 1.2, .72, .92, 10], ['frog', -1.08, .1, .86, -8], ['cow', 1.12, .08, .94, 6], ['chick', -.72, -.16, .74, -4], ['penguin', .76, -.18, .8, 5], ['panda', 0, -.2, 2.02]].map(([id, x, y, h, a]) => pet(id, cx + x * u, base - y * u, h * u, a)).join('');
const face = (id, x, y, d, col) => `<div style="position:absolute;left:${x - d / 2}px;top:${y - d / 2}px;width:${d}px;height:${d}px;border-radius:50%;overflow:hidden;background:${col};border:${d * .045}px solid ${INK};box-sizing:border-box"><div class="p f" data-d="${d}" data-id="${id}">{${id}}</div></div>`;
const IDS = ['panda', 'fox', 'penguin', 'rabbit', 'cow', 'frog', 'chick', 'koala', 'cat', 'elephant', 'lion', 'dino'], COL = ['#ffd84d', '#9be3ff', '#ffb3c7', '#b9f0a0', '#ffc48a', '#d9c4ff'];
const house = (x, y, w, h) => svg(x, y, w, h, '0 0 1000 900', `<path d="M130 400 V880 H870 V400" fill="#fff4dc" stroke="${INK}" stroke-width="24" stroke-linejoin="round"/><path d="M690 170 V40 H800 V280" fill="#ffd447" stroke="${INK}" stroke-width="24" stroke-linejoin="round"/><path d="M500 24 L960 400 Q980 440 930 446 H70 Q20 440 40 400Z" fill="#ff5d6e" stroke="${INK}" stroke-width="26" stroke-linejoin="round"/><path d="M190 360 L500 108 L810 360" fill="none" stroke="#ff8d97" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>`);
const D = { // [الأيقونة ١٠٢٤×١٠٢٤، الغلاف ١٠٢٤×٥٠٠]
  a: [rays('#5fd3f3', '#46c3ea', '50% 60%') + glow(512, 480, 620) + heart(512, 520, 960, '#ff5d78', 3) + crowd(512, 862, 312) + spark([[80, 110, 40], [950, 150, 30], [110, 880, 34], [930, 860, 46], [860, 950, 20]]),
    rays('#5fd3f3', '#46c3ea', '70% 60%') + glow(716, 250, 340) + heart(716, 256, 510, '#ff5d78', 3) + crowd(716, 452, 170) + spark([[60, 60, 20], [390, 70, 26], [430, 430, 20], [70, 430, 26], [980, 60, 18]]) + title(18, 112, 420, 118)],
  b: [bg('linear-gradient(#8edcff,#c9f1ff 62%,#7ed36b 62%)') + glow(512, 380, 640) + house(12, 14, 1000, 900) + crowd(512, 962, 262) + heart(512, 238, 150, '#fff', 8),
    bg('linear-gradient(#8edcff,#c9f1ff 74%,#7ed36b 74%)') + glow(716, 200, 340) + house(436, 6, 560, 470) + crowd(716, 484, 137) + heart(716, 116, 78, '#fff', 8) + title(14, 112, 420, 118)],
  c: [rays('#ffd447', '#ffc21f', '50% 58%') + glow(512, 430, 620) + hero(512, 888, 292) + heart(512, 797, 286, '#ff4d67', 5) + band(512, 790, 192, -16),
    rays('#ffd447', '#ffc21f', '50% 70%') + glow(512, 330, 480) + row(512, 478, 192) + title(0, 10, 1024, 92, '#fff', ['الحيوانات اللطيفة'])],
  d: [bg('radial-gradient(circle,#a48bff,#7a5cff)') + IDS.map((id, i) => { const t = (i / 12) * 6.2832 - 1.5708; return face(id, 512 + Math.cos(t) * 386, 512 + Math.sin(t) * 386, 216, COL[i % 6]); }).join('') + glow(512, 512, 420) + heart(512, 520, 480, '#ff4d67', 4) + band(512, 505, 330, -18),
    bg('radial-gradient(circle at 72% 50%,#a48bff,#7a5cff)') + IDS.map((id, i) => { const t = (i / 12) * 6.2832 - 1.5708; return face(id, 740 + Math.cos(t) * 196, 250 + Math.sin(t) * 188, 104, COL[i % 6]); }).join('') + glow(740, 254, 220) + heart(740, 254, 236, '#ff4d67', 4) + band(740, 247, 160, -18) + title(24, 112, 430, 118)],
};
export async function draw(file, w, h, html, b, only = '') { // only: bg للخلفية وحدها، وfg للرسم بلا خلفية
  const p = await b.newPage({ viewport: { width: w, height: h } }); await p.goto('file://' + root + 'www/index.html#play'); await p.waitForTimeout(300);
  await p.evaluate(async ([html, w, h, only]) => {
    const st = document.createElement('style'); st.textContent = '.p{position:absolute;filter:drop-shadow(0 3px 0 #0003)}.p svg{height:100%;width:auto;display:block;overflow:visible;animation:none!important}.blink{display:none}'; document.head.append(st);
    document.body.style.cssText = `margin:0;width:${w}px;height:${h}px;overflow:hidden;direction:ltr`; document.documentElement.style.cssText = 'overflow:hidden;direction:ltr;margin:0'; document.documentElement.dir = 'ltr'; document.body.style.position = 'fixed'; document.body.style.inset = '0 auto auto 0'; document.body.innerHTML = html.replace(/\{(\w+)\}/g, (m, id) => petSvg(id, { ...FRESH(), hp: 100, wound: false, cuts: [[1, 1, 1], [1, 1, 1], [1, 1, 1], [1, 1, 1]], cure: [1, 1, 1], mud: [0, 0, 0, 0, 0], wear: {} }));
    for (const f of document.querySelectorAll('.f')) { // تقريب الوجه: المسافة بين العينين تحدد الحجم
      const c = byId[f.dataset.id], s = f.firstElementChild, vb = s.viewBox.baseVal, [a, e] = c.eyes, d = +f.dataset.d, k = d * .33 / (e[0] - a[0]); s.style.height = vb.height * k + 'px'; s.style.width = vb.width * k + 'px';
      f.style.left = d * .455 - ((a[0] + e[0]) / 2 - vb.x) * k + 'px'; f.style.top = d * .46 - (a[1] - vb.y) * k + 'px';
    }
    if (only === 'bg') for (const e of [...document.body.children]) if (!e.matches('.cbg')) e.remove();
    if (only === 'fg') { for (const e of document.querySelectorAll('.cbg')) e.remove(); document.documentElement.style.background = document.body.style.background = 'none'; document.body.style.transform = 'scale(.94)'; }
    await document.fonts.ready; for (const e of [document.documentElement, document.body, window]) e.scrollTo(0, 0);
  }, [html, w, h, only]);
  await p.waitForTimeout(500); await p.screenshot({ path: file, omitBackground: only === 'fg' }); await p.close();
}
if (process.argv[1].endsWith('cover.mjs')) {
  const b = await chromium.launch(); mkdirSync(root + 'store/covers', { recursive: true });
  const pick = process.argv.slice(2); await Promise.all(Object.entries(D).filter(([k]) => !pick.length || pick.includes(k)).flatMap(([k, [i, f]]) => [draw(`${root}store/covers/${k}-icon.png`, 1024, 1024, i, b), draw(`${root}store/covers/${k}-cover.png`, 1024, 500, f, b)])); await b.close();
}
export { D };
