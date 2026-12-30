// محرّك التلوين بالأرقام: لوحات بكسل (مربعات) ورسومات (مساحات)
const Play = (() => {
const cv = document.getElementById('cv'), cx = cv.getContext('2d'), mk = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
let G = null, view = { s: 1, x: 0, y: 0 }, fitS = 1, dpr = 1, dirty = false, anim = [], pulse = null, flash = null, fly = null;
const on = { fill() {}, done() {}, view() {}, pick() {}, first() {} };
// خريطة أرقام اللوحة المرسومة: تأتي من ملف flats/N.js عند فتح اللوحة فقط
const flatSrc = async k => {
  if (!FLATS[k]) await new Promise((ok, no) => { const e = document.createElement('script'); e.onload = ok; e.onerror = () => { e.remove(); no(new Error('flat ' + k)); }; e.src = 'flats/' + FLAT_AT[k] + '.js'; document.head.append(e); });
  return 'data:image/png;base64,' + FLATS[k];
};
const img = src => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = src; });
const rgb = h => [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16));
function pixels(k) { const [w, p, s] = PIX[k], n = s.length, num = new Uint8Array(n); for (let i = 0; i < n; i++) { const c = s.charCodeAt(i); num[i] = c > 92 ? c - 36 : c - 35; } return { w, h: n / w, num, pal: p.match(/.{6}/g) }; }
const cb = (() => { const c = mk(4, 4), x = c.getContext('2d'); x.fillStyle = '#cfcfd6'; x.fillRect(0, 0, 4, 4); x.fillStyle = '#e4e4e9'; x.fillRect(0, 0, 2, 2); x.fillRect(2, 2, 2, 2); return c; })();

