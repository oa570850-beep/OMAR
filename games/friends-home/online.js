// ===== اللعب الجماعي: سباق قفز للاعبين أو ثلاثة أو أربعة =====
// عنوان الخادم بعد تشغيله (apps/friends-server)، مثل 'https://cute-animals.example.workers.dev'. إذا بقي فارغًا لا يعمل اللعب مع الأصدقاء في التطبيق
const HOST = '';
// صفحة Claude لا تصل إلى خوادم خارجية، ففيها تُستعمل قناة room دائمًا
const SERVER = window.GAME_SERVER ?? (window.claude ? '' : HOST);
// لا أسماء مكتوبة ولا دردشة في الغرف (المحادثة بين الأصدقاء وحدهم، chat.js): كل لاعب يظهر باسم حيوانه، حفاظًا على الأطفال
const COLS = ['#ff5d73', '#35b6f0', '#5cc46a', '#9b6bff'], RACE = { wait: 3.5, fill: 15, cut: 0 }; // cut يقصّر السباق في التجارب
const online = { ok: false, room: null }; // room في صفحة Claude: قناة بين كل من يفتح الصفحة الآن
if (SERVER) online.ok = true; else window.claude?.use?.('room').then(r => { if (r) { online.room = r; online.ok = true; if (typeof palStart === 'function') { palStart(); if (ns?.view === 'pals') showPals(); } r.onConnection?.(() => { }, () => { online.ok = false; }); } }).catch(() => { });
const int = (v, a, b) => clamp(Number.isFinite(v) ? Math.round(v) : 0, a, b), animal = a => typeof a === 'string' && Object.hasOwn(byId, a) ? a : 'panda';

