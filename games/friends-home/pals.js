// ===== الأصدقاء: كل لاعب له رمز ثابت، يضيف صديقه برمزه ثم يدعوه إلى اللعب =====
// لقب اللاعب (start.js) يراه أصدقاؤه المقبولون وحدهم. والاسم الذي تكتبه أنت لصديقك يبقى على جهازك. والصداقة تحتاج إلى موافقة الاثنين
// save.pal: {id, key, reg, no, list: [{c: رمزه, a: حيوانه, ok: وافق, on: متصل, n: اسمه عندك، s: شعلة الصداقة}]}
// الشعلة عدد السباقات التي أكملها الصديقان معًا. تزيد مع كل سباق ولا تنقص
const PAL_MAX = 30, isPal = c => typeof c === 'string' && /^[1-9]\d{7}$/.test(c), palA = () => ns?.a || save.cur || 'panda';
let palNet = null, palAsks = [], palUp = false, palInv = null, palT = 0, palWait = 0;
const rndHex = n => [...crypto.getRandomValues(new Uint8Array(n))].map(b => b.toString(16).padStart(2, '0')).join('');
const newPal = () => ({ id: String(10000000 + crypto.getRandomValues(new Uint32Array(1))[0] % 90000000), key: rndHex(16), reg: false, no: [], list: [] });
const palOf = c => save.pal?.list.find(p => p.c === c), palName = p => p.n || p.u || byId[animal(p.a)].name;
const safe = s => String(s).replace(/[&<>"']/g, x => `&#${x.charCodeAt(0)};`), only8 = s => s.replace(/[٠-٩۰-۹]/g, d => d.charCodeAt(0) & 15).replace(/\D/g, '').slice(0, 8);

// ----- مع الخادم: هو الذي يحفظ القائمة ويخبر كل لاعب بمن اتصل من أصدقائه -----
function wsPal(hear) {
  const P = save.pal, w = new WebSocket(`${SERVER.replace(/^http/, 'ws')}/pal/${P.id}?v=1&a=${palA()}`, ['k' + P.key]); let over = false;
  const beat = setInterval(() => { if (w.readyState === 1) w.send('hi'); }, 25000), end = () => { clearInterval(beat); if (!over) { over = true; hear({ t: 'down' }); } };
  w.onmessage = e => { if (over || e.data === 'ok') return; try { hear(JSON.parse(e.data)); } catch { } }; w.onclose = w.onerror = end;
  return { say(o) { if (w.readyState === 1) w.send(JSON.stringify(o)); }, close() { over = true; clearInterval(beat); w.close(); } };
}
// ----- بلا خادم، في صفحة Claude: كل لاعب ينشر رمزه وقائمة من أضافهم، والصديقان من أضاف كل منهما الآخر -----
function roomPal(hear) {
  const R = online.room, P = save.pal, heard = new Set(); let inv = null, first = true;
  const pub = () => R.presence({ me: { c: P.id, a: palA(), l: P.list.map(p => p.c), s: Object.fromEntries(P.list.filter(p => p.s).map(p => [p.c, p.s])) }, inv }).catch(() => { });
  const look = () => {
    const on = new Map(); for (const p of R.peers()) { const m = p.presence.me; if (!p.sameTab && m && isPal(m.c) && m.c !== P.id && Array.isArray(m.l)) on.set(m.c, { a: animal(m.a), ok: m.l.includes(P.id), s: int(m.s?.[P.id], 0, 99999), inv: p.presence.inv }); }
    hear({ t: 'pals', list: P.list.map(p => { const o = on.get(p.c); return { c: p.c, a: o?.a || p.a, ok: o ? o.ok : p.ok, on: !!o, s: Math.max(p.s || 0, o?.s || 0) }; }), asks: [...on].filter(([c, o]) => o.ok && !palOf(c) && !P.no.includes(c)).slice(0, 20).map(([c, o]) => ({ c, a: o.a })) });
    for (const [c, o] of on) { const v = o.inv; if (o.ok && palOf(c) && v && Array.isArray(v.t) && v.t.includes(P.id) && typeof v.k === 'string' && !heard.has(v.k + v.r)) { heard.add(v.k + v.r); if (!first) hear({ t: 'inv', c, a: o.a, r: v.r, k: v.m }); } } first = false;
  };
  const off = R.onPeers(look); pub().then(look);
  return { say(o) {
    if (o.t === 'add') { P.no = P.no.filter(c => c !== o.c); P.list.push({ c: o.c, a: 'panda', ok: false }); }
    if (o.t === 'del' || o.t === 'block') { P.list = P.list.filter(p => p.c !== o.c); P.no = [...P.no.filter(c => c !== o.c), o.c].slice(-50); }
    if (o.t === 'inv') inv = inv?.r === o.r && inv.m === o.k ? { ...inv, t: [...new Set([...inv.t, o.c])] } : { t: [o.c], r: o.r, m: o.k, k: rndHex(4) }; if (o.t === 'quiet') inv = null;
    if (o.t === 'played') for (const c of new Set(o.l)) { const p = palOf(c); if (p?.ok) { p.s = (p.s || 0) + 1; hear({ t: 's', c, s: p.s }); } }
    if (o.t === 'wipe') return R.presence({ me: null, inv: null }).catch(() => { }); pub().then(look);
  }, close: () => { off(); R.presence({ me: null, inv: null }).catch(() => { }); } };
}

function palStart() { // لا اتصال قبل أن يفتح اللاعب شاشة الأصدقاء أول مرة
  if (!online.ok || !save.pal || palNet) return; clearTimeout(palT); let me; try { me = palNet = (SERVER ? wsPal : roomPal)(m => { if (!me || me === palNet) palHear(m); }); } catch { palHear({ t: 'down' }); }
}
function palWipe() { palNet?.say({ t: 'wipe' }); palNet = null; palUp = false; palAsks = []; clearTimeout(palT); delete save.pal; chatForget(); palDraw(); } // يحذف رمزي وأصدقائي من الخادم
function palStop() { palNet?.close(); palNet = null; palUp = false; clearTimeout(palT); }
function palHear(m) {
  const P = save.pal; if (!P) return;
  if (m.t === 'say' || m.t === 'vox' || m.t === 'said') return chatHear(m);
  if (m.t === 'down') { palNet = null; palUp = false; for (const p of P.list) p.on = false; palWait = Math.min(60, palWait * 2 || 3); clearTimeout(palT); palT = setTimeout(palStart, palWait * 1000); return palDraw(); }
  if (m.t === 'taken') { palStop(); if (!P.reg) { save.pal = { ...newPal(), list: P.list }; palStart(); } return; } // الرمز لغيرك: نختار رمزًا جديدًا
  if (m.t === 'pals') { palUp = true; palWait = 0; P.reg = true; P.list = m.list.filter(p => isPal(p.c)).slice(0, PAL_MAX).map(p => ({ c: p.c, a: animal(p.a), ok: !!p.ok, on: !!p.on, s: int(p.s, 0, 99999), n: palOf(p.c)?.n || '', u: typeof p.n === 'string' ? cleanName(p.n) : '' })); palAsks = m.asks.filter(p => isPal(p.c)); P.block = (m.block || []).filter(isPal); if (SERVER) palNet?.say(palMe()); }
  if (m.t === 'pal' && isPal(m.c)) { let p = palOf(m.c); if (!p) P.list.push(p = { c: m.c, n: '' }); p.a = animal(m.a); p.ok = !!m.ok; p.on = !!m.on; if (typeof m.n === 'string') p.u = cleanName(m.n); p.s = int(m.s ?? p.s, 0, 99999); palAsks = palAsks.filter(x => x.c !== m.c); }
  if (m.t === 's' && palOf(m.c)) { const p = palOf(m.c); p.s = int(m.s, 0, 99999); if (ns) { (ns.fl ||= new Set()).add(m.c); if (ns.view === 'end' && !G?.race) drawNet(); } }
  if (m.t === 'asks') { if (m.asks.length > palAsks.length) sfx.star(); palAsks = m.asks.filter(p => isPal(p.c)); }
  if (m.t === 'blocks') P.block = m.block.filter(isPal);
  if (m.t === 'bye') { P.list = P.list.filter(p => p.c !== m.c); chatForget(m.c); palAsks = palAsks.filter(p => p.c !== m.c); }
  if (m.t === 'err' && m.why === 'none' && ns) ns.tab = 'add2';
  if (m.t === 'err') toast({ none: _('لا يوجد لاعب بهذا الرمز.'), self: _('هذا رمزك أنت.'), many: _('وصل عدد الأصدقاء إلى الحد.'), away: _('صديقك غير متصل الآن.') }[m.why] || _('انقطع الاتصال. حاول مرة أخرى.'), 2600);
  if (m.t === 'sent') toast(_('أُرسل الطلب. تصيران صديقين عندما يقبل.'), 2800);
  if (m.t === 'inv' && palOf(m.c)?.ok && /^\d{5}$/.test(m.r) && ns?.room?.code !== m.r && vs?.code !== m.r && talk.party !== m.r) palLater(palOf(m.c), m.r, ['home', 'ask', 'lobby'].includes(m.k) ? m.k : 'race');
  store(); palDraw(); chatDraw();
}
// في وسط اللعب تظهر الدعوة سطرًا قصيرًا، ثم كاملة بعد الخروج من اللعبة
let palPend = null;
function palLater(p, r, k) { if (mode === 'off') return palInvite(p, r, k); palPend = { p, r, k, at: Date.now() }; snd('star', .5); toast(palWhat(p, k), 2600); }
setInterval(() => { if (palPend && mode === 'off' && !busy) { const o = palPend; palPend = null; if (Date.now() - o.at < 60000) palInvite(o.p, o.r, o.k); } }, 700);
const palWhat = (p, k) => k === 'ask' ? _('يريد زيارة بيتك: {0}', palName(p)) : k === 'home' ? _('دعوة إلى البيت من: {0}', palName(p)) : k === 'lobby' ? _('دعوة إلى اللوبي من: {0}', palName(p)) : _('دعوة إلى اللعب من: {0}', palName(p));
// الدعوة تظهر أعلى الشاشة دقيقة واحدة
function palInvite(p, r, k) {
  if (k === 'home' && askedVisit?.c === p.c && Date.now() - askedVisit.at < 60000 && !busy) { askedVisit = null; $('inv').hidden = true; return void enterHouse({ code: r }); } // طلبتُ الزيارة وفتح لي الباب
  if (k === 'ask' && vs?.mine) return houseInvite(p.c); palInv = { r, k, c: p.c }; $('inv').innerHTML = `${face(animal(p.a))}<b>${safe(palWhat(p, k))}</b><button class="big" data-i="go">${k === 'ask' ? _('افتح الباب') : _('ادخل')}</button><button class="btn" data-i="no">${_('لاحقًا')}</button>`;
  $('inv').hidden = false; sfx.friend(); clearTimeout(palInvite.t); palInvite.t = setTimeout(() => { $('inv').hidden = true; }, 60000);
}
$('inv').onclick = e => { const b = e.target.closest('button'); if (!b) return; audio(); sfx.pop(); if (b.dataset.i === 'go') { if (busy) return; if (!$('clinic').hidden) closeClinic(); $('sets').hidden = $('acc').hidden = true; if (palInv.k !== 'lobby' && lobbyOn()) lobbyHide(); if (palInv.k === 'lobby') { leaveHouse(); openLobby(palInv.r); } else if (palInv.k === 'race') { leaveHouse(); openNet(); connect({ code: palInv.r }); } else enterHouse(palInv.k === 'ask' ? { want: [palInv.c] } : { code: palInv.r }); } $('inv').hidden = true; };
// إعادة الرسم لا تقطع كتابة رمز أو اسم
function palDraw() {
  if (vs) drawGuests(); const n = palAsks.length + chatNew(); for (const b of document.querySelectorAll('.palBtn')) { b.classList.toggle('new', n > 0); b.querySelector('i').textContent = n ? num(n) : ''; }
  if (ns && !$('net').hidden && (ns.view === 'pals' || (ns.view === 'room' && ns.room)) && document.activeElement?.tagName !== 'INPUT') drawNet();
}
$('nBody').addEventListener('focusout', () => setTimeout(palDraw, 300));
$('nBody').addEventListener('change', e => { const p = palOf(e.target.dataset.pn); if (!p) return; const n = e.target.value.trim().slice(0, 14); if (nameBad(n)) { e.target.value = p.n || ''; return toast(nameSay(n), 2600); } p.n = n; store(); });
function openPals() { if (busy) return; audio(); sfx.pop(); openNet(); showPals(); }
function showPals() { ns.view = 'pals'; ns.del = ns.blk = ns.rep = null; ns.tab = save.pal?.list.length ? 'list' : 'add2'; if (online.ok) { if (!save.pal) { save.pal = newPal(); store(); } palWait = 0; if (palNet) palNet.say({ t: 'me', a: palA() }); else palStart(); } drawNet(); }
for (const b of document.querySelectorAll('.palBtn')) b.onclick = openPals;

levelViews.pals = () => {
  const back = `<button class="btn" data-n="menu">${_('رجوع')}</button>`, P = save.pal;
  if (!online.ok && !P?.list.length) return `<h3>${_('الأصدقاء')}</h3><p>${window.claude ? _('سجّل الدخول إلى Claude لتلعب مع أصدقائك هنا. يجب أن يدعوك صاحب الصفحة إليها.') : _('اللعب مع الأصدقاء لم يُشغَّل بعد في هذه النسخة.')}</p>` + back;
  if (!palUp && !P?.list.length) return `<h3>${_('الأصدقاء')}</h3><p>${_('جارٍ الاتصال…')}</p><button class="btn" data-n="pick">${_('غرفة برمز أو لاعبون آخرون')}</button>` + back;
  const isOn = p => palUp && p.on && p.ok, best = Math.max(0, ...P.list.map(p => p.ok ? p.s || 0 : 0)), row = p => ns.del === p.c ? `<li><b>${safe(palName(p))}</b><button class="btn" data-p="del">${_('احذف الصديق')}</button><button class="btn" data-p="keep">${_('لا')}</button></li>`
    : ns.blk === p.c ? `<li class="ask"><p>${safe(palName(p))}: ${_('هل تحظره؟ لن يستطيع مراسلتك ولا إضافتك.')}</p><button class="btn" data-p="block" data-c="${p.c}">${_('احظر')}</button><button class="btn" data-p="keep">${_('لا')}</button></li>`
    : ns.rep === p.c ? `<li class="ask"><p>${safe(palName(p))}: ${_('ما المشكلة؟')}<br><small>${_('يصل البلاغ إلى صاحب اللعبة، ثم يُحظر هذا الصديق.')}</small></p>${REP().map((t, i) => `<button class="btn" data-p="rep" data-why="${i}" data-c="${p.c}">${t}</button>`).join('')}<button class="btn" data-p="keep">${_('لا')}</button></li>`
    : `<li class="${isOn(p) ? 'on' : ''}">${face(animal(p.a))}<div><input data-pn="${p.c}" maxlength="14" value="${safe(p.n || '')}" placeholder="${safe(p.u || byId[animal(p.a)].name)}" aria-label="${_('اسم الصديق عندك')}" autocomplete="off"><small>${!p.ok ? _('ينتظر الموافقة') : isOn(p) ? _('متصل الآن') : _('غير متصل')}${best && p.ok && p.s === best ? ' · ' + _('أقرب صديق') : ''}</small></div>${palUp ? `<button class="round" data-p="ask" data-c="${p.c}" aria-label="${_('احذف الصديق')}"><svg viewBox="0 0 24 24"><path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13"/></svg></button>` : ''}${p.ok ? `<span class="pRow">${flame(p.s || 0)}${SERVER ? `<button class="btn chatB" data-p="chat" data-c="${p.c}">${_('تحدث')}${chat.un[p.c] ? `<i>${num(chat.un[p.c])}</i>` : ''}</button>` : ''}${isOn(p) ? `<button class="btn go" data-p="play" data-c="${p.c}">${_('العب')}</button><button class="btn" data-p="visit" data-c="${p.c}">${_('زُر بيته')}</button>` : ''}</span>${palUp ? `<span class="pSafe"><button data-p="blk" data-c="${p.c}">${SAFE_IC.block}${_('احظر')}</button>${SERVER ? `<button data-p="rp" data-c="${p.c}">${SAFE_IC.rep}${_('أبلغ')}</button>` : ''}</span>` : ''}` : ''}</li>`;
  // القائمة: المتصلون ثم غير المتصلين ثم من ينتظر الموافقة، والأعلى شعلة أولًا
  const sorted = [...P.list].sort((a, b) => (b.s || 0) - (a.s || 0)), group = (name, l) => l.length ? `<h4>${name} <em>${num(l.length)}</em></h4><ul class="frs">${l.map(row).join('')}</ul>` : '', tab = palUp ? ns.tab || 'list' : 'list', T = (k, name) => `<button data-p="${k}" aria-pressed="${tab === k}">${name}</button>`;
  const list = P.list.length ? (SERVER && palUp && P.list.some(p => p.ok) ? `<button class="big" data-p="lobby">${_('اللوبي')}</button>` : '') + group(_('متصل الآن'), sorted.filter(isOn)) + group(_('غير متصل'), sorted.filter(p => p.ok && !isOn(p))) + group(_('ينتظر الموافقة'), sorted.filter(p => !p.ok)) + (palUp && P.list.some(p => p.ok) ? `<button class="big" data-p="home">${_('اجتمعوا في بيتي')}</button>` : '') : `<p>${_('أضف أول صديق لك برمزه، ثم ادعه إلى اللعب.')}</p>`;
  return `<h3>${_('الأصدقاء')}</h3>` + (palUp ? `<div class="pTabs">${T('list', `${_('أصدقائي')} <em>${num(P.list.filter(p => p.ok).length)}</em>`)}${T('add2', _('أضف صديقًا'))}</div>` : `<p>${online.ok ? _('جارٍ الاتصال…') : _('اللعب مع الأصدقاء لم يُشغَّل بعد في هذه النسخة.')}</p>`)
    + (palUp ? palAsks : []).map(p => `<div class="pAsk"><p>${face(animal(p.a))}<b>${_('طلب صداقة من: {0}', byId[animal(p.a)].name)}</b></p><button class="btn go" data-p="yes" data-c="${p.c}">${_('اقبل')}</button><button class="btn" data-p="no" data-c="${p.c}">${_('لا')}</button><button class="btn" data-p="block" data-c="${p.c}">${_('احظر')}</button></div>`).join('')
    + (tab === 'list' ? list : `<p>${_('رمزك، أعطه لصديقك:')}</p><div class="pMe"><span class="nCode">${P.id.slice(0, 4)} ${P.id.slice(4)}</span><button class="btn" data-p="copy">${_('انسخ')}</button></div>`
      + `<div class="nJoin"><input id="palIn" inputmode="numeric" maxlength="10" autocomplete="off" placeholder="${_('رمز صديقك')}" aria-label="${_('رمز صديقك')}"><button class="btn go" data-p="add">${_('أضف')}</button></div>` + (P.block?.length ? `<h4>${_('المحظورون')} <em>${num(P.block.length)}</em></h4><ul class="frs">${P.block.map(c => `<li><b><bdi>${c.slice(0, 4)} ${c.slice(4)}</bdi></b><button class="btn" data-p="free" data-c="${c}">${_('ألغِ الحظر')}</button></li>`).join('')}</ul>` : ''))
    + `<button class="btn" data-n="pick">${_('غرفة برمز أو لاعبون آخرون')}</button>` + back;
};
// الحظر: تُحذف الصداقة من الطرفين، ولا يصلك منه طلب ولا رسالة حتى تلغي الحظر. والبلاغ يحظر أيضًا
const SAFE_IC = { block: '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M6 6l12 12"/></svg>', rep: '<svg viewBox="0 0 24 24"><path d="M6 21V4h12l-3 4 3 4H6"/></svg>' };
function palBlock(c) { if (!palUp) return toast(_('انقطع الاتصال. حاول مرة أخرى.')); palNet.say({ t: 'block', c }); toast(_('حُظر هذا اللاعب.'), 2400); }
function palReport(c, why) { if (!palUp) return toast(_('انقطع الاتصال. حاول مرة أخرى.')); palNet.say({ t: 'rep', c, why }); }
const flame = n => `<span class="flame ${n ? '' : 'zero'}" aria-label="${_('شعلة الصداقة: {0}', num(n))}"><svg viewBox="0 0 24 28"><path d="M12 2q7 6 7 13a7 8.500 0 0 1-14 1q0-4 3-6q1 3 3 3q2-5 1-11z" fill="#ff7a1a" stroke="#120c10" stroke-width="2.200" stroke-linejoin="round"/><path d="M12 23q-3.500-1-3-4.500q2 0 3-3.500q3.500 3 3 5.500q-.5 2-3 2.500z" fill="#ffd23c"/></svg><b>${num(n)}</b></span>`;
const palFlames = () => [...ns.fl || []].map(palOf).filter(Boolean).map(p => `<p class="grew">${flame(p.s)}<b>${_('زادت شعلة الصداقة مع {0}!', safe(palName(p)))}</b></p>`).join(''); // بعد السباق
// داخل الغرفة: دعوة الأصدقاء المتصلين
const palSeats = r => { const l = (save.pal?.list || []).filter(p => p.on && p.ok); return !palUp || r.pub || r.ps.length >= r.size || !l.length ? '' : `<p>${_('ادعُ أصدقاءك:')}</p><div class="pInv">${l.map(p => `<button class="btn" data-p="inv" data-c="${p.c}" ${ns.sent?.includes(p.c) ? 'disabled' : ''}>${face(animal(p.a))}<span>${safe(palName(p))}</span></button>`).join('')}</div>`; };
function palSend(c) { if (!palNet || !ns.room || !palOf(c)) return; (ns.sent ||= []).push(c); palNet.say({ t: 'inv', c, r: ns.room.code, k: 'race' }); toast(_('أُرسلت الدعوة إلى {0}.', palName(palOf(c)))); drawNet(); }
function palClick(b) {
  const k = b.dataset.p, c = b.dataset.c;
  if (k === 'add') { const v = only8($('palIn').value); if (!isPal(v)) return toast(_('اكتب رمز صديقك: ثمانية أرقام.')); if (v === save.pal.id) return palHear({ t: 'err', why: 'self' }); if (!palOf(v) && save.pal.list.length >= PAL_MAX) return palHear({ t: 'err', why: 'many' }); $('palIn').value = ''; if (!palOf(v)) { const asked = palAsks.some(p => p.c === v); ns.tab = 'list'; palNet?.say({ t: 'add', c: v }); if (!SERVER && !asked) palHear({ t: 'sent' }); } }
  if (k === 'list' || k === 'add2') { ns.tab = k; }
  if (k === 'yes') { ns.tab = 'list'; palNet?.say({ t: 'add', c }); } if (k === 'no') palNet?.say({ t: 'del', c });
  if (['ask', 'blk', 'rp', 'keep', 'block', 'rep', 'list', 'add2'].includes(k)) ns.del = ns.blk = ns.rep = null; if (k === 'ask') ns.del = c; if (k === 'blk') ns.blk = c; if (k === 'rp') ns.rep = c; if (k === 'block') palBlock(c); if (k === 'rep') palReport(c, +b.dataset.why); if (k === 'free') palNet?.say({ t: 'unblock', c }); if (k === 'del') { palNet?.say({ t: 'del', c: ns.del }); ns.del = null; }
  if (k === 'copy') return void Promise.resolve().then(() => navigator.clipboard.writeText(save.pal.id)).then(() => toast(_('نُسخ الرمز.')), () => toast(save.pal.id, 4000));
  if (k === 'chat') return openChat(c); if (k === 'lobby') return openLobby(); if (k === 'home') return enterHouse({}); if (k === 'visit') { askedVisit = { c, at: Date.now() }; palNet?.say({ t: 'inv', c, r: '00000', k: 'ask' }); return toast(_('طرقنا الباب. ندخل عندما يفتح لك صديقك.'), 3000); }
  if (k === 'inv') return palSend(c); if (k === 'play') { ns.first = c; ns.sent = []; return connect({ size: 4 }); }
  drawNet();
}
document.addEventListener('visibilitychange', () => { if (!document.hidden) { palWait = 0; palStart(); } });
palStart();