async function open(pic, order) {
  G = null; anim = []; pulse = null; flash = null; fly = null; const g = pic.type === 'px' ? openPx(pic) : await openLn(pic);
  g.type = pic.type; g.left = g.pal.map(() => 0); g.done = new Uint8Array(g.n); g.order = []; g.sel = -1; g.fillN = 0; g.total = 0;
  for (let i = 0; i < g.n; i++) if (g.num[i] < 255) { g.left[g.num[i]]++; g.total++; } g.sum = [...g.left];
  G = g; for (const k of order || []) { const i = g.type === 'px' ? k : g.L[k]; if (i < g.n && g.num[i] < 255 && !g.done[i]) { mark(i); stamp(i); } }
  g.edge = 0; resize(); return g;
}
function openPx(pic) { const p = pixels(pic.k), g = { ...p, W: p.w, H: p.h, n: p.num.length, paint: mk(p.w, p.h), hl: mk(p.w * 4, p.h * 4) }; g.px = g.paint.getContext('2d'); return g; }
async function openLn(pic) {
  const W = Art.W, H = Art.H, [a, b, f] = await Promise.all((pic.src ? [pic.src + '-l.webp', pic.src + '-c.webp', await flatSrc(pic.src.slice(6))] : [Art.url(pic.d, false, W * 2, H * 2), Art.url(pic.d, true, W, H), Art.url(pic.d, 'flat', W, H)]).map(img));
  const lines = mk(W * 2, H * 2), lx = lines.getContext('2d', { willReadFrequently: true }); lx.drawImage(a, 0, 0, W * 2, H * 2); const d = lx.getImageData(0, 0, W * 2, H * 2), q = d.data;
  for (let i = 0; i < q.length; i += 4) { q[i + 3] = Math.max(0, Math.min(255, (255 - q[i + 1]) * 1.14)); q[i] = 43; q[i + 1] = 27; q[i + 2] = 36; } lx.putImageData(d, 0, 0);
  const s = mk(W, H).getContext('2d', { willReadFrequently: true }); s.drawImage(lines, 0, 0, W, H); const sd = s.getImageData(0, 0, W, H).data, al = new Uint8Array(W * H); for (let i = 0; i < al.length; i++) al[i] = sd[i * 4 + 3];
  const { L, R } = findRegions(al, W, H, 40); const shot = i => { s.clearRect(0, 0, W, H); s.drawImage(i, 0, 0, W, H); return s.getImageData(0, 0, W, H); }, flat = shot(f).data, truth = shot(b), t = truth.data;
  const num = new Uint8Array(R.length).fill(255), cols = [], raw = [], pre = [];
  for (let i = 1; i < R.length; i++) { const r = R[i]; if (r.a < 40) continue; const o = (r.y * W + r.x) * 4, c = [flat[o], flat[o + 1], flat[o + 2]]; if (r.r < (pic.src ? 7.5 : 5)) { pre.push(i); continue; } let k = cols.findIndex(e => Math.abs(e[0] - c[0]) + Math.abs(e[1] - c[1]) + Math.abs(e[2] - c[2]) < 16); if (k < 0) { k = cols.length; cols.push(c); } raw[i] = k; }
  if (pic.src) absorb(L, R, pre, W);
  const hue = c => { const M = Math.max(...c), m = Math.min(...c), d = M - m; if (d < 18) return -1 + M / 999; return (M === c[0] ? ((c[1] - c[2]) / d + 6) % 6 : M === c[1] ? (c[2] - c[0]) / d + 2 : (c[0] - c[1]) / d + 4) * 10 + (255 - M) / 99; };
  const ord = cols.map((c, i) => i).sort((x, y) => hue(cols[x]) - hue(cols[y])), at = []; ord.forEach((o, i) => at[o] = i); raw.forEach((k, i) => num[i] = at[k]);
  if (!pic.src) shade(t, L, R, .55); const g = { W, H, n: R.length, num, pal: ord.map(i => cols[i].map(v => v.toString(16).padStart(2, '0')).join('')), L, R, truth, lines, pre, paint: mk(W, H), hl: mk(W, H) }; g.px = g.paint.getContext('2d'); for (const i of pre) stampLn(g, i); return g;
}
// المساحات الأصغر من الإصبع تنضم إلى أقرب مساحة مرقّمة وتتلوّن معها
function absorb(L, R, pre, W) {
  const n = L.length, tiny = new Uint8Array(R.length), q = new Int32Array(n); let h = 0, t = 0; tiny[0] = 1; for (const i of pre) tiny[i] = 1; for (let i = 1; i < R.length; i++) if (R[i].a < 40) tiny[i] = 1;
  const nb = (c, f) => { const x = c % W; if (x) f(c - 1); if (x < W - 1) f(c + 1); if (c >= W) f(c - W); if (c < n - W) f(c + W); };
  for (let i = 0; i < n; i++) if (!tiny[L[i]]) { let e = 0; nb(i, k => { if (tiny[L[k]]) e = 1; }); if (e) q[t++] = i; }
  while (h < t) { const c = q[h++], v = L[c]; nb(c, k => { if (!tiny[L[k]]) return; L[k] = v; q[t++] = k; const b = R[v].b, x = k % W, y = k / W | 0; if (x < b[0]) b[0] = x; if (y < b[1]) b[1] = y; if (x > b[2]) b[2] = x; if (y > b[3]) b[3] = y; }); }
  pre.length = 0;
}
function mark(i) { G.done[i] = 1; G.left[G.num[i]]--; G.fillN++; G.order.push(G.type === 'px' ? i : G.R[i].y * G.W + G.R[i].x); }
function cut(g, i) { const [a, b, c, e] = g.R[i].b, w = c - a + 1, h = e - b + 1, v = mk(w, h), x = v.getContext('2d'), m = x.createImageData(w, h), s = g.truth.data, d = m.data; for (let y = 0; y < h; y++) for (let k = 0; k < w; k++) { const p = (y + b) * g.W + k + a; if (g.L[p] === i) { const o = (y * w + k) * 4, q = p * 4; d[o] = s[q]; d[o + 1] = s[q + 1]; d[o + 2] = s[q + 2]; d[o + 3] = 255; } } x.putImageData(m, 0, 0); return [v, a, b]; }
const stampLn = (g, i) => { const [v, a, b] = cut(g, i); g.px.drawImage(v, a, b); };
function stamp(i, g = G) { if (g.type === 'px') { g.px.fillStyle = '#' + g.pal[g.num[i]]; g.px.fillRect(i % g.W, i / g.W | 0, 1, 1); } else stampLn(g, i); }

