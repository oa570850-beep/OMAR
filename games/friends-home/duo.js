// ===== حركات بين صديقين: حضن وبوسة وكف وضحك ورقص. لكل حيوان جسم واقف بذراعين ورجلين، فوقه رأسه الأصلي =====
// لإضافة حركة: زد اسمها في ACTS وأيقونتها في ACT_IC، واكتب خطواتها في MOVES. الترتيب جزء من رسائل الخادم فلا تغيّره
const ACTS = ['hug', 'kiss', 'five', 'slap', 'laugh', 'dance'];
const ACT_NAME = () => ({ hug: _('حضن'), kiss: _('بوسة'), five: _('خمسة'), slap: _('كف'), laugh: _('ضحك'), dance: _('رقصة') });
const ACT_IC = {
  hug: '<circle cx="34" cy="28" r="17" fill="#ffb3c4"/><circle cx="68" cy="28" r="17" fill="#8fc7f2"/><path d="M14 86Q12 50 34 50q18 0 20 36z" fill="#ffb3c4"/><path d="M48 86q0-36 20-36 22 0 20 36z" fill="#8fc7f2"/><path d="M26 62q22 12 48 2" fill="none" stroke-width="15"/><path d="M26 62q22 12 48 2" fill="none" stroke="#ffb3c4" stroke-width="6"/>',
  kiss: '<path d="M10 48Q30 22 42 30q8 6 16 0 12-8 32 18Q74 82 50 82T10 48z" fill="#ff5d73"/><path d="M10 48q22-4 32 0 8 4 16 0 10-4 32 0" fill="none"/><path d="M30 68q18 6 36-2" fill="none" stroke="#fff"/>',
  five: '<path d="M36 90Q22 74 24 56l-8-18q5-8 12 2l6 10-3-30q7-7 12 2l5 24 1-30q8-6 12 2l0 30 6-24q9-5 11 4l-5 30 7-10q9-3 9 6L78 76q-4 12-14 14z" fill="#ffd36b"/><path d="M8 20l8 8M50 4v2M92 20l-8 8" fill="none" stroke="#ff7a1a" stroke-width="7"/>',
  slap: '<path d="M40 88Q26 78 26 62L14 50q3-9 12-3l8 7-8-30q6-8 12 0l9 22-3-26q7-7 12 2l4 26 4-20q8-5 11 4l-2 28q0 22-14 28z" fill="#ffd36b"/><path d="M82 34q10 12 6 28M92 26q12 18 6 42" transform="translate(-6)" fill="none" stroke="#ff5d73" stroke-width="7"/>',
};
// c اللون: الجسم، البطن، الذراع، الرجل، القدم. m: مكان الفم. face: لون الوجه حوله. وللصور الأربع: n نقطة الرقبة، و cut قصّ الرأس، و k مقياسه
const RIG = {
  panda: { c: ['#433a3c', '#fff8ee', '#433a3c', '#433a3c', '#433a3c'], n: [178, 283], k: .56, m: [178, 213], face: '#fffaf1', cut: 'M-9 -20H362V238Q336 268 275 283 178 296 82 283 22 268 -9 238Z' },
  penguin: { c: ['#20252f', '#fff', '#20252f', '#20252f', '#ffad1f'], n: [160, 247], k: .62, m: [160, 194], beak: 1, cut: 'M-9 -20H330V205Q300 246 262 254H58Q20 246 -9 205Z' },
  cow: { c: ['#fffdfb', '#ffe3e0', '#fffdfb', '#fffdfb', '#2b2426'], n: [214, 277], k: .6, m: [213, 248], beak: 1, cut: 'M-9 -20H440V205H372Q352 268 300 282H128Q76 268 62 205H-9Z', spots: true },
  chick: { c: ['#ffd633', '#ffe88a', '#ffd633', '#ff8a2b', '#ff8a2b'], n: [167, 281], k: .56, m: [167, 226], beak: 1, cut: 'M-9 -20H345V240Q318 280 262 287H74Q22 280 -9 240Z' },
  rabbit: { c: ['#fff6f3', '#ffe1e1'], m: [110, 134] }, cat: { c: ['#fffaf0', '#ffe9c9'], m: [110, 131] }, fox: { c: ['#f47b35', '#fff7ea', '#4a3236', '#4a3236', '#4a3236'], m: [110, 135], face: '#fff7ea' }, frog: { c: ['#6fd058', '#e9fbb9'], m: [110, 131], wide: 1 }, koala: { c: ['#a9b8cb', '#eef3f8'], m: [110, 146] },
  lion: { c: ['#ffc74a', '#fff0c2'], m: [110, 133], face: '#fff6dc' }, elephant: { c: ['#8fc7f2', '#d6edff'], m: [78, 140], beak: 1 }, dino: { c: ['#3cc4b4', '#fff3bf'], m: [110, 141], face: '#b9f0e2', wide: 1 },
};
for (const c of CAST) {
  const r = RIG[c.id]; const [body, , arm = body, leg = body, foot = leg] = r.c; Object.assign(r, { body, belly: r.c[1], arm, leg, foot, src: c.src, tail: '' });
  if (c.vb) { const [x, y, , h] = c.vb, a = ART[c.id]; r.k = h / 440; r.n = [(110 - x) / r.k, (163 - y) / r.k]; r.m = [(r.m[0] - x) / r.k, (r.m[1] - y) / r.k]; r.src = 'data:image/svg+xml,' + encodeURIComponent(a.replace(/<!--[bt]-->[^]*?<!--\/-->/g, '')); r.tail = (a.match(/<!--t-->([^]*?)<!--\/-->/) || [])[1] || ''; }
}

