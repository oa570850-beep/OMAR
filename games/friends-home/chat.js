// ===== المحادثة بين صديقين: حركات وتعبيرات للجميع، وكتابة ورسائل صوتية يمكن إيقافها =====
// تعمل مع الخادم وحده، وهو يمرّر الرسائل ولا يحفظها. المكتوب يبقى على هذا الجهاز، والصوت يُحذف عند إغلاق اللعبة
// في نسخة المتجر (window.STORE) يُسأل اللاعب عن عمره قبل الكتابة والصوت: من ١٣ سنة فما فوق. لا يُحفظ العمر، بل الفئة، وعلى الجهاز وحده
// chat: {on: الكتابة والصوت يعملان، age: k أقل من ١٣، t أكبر، log: {رمز الصديق: [{m: أنا، k: t أو e أو a أو v، x، n، bad}]}، un: {رمز الصديق: لم يُقرأ}}
const CHAT_KEY = 'friends-home-chat', CHAT_MAX = 60, VOX_SEC = 15, VOX_TYPES = ['audio/mp4', 'audio/webm;codecs=opus', 'audio/webm', 'audio/ogg;codecs=opus'];
const chat = { on: true, age: '', log: {}, un: {}, c: null, duo: null, n: Date.now() % 1e9, rec: null, au: null, last: 0 };
try { const s = JSON.parse(localStorage.getItem(CHAT_KEY)); if (s) { chat.on = s.on !== false; if (s.age === 'k' || s.age === 't') chat.age = s.age; for (const c in s.log) if (isPal(c) && Array.isArray(s.log[c])) chat.log[c] = s.log[c].filter(o => o && 'tea'.includes(o.k)).slice(-CHAT_MAX); for (const c in s.un) if (isPal(c)) chat.un[c] = int(s.un[c], 0, 99); } } catch { }
const chatKeep = () => { try { localStorage.setItem(CHAT_KEY, JSON.stringify({ on: chat.on, age: chat.age, un: chat.un, log: Object.fromEntries(Object.entries(chat.log).map(([c, l]) => [c, l.filter(o => o.k !== 'v')])) })); } catch { } };
const chatNew = () => Object.values(chat.un).reduce((a, b) => a + b, 0), chatLog = c => chat.log[c] ||= [];
function chatForget(c) { if (c) { delete chat.log[c]; delete chat.un[c]; if (chat.c === c) closeChat(); } else { chat.log = {}; chat.un = {}; chat.on = true; closeChat(); } chatKeep(); }
const chatOk = () => chat.on && (chat.age === 't' || (!window.STORE && chat.age !== 'k'));
const chatSet = on => { chat.on = on; chatKeep(); palNet?.say(palMe()); drawBar(); };

