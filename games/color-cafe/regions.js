// يستخرج المساحات المغلقة من خطوط الرسمة، ويمدّها تحت الخطوط
function findRegions(alpha, W, H, min = 26) {
  const n = W * H, L = new Uint16Array(n), area = [0], st = new Int32Array(n), wall = new Uint8Array(n); let id = 0;
  for (let i = 0; i < n; i++) wall[i] = alpha[i] > 100 ? 1 : 0;
  const pts = []; // أبعد نقطة عن الحدود داخل كل مساحة: مكان الرقم
  for (let s = 0; s < n; s++) {
    if (wall[s] || L[s]) continue; let sp = 0, a = 0; id++; st[sp++] = s; L[s] = id;
    while (sp) { const c = st[--sp], x = c % W; a++;
      if (x > 0 && !wall[c - 1] && !L[c - 1]) { L[c - 1] = id; st[sp++] = c - 1; } if (x < W - 1 && !wall[c + 1] && !L[c + 1]) { L[c + 1] = id; st[sp++] = c + 1; }
      if (c >= W && !wall[c - W] && !L[c - W]) { L[c - W] = id; st[sp++] = c - W; } if (c < n - W && !wall[c + W] && !L[c + W]) { L[c + W] = id; st[sp++] = c + W; } }
    area.push(a);
  }
  const D = new Uint16Array(n); for (let i = 0; i < n; i++) if (!wall[i]) { const x = i % W; D[i] = x && i >= W ? Math.min(D[i - 1] + 3, D[i - W] + 3, D[i - W - 1] + 4, x < W - 1 ? D[i - W + 1] + 4 : 9999) : 3; }
  const R = Array.from({ length: id + 1 }, (_, i) => ({ a: area[i], r: 0, x: 0, y: 0, b: [W, H, 0, 0] }));
  for (let i = n - 1; i >= 0; i--) if (!wall[i]) { const x = i % W; if (x < W - 1 && i < n - W) D[i] = Math.min(D[i], D[i + 1] + 3, D[i + W] + 3, D[i + W + 1] + 4, x ? D[i + W - 1] + 4 : 9999); else D[i] = 3; const q = R[L[i]]; if (D[i] / 3 > q.r) { q.r = D[i] / 3; q.x = x; q.y = i / W | 0; } }
  for (let i = 0; i < n; i++) if (L[i] && area[L[i]] < min) L[i] = 0;
  let h = 0, t = 0; const q = st;
  for (let i = 0; i < n; i++) if (L[i]) { const x = i % W; if ((x && !L[i - 1]) || (x < W - 1 && !L[i + 1]) || (i >= W && !L[i - W]) || (i < n - W && !L[i + W])) q[t++] = i; }
  while (h < t) { const c = q[h++], x = c % W, v = L[c]; if (x && !L[c - 1]) { L[c - 1] = v; q[t++] = c - 1; } if (x < W - 1 && !L[c + 1]) { L[c + 1] = v; q[t++] = c + 1; } if (c >= W && !L[c - W]) { L[c - W] = v; q[t++] = c - W; } if (c < n - W && !L[c + W]) { L[c + W] = v; q[t++] = c + W; } }
  for (let i = 0; i < n; i++) { const r = R[L[i]].b, x = i % W, y = i / W | 0; if (x < r[0]) r[0] = x; if (y < r[1]) r[1] = y; if (x > r[2]) r[2] = x; if (y > r[3]) r[3] = y; }
  return { L, R };
}
// ضوء من أعلى اليسار وظل بنفسجي في الأسفل، لكل مساحة على حدة
function shade(d, L, R, k = 1) {
  const W = 1200; for (let i = 0; i < L.length; i++) { const b = R[L[i]].b, x = i % W, y = i / W | 0, t = 1 - 2 * ((x - b[0]) / (b[2] - b[0] + 1) * .35 + (y - b[1]) / (b[3] - b[1] + 1) * .65), j = i * 4;
    if (t > 0) { const m = t * .3 * k; d[j] += (255 - d[j]) * m; d[j + 1] += (250 - d[j + 1]) * m * .9; d[j + 2] += (225 - d[j + 2]) * m * .6; }
    else { const m = -t * k; d[j] *= 1 - m * .32; d[j + 1] *= 1 - m * .4; d[j + 2] *= 1 - m * .2; } }
}