// ----- الرسم: ارتفاع الجسم ١٠٠ من الأرض إلى الرقبة، والرأس فوقه -----
let duoN = 0;
const duoEye = (c, k) => { const r = c.eyes[2], S = r * 1.14, q = r * .8; if (k === 'heart') return [c.eyes[0], c.eyes[1]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="${S}" fill="${c.lid}"/><g transform="translate(${x} ${y}) scale(${r / 30})"><path d="${HEART}" fill="#f0344e" stroke="${K}" stroke-width="6"/></g>`).join(''); if (k === 'big') return [c.eyes[0], c.eyes[1]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="${S * 1.080}" fill="#fff" stroke="${K}" stroke-width="7"/><circle cx="${x}" cy="${y}" r="${r * .5}" fill="${K}"/><circle cx="${x + r * .18}" cy="${y - r * .2}" r="${r * .17}" fill="#fff"/>`).join(''); return [c.eyes[0], c.eyes[1]].map(([x, y], i) => `<circle cx="${x}" cy="${y}" r="${S}" fill="${c.lid}"/><path fill="none" stroke="${K}" stroke-width="9" stroke-linecap="round" d="${k === 'happy' || k === 'cry' ? `M${x - q} ${y + r * .3}q${q} ${-r * 1.1} ${q * 2} 0` : k === 'shut' ? `M${x - q} ${y}q${q} ${r * .7} ${q * 2} 0` : k === 'ouch' ? (i ? `M${x + q} ${y - q * .8}L${x - q * .7} ${y}L${x + q} ${y + q * .8}` : `M${x - q} ${y - q * .8}L${x + q * .7} ${y}L${x - q} ${y + q * .8}`) : `M${x} ${y}q${q * .5} ${-q * .6} ${q * .6} ${q * .2}t${-q * 1.2} ${q * .4}t${-q * .1} ${-q * 1.5}t${q * 1.700} ${q * .3}`}"/>${k === 'cry' ? `<path class="tear" d="M${x - r * .45} ${y + r * .4}q${-r * .25} ${r * 1.600} ${r * .1} ${r * 2.400}h${r * .7}q${r * .3} ${-r * .8} ${r * .1} ${-r * 2.400}z" fill="#7cd0ff" stroke="${K}" stroke-width="5"/>` : ''}`).join(''); };
// الفم: شفاه للقبلة، وضحكة مفتوحة، وحزن، ودهشة. تحته رقعة بلون الوجه تخفي الفم المرسوم
const LIPS = `<path d="M-19 1Q-15 -17 -5 -13 0 -9 5 -13 15 -17 19 1 14 19 0 19T-19 1z" fill="#ff6f8d" stroke="${K}" stroke-width="5" stroke-linejoin="round"/><path d="M-13 2q7 -5 13 0 6 -5 13 0" fill="none" stroke="${K}" stroke-width="4" stroke-linecap="round"/><path d="M-6 11q6 3 12 0" fill="none" stroke="#ffd0da" stroke-width="4" stroke-linecap="round"/>`;
const duoMouth = (id, k) => {
  const r = RIG[id], c = byId[id], q = c.eyes[2] / 29, patch = r.beak ? '' : `<ellipse rx="${r.wide ? 64 : 42}" ry="${r.wide ? 30 : 22}" cy="${r.wide ? -2 : 0}" fill="${r.face || c.lid}"/>`, st = `stroke="${K}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"`;
  return `<g transform="translate(${r.m}) scale(${q})">${patch}<g class="mv">` + ({ kiss: `<g transform="scale(1.250)">${LIPS}</g>`, laugh: `<path d="M-40 -14Q0 -2 40 -14 38 40 0 40T-40 -14z" fill="#7a1f2e" ${st}/><path d="M-33 -9Q0 1 33 -9L29 3Q0 11 -29 3z" fill="#fff"/><path d="M-22 27Q0 10 22 27 12 37 0 37T-22 27z" fill="#ff7d8b"/>`, sad: `<path d="M-24 14Q0 -14 24 14" fill="none" ${st}/>`, o: `<ellipse cy="4" rx="16" ry="21" fill="#7a1f2e" ${st}/><ellipse cy="14" rx="9" ry="7" fill="#ff7d8b"/>`, smile: `<path d="M-24 -6Q0 20 24 -6" fill="none" ${st}/>` }[k] || '') + '</g></g>';
};
function duoFig(p, i) { // p: {a: الحيوان, w: ملابسه, g: عمره}
  const c = byId[p.a], r = RIG[p.a], w = p.w || {}, id = `dc${++duoN}`, limb = k => `<path data-k="${k}o" fill="none" stroke="${K}"/><path data-k="${k}" fill="none"/>`, lay = {};
  const pet = s => `<g transform="scale(${r.k}) translate(${-r.n[0]} ${-r.n[1]})">${s}</g>`, neck = w.neck ? `<g ${G5} transform="translate(0 -98) scale(${c.neck[2] * r.k / 112 * .86})">${WEAR[w.neck][3]}</g>` : '';
  lay.body = `<g data-f="${i}">${w.back ? `<path data-k="cape" d="M-30 -96C-52 -60 -66 -30 -70 -12Q0 6 70 -12C66 -30 52 -60 30 -96Z" fill="#e2364a" ${G5}/>` : ''}<g ${G5}><g transform="translate(-110 -256)">${r.tail}</g>${limb('ll')}<path data-k="fl" fill="${r.foot}"/>${limb('rl')}<path data-k="fr" fill="${r.foot}"/></g>`
    + `<g data-k="torso" ${G5} stroke-width="7"><path d="M-33 -112C-54 -84 -58 -34 -36 -24Q0 -14 36 -24C58 -34 54 -84 33 -112Z" fill="${r.body}"/>${r.spots ? `<path d="M-46 -76q18 2 16 18t-20 10zM47 -52q-18 -4 -20 10t12 18z" fill="#2b2426" stroke="none"/>` : ''}<ellipse cy="-58" rx="${p.a === 'penguin' ? 38 : 28}" ry="${p.a === 'penguin' ? 46 : 31}" fill="${r.belly}" stroke="none"/></g></g>`;
  lay.arm = k => `<g data-f="${i}" data-l="${k}" ${G5}>${limb(k)}</g>`;
  lay.head = `<g data-f="${i}"><g data-k="head"><clipPath id="${id}"><path d="${r.cut || `M-90 -200H${c.w + 90}V700H-90Z`}"/></clipPath>${pet(`<g clip-path="url(#${id})"><image href="${r.src}" width="${c.w}" height="440"/></g><g data-k="eye"></g><g data-k="mark" opacity="0" transform="translate(${c.eyes[i ? 0 : 1][0] + (i ? -6 : 6)} ${c.eyes[0][1] + c.eyes[2] * 2}) scale(${c.eyes[2] / 28}) rotate(-12)">${LIPS}</g><g data-k="pink" opacity="0" fill="#ff5d73"><ellipse cx="${c.eyes[0][0] - 20}" cy="${c.eyes[0][1] + c.eyes[2] * 2.100}" rx="${c.eyes[2] * 1.1}" ry="${c.eyes[2] * .7}"/><ellipse cx="${c.eyes[1][0] + 20}" cy="${c.eyes[1][1] + c.eyes[2] * 2.100}" rx="${c.eyes[2] * 1.1}" ry="${c.eyes[2] * .7}"/></g>${wearSvg(c, { eyes: w.eyes, hat: w.hat }, false)}<g data-k="mouth"></g>`)}<g data-k="orbit"></g></g></g>`;
  lay.neck = neck && `<g data-f="${i}"><g data-k="scarf">${neck}</g></g>`; return lay;
}

