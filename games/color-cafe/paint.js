// محرّك التلوين: مناطق مغلقة تُستخرج من الخطوط، وضربات تُقصّ داخل منطقتها
const Paint = (() => {
const W = Art.W, H = Art.H, mk = (w = W, h = H) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const cv = document.getElementById('cv'), vx = cv.getContext('2d');
const paint = mk(), base = mk(), stroke = mk(), tmp = mk(), mask = mk(), lines = mk(W * 2, H * 2);
const px = paint.getContext('2d', { willReadFrequently: false }), bx = base.getContext('2d'), sx = stroke.getContext('2d'), tx = tmp.getContext('2d'), mx = mask.getContext('2d');
let lab = null, box = [], ready = false, view = { s: 1, x: 0, y: 0 }, fitS = 1, dpr = 1, dirty = false, onChange = () => {};
const o = { tool: 'marker', color: '#f2857c', size: 44, op: 1, lines: true, stab: .3, nib: 'round', pat: 'solid', penOnly: false, onPick: () => {} };
const LINE = [43, 27, 36];

/* ---- المناطق ---- */
function regions(img) {
  const d = img.data, n = W * H, L = new Uint16Array(n), area = [0], st = new Int32Array(n); let id = 0;
  const wall = new Uint8Array(n); for (let i = 0; i < n; i++) wall[i] = d[i * 4 + 3] > 100 ? 1 : 0;
  for (let s = 0; s < n; s++) {
    if (wall[s] || L[s]) continue; let sp = 0, a = 0; id++; st[sp++] = s; L[s] = id;
    while (sp) { const c = st[--sp], x = c % W; a++;
      if (x > 0 && !wall[c - 1] && !L[c - 1]) { L[c - 1] = id; st[sp++] = c - 1; } if (x < W - 1 && !wall[c + 1] && !L[c + 1]) { L[c + 1] = id; st[sp++] = c + 1; }
      if (c >= W && !wall[c - W] && !L[c - W]) { L[c - W] = id; st[sp++] = c - W; } if (c < n - W && !wall[c + W] && !L[c + W]) { L[c + W] = id; st[sp++] = c + W; } }
    area.push(a);
  }
  // الفتات الصغير يُضمّ إلى جيرانه، ثم تتمدد المناطق تحت الخطوط كي لا يبقى بياض عند الحواف
  let h = 0, t = 0; const q = new Int32Array(n); for (let i = 0; i < n; i++) if (L[i] && area[L[i]] < 26) L[i] = 0;
  for (let i = 0; i < n; i++) if (L[i]) { const x = i % W; if ((x && !L[i - 1]) || (x < W - 1 && !L[i + 1]) || (i >= W && !L[i - W]) || (i < n - W && !L[i + W])) q[t++] = i; }
  while (h < t) { const c = q[h++], x = c % W, v = L[c]; if (x && !L[c - 1]) { L[c - 1] = v; q[t++] = c - 1; } if (x < W - 1 && !L[c + 1]) { L[c + 1] = v; q[t++] = c + 1; } if (c >= W && !L[c - W]) { L[c - W] = v; q[t++] = c - W; } if (c < n - W && !L[c + W]) { L[c + W] = v; q[t++] = c + W; } }
  const b = Array.from({ length: id + 1 }, () => [W, H, 0, 0]);
  for (let i = 0; i < n; i++) { const r = b[L[i]], x = i % W, y = i / W | 0; if (x < r[0]) r[0] = x; if (y < r[1]) r[1] = y; if (x > r[2]) r[2] = x; if (y > r[3]) r[3] = y; }
  return [L, b, area];
}
const labelAt = (x, y) => lab[clampI(y, H) * W + clampI(x, W)], clampI = (v, m) => Math.max(0, Math.min(m - 1, Math.floor(v)));
function setMask(id) {
  mx.clearRect(0, 0, W, H); if (!id) { mx.fillStyle = '#000'; mx.fillRect(0, 0, W, H); return [0, 0, W, H]; }
  const [a, b, c, e] = box[id], w = c - a + 1, h = e - b + 1, im = mx.createImageData(w, h);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (lab[(y + b) * W + x + a] === id) im.data[(y * w + x) * 4 + 3] = 255;
  mx.putImageData(im, a, b); return [a, b, w, h];
}
const loadImg = src => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = src; });