function select(n) {
  if (!G) return; G.sel = n; pulse = null; const x = G.hl.getContext('2d'); x.globalCompositeOperation = 'source-over'; x.clearRect(0, 0, G.hl.width, G.hl.height); if (n < 0) return draw();
  if (G.type === 'px') { for (let i = 0; i < G.n; i++) if (G.num[i] === n && !G.done[i]) x.drawImage(cb, i % G.W * 4, (i / G.W | 0) * 4); }
  else { const d = x.createImageData(G.W, G.H), u = new Uint32Array(d.data.buffer), w = G.W; for (let i = 0; i < u.length; i++) { const l = G.L[i]; if (G.num[l] === n && !G.done[l]) u[i] = ((i % w >> 3) + ((i / w | 0) >> 3)) & 1 ? 0xffdad2d2 : 0xffc6bcbc; } x.putImageData(d, 0, 0); }
  draw();
}
function fill(i, wx, wy) {
  if (G.done[i] || G.num[i] !== G.sel) return false; mark(i);
  if (G.type === 'px') { stamp(i); G.hl.getContext('2d').clearRect(i % G.W * 4, (i / G.W | 0) * 4, 4, 4); anim.push({ i, t: performance.now() }); }
  else { const [v, a, b] = cut(G, i), r = G.R[i].b, far = Math.max(...[[r[0], r[1]], [r[2], r[1]], [r[0], r[3]], [r[2], r[3]]].map(p => Math.hypot(p[0] - wx, p[1] - wy))); anim.push({ i, v, a, b, x: wx, y: wy, far, t: performance.now() }); }
  if (pulse && pulse.i === i) pulse = null; on.fill(i, G.num[i]); if (G.fillN === G.total) { const g = G; setTimeout(() => g === G && on.done(), 700); } draw(); return true;
}
const world = ([x, y]) => [(x - view.x) / view.s, (y - view.y) / view.s];
function hit([x, y]) { const X = Math.floor(x), Y = Math.floor(y); return X < 0 || Y < 0 || X >= G.W || Y >= G.H ? -1 : G.type === 'px' ? Y * G.W + X : G.L[Y * G.W + X]; }
// في الرسومات: لو أخطأ الإصبع المساحة بقليل نأخذ أقرب مساحة تحمل الرقم المختار
function near(l) { const p = world(l); let i = hit(p); const ok = k => k > 0 && G.num[k] === G.sel && !G.done[k]; if (ok(i)) return i; const m = G.type === 'px' ? Math.min(14, view.s * .55) : 18; for (let r = 4; r <= m; r += 3.5) for (let a = 0; a < 12; a++) { const k = hit(world([l[0] + Math.cos(a * .5236) * r, l[1] + Math.sin(a * .5236) * r])); if (ok(k)) return k; } return i; }