// ----- المشهد: L يسار و R يمين. الموضع x بعد كل منهما عن الوسط، و"إلى الأمام" يعني نحو الصديق -----
const REST = { x: 112, y: 0, lean: 0, head: 0, hx: 0, sq: 0, fx: 50, fy: -40, bx: -50, by: -40, pink: 0, mark: 0, mx: 0 };
class Duo {
  constructor(box, l, r, cam) { // cam: تقترب الصورة من الوجهين في القبلة والحضن
    this.cam = cam; this.vb = 0; this.mouth = ['', ''];
    const [a, b] = [duoFig(l, 0), duoFig(r, 1)]; this.box = box; this.P = [{ ...REST }, { ...REST }]; this.walk = [0, 0]; this.eyes = ['', '']; this.lay = [[], []]; this.t0 = performance.now(); this.act = null;
    box.innerHTML = `<svg class="duo" viewBox="-250 -325 500 345" aria-hidden="true"><g data-g="0"><ellipse cy="0" rx="62" ry="11" fill="#0002" data-s="0"/><ellipse cy="0" rx="62" ry="11" fill="#0002" data-s="1"/></g><g data-g="under"></g><g data-g="bodies">${a.body}${b.body}${a.neck}${b.neck}</g><g data-g="mid">${['f', 'b'].map(k => a.arm(k) + b.arm(k)).join('')}</g><g data-g="heads">${a.head}${b.head}</g><g data-g="top"></g><g data-g="fx"></g></svg>`;
    this.svg = box.firstElementChild; this.sh = [...this.svg.querySelectorAll('[data-s]')]; this.G = Object.fromEntries([...this.svg.children].map(g => [g.dataset.g, g])); this.F = [0, 1].map(i => [...this.svg.querySelectorAll(`[data-f="${i}"]`)]); this.k = [0, 1].map(i => Object.fromEntries(this.F[i].flatMap(g => [...g.querySelectorAll('[data-k]')]).map(e => [e.dataset.k, e])));
    this.arms = [0, 1].map(i => Object.fromEntries(this.F[i].filter(g => g.dataset.l).map(g => [g.dataset.l, g]))); this.who = [l, r]; const go = () => { if (!box.isConnected || this.dead) return; this.draw(); requestAnimationFrame(go); }; go();
  }
  stop() { this.dead = true; this.box.innerHTML = ''; }
  // kind: اسم الحركة، from: من بدأها (0 يسار، 1 يمين). تعيد وعدًا ينتهي مع نهايتها
  // رأس من بدأ يظهر فوق رأس صديقه
  play(kind, from) { const m = MOVES[kind]; return new Promise(done => { this.act?.done(); this.G.fx.innerHTML = ''; this.G.heads.append(this.F[from].find(g => g.parentNode === this.G.heads)); this.act = { kind, from, t: performance.now(), m, n: 0, done, base: this.P.map(p => ({ ...p })) }; }); }
  pose(now) {
    const a = this.act, s = (now - this.t0) / 1000;
    if (!a) return this.P.map((p, i) => ({ ...REST, y: 0, sq: Math.sin(s * 2.400 + i * 2) * .012, head: Math.sin(s * 1.100 + i * 1.700) * 2.500, fy: -40 + Math.sin(s * 2.400 + i * 2) * 2, by: -40 + Math.sin(s * 2.400 + i * 2) * 2, eye: (s + i * 1.300) % 3.600 < .13 ? 'shut' : '' }));
    const t = (now - a.t) / 1000 * (calm ? 1.500 : 1); while (a.n < a.m.cue.length && a.m.cue[a.n][0] <= t) { const [, fn] = a.m.cue[a.n++]; fn(this, a.from); }
    if (t >= a.m.T) { this.act = null; a.done(); return this.pose(now); }
    return [0, 1].map(i => { const role = i === a.from ? 'me' : 'you', p = { ...REST, ...a.base[i] }; p.eye = ''; p.mo = ''; p.fl = p.bl = 'mid'; for (const [t0, t1, to] of a.m[role]) { if (t < t0) break; const k = Math.min(1, (t - t0) / (t1 - t0)), e = k * k * (3 - 2 * k); for (const q in to) typeof to[q] === 'string' ? p[q] = to[q] : p[q] = p[q] + (to[q] - p[q]) * e; } a.m.also?.(p, t, role); return p; });
  }
  draw() {
    const now = performance.now(), next = this.pose(now), a = this.act, near = this.cam && a?.m.cam && (now - a.t) / 1000 > a.m.cam[0] && (now - a.t) / 1000 < a.m.cam[1] ? 1 : 0;
    if (Math.abs(near - this.vb) > .002) { this.vb += (near - this.vb) * .09; const k = this.vb, z = [-250 + 62 * k, -325 + 34 * k, 500 - 124 * k, 345 - 86 * k]; this.svg.setAttribute('viewBox', z.map(n => n.toFixed(1)).join(' ')); }
    next.forEach((p, i) => {
      const s = i ? -1 : 1, X = -s * p.x, K_ = this.k[i], old = this.P[i], v = Math.abs(p.x - old.x); this.walk[i] += v * .085; const w = this.walk[i], step = Math.min(1, v * .9); this.stepK ||= [0, 0]; this.stepK[i] += (step - this.stepK[i]) * .3; const st = this.stepK[i], g = AGE_K[this.who[i].g ?? 2], y = p.y - Math.abs(Math.sin(w)) * 7 * st, lean = s * p.lean + Math.sin(w) * 3 * st;
      for (const e of this.F[i]) e.setAttribute('transform', `translate(${X.toFixed(1)} ${y.toFixed(1)}) scale(${(g * (1 - p.sq)).toFixed(3)} ${(g * (1 + p.sq)).toFixed(3)}) rotate(${lean.toFixed(1)})`);
      const S = this.sh[i]; S.setAttribute('cx', X); S.setAttribute('rx', 62 * g * (1 + y / 260));
      const limb = (k, a, b, bend, W, c) => { const mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2, dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1, d = `M${a[0].toFixed(1)} ${a[1].toFixed(1)}Q${(mx - dy / L * bend).toFixed(1)} ${(my + dx / L * bend).toFixed(1)} ${b[0].toFixed(1)} ${b[1].toFixed(1)}`; K_[k + 'o'].setAttribute('d', d); K_[k + 'o'].setAttribute('stroke-width', W); K_[k].setAttribute('d', d); K_[k].setAttribute('stroke-width', W - 13); K_[k].setAttribute('stroke', c); };
      const r = RIG[this.who[i].a], ph = Math.sin(w) * st, foot = (k, x, u) => { const f = K_[k]; f.setAttribute('d', `M${x - 22} ${-5 - u}q0 -15 22 -15t22 15q0 8 -22 8t-22 -8z`); }, u1 = Math.max(0, ph) * 13 + (p.ll || 0), u2 = Math.max(0, -ph) * 13 + (p.rl || 0);
      limb('ll', [-20, -30], [-23, -12 - u1], 0, 32, r.leg); limb('rl', [20, -30], [23, -12 - u2], 0, 32, r.leg); foot('fl', -26 + ph * 8 * s, u1); foot('fr', 26 + ph * 8 * s, u2);
      const swing = Math.sin(w) * 14 * st, bendOf = (dx, dy) => Math.max(0, 74 - Math.hypot(dx, dy)) * .55; // الذراع القصيرة المسافة ينثني مرفقها
      const F = [s * 38, -88], fh = [s * (p.fx + swing), p.fy], B = [-s * 38, -88], bh = [s * (p.bx - swing), p.by]; limb('f', F, fh, -s * bendOf(fh[0] - F[0], fh[1] - F[1]), 31, r.arm); limb('b', B, bh, s * bendOf(bh[0] - B[0], bh[1] - B[1]), 31, r.arm);
      for (const [k, l] of [['f', p.fl || 'mid'], ['b', p.bl || 'mid']]) if (this.lay[i][k] !== l) { this.lay[i][k] = l; this.G[l].append(this.arms[i][k]); }
      K_.head.setAttribute('transform', `translate(${(s * p.hx).toFixed(1)} -98) rotate(${(s * p.head).toFixed(1)})`); K_.pink.setAttribute('opacity', p.pink.toFixed(2)); K_.mark.setAttribute('opacity', p.mark.toFixed(2)); const mo = p.mo || ''; if (this.mouth[i] !== mo) { this.mouth[i] = mo; K_.mouth.innerHTML = mo ? duoMouth(this.who[i].a, mo) : ''; } if (mo) K_.mouth.querySelector('.mv').setAttribute('transform', `translate(${(s * p.mx).toFixed(1)} 0)`); if (K_.scarf) K_.scarf.setAttribute('transform', `translate(${s * p.hx * .3} 0)`);
      const eye = p.eye || ''; if (this.eyes[i] !== eye) { this.eyes[i] = eye; K_.eye.innerHTML = eye ? duoEye(byId[this.who[i].a], eye) : ''; K_.orbit.innerHTML = eye === 'dizzy' ? [0, 1, 2].map(() => `<g><path d="M0 -15L5 -5 15 -4 7 3 10 14 0 8 -10 14 -7 3 -15 -4 -5 -5Z" fill="#ffc928" stroke="${K}" stroke-width="4" stroke-linejoin="round"/></g>`).join('') : ''; }
      if (eye === 'dizzy') [...K_.orbit.children].forEach((e, n) => { const a = now / 260 + n * 2.094; e.setAttribute('transform', `translate(${Math.cos(a) * 78} ${-142 + Math.sin(a) * 18}) scale(${1 + Math.sin(a) * .25})`); });
    }); this.P = next;
  }
  // فقاعة فوق رأس أحدهما
  say(html, x) { const o = document.createElementNS('http://www.w3.org/2000/svg', 'g'); o.setAttribute('transform', `translate(${x} -286)`); o.innerHTML = `<g class="dSay"><circle r="33" fill="#fff" stroke="${K}" stroke-width="5"/><foreignObject x="-24" y="-24" width="48" height="48"><div xmlns="http://www.w3.org/1999/xhtml" class="dIn">${html}</div></foreignObject></g>`; this.G.fx.append(o); setTimeout(() => o.remove(), 1900); }
  // قلوب ونجوم وضحكات تطير من مكان في المشهد
  puff(kind, x, y, n = 1) {
    const A = { heart: `<path d="${HEART}" fill="#ff5d73" transform="scale(.55)" stroke="${K}" stroke-width="9"/>`, star: `<g transform="scale(.6)">${FXS}</g>`, boom: `<path d="M0 -46L12 -20 40 -28 24 -4 46 14 16 16 10 44 -6 20 -34 34 -22 8 -48 -4 -20 -12 -28 -38 -8 -22Z" fill="#fff" stroke="${K}" stroke-width="6" stroke-linejoin="round"/>`, note: `<g transform="scale(.6) translate(-50 -50)" stroke="${K}" stroke-width="7">${EMO.dance}</g>`, lips: `<g transform="scale(.42) translate(-50 -54)" stroke="${K}" stroke-width="7" stroke-linejoin="round">${ACT_IC.kiss}</g>` }[kind];
    for (let i = 0; i < n; i++) { const g = document.createElementNS('http://www.w3.org/2000/svg', 'g'); g.innerHTML = A; this.G.fx.append(g); const a = -Math.PI / 2 + (Math.random() - .5) * 2.200, d = kind === 'boom' ? 0 : 45 + Math.random() * 60; g.animate([{ transform: `translate(${x}px,${y}px) scale(.2)`, opacity: 1 }, { transform: `translate(${x + Math.cos(a) * d * .5}px,${y + Math.sin(a) * d * .5}px) scale(1.15)`, opacity: 1, offset: .35 }, { transform: `translate(${x + Math.cos(a) * d}px,${y + Math.sin(a) * d}px) scale(1)`, opacity: 0 }], { duration: kind === 'boom' ? 420 : 1100 + Math.random() * 500, fill: 'both' }).onfinish = () => g.remove(); }
  }
}
const actIc = k => ACT_IC[k] || EMO[k];
const AGE_K = [.84, .9, .96, 1];
const clap = (v = .35) => { if (snd('slap', v * 1.8)) return; const V = v * (save.set.vol ?? 1); if (!save.sound || !ac || ac.state !== 'running') return; const n = ac.sampleRate * .09 | 0, b = ac.createBuffer(1, n, ac.sampleRate), d = b.getChannelData(0); for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * Math.exp(-i / n * 7); const s = ac.createBufferSource(), g = ac.createGain(); g.gain.value = V; s.buffer = b; s.connect(g).connect(ac.destination); s.start(); };
const haha = () => snd('laugh', .5, .9 + Math.random() * .3) || [0, .16, .32, .48].forEach((w, i) => tone(620 - i * 40, 440 - i * 30, .11, 'triangle', .1, w));
const sideX = (from, x) => (from ? 1 : -1) * x; // موضع في جهة من بدأ الحركة