async function load(desc, blob) {
  ready = false; undoS = []; redoS = []; bytes = 0; cur = null;
  const im = await loadImg(Art.url(desc, false, W * 2, H * 2)), lx = lines.getContext('2d', { willReadFrequently: true });
  lx.globalCompositeOperation = 'source-over'; lx.drawImage(im, 0, 0, W * 2, H * 2);
  const d = lx.getImageData(0, 0, W * 2, H * 2), a = d.data; // الأبيض يصير شفافًا
  for (let i = 0; i < a.length; i += 4) { const g = (a[i] + a[i + 1] + a[i + 2]) / 3; a[i + 3] = Math.max(0, Math.min(255, (255 - g) * 1.14)); a[i] = LINE[0]; a[i + 1] = LINE[1]; a[i + 2] = LINE[2]; }
  lx.putImageData(d, 0, 0);
  const s = mk(), c = s.getContext('2d'); c.drawImage(lines, 0, 0, W, H); [lab, box] = regions(c.getImageData(0, 0, W, H));
  px.globalCompositeOperation = 'source-over'; px.globalAlpha = 1; px.clearRect(0, 0, W, H);
  if (blob) { const u = URL.createObjectURL(blob); try { px.drawImage(await loadImg(u), 0, 0); } catch (e) {} URL.revokeObjectURL(u); }
  ready = true; fit();
}

/* ---- التراجع ---- */
let undoS = [], redoS = [], bytes = 0;
function commit(b) {
  const x = Math.max(0, Math.floor(b[0])), y = Math.max(0, Math.floor(b[1])), w = Math.min(W, Math.ceil(b[2])) - x, h = Math.min(H, Math.ceil(b[3])) - y; if (w < 1 || h < 1) return;
  undoS.push({ x, y, a: bx.getImageData(x, y, w, h), b: px.getImageData(x, y, w, h), n: w * h * 8 }); bytes += w * h * 8; for (const r of redoS) bytes -= r.n; redoS = [];
  while (bytes > 11e7 && undoS.length > 1) bytes -= undoS.shift().n; onChange();
}
function undo() { const u = undoS.pop(); if (!u) return; px.putImageData(u.a, u.x, u.y); redoS.push(u); draw(); onChange(); }
function redo() { const u = redoS.pop(); if (!u) return; px.putImageData(u.b, u.x, u.y); undoS.push(u); draw(); onChange(); }
const snap = () => { bx.clearRect(0, 0, W, H); bx.drawImage(paint, 0, 0); };
function clear() { snap(); px.clearRect(0, 0, W, H); commit([0, 0, W, H]); draw(); }