// ----- الاتصال بالخادم. الطريقتان ترسلان إلى hear الرسائل نفسها: room, go, p, left, end, no -----
async function wsNet({ size, code, quick, a }, hear) {
  if (!code) { const r = await (await fetch(`${SERVER}/${quick ? 'quick' : 'create'}?size=${size}&v=1`)).json(); if (!r.code) return hear({ t: 'no', why: r.error }); code = r.code; }
  const w = new WebSocket(`${SERVER.replace(/^http/, 'ws')}/room/${code}?v=1&a=${a}${save.pal?.reg ? '&p=' + save.pal.id : ''}`), say = o => { if (w.readyState === 1) w.send(JSON.stringify(o)); }; let over = false;
  const beat = setInterval(() => say({ t: 'hi' }), 5000), stop = why => { clearInterval(beat); if (!over) { over = true; hear({ t: 'no', why }); } };
  w.onmessage = e => { let m; try { m = JSON.parse(e.data); } catch { return; } if (over) return; if (m.t === 'no') return stop(m.why); hear(m); };
  w.onclose = () => stop('lost'); w.onerror = () => stop('lost');
  return { say, close() { over = true; clearInterval(beat); w.close(); } };
}
// ----- بلا خادم، في صفحة Claude: أول من فتح الغرفة ينظمها، والحالة كلها في presence -----
async function roomNet({ size, code, quick, a }, hear, tries = 0) {
  const R = online.room, ads = () => R.peers().filter(p => !p.sameTab).map(p => p.presence.o).filter(o => o && o.z === size && o.n < size && /^\d{5}$/.test(o.c)).sort((x, y) => y.n - x.n || (x.c < y.c ? -1 : 1));
  const asked = !!code; let made = !code, chan, dead = false, phase = 'wait', lastGo = 0, seen = '', t = 0, ids = [], heights = new Map(), timers = [], fill = 0; let level = quick ? 1 + (Math.random() * MAPS.length | 0) * PER + (Math.random() * 5 | 0) : 1, heatId = 0; const born = Date.now(), times = new Map();
  if (quick) { const ad = ads()[0]; if (ad && tries < 4) { code = ad.c; made = false; } } code ||= String(10000 + crypto.getRandomValues(new Uint32Array(1))[0] % 90000);
  chan = await R.join('g' + code); const enter = () => chan.presence({ a, t: born, h: made ? 1 : 0, z: size, b: quick ? 1 : 0, p: save.pal?.id || null, r: 1, ph: 0, l: level }); if (made) await enter();
  if (!made) { // هل في الغرفة أحد؟
    for (let i = 0; i < 25 && !chan.peers().some(p => !p.sameTab && p.presence.z); i++) await wait(120);
    const o = chan.peers().find(p => !p.sameTab && p.presence.z)?.presence, on = chan.peers().some(p => !p.sameTab && p.presence.ph);
    if (!o || on) { await chan.leave(); return asked ? hear({ t: 'no', why: on ? 'started' : 'none' }) : roomNet({ size, quick, a }, hear, tries + 1); }
    size = int(o.z, 2, 4); quick = !!o.b; level = int(o.l, 1, LEVELS.length); await enter(); // لا يُحسب لاعبًا قبل هذا، فلا يبدأ السباق دونه
  }
  const all = () => chan.peers().filter(p => p.presence.t).sort((x, y) => (y.presence.h || 0) - (x.presence.h || 0) || x.presence.t - y.presence.t || (x.peer < y.peer ? -1 : 1)), mine = p => p.sameTab;
  const shut = async () => { if (dead) return; dead = true; timers.forEach(clearTimeout); clearTimeout(fill); clearInterval(tick); off(); R.presence({ o: null }).catch(() => { }); await chan.leave().catch(() => { }); };
  const begin = () => { const l = all().filter(p => p.presence.r).slice(0, size); clearTimeout(fill); fill = 0; if (phase === 'wait' && l.length > 1) chan.presence({ go: { id: Date.now(), l: level, ps: l.map(p => p.peer) } }).then(look); };
  const finish = () => {
    if (phase !== 'race' || dead) return; phase = 'wait'; timers.forEach(clearTimeout); const l = all().filter(p => ids.includes(p.peer)).map(p => ({ i: p.peer, a: animal(p.presence.a), h: heights.get(p.peer) || 0, f: times.get(p.peer) || 0 })), better = (x, y) => x.f && y.f ? x.f < y.f : x.f ? true : y.f ? false : x.h > y.h; l.sort((x, y) => better(x, y) ? -1 : better(y, x) ? 1 : 0);
    for (const x of l) x.r = 1 + l.filter(y => better(y, x)).length; if (l.some(x => x.f)) level = Math.min(LEVELS.length, level + 1); palNet?.say({ t: 'played', l: all().filter(p => !p.sameTab && ids.includes(p.peer)).map(p => p.presence.p) }); hear({ t: 'end', rank: l }); chan.presence({ r: 0, ph: 0, l: level }); look();
  };
  function look() {
    if (dead) return; const l = all(), me = l.findIndex(mine), host = l[0]; if (me < 0) return;
    if (me >= size && phase === 'wait') { shut(); return asked ? hear({ t: 'no', why: 'full' }) : roomNet({ size, quick, a }, n => hear(n), tries + 1).then(n => { if (n) hear({ t: 'moved', net: n }); }); }
    const go = l.map(p => p.presence.go).filter(o => o && Number.isFinite(o.id) && Array.isArray(o.ps) && o.ps.includes(l[me].peer)).sort((x, y) => y.id - x.id)[0];
    if (phase === 'wait' && go && go.id > lastGo && l[me].presence.r) {
      lastGo = go.id; phase = 'race'; heights = new Map(); times.clear(); heatId = go.id; level = int(go.l, 1, LEVELS.length); ids = go.ps.slice(0, 4); chan.presence({ ph: 1, r: 0, s: null }); R.presence({ o: null }).catch(() => { });
      const time = RACE.cut || LEVELS[level - 1].time; hear({ t: 'go', l: level, wait: RACE.wait, race: time, ps: l.filter(p => ids.includes(p.peer)).map(p => ({ i: p.peer, a: animal(p.presence.a) })) }); timers = [setTimeout(finish, (RACE.wait + time) * 1000 + 900)];
    }
    if (phase === 'wait' && !host.sameTab) level = int(host.presence.l, 1, LEVELS.length); const ps = l.slice(0, size).map(p => ({ i: p.peer, a: animal(p.presence.a), r: !!p.presence.r })), sig = JSON.stringify([ps, phase, level]);
    if (sig !== seen) { seen = sig; hear({ t: 'room', code, size, pub: quick, l: level, host: host.peer, me: l[me].peer, ps }); }
    if (phase === 'race') { const on = l.filter(p => ids.includes(p.peer)); if (on.length < 2 || on.every(p => times.has(p.peer))) return finish(); }
    if (phase === 'wait') { // المنظّم وحده يبدأ السباق، ويعلن الغرفة العامة لمن يبحث
      const ready = ps.filter(p => p.r).length, lead = host.sameTab;
      if (lead && ready === size) begin(); else if (lead && quick && ready > 1) fill ||= setTimeout(begin, RACE.fill * 1000); else { clearTimeout(fill); fill = 0; }
      const ad = lead && quick && ps.length < size ? { c: code, z: size, n: ps.length } : null, k = JSON.stringify(ad); if (k !== t) { t = k; R.presence({ o: ad }).catch(() => { }); }
    }
  }
  const off = chan.onPeers(c => {
    for (const p of c.updated) if (!p.sameTab && phase === 'race' && ids.includes(p.peer) && Array.isArray(p.presence.s) && p.presence.s[5] === heatId) { const [x, y, v, f, done] = p.presence.s; if (done > 0) times.set(p.peer, int(done, 1, 600000)); const h = Math.max(heights.get(p.peer) || 0, int(-y / 10, 0, 20000)); heights.set(p.peer, h); hear({ t: 'p', i: p.peer, x: int(x, -1000, 1000), y: int(y, -200000, 500), v: int(v, -2000, 2000), f: int(f, 0, 3), h }); }
    for (const p of c.left) hear({ t: 'left', i: p.peer }); look();
  }, () => { if (!dead) { shut(); hear({ t: 'no', why: 'lost' }); } });
  // فُتحت غرفتان عامتان في اللحظة نفسها: ينتقل كل لاعب من الغرفة الأصغر إلى الأكبر
  const tick = setInterval(() => { if (!dead && quick && !asked && phase === 'wait' && all().length < size) { const ad = ads().find(o => o.c !== code), n = all().length; if (ad && (ad.n > n || (ad.n === n && ad.c < code))) { shut(); roomNet({ size, quick, a }, hear, 0).then(n => { if (n) hear({ t: 'moved', net: n }); }); } } }, 1500);
  setTimeout(look, 0);
  return { say(o) { if (dead) return; if (o.t === 's') { const id = all().find(mine)?.peer; heights.set(id, Math.max(heights.get(id) || 0, int(-o.y / 10, 0, 20000))); if (o.d) times.set(id, o.d); chan.presence({ s: [o.x, o.y, o.v, o.f, o.d || 0, heatId] }).then(look); } else if (o.t === 'level' && all()[0]?.sameTab && phase === 'wait') { level = int(o.l, 1, LEVELS.length); chan.presence({ l: level }).then(look); } else if (o.t === 'again') chan.presence({ r: 1 }).then(look); else if (o.t === 'start' && !quick && all()[0]?.sameTab) begin(); }, close: shut };
}