/* ---- الرسم ---- */
const glyph = new Map(); let gs = 0;
function num(n, f, bold) { if (gs !== f) { glyph.clear(); gs = f; } const k = n + (bold ? 'b' : ''); let c = glyph.get(k); if (!c) { const w = Math.ceil(f * (n > 9 ? 1.5 : .95)) + 4; c = mk(w, Math.ceil(f * 1.3)); const x = c.getContext('2d'); x.font = `${bold ? 700 : 500} ${f}px "Baloo Bhaijaan 2",Arial,sans-serif`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = bold ? '#17121a' : '#4b464f'; x.fillText(n, w / 2, f * .7); glyph.set(k, c); } return c; }
function draw() { if (!dirty) { dirty = true; requestAnimationFrame(render); } }
function render(now) {
  dirty = false; if (fly) { const k = Math.min(1, (performance.now() - fly.t) / fly.d), e = 1 - (1 - k) ** 3; view = { s: fly.a.s * (fly.b.s / fly.a.s) ** e, x: 0, y: 0 }; const cxw = fly.ca[0] + (fly.cb[0] - fly.ca[0]) * e, cyw = fly.ca[1] + (fly.cb[1] - fly.ca[1]) * e; view.x = cv.width / dpr / 2 - cxw * view.s; view.y = cv.height / dpr / 2 - cyw * view.s; if (k >= 1) { view = fly.b; fly = null; } on.view(zoomed()); dirty = false; draw(); }
  const w = cv.width, h = cv.height; cx.setTransform(1, 0, 0, 1, 0, 0); cx.clearRect(0, 0, w, h); if (!G) return; const s = view.s * dpr, ox = view.x * dpr, oy = view.y * dpr, W = G.W, H = G.H, t = performance.now(), px = G.type === 'px';
  const X = v => ox + v * s, set = () => cx.setTransform(s, 0, 0, s, ox, oy); set(); cx.fillStyle = '#fff'; cx.fillRect(0, 0, W, H);
  cx.imageSmoothingEnabled = !px; cx.imageSmoothingQuality = 'high'; if (!G.replay) cx.drawImage(G.hl, 0, 0, W, H); cx.drawImage(G.paint, 0, 0, W, H);
  if (!px) for (const a of anim) { const k = Math.min(1, (t - a.t) / 320); cx.save(); cx.beginPath(); cx.arc(a.x, a.y, a.far * (k * (2 - k)) + 1, 0, 7); cx.clip(); cx.drawImage(a.v, a.a, a.b); cx.restore(); if (k >= 1) { G.px.drawImage(a.v, a.a, a.b); a.end = 1; } }
  if (!px) cx.drawImage(G.lines, 0, 0, W, H); cx.setTransform(1, 0, 0, 1, 0, 0); const c = view.s;
  if (px) {
    const x0 = Math.max(0, Math.floor(-ox / s)), x1 = Math.min(W, Math.ceil((w - ox) / s)), y0 = Math.max(0, Math.floor(-oy / s)), y1 = Math.min(H, Math.ceil((h - oy) / s));
    for (const a of anim) { const k = Math.min(1, (t - a.t) / 260), i = a.i, z = .55 + .45 * k, u = i % W, v = i / W | 0; cx.fillStyle = '#fff'; cx.fillRect(X(u), oy + v * s, s, s); cx.fillStyle = '#' + G.pal[G.num[i]]; const r = s * z, q = (s - r) / 2; cx.beginPath(); cx.roundRect ? cx.roundRect(X(u) + q, oy + v * s + q, r, r, r * .3 * (1 - k)) : cx.rect(X(u) + q, oy + v * s + q, r, r); cx.fill(); cx.fillStyle = `rgba(255,255,255,${.55 * (1 - k)})`; cx.fill(); if (k >= 1) a.end = 1; }
    if (c >= 3.2 && !G.clean) { cx.strokeStyle = c > 12 ? '#2b2430' : `rgba(43,36,48,${Math.min(.85, (c - 2) / 12)})`; cx.lineWidth = Math.max(.6, Math.min(2.2, c / 18)) * dpr; cx.beginPath(); for (let i = x0; i <= x1; i++) { cx.moveTo(X(i), oy + y0 * s); cx.lineTo(X(i), oy + y1 * s); } for (let i = y0; i <= y1; i++) { cx.moveTo(X(x0), oy + i * s); cx.lineTo(X(x1), oy + i * s); } cx.stroke(); }
    if (c >= 11.5 && !G.replay) { const f = Math.round(c * .56 * dpr); for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) { const i = y * W + x; if (G.done[i]) continue; const n = num(G.num[i] + 1, f, G.num[i] === G.sel); cx.drawImage(n, Math.round(X(x + .5) - n.width / 2), Math.round(oy + (y + .5) * s - n.height / 2)); } }
  } else if (!G.replay) { cx.textAlign = 'center'; cx.textBaseline = 'middle'; for (let i = 1; i < G.n; i++) { if (G.num[i] > 254 || G.done[i]) continue; const r = G.R[i], q = r.r * c; if (q < 5) continue; const x = X(r.x), y = oy + r.y * s; if (x < -20 || y < -20 || x > w + 20 || y > h + 20) continue; const b = G.num[i] === G.sel, l = G.num[i] > 8 ? .95 : 1.25; cx.font = `${b ? 700 : 500} ${Math.max(7, Math.min(21, q * l)) * dpr}px "Baloo Bhaijaan 2",Arial,sans-serif`; cx.fillStyle = b ? '#17121a' : '#5a535e'; cx.fillText(G.num[i] + 1, x, y + 1.5 * dpr); } }
  if (pulse) { const k = (t - pulse.t) / 700, [x, y, r] = mid(pulse.i), e = Math.max(r * s, 15 * dpr) * (1.5 + .35 * Math.sin(k * 6.28)); cx.strokeStyle = '#cf2f63'; cx.lineWidth = 4 * dpr; cx.beginPath(); cx.arc(X(x), oy + y * s, e, 0, 7); cx.stroke(); if (k > 6) pulse = null; draw(); }
  if (flash) { const k = (t - flash.t) / 220; if (k >= 1 || G.done[flash.i]) flash = null; else { const [x, y, r] = mid(flash.i); cx.fillStyle = `rgba(207,47,99,${.35 * (1 - k)})`; if (px) cx.fillRect(ox + (x - .5) * s, oy + (y - .5) * s, s, s); else { cx.beginPath(); cx.arc(X(x), oy + y * s, Math.max(r * s, 10 * dpr), 0, 7); cx.fill(); } draw(); } }
  if (anim.length) { anim = anim.filter(a => !a.end); draw(); }
}
const mid = i => G.type === 'px' ? [i % G.W + .5, (i / G.W | 0) + .5, .6] : [G.R[i].x, G.R[i].y, G.R[i].r];