/* ---- النقشات ---- */
const hex = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16));
const mix = (c, to, k) => { const a = hex(c); return `rgb(${a.map((v, i) => Math.round(v + (to[i] - v) * k))})`; };
const alt = c => { const [r, g, b] = hex(c); return r * .3 + g * .59 + b * .11 > 120 ? mix(c, [255, 255, 255], .55) : mix(c, [255, 255, 255], .35); };
const PATS = { solid: 'لون كامل', dots: 'نقاط', stripes: 'خطوط', checks: 'مربعات', hearts: 'قلوب', stars: 'نجوم', waves: 'أمواج', fade: 'تدرّج' };
function pattern(name, color, ctx, b) {
  if (name === 'solid') return color; if (name === 'fade') { const g = ctx.createLinearGradient(0, b[1], 0, b[1] + b[3]); g.addColorStop(0, mix(color, [255, 255, 255], .65)); g.addColorStop(1, color); return g; }
  const c = mk(46, 46), x = c.getContext('2d'); x.fillStyle = color; x.fillRect(0, 0, 46, 46); x.fillStyle = x.strokeStyle = alt(color);
  const at = (f, k = 1) => [[11.5, 11.5], [34.5, 34.5]].forEach(p => { x.save(); x.translate(...p); x.scale(k, k); x.beginPath(); f(); x.fill(); x.restore(); });
  if (name === 'dots') at(() => x.arc(0, 0, 6, 0, 7)); if (name === 'stripes') { x.fillRect(0, 0, 12, 46); x.fillRect(23, 0, 12, 46); } if (name === 'checks') { x.fillRect(0, 0, 23, 23); x.fillRect(23, 23, 23, 23); }
  if (name === 'hearts') at(() => { x.moveTo(0, 8); x.bezierCurveTo(-15, -2, -7, -12, 0, -4); x.bezierCurveTo(7, -12, 15, -2, 0, 8); });
  if (name === 'stars') at(() => { for (let i = 0; i < 10; i++) { const r = i % 2 ? 4 : 9.5, a = i * Math.PI / 5 - Math.PI / 2; x.lineTo(Math.cos(a) * r, Math.sin(a) * r); } });
  if (name === 'waves') { x.lineWidth = 6; for (const y of [11.5, 34.5]) { x.beginPath(); x.moveTo(-1, y); x.quadraticCurveTo(11.5, y - 14, 23, y); x.quadraticCurveTo(34.5, y + 14, 47, y); x.stroke(); } }
  return ctx.createPattern(c, 'repeat');
}
// حبيبات الشمع
const grain = (() => { const c = mk(256, 256), x = c.getContext('2d'), d = x.createImageData(256, 256); let r = 7; for (let i = 3; i < d.data.length; i += 4) { r = (r * 16807) % 2147483647; const v = r % 1000 / 1000; d.data[i] = v > .52 ? 150 + v * 105 : v * 60; } x.putImageData(d, 0, 0); const e = mk(512, 512), y = e.getContext('2d'); y.imageSmoothingEnabled = true; y.drawImage(c, 0, 0, 512, 512); return e; })();