// ----- الشاشة: اختيار ثم غرفة ثم نتيجة -----
let net = null, ns = null, netRun = 0; // ns: {view, room, rank, a, size}
const face = a => `<img src="${byId[a].src}" alt="">`, digits = s => s.replace(/[٠-٩۰-۹]/g, d => d.charCodeAt(0) & 15).replace(/\D/g, '').slice(0, 5);
const who = p => p.i === ns.room?.me ? _('أنت') : byId[animal(p.a)].name;
function openNet() { closeNet(); ns = { view: 'menu', a: ns?.a || save.cur || 'panda', size: ns?.size || 2 }; $('net').hidden = false; drawNet(); }
function closeNet() { netRun++; net?.close(); net = null; if (ns) { if (ns.sent) palNet?.say({ t: 'quiet' }); ns.room = ns.sent = null; } }
function drawNet() {
  const typed = $('nCodeIn')?.value || '', typedPal = $('palIn')?.value || '', top = $('nBody').scrollTop, B = $('nBody'); let h = '';
  h = levelViews[ns.view]?.() || h;
  if (ns.view === 'pick') h = `<h3>${_('مع الأصدقاء')}</h3>`
    + `<p>${_('كم لاعبًا؟')}</p><div id="nN">${[2, 3, 4].map(n => `<button class="btn" data-size="${n}" aria-pressed="${n === ns.size}">${num(n)}</button>`).join('')}</div><button class="big" data-n="quick">${_('ابحث عن لاعبين')}</button><button class="btn" data-n="make">${_('أنشئ غرفة لأصدقائي')}</button>`
    + `<div class="nJoin"><input id="nCodeIn" inputmode="numeric" maxlength="5" autocomplete="off" placeholder="${_('رمز الغرفة')}" aria-label="${_('رمز الغرفة')}"><button class="btn" data-n="join">${_('ادخل')}</button></div><button class="btn" data-n="friends">${_('رجوع')}</button>`;
  if (ns.view === 'load') h = `<p>${_('جارٍ الاتصال…')}</p><button class="btn" data-n="leave">${_('رجوع')}</button>`;
  if (ns.view === 'room' && ns.room) {
    const r = ns.room, n = r.ps.length, boss = r.host === r.me;
    h = (r.pub ? '' : `<p>${_('أعطِ هذا الرمز لأصدقائك:')}</p><div class="nCode">${esc(r.code)}</div>`) + pickLevel(r, boss) + `<ul id="nSeats">${r.ps.map((p, i) => `<li style="border-bottom-color:${COLS[i]}">${face(animal(p.a))}<b>${who(p)}</b></li>`).join('')}${'<li class="empty">؟</li>'.repeat(Math.max(0, r.size - n))}</ul>` + palSeats(r)
      + `<p>${n < 2 || r.pub ? _('ننتظر اللاعبين… {0} من {1}', num(n), num(r.size)) : boss ? _('يمكنك البدء الآن أو انتظار البقية.') : _('ننتظر صاحب الغرفة ليبدأ.')}</p>${!r.pub && boss && n > 1 ? `<button class="big" data-n="start">${_('ابدأ السباق')}</button>` : ''}<button class="btn" data-n="leave">${_('خروج من الغرفة')}</button>`;
  }
  if (ns.view === 'end') {
    const me = ns.rank.find(p => p.i === ns.room?.me), again = ns.room && ns.room.ps.length > 1, waits = ns.again;
    h = `<h2>${me?.r === 1 ? _('فزت! أنت الأول') : _('سباق رائع!')}</h2><ol id="nRank">${ns.rank.map(p => `<li class="${p === me ? 'me' : ''}"><i>${num(p.r)}</i>${face(animal(p.a))}<b>${who(p)}</b><span>${p.f ? _('{0} ثانية', (p.f / 1000).toLocaleString(LOC, { maximumFractionDigits: 1 })) : _('{0} متر', num(p.h))}</span></li>`).join('')}</ol>` + palFlames()
      + (again ? pickLevel(ns.room, ns.room.host === ns.room.me) : '') + (waits ? `<p>${_('ننتظر اللاعبين… {0} من {1}', num(ns.room?.ps.filter(p => p.r).length || 0), num(ns.room?.size || 0))}</p>` : '') + (again && !waits ? `<button class="big" data-n="again">${_('سباق آخر معًا')}</button>` : again ? '' : `<p>${_('خرج بقية اللاعبين.')}</p>`) + (waits && !ns.room?.pub && ns.room?.host === ns.room?.me && ns.room.ps.filter(p => p.r).length > 1 ? `<button class="big" data-n="start">${_('ابدأ السباق')}</button>` : '') + `<button class="btn" data-n="leave">${_('خروج من الغرفة')}</button>`;
  }
  B.innerHTML = h; if ($('nCodeIn')) $('nCodeIn').value = typed; if ($('palIn')) $('palIn').value = typedPal; if (ns.drawn === ns.view) B.scrollTop = top; ns.drawn = ns.view;
}
// المرحلة القادمة: يغيّرها صاحب الغرفة، حتى أبعد مرحلة فتحها
const pickLevel = (r, boss) => { const l = LEVELS[r.l - 1], can = boss && !r.pub, b = (n, t, s) => can ? `<button class="btn" data-set="${n}" ${n && lvOpen(n) ? '' : 'disabled'} aria-label="${t}">${s}</button>` : '', at = w => w >= 0 && w < MAPS.length ? lvNext(w) : 0;
  return `<div class="nMap" style="${picBg(l.w)}">${b(at(l.w - 1), _('الخريطة السابقة'), '−')}<b>${l.map.name}</b>${b(at(l.w + 1), _('الخريطة التالية'), '+')}</div><div class="nPick">${b(l.k > 1 ? r.l - 1 : 0, _('المرحلة السابقة'), '−')}<b>${_('المرحلة {0}', num(l.k))}</b>${b(l.k < PER ? r.l + 1 : 0, _('المرحلة التالية'), '+')}</div>`; };