// ----- الإرسال والاستقبال -----
function chatAdd(c, o) { const l = chatLog(c); l.push(o); if (l.length > CHAT_MAX) l.splice(0, l.length - CHAT_MAX); chatKeep(); if (chat.c === c) drawLog(); }
function chatSend(k, x, extra) {
  const c = chat.c, p = palOf(c); if (!p || Date.now() - chat.last < 300) return false; if (!palUp || !p.on) { toast(_('صديقك غير متصل الآن.')); return false; } chat.last = Date.now();
  const n = ++chat.n; if (k === 'v') palNet.say({ t: 'vox', c, n, ...extra }); else palNet.say({ t: 'say', c, n, k, x }); chatAdd(c, { m: 1, k, x, n }); return true;
}
function chatHear(m) {
  if (m.t === 'repd') return toast(_('وصل بلاغك، وحُظر هذا الصديق.'), 3000);
  if (m.t === 'said') { const o = chat.log[m.c]?.find(o => o.n === m.n); if (o) { if (m.x) o.x = String(m.x); if (m.why) { o.bad = 1; toast(m.why === 'mute' ? _('الكتابة والصوت متوقفان عندك لأيام بسبب بلاغات.') : m.why === 'off' ? _('صديقك لم يشغّل الكتابة والصوت بعد.') : m.why === 'away' ? _('صديقك غير متصل الآن.') : _('انقطع الاتصال. حاول مرة أخرى.'), 2800); } chatKeep(); if (chat.c === m.c) drawLog(); } return; }
  const p = palOf(m.c); if (!p?.ok) return; let o;
  if (m.t === 'vox') { if (!chatOk() || !/^audio\/(mp4|webm|ogg|aac)$/.test(m.m)) return; try { o = { m: 0, k: 'v', x: URL.createObjectURL(new Blob([Uint8Array.from(atob(m.d), q => q.charCodeAt(0))], { type: m.m })) }; } catch { return; } }
  else if (m.k === 't') { if (!chatOk() || typeof m.x !== 'string') return; o = { m: 0, k: 't', x: m.x.slice(0, 160) }; }
  else if (m.k === 'e' ? EMOTES[m.x] : m.k === 'a' && ACTS[m.x]) o = { m: 0, k: m.k, x: m.x }; else return;
  chatAdd(m.c, o); if (chat.c === m.c) return chatShow(o, 1);
  chat.un[m.c] = Math.min(99, (chat.un[m.c] || 0) + 1); chatKeep(); palDraw(); if (mode !== 'play') { sfx.star(); toast(_('رسالة من: {0}', palName(p)), 2400); }
}
// تظهر الرسالة على الشخصيات أيضًا: الحركة تُمثَّل، والتعبير يطير فوق صاحبه
function chatShow(o, who) {
  const d = chat.duo; if (!d) return; if (o.k === 'a') return d.play(ACTS[o.x], who); const x = who ? 112 : -112;
  if (o.k === 'e') { const k = EMOTES[o.x]; d.play(k === 'kiss' ? 'blow' : k, who); if (k !== 'dance' && k !== 'laugh') d.say(wrap(EMO[k]), x); k === 'zzz' ? snd('yawn', .45) || tone(260, 180, .5, 'sine', .08) : sfx.star(); } else { d.say(o.k === 'v' ? VOX_IC : '<b>…</b>', x); sfx.pop(); }
}

