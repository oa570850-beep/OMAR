// ===== زيارة البيوت: يجتمع حتى أربعة أصدقاء في بيت واحد، يمشون ويلعبون بالكرة ويرسلون تعبيرات ويتعانقون =====
// رسائل البيت: house (كل من فيه وشكله)، at (مشى)، e (تعبير)، act (حركة مع صديق، duo.js)، b (الكرة)، no (أُغلق)
const EMOTES = ['heart', 'hello', 'laugh', 'dance', 'zzz', 'kiss', 'cry', 'wow', 'star', 'like', 'flower', 'cake'], HOUSE_MAX = 4;
const EMO = {
  heart: '<path d="M50 84C10 56 14 22 34 22q12 0 16 13 4-13 16-13c20 0 24 34-16 62z" fill="#ff5d73"/>',
  hello: '<path d="M34 86Q22 70 24 50l-6-18q6-8 12 2l5 12-3-26q7-7 12 2l4 22 2-25q8-5 11 3l-1 26 8-18q9-3 9 6l-9 28q-2 20-12 28z" fill="#ffd36b"/>',
  laugh: '<circle cx="50" cy="50" r="34" fill="#ffc928"/><path d="M30 42q6-8 12 0M58 42q6-8 12 0" fill="none"/><path d="M30 54h40q-3 22-20 22T30 54z" fill="#fff"/>',
  dance: '<path d="M38 72V26l36-8v46" fill="none"/><ellipse cx="29" cy="74" rx="11" ry="9" fill="#9b6bff"/><ellipse cx="65" cy="66" rx="11" ry="9" fill="#9b6bff"/>',
  zzz: '<path d="M22 58h26L22 84h26M54 18h24L54 44h24" fill="none"/>',
  kiss: '<circle cx="46" cy="52" r="34" fill="#ffc928"/><path d="M28 46q6 5 12 0" fill="none"/><path d="M54 40v8" fill="none" stroke-width="9"/><path d="M44 58q12 2 3 7q12 3 0 9" fill="none"/><path d="M78 44C62 32 64 18 72 18q5 0 6 6 1-6 6-6c8 0 10 14-6 26z" fill="#ff5d73"/>',
  cry: '<circle cx="50" cy="50" r="34" fill="#ffc928"/><path d="M30 42q6 6 12 0M58 42q6 6 12 0M38 68q12-12 24 0" fill="none"/><path d="M30 52q-9 14 0 18 9-4 0-18zM70 52q-9 14 0 18 9-4 0-18z" fill="#7cd0ff" stroke-width="4"/>',
  wow: '<circle cx="50" cy="50" r="34" fill="#ffc928"/><path d="M36 38v9M64 38v9" fill="none" stroke-width="9"/><ellipse cx="50" cy="67" rx="8" ry="10" fill="#c23b4c"/>',
  star: '<path d="M50 14l11 24 26 3-19 18 5 26-23-13-23 13 5-26-19-18 26-3z" fill="#ffc928"/>',
  like: '<path d="M20 46h16v38H20z" fill="#7cd0ff"/><path d="M36 48l14-30q12-2 11 10l-3 14h20q10 2 8 12l-6 24q-2 7-10 7H36z" fill="#ffd36b"/>',
  flower: '<path d="M50 56v32M50 78q12-14 22-6-6 12-22 6z" fill="#5fc36a"/><circle cx="50" cy="20" r="12" fill="#ff8fb0"/><circle cx="68" cy="34" r="12" fill="#ff8fb0"/><circle cx="61" cy="54" r="12" fill="#ff8fb0"/><circle cx="39" cy="54" r="12" fill="#ff8fb0"/><circle cx="32" cy="34" r="12" fill="#ff8fb0"/><circle cx="50" cy="39" r="11" fill="#ffc928"/>',
  cake: '<path d="M16 52h68v32H16z" fill="#ffb3c4"/><path d="M16 52q0-12 12-12h44q12 0 12 12-6 12-12 0-6 12-11 0-6 12-11 0-6 12-11 0-6 12-11 0-6 12-12 0z" fill="#fff"/><path d="M50 40V26" fill="none"/><path d="M50 10q9 10 0 16-9-6 0-16z" fill="#ff7a1a"/>',
};
let vs = null; // {net, me, host, look, ps: Map, ball, mine, asked}
let askedVisit = null; // طلبت زيارة هذا الصديق: إذا فتح الباب أدخل مباشرة
const okPos = (v, d) => int(Number.isFinite(v) ? v : d, 0, 100), wearIds = p => Object.values(p?.wear || {}).filter(x => WEAR[x]);
const wearMap = l => Object.fromEntries((Array.isArray(l) ? l : []).filter(x => typeof x === 'string' && Object.hasOwn(WEAR, x)).slice(0, 6).map(x => [WEAR[x][0], x]));
const cleanLook = l => ({ h: typeof l?.h === 'string' && Object.hasOwn(HOUSE, l.h) ? l.h : 'box', d: (Array.isArray(l?.d) ? l.d : []).filter(x => typeof x === 'string' && Object.hasOwn(ICON, x) && good[x]?.t === 'decor').slice(0, 8) });
const myLook = () => ({ h: pet()?.house || 'box', d: Object.keys(save.decor).filter(k => good[k]?.t === 'decor') });
const meIn = () => ({ a: save.cur || palA(), g: pet() ? stageOf(pet()) : 0, w: wearIds(pet()) });