const esc = s => String(s).replace(/[^\w-]/g, '');
const WHY = () => ({ none: _('لا توجد غرفة بهذا الرمز.'), full: _('الغرفة ممتلئة.'), started: _('بدأ السباق في هذه الغرفة.'), version: _('حدّث اللعبة لتلعب مع الآخرين.') });
async function connect(o) {
  closeNet(); const run = netRun; ns.view = 'load'; drawNet(); const hear = m => { if (run === netRun) heard(m); else if (m.t === 'moved') m.net.close(); };
  const n = await (SERVER ? wsNet : roomNet)({ a: ns.a, size: ns.size, ...o }, hear).catch(() => void hear({ t: 'no' }));
  if (run !== netRun) n?.close(); else if (n) net ||= n;
}
function heard(m) {
  if (m.t === 'moved') { net = m.net; return; }
  if (m.t === 'no') { closeNet(); if (G?.race) jumpMode('off'); ns.view = 'pick'; $('net').hidden = false; drawNet(); return toast(WHY()[m.why] || _('انقطع الاتصال. حاول مرة أخرى.'), 2800); }
  if (m.t === 'room') { m.l = int(m.l, 1, LEVELS.length); ns.room = m; if (ns.view === 'load') ns.view = 'room'; if (ns.first) { const c = ns.first; ns.first = null; palSend(c); } if (!G?.race) drawNet(); }
  if (m.t === 'go') { ns.fl = null; return race(m); }
  if (m.t === 'p') { const o = G?.race?.others.get(m.i); if (o) { o.tx = m.x; o.ty = m.y; o.v = m.v; o.f = m.f; o.h = m.h; if (o.x === undefined) { o.x = m.x; o.y = m.y; } } }
  if (m.t === 'left' && G?.race?.others.has(m.i)) { toast(_('خرج لاعب: {0}', byId[G.race.others.get(m.i).a].name)); G.race.others.delete(m.i); }
  if (m.t === 'end') {
    const me = m.rank.find(p => p.i === ns.room?.me), lv = G?.lv; if (me?.f && lv) winLevel(lv.n, me.r === 1 ? 3 : 2); const got = (G?.stars || 0) + (me && m.rank.length > 1 ? [0, 30, 20, 12, 8][me.r] : 0);
    ns.rank = m.rank; ns.view = 'end'; ns.again = false; jumpMode('off'); $('net').hidden = false; $('toast').className = ''; drawNet(); sfx.friend(); if (got) gain(got);
  }
}
async function race(m) {
  const run = netRun, t0 = performance.now() + m.wait * 1000, others = new Map(m.ps.flatMap((p, i) => p.i === ns.room.me ? [] : [[p.i, { a: animal(p.a), col: COLS[i], h: 0 }]]));
  audio(); const me = byId[ns.a], sprites = await Promise.all([spriteOf(me, {}), ...[...others.values()].map(o => spriteOf(byId[o.a], {}))]).catch(() => null);
  if (run !== netRun) return; if (!sprites) return heard({ t: 'no' }); sprite = sprites[0]; [...others.values()].forEach((o, i) => { o.sp = sprites[i + 1]; });
  $('net').hidden = true; startJump(me, { t0, end: t0 + m.race * 1000, others, hold: true, col: COLS[m.ps.findIndex(p => p.i === ns.room.me)], sent: 0, left: -1, hud: 0 }, LEVELS[int(m.l, 1, LEVELS.length) - 1]); G.p.vy = 0;
}
// كل إطار: العد التنازلي، وإرسال موضعي ١٢ مرة في الثانية، وتقريب مواضع الآخرين
function raceTick(dt) {
  const R = G.race, t = performance.now(), c = Math.ceil((R.t0 - t) / 1000);
  if (R.hold && t < R.t0) { if (c !== R.c) { R.c = c; $('hC').textContent = c > 3 ? '' : num(c); tone(520, 520, .12, 'triangle', .1); } }
  else if (R.hold && !R.won && !R.go && t < R.end) { R.go = true; R.hold = false; G.p.vy = -JUMP; acc = 0; G.t = (t - R.t0) / 1000; $('hC').textContent = _('انطلق!'); sfx.spring(); setTimeout(() => { if (G?.race === R) $('hC').textContent = ''; }, 700); }
  if (R.won && !R.done && t - R.sent > 1000) send(); // يعيد إرسال الوصول إذا ضاع
  if (t > R.end && !R.done) { R.done = R.hold = true; aim = null; $('hC').textContent = _('انتهى!'); sfx.end(); send(); }
  if (!R.hold && t - R.sent > 80) send();
  function send() { R.sent = t; const p = G.p; net?.say({ t: 's', x: Math.round(p.x), y: Math.round(Math.min(400, p.y)), v: Math.round(p.vy), f: (p.boost > 0 ? 1 : 0) + (p.shield ? 2 : 0), d: R.won || 0 }); }
  R.send = send;
  for (const o of R.others.values()) if (o.x !== undefined) { const k = 1 - Math.exp(-dt * 14); if (Math.abs(o.tx - o.x) > 200) o.x = o.tx; o.x += (o.tx - o.x) * k; o.y += (o.ty - o.y) * k; }
  if (t - R.hud > 250) {
    R.hud = t; const L = [{ me: 1, h: G.top, col: R.col, n: _('أنت') }, ...[...R.others.values()].map(o => ({ h: o.h, col: o.col, n: byId[o.a].name }))].sort((a, b) => b.h - a.h), s = Math.max(0, Math.ceil((R.end - Math.max(t, R.t0)) / 1000));
    $('hR').innerHTML = `<li><b>${_('الوقت: {0}', num(s))}</b></li>` + L.map(o => `<li><span><i style="background:${o.col}"></i>${o.me ? `<b>${o.n}</b>` : o.n}</span><span>${num(o.h)}</span></li>`).join('');
  }
}
function raceWon() { const R = G.race; if (R.won) return; R.won = Math.max(1, Math.round(performance.now() - R.t0)); R.hold = true; aim = null; $('hC').textContent = _('وصلت!'); sfx.friend(); burst(G.p.x, G.p.y - 40, ['#ff5d73', '#ffc928', '#4fc3f7', '#fff'], 24, 280); R.send(); }
function tag(x, y, s, col) { g.font = '800 13px "Baloo Bhaijaan 2",sans-serif'; g.textAlign = 'center'; const w = g.measureText(s).width + 16; g.beginPath(); g.roundRect(x - w / 2, y - 122, w, 20, 10); g.fillStyle = col; g.fill(); g.lineWidth = 2.5; g.strokeStyle = INK; g.stroke(); g.fillStyle = '#fff'; g.strokeStyle = INK; g.lineWidth = 3; g.strokeText(s, x, y - 107.5); g.fillText(s, x, y - 107.5); }
function drawRivals() {
  let k = 0; const N = G.race.others.size;
  for (const o of G.race.others.values()) { k++; const x = o.x ?? FW * k / (N + 1), y = o.y ?? 0; if (y < G.cam - 40 || y > G.cam + VH + 130) continue; g.globalAlpha = .72; if (o.f & 1) rocket(x, y - 10); drawChar(x, y + 3, .92, 1, 1, 0, o.sp); g.globalAlpha = 1; tag(x, y, byId[o.a].name, o.col); }
}
function quitRace() { closeNet(); $('hC').textContent = ''; jumpMode('off'); openNet(); }
$('nX').onclick = () => { sfx.pop(); closeNet(); $('net').hidden = true; if (pet()) drawHome(); };
$('nBody').onclick = e => {
  const b = e.target.closest('button'); if (!b) return; audio(); sfx.pop(); const n = b.dataset.n, d = b.dataset;
  if (d.lv) return void startLevel(+d.lv); if (d.set) return net?.say({ t: 'level', l: +d.set }); if (d.map) { ns.map = +d.map; ns.view = 'levels'; drawNet(); return lvShow(); }
  if (n === 'levels' || n === 'menu' || n === 'maps') { ns.view = n; drawNet(); return n === 'levels' && lvShow(); } if (n === 'friends') return showPals(); if (n === 'pick') { ns.view = n; return drawNet(); } if (d.p) return palClick(b);
  if (d.who) { ns.a = d.who; palNet?.say({ t: 'me', a: d.who }); return drawNet(); } if (d.size) { ns.size = +d.size; return drawNet(); }
  if (n === 'solo') { const p = pet(); if (!p) return toast(_('خذ حيوانًا إلى البيت أولًا.')); const f = byId[save.cur].f; if (p.hp < 100) return toast(_g(f, '{0} ما زال يحتاج إلى الراحة. تبدأ النزهة بعد الشفاء.', '{0} ما زالت تحتاج إلى الراحة. تبدأ النزهة بعد الشفاء.', nameOf(save.cur)), 2600); $('net').hidden = true; return outing(); }
  if (n === 'quick') return connect({ quick: true }); if (n === 'make') return connect({});
  if (n === 'join') { const c = digits($('nCodeIn').value); return c.length === 5 ? connect({ code: c }) : toast(_('اكتب رمز الغرفة: خمسة أرقام.')); }
  if (n === 'start') net?.say({ t: 'start' }); if (n === 'again') { ns.again = true; net?.say({ t: 'again' }); drawNet(); }
  if (n === 'leave') { closeNet(); ns.view = 'pick'; drawNet(); }
};