// ----- الشاشة -----
const VOX_IC = '<svg viewBox="0 0 24 24"><path d="M12 3a3 3 0 0 0-3 3v6a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3zM5 11.500a7 7 0 0 0 14 0M12 18.500V22" fill="none" stroke="currentColor" stroke-width="2.400" stroke-linecap="round"/></svg>';
function openChat(c) {
  const p = palOf(c); if (!p?.ok || !SERVER) return; audio(); chatIcons(); chat.c = c; const seen = chat.un[c]; delete chat.un[c]; chatKeep(); $('chat').hidden = false; $('cMenu').hidden = true; chat.duo?.stop();
  const me = pet(), a = me ? save.cur : palA(); chat.duo = new Duo($('cStage'), { a, w: me?.wear, g: me ? stageOf(me) : 2 }, { a: animal(p.a), g: 2 }, true); chat.a = p.a; drawChatHead(); drawLog(); drawBar(); palDraw();
  const l = chatLog(c).at(-1); if (seen && l && !l.m && l.k === 'a') setTimeout(() => { if (chat.c === c) chatShow(l, 1); }, 500); // آخر حركة فاتتني
}
function closeChat() { voxStop(false); chat.au?.pause(); chat.c = null; chat.duo?.stop(); chat.duo = null; $('chat').hidden = true; }
function chatDraw() { const p = chat.c && palOf(chat.c); if (!chat.c) return; if (!p?.ok) return closeChat(); if (p.a !== chat.a) return openChat(chat.c); drawChatHead(); }
function drawChatHead() { const p = palOf(chat.c), on = palUp && p.on; $('cName').textContent = palName(p); $('cOn').textContent = on ? _('متصل الآن') : _('غير متصل'); $('cOn').className = on ? 'on' : ''; }
function drawLog() {
  $('cLog').innerHTML = `<p class="cTip">${_('تحدث فقط مع أصدقاء تعرفهم، ولا ترسل رقم هاتفك ولا عنوانك ولا اسم مدرستك.')}</p>` + chatLog(chat.c).map((o, i) => { const c = `msg${o.m ? ' me' : ''}${o.bad ? ' bad' : ''}`; return o.k === 't' ? `<p class="${c}" dir="auto" style="margin-block:0">${safe(o.x)}</p>` : o.k === 'v' ? `<button class="${c}" data-v="${i}"><svg viewBox="0 0 24 24"><path d="M7 4l13 8-13 8z"/></svg>${_('رسالة صوتية')}</button>` : `<span class="${c} ic">${wrap(o.k === 'a' ? actIc(ACTS[o.x]) : EMO[EMOTES[o.x]])}</span>`; }).join(''); $('cLog').scrollTop = 1e6;
}
function drawBar() {
  if (!chat.c) return; if (!chat.on) { $('cBar').innerHTML = `<button class="btn go" data-r="on" style="width:100%">${_('شغّل الكتابة والصوت')}</button>`; return; }
  if (!chatOk()) { $('cBar').innerHTML = chat.age ? `<p class="cTip">${_('يمكنك أن ترسل الحركات والتعبيرات.')}</p>` : `<form data-f="age" class="age"><label for="cAge">${_('كم عمرك؟')}</label><input id="cAge" inputmode="numeric" maxlength="3" autocomplete="off"><button class="btn go">${_('تابع')}</button></form>`; return; }
  const r = chat.rec; if (r) { $('cBar').innerHTML = `<div class="rec"><button class="btn" data-r="no">${_('ألغِ')}</button><b id="cSec">${num(0)}</b><button class="btn go" data-r="yes">${_('أرسل')}</button></div>`; return; }
  $('cBar').innerHTML = `<form><button type="button" class="round" data-r="mic" aria-label="${_('سجّل رسالة صوتية')}">${VOX_IC}</button><input id="cIn" maxlength="160" autocomplete="off" dir="auto" enterkeyhint="send" placeholder="${_('اكتب رسالة')}" aria-label="${_('اكتب رسالة')}"><button class="round" aria-label="${_('أرسل')}"><svg viewBox="0 0 24 24"><path d="M12 20V5M5 11l7-7 7 7"/></svg></button></form>`;
}
$('cBar').addEventListener('submit', e => {
  e.preventDefault(); audio();
  if (e.target.dataset.f === 'age') { const n = +digits($('cAge').value); if (!Number.isInteger(n) || n < 1 || n > 120) return; chat.age = n < 13 ? 'k' : 't'; return chatSet(true); }
  const x = $('cIn').value.trim(); if (x && chatSend('t', x)) { $('cIn').value = ''; chatShow({ k: 't' }, 0); }
});
$('cBar').addEventListener('click', e => { const k = e.target.closest('[data-r]')?.dataset.r; if (k === 'on') chatSet(true); if (k === 'mic') voxStart(); if (k === 'yes') voxStop(true); if (k === 'no') voxStop(false); });
const chatIcons = () => { $('cActs').innerHTML = ACTS.map((k, i) => `<button data-act="${i}">${wrap(actIc(k))}<span>${ACT_NAME()[k]}</span></button>`).join(''); $('cEmos').innerHTML = EMOTES.map((k, i) => `<button data-e="${i}">${wrap(EMO[k])}</button>`).join(''); };
$('cActs').onclick = e => { const b = e.target.closest('button'); if (!b || chat.duo?.act) return; audio(); const x = +b.dataset.act; if (chatSend('a', x)) chatShow({ k: 'a', x }, 0); };
$('cEmos').onclick = e => { const b = e.target.closest('button'); if (!b) return; audio(); const x = +b.dataset.e; if (chatSend('e', x)) chatShow({ k: 'e', x }, 0); };
$('cLog').onclick = e => { const b = e.target.closest('[data-v]'); if (!b) return; chat.au?.pause(); chat.au = new Audio(chatLog(chat.c)[+b.dataset.v].x); chat.au.play().catch(() => toast(_('انقطع الاتصال. حاول مرة أخرى.'))); };
$('cX').onclick = () => { sfx.pop(); closeChat(); };
$('cMore').onclick = () => { sfx.pop(); const m = $('cMenu'); m.hidden = !m.hidden; m.innerHTML = (chatOk() ? `<button data-m="off">${_('أوقف الكتابة والصوت')}</button>` : '') + `<button data-m="clear">${_('امسح الرسائل')}</button><button data-m="block">${_('احظر هذا الصديق')}</button><button data-m="rep">${_('أبلغ عن هذا الصديق')}</button>`; };
const REP = () => [_('كلام مسيء'), _('إزعاج'), _('طلب رقمي أو عنواني أو صورتي'), _('شيء آخر')]; // ترتيبها هو رقم السبب في الخادم
$('cMenu').onclick = e => { const k = e.target.closest('button')?.dataset.m, c = chat.c; if (!k) return; sfx.pop();
  if (k === 'rep') { $('cMenu').innerHTML = `<b>${_('ما المشكلة؟')}</b><small>${_('تُرسل آخر رسائله المكتوبة مع البلاغ، ثم يُحظر.')}</small>` + REP().map((t, i) => `<button data-m="r${i}">${t}</button>`).join(''); return; }
  if (/^r\d$/.test(k)) { if (!palUp) return toast(_('انقطع الاتصال. حاول مرة أخرى.')); palNet.say({ t: 'rep', c, why: +k[1], x: chatLog(c).filter(o => !o.m && o.k === 't').slice(-5).map(o => o.x) }); }
  $('cMenu').hidden = true; if (k === 'off') chatSet(false); if (k === 'clear') { chat.log[c] = []; chatKeep(); drawLog(); } if (k === 'block') palNet?.say({ t: 'del', c }); };