async function wsHouse({ code, look }, hear) {
  if (look) { const r = await (await fetch(`${SERVER}/house/new?v=1&h=${look.h}&d=${look.d.join()}`)).json(); if (!r.code) throw Error('busy'); code = r.code; }
  const m = meIn(), w = new WebSocket(`${SERVER.replace(/^http/, 'ws')}/house/${code}?v=1&a=${m.a}&g=${m.g}&w=${m.w.join()}`); let over = false;
  const say = o => { if (w.readyState === 1) w.send(JSON.stringify(o)); }, beat = setInterval(() => say({ t: 'hi' }), 5000), stop = why => { clearInterval(beat); if (!over) { over = true; hear({ t: 'no', why }); } };
  w.onmessage = e => { let o; try { o = JSON.parse(e.data); } catch { return; } if (over) return; if (o.t === 'no') return stop(o.why); hear(o); }; w.onclose = w.onerror = () => stop('lost');
  return { say, close() { over = true; clearInterval(beat); w.close(); } };
}
async function roomHouse({ code, look }, hear) {
  code ||= String(10000 + crypto.getRandomValues(new Uint32Array(1))[0] % 90000); const chan = await online.room.join('h' + code), seen = new Map(); let sig = '', over = false, n = 0;
  const host = () => chan.peers().find(p => p.presence.look), stop = why => { if (over) return; over = true; clearInterval(tick); off(); chan.leave().catch(() => { }); hear({ t: 'no', why }); };
  if (!look) { for (let i = 0; i < 25 && !host(); i++) await wait(120); if (!host()) { chan.leave().catch(() => { }); throw Error('none'); } if (chan.peers().filter(p => p.presence.t).length >= HOUSE_MAX) { chan.leave().catch(() => { }); throw Error('full'); } }
  await chan.presence({ ...meIn(), t: Date.now(), x: look ? 50 : 20 + Math.random() * 60 | 0, y: 60, ...(look ? { look, c: code } : {}) });
  const go = () => {
    if (over) return; const h = host(); if (!h) return stop('closed'); const l = chan.peers().filter(p => p.presence.t).sort((a, b) => !!b.presence.look - !!a.presence.look || a.presence.t - b.presence.t).slice(0, HOUSE_MAX), me = chan.peers().find(p => p.sameTab)?.peer;
    if (!l.some(p => p.sameTab)) return stop('full'); const s = JSON.stringify(l.map(p => [p.peer, p.presence.a])); if (s !== sig) { sig = s; hear({ t: 'house', code, me, host: h.peer, look: h.presence.look, ps: l.map(p => ({ i: p.peer, ...p.presence })) }); }
    for (const p of l) { const q = p.presence, o = seen.get(p.peer) || {}; if (!p.sameTab) { if (o.x !== q.x || o.y !== q.y) hear({ t: 'at', i: p.peer, x: q.x, y: q.y }); if (q.e && o.e !== q.e[1]) { if (seen.has(p.peer)) hear({ t: 'e', i: p.peer, k: q.e[0] }); } if (q.d && o.d !== q.d[2] && seen.has(p.peer)) hear({ t: 'act', i: p.peer, k: q.d[0], to: q.d[1] }); if (q.b && o.b !== q.b[2]) hear({ t: 'b', x: q.b[0], y: q.b[1] }); } seen.set(p.peer, { x: q.x, y: q.y, e: q.e?.[1], b: q.b?.[2], d: q.d?.[2] }); }
  };
  const off = chan.onPeers(go, () => stop('lost')), tick = setInterval(go, 2000); setTimeout(go, 0);
  return { say(o) { if (over) return; if (o.t === 'at') chan.presence({ x: o.x, y: o.y }); if (o.t === 'e') chan.presence({ e: [o.k, Date.now() + ++n] }); if (o.t === 'b') chan.presence({ b: [o.x, o.y, Date.now() + ++n] }); if (o.t === 'act') { chan.presence({ d: [o.k, o.to, Date.now() + ++n] }); hear({ t: 'act', i: chan.peers().find(p => p.sameTab)?.peer, k: o.k, to: o.to }); } }, close() { over = true; clearInterval(tick); off(); chan.leave().catch(() => { }); } };
}