/* ---- الضربات ---- */
let cur = null;
const grow = (b, x, y, r) => { b[0] = Math.min(b[0], x - r); b[1] = Math.min(b[1], y - r); b[2] = Math.max(b[2], x + r); b[3] = Math.max(b[3], y + r); };
function begin(x, y, p) {
  if (!ready) return; const id = labelAt(x, y); snap();
  if (o.tool === 'pick') { const d = px.getImageData(clampI(x, W), clampI(y, H), 1, 1).data, k = d[3] / 255; o.onPick('#' + [0, 1, 2].map(i => Math.round(d[i] * k + 255 * (1 - k)).toString(16).padStart(2, '0')).join('')); return; }
  if (o.tool === 'fill') {
    if (x < 0 || y < 0 || x > W || y > H) return; const b = setMask(id); mx.globalCompositeOperation = 'source-in'; mx.fillStyle = pattern(o.pat, o.color, mx, b); mx.fillRect(...b); mx.globalCompositeOperation = 'source-over';
    px.globalAlpha = o.op; px.drawImage(mask, 0, 0); px.globalAlpha = 1; commit([b[0], b[1], b[0] + b[2], b[1] + b[3]]); draw(); return;
  }
  setMask(o.lines ? id : 0); sx.clearRect(0, 0, W, H); cur = { x, y, tx: x, ty: y, p, all: [x, y, x, y], d: 0, r: 1 + Math.floor(x * 31 + y * 17) };
  seg(x, y, x + .01, y, p); draw();
}
function seg(x0, y0, x1, y1, p) {
  const r = o.size / 2, c = o.color, t = o.tool, b = [Math.min(x0, x1), Math.min(y0, y1), Math.max(x0, x1), Math.max(y0, y1)], L = Math.hypot(x1 - x0, y1 - y0); let pad = r + 3;
  if (t === 'blend') { blend(x0, y0, x1, y1, r); grow(cur.all, x0, y0, r * 2); grow(cur.all, x1, y1, r * 2); return; }
  sx.fillStyle = sx.strokeStyle = c; sx.lineCap = 'round'; sx.lineJoin = 'round';
  if (t === 'brush') {
    const step = Math.max(1, r * .16); pad = r * 1.2 + 3; const [R, G, B] = hex(c);
    for (cur.d += L; cur.d >= step || L < .1; cur.d -= step) { const k = L < .1 ? 0 : 1 - (cur.d - step) / L, x = x0 + (x1 - x0) * Math.max(0, Math.min(1, k)), y = y0 + (y1 - y0) * Math.max(0, Math.min(1, k)), q = r * (.45 + p * 1.1), g = sx.createRadialGradient(x, y, 0, x, y, q); g.addColorStop(0, `rgba(${R},${G},${B},.34)`); g.addColorStop(.6, `rgba(${R},${G},${B},.18)`); g.addColorStop(1, `rgba(${R},${G},${B},0)`); sx.fillStyle = g; sx.fillRect(x - q, y - q, q * 2, q * 2); if (L < .1) break; }
  } else if (t === 'glitter') {
    const step = Math.max(5, r * .35); pad = r + 18; cur.d += L; let k = L < .1 ? 1 : Math.floor(cur.d / step); if (L >= .1) cur.d -= k * step;
    const n = () => (cur.r = cur.r * 16807 % 2147483647) / 2147483647;
    for (k *= 3; k > 0; k--) { const a = n() * 6.28, q = Math.sqrt(n()) * r, z = 3 + n() * Math.min(12, 4 + r * .16), v = n(); star(x1 + Math.cos(a) * q, y1 + Math.sin(a) * q, z, v > .6 ? '#fff6d8' : v > .4 ? alt(c) : c, n() * 1.5); }
  } else if (t === 'marker' && o.nib === 'chisel') { sx.lineWidth = Math.max(2, r * .5); for (let k = -1; k <= 1.01; k += .25) { const dx = k * r * .75, dy = -k * r * .55; sx.beginPath(); sx.moveTo(x0 + dx, y0 + dy); sx.lineTo(x1 + dx, y1 + dy); sx.stroke(); } }
  else { sx.lineWidth = r * 2; sx.beginPath(); sx.moveTo(x0, y0); sx.lineTo(x1, y1); sx.stroke(); }
  grow(cur.all, x0, y0, pad); grow(cur.all, x1, y1, pad); flush(b[0] - pad, b[1] - pad, b[2] + pad, b[3] + pad);
}
function star(x, y, r, c, a) { sx.fillStyle = c; sx.beginPath(); for (let i = 0; i < 8; i++) { const q = i % 2 ? r * .38 : r; sx.lineTo(x + Math.cos(a + i * Math.PI / 4) * q, y + Math.sin(a + i * Math.PI / 4) * q); } sx.fill(); }
// يعيد تركيب المستطيل المتغيّر فقط: الأصل + (الضربة ∩ المنطقة) بالشفافية المختارة
function flush(x0, y0, x1, y1) {
  const x = Math.max(0, Math.floor(x0)), y = Math.max(0, Math.floor(y0)), w = Math.min(W, Math.ceil(x1)) - x, h = Math.min(H, Math.ceil(y1)) - y; if (w < 1 || h < 1) return;
  tx.save(); tx.beginPath(); tx.rect(x, y, w, h); tx.clip(); tx.clearRect(x, y, w, h); tx.drawImage(stroke, x, y, w, h, x, y, w, h); tx.globalCompositeOperation = 'destination-in';
  if (o.tool === 'crayon') { tx.fillStyle = tx.createPattern(grain, 'repeat'); tx.fillRect(x, y, w, h); } tx.drawImage(mask, 0, 0); tx.restore();
  px.save(); px.beginPath(); px.rect(x, y, w, h); px.clip(); px.clearRect(x, y, w, h); px.drawImage(base, x, y, w, h, x, y, w, h); px.globalAlpha = o.op; if (o.tool === 'erase') px.globalCompositeOperation = 'destination-out'; px.drawImage(tmp, x, y, w, h, x, y, w, h); px.restore();
}
const patch = mk(8, 8), qx = patch.getContext('2d');
function blend(x0, y0, x1, y1, r) {
  const L = Math.hypot(x1 - x0, y1 - y0); if (L < .5) return; r = Math.max(6, r); const D = Math.ceil(r * 2), n = Math.max(1, Math.ceil(L / (r * .18))); if (patch.width !== D) patch.width = patch.height = D;
  let ax = x0, ay = y0; for (let i = 1; i <= n; i++) { const cx = x0 + (x1 - x0) * i / n, cy = y0 + (y1 - y0) * i / n;
    qx.globalCompositeOperation = 'source-over'; qx.clearRect(0, 0, D, D); qx.drawImage(paint, r - ax, r - ay); qx.globalCompositeOperation = 'destination-in'; qx.drawImage(mask, r - ax, r - ay); qx.drawImage(mask, r - cx, r - cy);
    const g = qx.createRadialGradient(r, r, 0, r, r, r); g.addColorStop(0, '#000'); g.addColorStop(.5, '#000b'); g.addColorStop(1, '#0000'); qx.fillStyle = g; qx.fillRect(0, 0, D, D);
    px.globalAlpha = .25 + o.op * .55; px.drawImage(patch, cx - r, cy - r); px.globalAlpha = 1; ax = cx; ay = cy; }
}
function moveTo(x, y, p, end) { if (!cur) return; cur.tx = x; cur.ty = y; const k = end ? 1 : 1 - o.stab, nx = cur.x + (x - cur.x) * k, ny = cur.y + (y - cur.y) * k; if (Math.hypot(nx - cur.x, ny - cur.y) < .4 && !end) return; cur.p += (p - cur.p) * .4; seg(cur.x, cur.y, nx, ny, cur.p); cur.x = nx; cur.y = ny; draw(); }
function finish() { if (!cur) return; if (Math.hypot(cur.tx - cur.x, cur.ty - cur.y) > 1) moveTo(cur.tx, cur.ty, cur.p, true); const b = cur.all; cur = null; commit(b); }
function cancel() { if (!cur) return; px.clearRect(0, 0, W, H); px.drawImage(base, 0, 0); cur = null; draw(); }