// ----- الصوت: ضغطة تبدأ التسجيل، ثم «أرسل» أو «ألغِ». الحد ١٥ ثانية -----
async function voxStart() {
  if (chat.rec) return; const c = chat.c, p = palOf(c); if (!palUp || !p?.on) return toast(_('صديقك غير متصل الآن.')); const type = window.MediaRecorder && VOX_TYPES.find(t => MediaRecorder.isTypeSupported(t)); let s;
  try { if (!type) throw 0; sound.mic = true; soundMode(); s = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true, channelCount: 1 } }); } catch { return toast(_('لم نستطع تشغيل الميكروفون. اسمح به من إعدادات المتصفح أو الهاتف.'), 3600); } finally { sound.mic = false; }
  if (chat.c !== c || chat.rec) return s.getTracks().forEach(t => t.stop()); const parts = [], r = new MediaRecorder(s, { mimeType: type, audioBitsPerSecond: 24000 }), t0 = Date.now(), me = chat.rec = { r, s, send: false };
  r.ondataavailable = e => { if (e.data.size) parts.push(e.data); }; r.onstop = async () => {
    s.getTracks().forEach(t => t.stop()); clearInterval(me.tick); if (chat.rec === me) { chat.rec = null; drawBar(); } if (!me.send || chat.c !== c || Date.now() - t0 < 500) return; const b = new Blob(parts, { type: type.split(';')[0] }), f = new FileReader();
    f.onload = () => { const d = f.result.split(',')[1]; if (d && d.length <= 400000 && chatSend('v', URL.createObjectURL(b), { m: b.type, d })) chatShow({ k: 'v' }, 0); }; f.readAsDataURL(b);
  };
  me.tick = setInterval(() => { const q = (Date.now() - t0) / 1000 | 0; if ($('cSec')) $('cSec').textContent = num(q); if (q >= VOX_SEC) voxStop(true); }, 250); r.start(); drawBar();
}
function voxStop(send) { const m = chat.rec; if (!m || m.r.state === 'inactive') return; m.send = send; m.r.stop(); }
document.addEventListener('visibilitychange', () => { if (document.hidden) voxStop(false); });