// ----- الدخول والخروج -----
async function enterHouse(o) { // {look} بيتي، أو {code} بيت صديق
  if (!o.code && !pet()) return toast(_('خذ حيوانًا إلى البيت أولًا.')); leaveHouse(); closeNet(); $('net').hidden = true; $('visit').hidden = false; $('vPets').innerHTML = ''; $('vHouse').innerHTML = $('vDecor').innerHTML = ''; $('vName').textContent = _('جارٍ الاتصال…');
  const v = vs = { ps: new Map(), ball: [72, 80], mine: !o.code, want: o.want || [], sent: [] };
  try { const n = await (SERVER ? wsHouse : roomHouse)({ code: o.code, look: o.code ? null : myLook() }, m => { if (vs === v) houseHear(m); }); if (vs === v) v.net = n; else n.close(); } catch (e) { if (vs === v) houseHear({ t: 'no', why: e.message }); }
}
function leaveHouse() { if (!vs) return; const v = vs; vs = null; v.net?.close(); if (v.mine) palNet?.say({ t: 'quiet' }); $('visit').hidden = true; if (view === 'home' && pet() && !busy) drawHome(); }
function houseHear(m) {
  const v = vs; if (m.t === 'no') { leaveHouse(); return toast({ none: _('أُغلق هذا البيت.'), closed: _('أُغلق هذا البيت.'), full: _('البيت ممتلئ.') }[m.why] || _('انقطع الاتصال. حاول مرة أخرى.'), 2800); }
  if (m.t === 'house') {
    const first = !v.code; v.code = m.code; v.me = m.me; v.host = m.host; const old = v.ps; v.ps = new Map(m.ps.slice(0, HOUSE_MAX).map(p => [p.i, { a: animal(p.a), g: int(p.g, 0, 3), w: wearMap(p.w), x: okPos(old.get(p.i)?.x ?? p.x, 50), y: okPos(old.get(p.i)?.y ?? p.y, 60) }])); if (Array.isArray(m.ball)) v.ball = m.ball.map(n => okPos(n, 50));
    if (first) { talkGo('home', v.code); snd('door', .5); v.look = cleanLook(m.look); $('vHouse').innerHTML = wrap(HOUSE[v.look.h], '0 0 300 260'); $('vDecor').innerHTML = v.look.d.filter(k => k !== 'ball').map(k => wrap(ICON[k], k === 'lights' ? '0 20 100 44' : '0 0 100 100', 'd-' + k)).join(''); }
    if (!first && m.ps.length > old.size) snd('door', .5) || sfx.friend(); drawVisit(); for (const c of v.want.splice(0)) houseInvite(c);
  }
  if (m.t === 'at' && v.ps.has(m.i)) { const p = v.ps.get(m.i); p.x = okPos(m.x, 50); p.y = okPos(m.y, 60); placePet(m.i, true); }
  if ((m.t === 'e' || m.t === 'act') && !chat.on) return;
  if (m.t === 'e' && v.ps.has(m.i) && EMOTES[m.k]) emote(m.i, EMOTES[m.k]);
  if (m.t === 'act' && v.ps.has(m.i) && v.ps.has(m.to) && ACTS[m.k]) return houseAct(m.i, m.to, ACTS[m.k]);
  if (m.t === 'b') { v.ball = [okPos(m.x, 50), okPos(m.y, 60)]; placeBall(true); }
}
function houseInvite(c) { const p = palOf(c); if (!vs?.code || !p || vs.sent.includes(c)) return; vs.sent.push(c); setTimeout(() => { if (vs) { vs.sent = vs.sent.filter(x => x !== c); drawGuests(); } }, 20000); palNet?.say({ t: 'inv', c, r: vs.code, k: 'home' }); toast(_('أُرسلت الدعوة إلى {0}.', palName(p))); drawGuests(); }