/* ---- الحركة والتكبير ---- */
const zoomed = () => view.s > fitS * 1.08, maxS = () => G.type === 'px' ? 58 : 7;
function resize() { const r = cv.getBoundingClientRect(); if (!r.width) return; dpr = Math.min(2, devicePixelRatio || 1); const w = Math.round(r.width * dpr), h = Math.round(r.height * dpr); if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; } if (G) { view = home(); on.view(false); } draw(); }
function home(b = G.pad || 0) { const w = cv.width / dpr, h = cv.height / dpr - b; fitS = Math.min((w - 24) / G.W, (h - (b ? 40 : 24)) / G.H); return { s: fitS, x: (w - G.W * fitS) / 2, y: (h - G.H * fitS) / 2 }; }
const ctr = v => [(cv.width / dpr / 2 - v.x) / v.s, (cv.height / dpr / 2 - v.y) / v.s];
function flyTo(b, d = 380) { if (matchMedia('(prefers-reduced-motion:reduce)').matches) { view = b; on.view(zoomed()); return draw(); } fly = { a: { ...view }, b, ca: ctr(view), cb: ctr(b), t: performance.now(), d }; draw(); }
const center = (x, y, s) => ({ s, x: cv.width / dpr / 2 - x * s, y: cv.height / dpr / 2 - y * s });
const fit = () => G && flyTo(home());
function zoomAt(s, x, y) { s = Math.max(fitS * .8, Math.min(maxS(), s)); const k = s / view.s; view = { s, x: x - (x - view.x) * k, y: y - (y - view.y) * k }; hold(); on.view(zoomed()); draw(); }
function hold() { const w = cv.width / dpr, h = cv.height / dpr, m = Math.min(w, h) * .35; view.x = Math.max(m - G.W * view.s, Math.min(w - m, view.x)); view.y = Math.max(m - G.H * view.s, Math.min(h - m, view.y)); }
function hint() { if (!G || G.sel < 0) return false; const c = ctr(view); let b = -1, m = 1e9; for (let i = 0; i < G.n; i++) if (G.num[i] === G.sel && !G.done[i]) { const p = mid(i), d = Math.hypot(p[0] - c[0], p[1] - c[1]); if (d < m) { m = d; b = i; } } if (b < 0) return false; const p = mid(b); flyTo(center(p[0], p[1], G.type === 'px' ? Math.max(view.s, 30) : Math.max(view.s, Math.min(maxS(), 17 / p[2]))), 520); pulse = { i: b, t: performance.now() }; return true; }

