// ===== المحادثة بين صديقين: حركات وتعبيرات وعبارات جاهزة للجميع، ورسائل صوتية من ١٣ سنة =====
// لا كتابة حرة: يُرسل رقم العبارة وحده، والخادم يرفض كل ما ليس رقمًا في القائمة. «الرسائل مع الأصدقاء» في الإعدادات توقف كل ذلك، وخلفها سؤال للكبار
// تعمل مع الخادم وحده، وهو يمرّر الرسائل ولا يحفظها. العبارات تبقى على هذا الجهاز، والصوت يُحذف عند إغلاق اللعبة
// في نسخة المتجر (window.STORE) لا يعمل الصوت إلا لمن كتب عند البدء أن عمره ١٣ سنة فما فوق. لا يخرج العمر من الجهاز
// chat: {on: الرسائل والصوت يعملان، age: k أقل من ١٣، t أكبر، log: {رمز الصديق: [{m: أنا، k: p أو e أو a أو v، x، n، bad}]}، un: {رمز الصديق: لم يُقرأ}}
// الترتيب هو رقم العبارة في الخادم: لا تغيّره، وزد في الآخر فقط، ومعه RULES.phrases
const PHRASES = () => [_('مرحبًا!'), _('كيف حالك؟'), _('أنا بخير'), _('هيا نلعب!'), _('هل تريد اللعب؟'), _('نعم'), _('لا، شكرًا'), _('انتظرني قليلًا'), _('أنا جاهز!'), _('أحسنت!'), _('لعبة رائعة!'), _('مرة أخرى؟'), _('حظًا سعيدًا!'), _('شكرًا لك'), _('عذرًا'), _('تعال إلى بيتي'), _('حيوانك جميل'), _('أنت صديق رائع'), _('عليّ أن أذهب الآن'), _('إلى اللقاء!')];
const LISTS = { p: Array(20).fill(1), e: EMOTES, a: ACTS };
const CHAT_KEY = 'friends-home-chat', CHAT_MAX = 60, VOX_SEC = 15, VOX_TYPES = ['audio/mp4', 'audio/webm;codecs=opus', 'audio/webm', 'audio/ogg;codecs=opus'];
const chat = { on: true, age: '', log: {}, un: {}, c: null, duo: null, n: Date.now() % 1e9, rec: null, au: null, last: 0 };
try { const s = JSON.parse(localStorage.getItem(CHAT_KEY)); if (s) { chat.on = s.on !== false; if (s.age === 'k' || s.age === 't') chat.age = s.age; for (const c in s.log) if (isPal(c) && Array.isArray(s.log[c])) chat.log[c] = s.log[c].filter(o => o && 'pea'.includes(o.k) && Number.isInteger(o.x) && LISTS[o.k][o.x]).slice(-CHAT_MAX); for (const c in s.un) if (isPal(c)) chat.un[c] = int(s.un[c], 0, 99); } } catch { }
const chatKeep = () => { try { localStorage.setItem(CHAT_KEY, JSON.stringify({ on: chat.on, age: chat.age, un: chat.un, log: Object.fromEntries(Object.entries(chat.log).map(([c, l]) => [c, l.filter(o => o.k !== 'v')])) })); } catch { } };
const chatNew = () => Object.values(chat.un).reduce((a, b) => a + b, 0), chatLog = c => chat.log[c] ||= [];
function chatForget(c) { if (c) { delete chat.log[c]; delete chat.un[c]; if (chat.c === c) closeChat(); } else { chat.log = {}; chat.un = {}; closeChat(); } chatKeep(); }
const chatOk = () => chat.on && (chat.age === 't' || (!window.STORE && chat.age !== 'k'));
const msgLook = () => document.documentElement.classList.toggle('noMsg', !chat.on); msgLook(); // يُخفي التعبيرات والحركات في البيوت واللوبي أيضًا
const chatSet = on => { chat.on = on; chatKeep(); msgLook(); if (!on) voxStop(false); palNet?.say(palMe()); drawBar(); };