// ----- الرسم والحركة -----
const WELL = { hp: 100, food: 100, joy: 100, mud: [0, 0, 0, 0, 0], foam: [0, 0, 0, 0, 0], wet: [0, 0, 0, 0, 0], wound: false, cure: [1, 1, 1], cuts: [[1, 1, 1], [1, 1, 1], [1, 1, 1], [1, 1, 1]], teeth: [0, 0, 0], done: {}, healed: true };
const spotOf = (x, y) => ({ left: 8 + x * .84 + '%', bottom: 21 + (100 - y) * .17 + '%', zIndex: 10 + Math.round(y), k: .72 + y * .0032 });
function drawVisit() {
  const v = vs, h = v.ps.get(v.host); $('vName').textContent = v.host === v.me ? _('بيتي') : _('بيت: {0}', byId[h?.a || 'panda'].name);
  for (const e of [...$('vPets').children]) if (e.dataset.i !== undefined && ![...v.ps.keys()].some(i => String(i) === e.dataset.i)) e.remove();
  for (const [i, p] of v.ps) { let e = petEl(i); if (!e) { e = document.createElement('button'); e.className = 'vPet'; e.dataset.i = i; $('vPets').append(e); } e.style.setProperty('--ar', byId[p.a].w / 440); e.style.setProperty('--g', AGES[p.g][1]); e.setAttribute('aria-label', byId[p.a].name); e.innerHTML = `<div class="vIn">${petSvg(p.a, { ...WELL, wear: p.w }, { happy: true })}</div>${i === v.me ? `<b>${_('أنت')}</b>` : ''}`; placePet(i); }
  if (!$('vBall')) { const b = document.createElement('button'); b.id = 'vBall'; b.setAttribute('aria-label', _('الكرة')); b.innerHTML = wrap(ICON.ball); $('vPets').append(b); } placeBall(); drawGuests(); if (!$('vActs').children.length || v.lang !== lang) { v.lang = lang; $('vActs').innerHTML = ACTS.map((k, i) => `<button data-act="${i}" aria-label="${ACT_NAME()[k]}">${wrap(actIc(k))}</button>`).join(''); } $('vActs').hidden = v.ps.size < 2 || !v.ps.has(v.me); if (v.duo && !v.duo.ids.every(i => v.ps.has(i))) houseActEnd(); for (const i of v.duo?.ids || []) petEl(i).style.visibility = 'hidden';
}
// حركة مع صديق: يقف الاثنان معًا حيث الصديق، ثم يعودان
function houseAct(i, to, k) {
  const v = vs; if (v.duo) return; const p = v.ps.get(i), q = v.ps.get(to), s = spotOf(clamp(q.x, 16, 84), q.y), e = document.createElement('div'); e.className = 'vDuo'; e.style.cssText = `left:${s.left};bottom:${s.bottom};z-index:${s.zIndex + 1};--k:${s.k}`; $('vPets').append(e);
  const d = v.duo = { ids: [i, to], e, o: new Duo(e, { a: p.a, w: p.w, g: p.g }, { a: q.a, w: q.w, g: q.g }) }; for (const x of d.ids) petEl(x).style.visibility = 'hidden'; p.x = clamp(q.x, 16, 84) - 9; q.x = clamp(q.x, 16, 84) + 9; p.y = q.y; d.o.play(k, 0).then(() => { if (vs === v && v.duo === d) houseActEnd(); });
}
function houseActEnd() { const d = vs.duo; vs.duo = null; d.o.stop(); d.e.remove(); for (const i of d.ids) { const e = petEl(i); if (e) { e.style.visibility = ''; placePet(i); } } }
const petEl = i => [...$('vPets').children].find(e => e.dataset.i === String(i));
function placePet(i, walk) { const e = petEl(i), p = vs.ps.get(i); if (!e) return; const s = spotOf(p.x, p.y); e.style.left = s.left; e.style.bottom = s.bottom; e.style.zIndex = s.zIndex; e.style.setProperty('--k', s.k); if (walk && !calm) e.firstElementChild.animate([{ transform: 'none' }, { transform: 'translateY(-9%) rotate(-3deg)' }, { transform: 'none' }, { transform: 'translateY(-9%) rotate(3deg)' }, { transform: 'none' }], { duration: 560 }); }
function placeBall(hop) { const e = $('vBall'); if (!e) return; const s = spotOf(...vs.ball); e.style.left = s.left; e.style.bottom = s.bottom; e.style.zIndex = s.zIndex; if (hop) { sfx.spring(); if (!calm) e.firstElementChild.animate([{ transform: 'none' }, { transform: 'translateY(-160%) rotate(220deg)' }, { transform: 'translateY(0) rotate(360deg)' }, { transform: 'translateY(-50%) rotate(420deg)' }, { transform: 'rotate(360deg)' }], { duration: 760 }); } }
function emote(i, k) {
  const e = petEl(i); if (!e) return; const b = document.createElement('span'); b.className = 'vEmo'; b.innerHTML = wrap(EMO[k]); e.append(b); setTimeout(() => b.remove(), 1900); k === 'laugh' ? haha() || tone(520, 900, .2, 'triangle', .1) : k === 'zzz' ? snd('yawn', .45) || tone(260, 180, .5, 'sine', .08) : sfx.star();
  if (!calm) e.firstElementChild.animate(k === 'dance' ? [{ transform: 'none' }, { transform: 'rotate(-12deg) translateY(-4%)' }, { transform: 'rotate(12deg)' }, { transform: 'none' }] : k === 'zzz' ? [{ transform: 'none' }, { transform: 'scale(1.04,.93)' }, { transform: 'none' }] : [{ transform: 'none' }, { transform: 'translateY(-12%)' }, { transform: 'none' }], { duration: k === 'zzz' ? 1400 : 420, iterations: k === 'dance' ? 4 : k === 'zzz' ? 1 : 2 });
}
function drawGuests() { // صاحب البيت يدعو من هو متصل من أصدقائه
  const l = vs?.mine && vs.code && vs.ps.size < HOUSE_MAX ? (save.pal?.list || []).filter(p => p.on && p.ok) : []; $('vGuests').hidden = !l.length;
  $('vGuests').innerHTML = l.length ? `<b>${_('ادعُ أصدقاءك:')}</b>` + l.map(p => `<button data-c="${p.c}" ${vs.sent.includes(p.c) ? 'disabled' : ''}>${face(animal(p.a))}<span>${safe(palName(p))}</span></button>`).join('') : '';
}
$('vEmos').innerHTML = EMOTES.slice(0, 8).map((k, i) => `<button data-e="${i}">${wrap(EMO[k])}</button>`).join('');
$('vEmos').onclick = e => { const b = e.target.closest('button'), i = +b?.dataset.e; if (!b || !vs?.net || Date.now() - (vs.said || 0) < 350) return; vs.said = Date.now(); audio(); vs.net.say({ t: 'e', k: i }); emote(vs.me, EMOTES[i]); };
$('vActs').onclick = e => { // مع الصديق الذي لمسته، أو الأقرب إليك
  const b = e.target.closest('button'), v = vs; if (!b || !v?.net || v.duo || !v.ps.has(v.me)) return; audio(); const m = v.ps.get(v.me), to = v.to !== v.me && v.ps.has(v.to) ? v.to : [...v.ps].filter(([i]) => i !== v.me).sort((a, b) => Math.hypot(a[1].x - m.x, a[1].y - m.y) - Math.hypot(b[1].x - m.x, b[1].y - m.y))[0]?.[0]; if (to !== undefined) { sfx.pop(); v.net.say({ t: 'act', k: +b.dataset.act, to }); }
};
$('vGuests').onclick = e => { const b = e.target.closest('button'); if (b) { audio(); sfx.pop(); houseInvite(b.dataset.c); } };
$('vX').onclick = () => { sfx.pop(); leaveHouse(); talkBack(); };
$('vPets').onclick = e => { // اللمس على الأرض يمشي، وعلى الكرة يركلها، وعلى صديق يرسل له قلبًا
  const v = vs; if (!v?.net || !v.ps.has(v.me) || Date.now() - (v.last || 0) < 120) return; v.last = Date.now(); audio(); const r = $('vPets').getBoundingClientRect();
  if (e.target.closest('#vBall')) { v.ball = [Math.round(rnd(4, 96)), Math.round(rnd(20, 100))]; v.net.say({ t: 'b', x: v.ball[0], y: v.ball[1] }); return placeBall(true); }
  const o = e.target.closest('.vPet'); if (o) { const i = [...v.ps.keys()].find(i => String(i) === o.dataset.i); if (i !== v.me) v.to = i; if (!chat.on) return; v.net.say({ t: 'e', k: 0 }); return emote(v.me, 'heart'); } if (v.duo?.ids.includes(v.me)) return;
  const p = v.ps.get(v.me); p.x = okPos(((e.clientX - r.left) / r.width * 100 - 8) / .84, 50); p.y = okPos(100 - ((r.bottom - e.clientY) / r.height * 100 - 21) / .17, 60); v.net.say({ t: 'at', x: p.x, y: p.y }); tone(300, 420, .08, 'sine', .06); placePet(v.me, true);
};