const pts = new Map(); let mode = null, st = null, lp = 0;
const loc = e => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; }, two = () => { const [a, b] = [...pts.values()]; return [Math.hypot(a[0] - b[0], a[1] - b[1]) || 1, [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]]; };
const small = () => G.type === 'px' && view.s < 11.5;
cv.addEventListener('touchstart', e => e.preventDefault(), { passive: false });
const match = i => i >= 0 && G.num[i] === G.sel && !G.done[i];
// ضغطة: تلوّن فورًا إن كان الرقم صحيحًا، وإلا ومضة خفيفة بلا أي انتظار
function tap(l) { const p = world(l); if (small()) { if (hit(p) >= 0) { flyTo(center(p[0], p[1], 27), 260); on.first(); } return; } const k = near(l); if (k >= 0 && G.num[k] < 255 && !G.done[k] && !fill(k, ...p)) { flash = { i: k, t: performance.now() }; draw(); } }
cv.addEventListener('pointerdown', e => { if (!G || G.replay) return; e.preventDefault(); try { cv.setPointerCapture(e.pointerId); } catch (_) {} const l = loc(e); if (fly && pts.size === 0) { view = fly.b; fly = null; } clearTimeout(lp);
  if (e.isPrimary) pts.clear(); pts.set(e.pointerId, l); const i = hit(world(l)), now = G.type === 'px' && !small() && match(i) && e.button !== 1; if (now) fill(i, ...world(l));
  if (pts.size === 2) { const [d, c] = two(), one = mode === 'pan' && !st.mv && !st.f ? st.l : null; mode = 'pinch'; st = { d, c, v: { ...view }, taps: [one, now ? null : l] }; return; } if (pts.size > 2) { if (!now && mode === 'pinch' && st.taps) st.taps.push(l); return; }
  st = { l, v: { ...view }, last: l, f: now }; mode = now && G.type !== 'px' ? 'paint' : 'pan'; // في المربعات: ضغطة = مربع واحد، والسحب يحرّك اللوحة
  if (!now) lp = setTimeout(() => { const k = hit(world(l)); if (mode === 'pan' && !st.mv && k >= 0 && G.num[k] < 255 && !G.done[k] && !small()) { mode = 'held'; on.pick(G.num[k]); } }, 500); });
cv.addEventListener('pointermove', e => { if (!pts.has(e.pointerId)) return; const l = loc(e); pts.set(e.pointerId, l);
  if (mode === 'pinch') { if (pts.size < 2) return; const [d, c] = two(); if (st.taps) { if (Math.abs(d - st.d) < 10 && Math.hypot(c[0] - st.c[0], c[1] - st.c[1]) < 10) return; st.taps = null; } const s = Math.max(fitS * .8, Math.min(maxS(), st.v.s * d / st.d)), k = s / st.v.s; view = { s, x: c[0] - (st.c[0] - st.v.x) * k, y: c[1] - (st.c[1] - st.v.y) * k }; hold(); on.view(zoomed()); draw(); return; }
  if (mode === 'pan') { if (!st.mv && Math.hypot(l[0] - st.l[0], l[1] - st.l[1]) < 11) return; st.mv = true; clearTimeout(lp); view.x = st.v.x + l[0] - st.l[0]; view.y = st.v.y + l[1] - st.l[1]; hold(); draw(); return; }
  if (mode === 'paint') { const ev = e.getCoalescedEvents ? e.getCoalescedEvents() : []; for (const c of ev.length ? ev : [e]) { const q = loc(c), n = Math.max(1, Math.ceil(Math.hypot(q[0] - st.last[0], q[1] - st.last[1]) / (view.s * .4))); for (let i = 1; i <= n; i++) { const k = hit(world([st.last[0] + (q[0] - st.last[0]) * i / n, st.last[1] + (q[1] - st.last[1]) * i / n])); if (k >= 0) fill(k); } st.last = q; } } });