// كل سطر: [من ثانية، إلى ثانية، الوضع]. me من بدأ و you صديقه. f اليد الأمامية (نحو الصديق) و b الخلفية، fl/bl طبقتها
const MOVES = {
  hug: { T: 4.600, cam: [.8, 3.500],
    me: [[0, .7, { x: 88, fx: 84, fy: -118, bx: -74, by: -112, eye: 'happy', mo: 'smile' }], [.7, 1.150, { x: 76, lean: 9, head: 7, hx: 2, fx: 104, fy: -66, bx: 82, by: -56, fl: 'under', bl: 'mid', sq: -.02 }], [3.500, 4.300, { x: 112, lean: 0, head: 0, hx: 0, fx: 50, fy: -40, bx: -50, by: -40, sq: 0 }]],
    you: [[.15, .8, { fx: 78, fy: -108, bx: -70, by: -104, x: 92 }], [.7, 1.150, { x: 76, lean: 9, head: 7, hx: 2, fx: 104, fy: -74, bx: 82, by: -80, fl: 'under', bl: 'mid', pink: .6, eye: 'happy', mo: 'smile' }], [3.500, 4.300, { x: 112, lean: 0, head: 0, hx: 0, fx: 50, fy: -40, bx: -50, by: -40, eye: 'happy', pink: 0 }]],
    also(p, t, role) { if (t > 1.100 && t < 3.500) { const q = Math.sin((t - 1.100) * 3.900); p.lean += (role === 'me' ? 1 : -1) * q * 5; if (role === 'me') p.by -= Math.abs(Math.sin(t * 7)) * 9; } }, // يتمايلان ويربت على ظهره
    cue: [[.9, () => snd('hug', .5) || tone(440, 660, .25, 'sine', .1)], [1.200, d => { d.puff('heart', 0, -210, 3); sfx.star(); }], [2, d => d.puff('heart', 0, -200, 3)], [2.800, d => { d.puff('heart', 0, -210, 3); tone(660, 880, .3, 'sine', .08); }]] },
  kiss: { T: 5, cam: [.5, 3.900],
    me: [[0, .8, { x: 84, bx: -56, by: -34, mo: 'smile' }], [.8, 1.200, { mo: 'kiss', eye: 'shut', x: 76, lean: 5, hx: 6, head: 4, fx: 70, fy: -74, fl: 'under' }], [1.300, 1.700, { lean: 8, hx: 12, head: 6, mx: 46, x: 84 }], [2.500, 2.900, { hx: 0, lean: 0, head: 0, mx: 0, x: 102, eye: 'happy', mo: 'smile', fl: 'mid', fx: 50, fy: -40 }], [4.100, 4.800, { x: 112 }]],
    you: [[.6, 1, { x: 86, head: 0 }], [1.550, 1.750, { head: -7, lean: -3, pink: .3, eye: 'big', mo: 'o' }], [2.500, 2.900, { x: 100 }], [2.500, 2.700, { pink: .8, mark: 1, eye: 'heart', mo: 'smile', lean: 0, head: 0 }], [2.900, 3.200, { fx: 26, fy: -100, fl: 'mid', bx: -26, by: -100 }], [4.200, 4.800, { x: 112, pink: 0, mark: 0, fx: 50, fy: -40, bx: -50, by: -40 }]],
    also(p, t, role) { if (role === 'me' && t > 1.700 && t < 2.500) p.mx += Math.sin((t - 1.700) * 12) * 5; if (role === 'you' && t > 2.800 && t < 4.200) { p.head += Math.sin(t * 8) * 6; p.y -= Math.abs(Math.sin(t * 7)) * 8; } },
    cue: [[1.700, d => { d.puff('heart', 0, -215, 3); tone(500, 900, .5, 'sine', .05); }], [2.480, (d, f) => { d.puff('heart', -sideX(f, 30), -200, 6); if (snd('kiss', .7)) return; tone(900, 1900, .1, 'sine', .2); tone(1700, 600, .07, 'sine', .14, .1); }], [3.100, (d, f) => d.puff('heart', -sideX(f, 90), -230, 4)]] },
  five: { T: 2.900,
    me: [[0, .55, { x: 92, fx: 40, fy: -30, sq: -.06 }], [.55, .85, { y: -34, fx: 78, fy: -152, fl: 'top', sq: .05, eye: 'happy', mo: 'laugh', x: 84 }], [1, 1.250, { y: 0, sq: -.05 }], [1.250, 1.500, { sq: 0 }], [1.700, 2.500, { fx: 50, fy: -40, x: 112, fl: 'mid' }]],
    you: [[0, .55, { x: 92, fx: 40, fy: -30, sq: -.06 }], [.55, .85, { y: -34, fx: 78, fy: -152, fl: 'top', sq: .05, eye: 'happy', mo: 'laugh', x: 84 }], [1, 1.250, { y: 0, sq: -.05 }], [1.250, 1.500, { sq: 0 }], [1.700, 2.500, { fx: 50, fy: -40, x: 112, fl: 'mid' }]],
    cue: [[.55, () => sfx.jump()], [.84, d => { clap(.4); d.puff('boom', 0, -186); d.puff('star', 0, -190, 5); }], [1.300, () => sfx.star()]] },
  slap: { T: 5,
    me: [[0, .7, { x: 88 }], [.6, 1, { fx: -10, fy: -128, fl: 'top', lean: -9, head: -6 }], [1, 1.140, { fx: 112, fy: -142, lean: 10, head: 6, x: 82 }], [1.300, 1.700, { fx: 50, fy: -40, lean: 0, head: 0, fl: 'mid' }], [2.300, 2.500, { eye: 'happy', mo: 'laugh', fx: 22, fy: -56, bx: -22, by: -56, bl: 'mid' }], [4.200, 4.800, { x: 112, fx: 50, fy: -40, bx: -50, by: -40 }]],
    you: [[1.120, 1.240, { head: -26, lean: -11, x: 112, eye: 'ouch', mo: 'o', pink: .5, fx: 66, fy: -70, bx: -72, by: -84 }], [1.250, 1.700, { head: 6, lean: 3, eye: 'dizzy', mo: 'sad' }], [1.700, 2.300, { head: -4, lean: -3, fx: 40, fy: -122, fl: 'top' }], [2.500, 2.700, { eye: 'happy', mo: 'laugh', head: 0, lean: 0, fx: 22, fy: -56, bx: -22, by: -56, fl: 'mid' }], [4.200, 4.800, { x: 112, fx: 50, fy: -40, bx: -50, by: -40, pink: 0 }]],
    also(p, t) { if (t > 2.700 && t < 4.200) { p.y -= Math.abs(Math.sin(t * 13)) * 6; p.head += Math.sin(t * 13) * 5; } }, // ثم يضحكان معًا: مزاح بين صديقين
    cue: [[.98, () => snd('throw', .6) || tone(260, 900, .12, 'sine', .08)], [1.130, (d, f) => { clap(.55); d.puff('boom', -sideX(f, 34), -172); d.puff('star', -sideX(f, 60), -200, 5); }], [1.350, () => [0, .14, .28].forEach(w => tone(900, 1300, .1, 'sine', .05, w))], [2.750, () => haha()], [3.500, () => haha()]] },
  laugh: { T: 3.200,
    me: [[0, .3, { eye: 'happy', mo: 'laugh', fx: 22, fy: -56, bx: -22, by: -56, lean: -4 }], [2.600, 3.100, { fx: 50, fy: -40, bx: -50, by: -40, lean: 0 }]],
    you: [[.7, 1, { eye: 'happy', mo: 'laugh', fx: 22, fy: -56, bx: -22, by: -56, lean: -4 }], [2.600, 3.100, { fx: 50, fy: -40, bx: -50, by: -40, lean: 0 }]],
    also(p, t, role) { if (t > (role === 'me' ? .3 : 1) && t < 2.700) { p.y -= Math.abs(Math.sin(t * 13)) * 9; p.head += Math.sin(t * 13) * 6; p.sq = Math.sin(t * 26) * .025; } },
    cue: [[.3, () => haha()], [1.050, () => haha()], [1.800, () => haha()]] },
  dance: { T: 5.200,
    me: [[0, .5, { x: 80, eye: 'happy', mo: 'laugh', fx: 62, fy: -100, bx: -70, by: -120 }], [4.400, 5, { x: 112, fx: 50, fy: -40, bx: -50, by: -40, lean: 0 }]],
    you: [[0, .5, { x: 80, eye: 'happy', mo: 'laugh', fx: 62, fy: -100, bx: -70, by: -120 }], [4.400, 5, { x: 112, fx: 50, fy: -40, bx: -50, by: -40, lean: 0 }]],
    also(p, t, role) { if (t > .5 && t < 4.400) { const b = (t - .5) * 6.400, m = role === 'me' ? 1 : -1; p.lean += Math.sin(b) * 9 * m; p.head += Math.sin(b + .5) * 9 * m; p.y -= Math.abs(Math.sin(b)) * 12; p.by += Math.sin(b * 2) * 22; p.fy += Math.cos(b) * 14; p.ll = Math.max(0, Math.sin(b)) * 16; p.rl = Math.max(0, -Math.sin(b)) * 16; } },
    cue: [523, 659, 784, 659, 587, 698, 880, 784].map((f, i) => [.5 + i * .49, d => { tone(f, f, .22, 'triangle', .09); tone(f / 2, f / 2, .12, 'sine', .08, .245); if (i % 2 === 0) d.puff('note', (Math.random() - .5) * 160, -230); }]) },
  // التعبيرات: يمثّلها من أرسلها وحده
  hello: { T: 2.200, me: [[0, .3, { fx: 74, fy: -150, fl: 'top', mo: 'laugh', head: 5 }], [1.800, 2.100, { fx: 50, fy: -40, head: 0 }]], you: [], also(p, t, role) { if (role === 'me' && t > .3 && t < 1.800) p.fx += Math.sin(t * 13) * 20; }, cue: [] },
  heart: { T: 2.600, me: [[0, .3, { eye: 'heart', mo: 'smile', pink: .7, fx: 14, fy: -72, bx: -14, by: -72 }], [2.100, 2.500, { pink: 0, fx: 50, fy: -40, bx: -50, by: -40 }]], you: [], also(p, t, role) { if (role === 'me' && t < 2.100) p.y -= Math.abs(Math.sin(t * 6)) * 9; }, cue: [[.4, (d, f) => d.puff('heart', -sideX(f, 112), -230, 4)], [1.200, (d, f) => d.puff('heart', -sideX(f, 112), -230, 4)]] },
  cry: { T: 3.200, me: [[0, .4, { eye: 'cry', mo: 'sad', head: -5, lean: -2, fx: 30, fy: -62, bx: -30, by: -62 }], [2.700, 3.100, { head: 0, lean: 0, fx: 50, fy: -40, bx: -50, by: -40 }]], you: [], also(p, t, role) { if (role === 'me' && t < 2.700) p.sq = Math.sin(t * 17) * .022; }, cue: [0, .8, 1.600].map(t => [t + .3, (d, f) => cry(d.who[f].a, true, t ? .3 : .45) || tone(520, 330, .5, 'sine', .08)]) },
  wow: { T: 2.200, me: [[0, .15, { eye: 'big', mo: 'o', y: -26, fx: 58, fy: -122, bx: -58, by: -122, fl: 'top', bl: 'top' }], [.15, .4, { y: 0 }], [1.700, 2.100, { fx: 50, fy: -40, bx: -50, by: -40 }]], you: [], cue: [[0, () => snd('magic', .45) || tone(400, 1200, .22, 'sine', .12)]] },
  zzz: { T: 3, me: [[0, .7, { eye: 'shut', mo: 'o', head: 14, lean: 3 }], [2.500, 2.900, { head: 0, lean: 0 }]], you: [], also(p, t, role) { if (role === 'me') p.sq = Math.sin(t * 3) * .02; }, cue: [] },
  blow: { T: 2.800, me: [[0, .5, { mo: 'kiss', eye: 'shut', fx: 22, fy: -108, fl: 'top' }], [.7, 1, { fx: 92, fy: -118, eye: 'happy', lean: 5 }], [2.200, 2.600, { fx: 50, fy: -40, lean: 0 }]], you: [[1.500, 1.800, { eye: 'heart', mo: 'smile', pink: .7 }], [2.300, 2.700, { pink: 0 }]], cue: [[.7, (d, f) => { snd('kiss', .7) || tone(900, 1900, .1, 'sine', .16); d.puff('heart', -sideX(f, 40), -190, 3); }], [1.300, (d, f) => d.puff('heart', sideX(f, 60), -200, 4)]] }, // قبلة في الهواء
};