/* ---- العرض والإيماءات ---- */
function resize() { const r = cv.getBoundingClientRect(); if (!r.width) return; dpr = Math.min(2, devicePixelRatio || 1); cv.width = r.width * dpr; cv.height = r.height * dpr; fit(); }
function fit() { const w = cv.width / dpr, h = cv.height / dpr; if (!w) return; fitS = Math.min((w - 20) / W, (h - 20) / H); view = { s: fitS, x: (w - W * fitS) / 2, y: (h - H * fitS) / 2 }; draw(); }
function zoom(k, x = cv.width / dpr / 2, y = cv.height / dpr / 2) { const s = Math.max(fitS * .7, Math.min(fitS * 9, view.s * k)); k = s / view.s; view.x = x - (x - view.x) * k; view.y = y - (y - view.y) * k; view.s = s; hold(); draw(); }
function hold() { const w = cv.width / dpr, h = cv.height / dpr, m = 90; view.x = Math.max(m - W * view.s, Math.min(w - m, view.x)); view.y = Math.max(m - H * view.s, Math.min(h - m, view.y)); }
function draw() { if (dirty) return; dirty = true; requestAnimationFrame(() => { dirty = false; vx.setTransform(1, 0, 0, 1, 0, 0); vx.clearRect(0, 0, cv.width, cv.height); if (!ready) return; const s = view.s * dpr; vx.setTransform(s, 0, 0, s, view.x * dpr, view.y * dpr); vx.fillStyle = '#0003'; vx.fillRect(0, 10, W, H); vx.fillStyle = '#fff'; vx.fillRect(0, 0, W, H); vx.imageSmoothingQuality = 'high'; vx.drawImage(paint, 0, 0); vx.drawImage(lines, 0, 0, W, H); }); }
const pts = new Map(); let pan = null, space = false, sawPen = false;
const loc = e => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; }, pg = ([x, y]) => [(x - view.x) / view.s, (y - view.y) / view.s];
const press = e => e.pointerType === 'pen' && e.pressure ? e.pressure : .5;
cv.addEventListener('pointerdown', e => { e.preventDefault(); try { cv.setPointerCapture(e.pointerId); } catch (_) {} const l = loc(e); pts.set(e.pointerId, l); if (e.pointerType === 'pen') sawPen = true;
  if (pts.size === 2) { cancel(); if (tap) { clearTimeout(tap.t); tap = null; } start2(); return; } if (pts.size > 2) return;
  if (space || e.button === 1 || (e.pointerType === 'touch' && (o.penOnly))) { pan = { l, v: { ...view } }; return; }
  if (o.tool === 'fill' || o.tool === 'pick') { tap = { l, id: e.pointerId }; return; } begin(...pg(l), press(e)); });