const up = e => { if (!pts.delete(e.pointerId)) return; clearTimeout(lp); const ok = e.type === 'pointerup';
  if (mode === 'pinch') { if (st.taps && ok) { const t = st.taps; st.taps = []; for (const l of t) if (l) tap(l); } if (!pts.size) mode = null; return; }
  if (mode === 'pan' && !st.mv && !st.f && ok) tap(st.l); mode = null; };
cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
cv.addEventListener('wheel', e => { if (!G || G.replay) return; e.preventDefault(); fly = null; zoomAt(view.s * Math.exp(-e.deltaY * (e.ctrlKey ? .01 : .0016)), ...loc(e)); }, { passive: false });
const ro = new ResizeObserver(resize); ro.observe(cv);

/* ---- إعادة العرض ---- */
function replay(pad, end) {
  const g = G; g.replay = true; g.pad = pad; anim = []; pulse = null; flyTo(home(pad), 500); g.px.clearRect(0, 0, g.W, g.H); if (g.pre) for (const i of g.pre) stampLn(g, i); const n = g.order.length, T = matchMedia('(prefers-reduced-motion:reduce)').matches ? 1 : Math.min(7000, 2600 + n * .6), t0 = performance.now() + 500; let k = 0, stop = false;
  const go = () => { if (G !== g || stop === 2) return; const m = stop ? n : Math.min(n, Math.floor(Math.max(0, performance.now() - t0) / T * n)); for (; k < m; k++) { const o = g.order[k]; stamp(g.type === 'px' ? o : g.L[o], g); } draw(); if (k < n) requestAnimationFrame(go); else { stop = 2; end(); } }; go(); return () => { if (!stop) { stop = true; } };
}
// صورة مصغّرة أو كاملة للحالة الحالية
function shot(w) { const g = G, h = Math.round(w * g.H / g.W), c = mk(w, h), x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, w, h); if (g.type === 'px') { x.imageSmoothingEnabled = false; x.drawImage(ghost(g, true), 0, 0, w, h); x.drawImage(g.paint, 0, 0, w, h); } else { x.imageSmoothingQuality = 'high'; x.drawImage(g.paint, 0, 0, w, h); x.drawImage(g.lines, 0, 0, w, h); } return c; }
function ghost(p) { const w = p.w, c = mk(w, p.h), x = c.getContext('2d'), d = x.createImageData(w, p.h), L = p.pal.map(h => { const [r, g, b] = rgb(h); return 255 - (255 - (r * .3 + g * .59 + b * .11)) * .5; }); for (let i = 0; i < p.num.length; i++) { const v = L[p.num[i]]; d.data[i * 4] = d.data[i * 4 + 1] = d.data[i * 4 + 2] = v; d.data[i * 4 + 3] = 255; } x.putImageData(d, 0, 0); return c; }
function thumbPx(k, color) { const p = pixels(k); if (!color) return ghost(p).toDataURL(); const c = mk(p.w, p.h), x = c.getContext('2d'); for (let i = 0; i < p.num.length; i++) { x.fillStyle = '#' + p.pal[p.num[i]]; x.fillRect(i % p.w, i / p.w | 0, 1, 1); } return c.toDataURL(); }
return { open, select, fit, hint, replay, shot, thumbPx, on, draw, get g() { return G; }, close() { G = null; }, fillAll(n) { const s = G.sel; let c = 0; for (let i = 0; i < G.n && c < n; i++) if (G.num[i] < 255 && !G.done[i]) { G.sel = G.num[i]; fill(i, 0, 0); c++; } G.sel = s; }, locate: i => { const p = mid(i); return [view.x + p[0] * view.s, view.y + p[1] * view.s]; } };
})();