// ----- الإرسال والاستقبال -----
function chatAdd(c, o) { const l = chatLog(c); l.push(o); if (l.length > CHAT_MAX) l.splice(0, l.length - CHAT_MAX); chatKeep(); if (chat.c === c) drawLog(); }
function chatSend(k, x, extra) {
  const c = chat.c, p = palOf(c); if (!p || !chat.on || Date.now() - chat.last < 300) return false; if (!palUp || !p.on) { toast(_('صديقك غير متصل الآن.')); return false; } chat.last = Date.now();
  const n = ++chat.n; if (k === 'v') palNet.say({ t: 'vox', c, n, ...extra }); else palNet.say({ t: 'say', c, n, k, x }); chatAdd(c, { m: 1, k, x, n }); return true;
}
function chatHear(m) {
  if (m.t === 'repd') return toast(_('وصل بلاغك، وحُظر هذا الصديق.'), 3000);
  if (m.t === 'said') { const o = chat.log[m.c]?.find(o => o.n === m.n); if (o) { if (m.why) { o.bad = 1; toast(m.why === 'mute' ? _('العبارات والصوت متوقفة عندك لأيام بسبب بلاغات.') : m.why === 'off' ? _('الصوت أو الرسائل متوقفة عند صديقك.') : m.why === 'away' ? _('صديقك غير متصل الآن.') : _('انقطع الاتصال. حاول مرة أخرى.'), 2800); } chatKeep(); if (chat.c === m.c) drawLog(); } return; }
  const p = palOf(m.c); if (!p?.ok || !chat.on) return; let o;
  if (m.t === 'vox') { if (!chatOk() || !/^audio\/(mp4|webm|ogg|aac)$/.test(m.m)) return; try { o = { m: 0, k: 'v', x: URL.createObjectURL(new Blob([Uint8Array.from(atob(m.d), q => q.charCodeAt(0))], { type: m.m })) }; } catch { return; } }
  else if (Number.isInteger(m.x) && Object.hasOwn(LISTS, m.k) && LISTS[m.k][m.x]) o = { m: 0, k: m.k, x: m.x }; else return;
  chatAdd(m.c, o); if (chat.c === m.c) return chatShow(o, 1);
  chat.un[m.c] = Math.min(99, (chat.un[m.c] || 0) + 1); chatKeep(); palDraw(); if (mode !== 'play') { sfx.star(); toast(_('رسالة من: {0}', palName(p)), 2400); }
}
// تظهر الرسالة على الشخصيات أيضًا: الحركة تُمثَّل، والتعبير يطير فوق صاحبه
function chatShow(o, who) {
  const d = chat.duo; if (!d) return; if (o.k === 'a') return d.play(ACTS[o.x], who); const x = who ? 112 : -112;
  if (o.k === 'e') { const k = EMOTES[o.x]; d.play({ kiss: 'blow', star: 'wow', like: 'hello', flower: 'heart', cake: 'laugh' }[k] || k, who); if (k !== 'dance' && k !== 'laugh') d.say(wrap(EMO[k]), x); k === 'zzz' ? snd('yawn', .45) || tone(260, 180, .5, 'sine', .08) : sfx.star(); } else { d.say(o.k === 'v' ? VOX_IC : '<b>…</b>', x); sfx.pop(); }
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
  $('cLog').innerHTML = `<p class="cTip">${_('تحدث فقط مع أصدقاء تعرفهم، ولا ترسل رقم هاتفك ولا عنوانك ولا اسم مدرستك.')}</p>` + chatLog(chat.c).map((o, i) => { const c = `msg${o.m ? ' me' : ''}${o.bad ? ' bad' : ''}`; return o.k === 'p' ? `<p class="${c}" style="margin-block:0">${PHRASES()[o.x]}</p>` : o.k === 'v' ? `<button class="${c}" data-v="${i}"><svg viewBox="0 0 24 24"><path d="M7 4l13 8-13 8z"/></svg>${_('رسالة صوتية')}</button>` : `<span class="${c} ic">${wrap(o.k === 'a' ? actIc(ACTS[o.x]) : EMO[EMOTES[o.x]])}</span>`; }).join(''); $('cLog').scrollTop = 1e6;
}
// لا يوجد مكان للكتابة: عبارات جاهزة يُرسل رقمها وحده، فيقرؤها كل صديق بلغته. والصوت من ١٣ سنة
function drawBar() {
  if (!chat.c) return; if (!chat.on) { $('cBar').innerHTML = `<p class="cTip">${_('الرسائل متوقفة. يشغّلها شخص بالغ من الإعدادات.')}</p>`; return; }
  const r = chat.rec; if (r) { $('cBar').innerHTML = `<div class="rec"><button class="btn" data-r="no">${_('ألغِ')}</button><b id="cSec">${num(0)}</b><button class="btn go" data-r="yes">${_('أرسل')}</button></div>`; return; }
  $('cBar').innerHTML = (chatOk() ? `<button class="round" data-r="mic" aria-label="${_('سجّل رسالة صوتية')}">${VOX_IC}</button>` : '') + `<div id="cSay">${PHRASES().map((t, i) => `<button data-say="${i}">${t}</button>`).join('')}</div>`;
}
$('cBar').addEventListener('click', e => { const b = e.target.closest('[data-r],[data-say]'), k = b?.dataset.r; if (b?.dataset.say) { audio(); const x = +b.dataset.say; if (chatSend('p', x)) chatShow({ k: 'p', x }, 0); } if (k === 'mic') voxStart(); if (k === 'yes') voxStop(true); if (k === 'no') voxStop(false); });
const chatIcons = () => { $('cActs').innerHTML = ACTS.map((k, i) => `<button data-act="${i}">${wrap(actIc(k))}<span>${ACT_NAME()[k]}</span></button>`).join(''); $('cEmos').innerHTML = EMOTES.map((k, i) => `<button data-e="${i}">${wrap(EMO[k])}</button>`).join(''); };
$('cActs').onclick = e => { const b = e.target.closest('button'); if (!b || chat.duo?.act) return; audio(); const x = +b.dataset.act; if (chatSend('a', x)) chatShow({ k: 'a', x }, 0); };
$('cEmos').onclick = e => { const b = e.target.closest('button'); if (!b) return; audio(); const x = +b.dataset.e; if (chatSend('e', x)) chatShow({ k: 'e', x }, 0); };
$('cLog').onclick = e => { const b = e.target.closest('[data-v]'); if (!b) return; chat.au?.pause(); chat.au = new Audio(chatLog(chat.c)[+b.dataset.v].x); chat.au.play().catch(() => toast(_('انقطع الاتصال. حاول مرة أخرى.'))); };
$('cX').onclick = () => { sfx.pop(); closeChat(); };
$('cMore').onclick = () => { sfx.pop(); const m = $('cMenu'); m.hidden = !m.hidden; m.innerHTML = `<button data-m="clear">${_('امسح الرسائل')}</button><button data-m="block">${_('احظر هذا الصديق')}</button><button data-m="rep">${_('أبلغ عن هذا الصديق')}</button>`; };
const REP = () => [_('كلام مسيء'), _('إزعاج'), _('طلب رقمي أو عنواني أو صورتي'), _('شيء آخر')]; // ترتيبها هو رقم السبب في الخادم
$('cMenu').onclick = e => { const k = e.target.closest('button')?.dataset.m, c = chat.c; if (!k) return; sfx.pop();
  if (k === 'rep') { $('cMenu').innerHTML = `<b>${_('ما المشكلة؟')}</b><small>${_('يصل البلاغ إلى صاحب اللعبة، ثم يُحظر هذا الصديق.')}</small>` + REP().map((t, i) => `<button data-m="r${i}">${t}</button>`).join(''); return; }
  if (/^r\d$/.test(k)) { palReport(c, +k[1]); }
  $('cMenu').hidden = true; if (k === 'clear') { chat.log[c] = []; chatKeep(); drawLog(); } if (k === 'block') palBlock(c); };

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
