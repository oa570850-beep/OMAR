// يبني pixels.js من الرسومات: node tools/build-pixels.js للناقص فقط، ومع all لكل المربعات، أو بأسماء لوحات محددة
const fs = require('fs'), path = require('path'), { chromium } = require('playwright'), dir = path.join(__dirname, '..'), rd = f => fs.readFileSync(path.join(dir, f), 'utf8');
const lab = c => { const f = c.map(v => { v /= 255; return v > .04045 ? ((v + .055) / 1.055) ** 2.4 : v / 12.92; }), g = t => t > .008856 ? Math.cbrt(t) : 7.787 * t + 16 / 116, x = g((f[0] * .4124 + f[1] * .3576 + f[2] * .1805) / .95), y = g(f[0] * .2126 + f[1] * .7152 + f[2] * .0722), z = g((f[0] * .0193 + f[1] * .1192 + f[2] * .9505) / 1.089); return [116 * y - 16, 500 * (x - y), 200 * (y - z)]; };
const d2 = (a, b) => (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2;
function quant(cells, K) {
  const P = cells.map(lab); let C = [P[0]]; const near = P.map(p => d2(p, C[0]));
  while (C.length < K) { let b = 0; for (let i = 0; i < P.length; i++) if (near[i] > near[b]) b = i; if (near[b] < 30) break; C.push(P[b]); for (let i = 0; i < P.length; i++) near[i] = Math.min(near[i], d2(P[i], P[b])); }
  let A = new Array(P.length); for (let t = 0; t < 14; t++) { const S = C.map(() => [0, 0, 0, 0]); P.forEach((p, i) => { let b = 0, m = 1e9; C.forEach((c, j) => { const q = d2(p, c); if (q < m) { m = q; b = j; } }); A[i] = b; const s = S[b]; s[0] += p[0]; s[1] += p[1]; s[2] += p[2]; s[3]++; }); C = C.map((c, j) => S[j][3] ? S[j].slice(0, 3).map(v => v / S[j][3]) : c); }
  const M = C.map(() => [0, 0, 0, 0]); A.forEach((a, i) => { for (let k = 0; k < 3; k++) M[a][k] += cells[i][k]; M[a][3]++; });
  const ord = M.map((m, i) => i).filter(i => M[i][3]).sort((a, b) => { const h = i => { const c = C[i], s = Math.hypot(c[1], c[2]); return s < 9 ? -10 + c[0] / 100 : Math.floor((Math.atan2(c[2], c[1]) + Math.PI) * 1.6) + c[0] / 100; }; return h(a) - h(b); }), at = {}; ord.forEach((o, i) => at[o] = i);
  return { pal: ord.map(i => M[i].slice(0, 3).map(v => Math.round(v / M[i][3]).toString(16).padStart(2, '0')).join('')), idx: A.map(a => at[a]) };
}
(async () => {
  const b = await chromium.launch(), out = {}, src = rd('art.js') + rd('royals.js') + rd('film.js') + rd('books.js') + rd('paint.js') + rd('pics.js') + rd('regions.js') + ';window.go=go;window.PICS=PICS;' + go.toString();
  const args = process.argv.slice(2), had = (() => { try { return new Function(rd('pixels.js') + ';return PIX')(); } catch (e) { return {}; } })(); const N = 4, pages = await Promise.all(Array.from({ length: N }, async () => { const p = await b.newPage(); await p.addScriptTag({ content: src }); await p.exposeFunction('file', f => 'data:image/webp;base64,' + fs.readFileSync(path.join(dir, f)).toString('base64')); return p; }));
  const all = await pages[0].evaluate(() => PICS.filter(p => p.type === 'px').map(p => [p.k, p.cat])), list = all.filter(([k]) => args[0] === 'all' || args.includes(k) || !had[k]); let n = 0;
  await Promise.all(pages.map(async p => { while (n < list.length) { const [k, c] = list[n++], easy = c === 'easy', [gw, gh] = easy ? [36, 42] : [78, 91], cells = await p.evaluate(a => go(...a), [k, gw, gh]), q = quant(cells, easy ? 22 : 52); out[k] = [gw, q.pal.join(''), q.idx.map(i => String.fromCharCode(i < 57 ? 35 + i : 36 + i)).join('')]; } }));
  const keys = all.map(l => l[0]); for (const k of keys) out[k] = out[k] || had[k]; fs.writeFileSync(path.join(dir, 'pixels.js'), '// ملف مولّد من tools/build-pixels.js\nconst PIX = {\n' + keys.map(k => JSON.stringify(k) + ':' + JSON.stringify(out[k])).join(',\n') + '\n};\n'); console.log(keys.length, 'pixel pictures', (fs.statSync(path.join(dir, 'pixels.js')).size / 1e6).toFixed(2), 'MB'); await b.close();
})();
async function go(k, gw, gh) {
  const W = 1200, H = 1400, pic = PICS.find(p => p.k === k), img = async c => { const i = new Image(); i.src = pic.src ? await file(pic.src + (c ? '-c.webp' : '-l.webp')) : Art.url(pic.d, c); await i.decode(); const v = document.createElement('canvas'); v.width = W; v.height = H; const x = v.getContext('2d'); const z = pic.z || [0, 0, 1]; x.drawImage(i, z[0] * i.width, z[1] * i.height, z[2] * i.width, z[2] * i.height, 0, 0, W, H); return x.getImageData(0, 0, W, H).data; };
  const l = await img(false), c = await img(true), al = new Uint8Array(W * H); for (let i = 0; i < al.length; i++) al[i] = 255 - l[i * 4 + 1];
  const { L, R } = findRegions(al, W, H), out = []; const flat = new Uint8ClampedArray(c); if (!pic.src) shade(c, L, R, 1);
  for (let y = 0; y < gh; y++) for (let x = 0; x < gw; x++) { const x0 = 14 + Math.floor(x * (W - 28) / gw), x1 = 14 + Math.floor((x + 1) * (W - 28) / gw), y0 = 14 + Math.floor(y * (H - 28) / gh), y1 = 14 + Math.floor((y + 1) * (H - 28) / gh); let n = 0, ln = 0; const m = new Map();
    for (let j = y0; j < y1; j++) for (let i = x0; i < x1; i++) { const q = j * W + i, o = q * 4; n++; if (al[q] > 110) { ln++; continue; } const e = m.get(L[q]) || [0, 0, 0, 0]; e[0] += c[o]; e[1] += c[o + 1]; e[2] += c[o + 2]; e[3]++; m.set(L[q], e); }
    let best = null; for (const e of m.values()) if (!best || e[3] > best[3]) best = e; const col = best ? best.slice(0, 3).map(v => v / best[3]) : [52, 34, 48], f = ln / n;
    out.push(!best || f > .8 ? [52, 34, 48] : f > .4 ? col.map((v, i) => v * .42 + [52, 34, 58][i] * .35) : col); }
  return out;
}