let tap = null;
function start2() { const [a, b] = [...pts.values()]; pan = { two: true, d: Math.hypot(a[0] - b[0], a[1] - b[1]), c: [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], v: { ...view } }; }
cv.addEventListener('pointermove', e => { if (!pts.has(e.pointerId)) return; const l = loc(e); pts.set(e.pointerId, l);
  if (pan && pan.two) { if (pts.size < 2) return; const [a, b] = [...pts.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]), c = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], s = Math.max(fitS * .7, Math.min(fitS * 9, pan.v.s * d / pan.d)), k = s / pan.v.s; view = { s, x: c[0] - (pan.c[0] - pan.v.x) * k, y: c[1] - (pan.c[1] - pan.v.y) * k }; hold(); draw(); return; }
  if (pan) { view.x = pan.v.x + l[0] - pan.l[0]; view.y = pan.v.y + l[1] - pan.l[1]; hold(); draw(); return; }
  if (tap && Math.hypot(l[0] - tap.l[0], l[1] - tap.l[1]) > 14) tap.off = true;
  if (cur) { const ev = e.getCoalescedEvents ? e.getCoalescedEvents() : []; for (const c of ev.length ? ev : [e]) moveTo(...pg(loc(c)), press(c)); } });
const up = e => { if (!pts.delete(e.pointerId)) return; if (pan) { if (!pts.size) pan = null; return; } if (tap) { if (!tap.off && e.type === 'pointerup') begin(...pg(tap.l), .5); tap = null; return; } e.type === 'pointerup' ? finish() : cancel(); };
cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
cv.addEventListener('wheel', e => { e.preventDefault(); const l = loc(e); if (e.ctrlKey || !e.shiftKey) zoom(Math.exp(-e.deltaY * (e.ctrlKey ? .01 : .0016)), ...l); else { view.x -= e.deltaY; hold(); draw(); } }, { passive: false });
addEventListener('keydown', e => { if (e.code === 'Space' && !e.target.closest('button,input')) { space = true; e.preventDefault(); } }); addEventListener('keyup', e => { if (e.code === 'Space') space = false; });
const ro = new ResizeObserver(resize); ro.observe(cv);
function compose(w) { const c = mk(w, Math.round(w * H / W)), x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); x.imageSmoothingQuality = 'high'; x.drawImage(paint, 0, 0, c.width, c.height); x.drawImage(lines, 0, 0, c.width, c.height); return c; }
return { o, load, undo, redo, clear, fit, zoom, draw, PATS, compose, patCss: (n, c) => { const k = mk(46, 46), x = k.getContext('2d'); x.fillStyle = pattern(n, c, x, [0, 0, 46, 46]); x.fillRect(0, 0, 46, 46); return `url(${k.toDataURL()})`; },
  blob: () => new Promise(r => paint.toBlob(r, 'image/png')), can: () => [undoS.length > 0, redoS.length > 0], set change(f) { onChange = f; }, get sawPen() { return sawPen; } };
})();
