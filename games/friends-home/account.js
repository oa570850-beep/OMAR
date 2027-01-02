// ===== الحساب: ربط اللعبة بحساب غوغل أو آبل أو فيسبوك، أو برمز استرجاع بلا حساب، فيعود كل شيء بعد حذف اللعبة =====
// لمن كتب أن عمره ١٣ سنة فما فوق (accOk): تقدّم من هو أصغر يبقى على جهازه ولا يُرفع. ومن ربط من قبل يبقى له الخروج والحذف
// يحتاج إلى الخادم (HOST في online.js). لا يُطلب اسم اللاعب ولا بريده، ويُحفظ في الخادم التقدّم وحده
// acc: {p: الطريقة، tok: مفتاح الدخول، rev: رقم آخر نسخة، at: وقتها، code: رمز الاسترجاع، dirty: تغيّر لم يُرفع بعد}
const ACC_KEY = 'friends-home-acc', ACC_NAME = { google: 'Google', apple: 'Apple', facebook: 'Facebook' };
let acc = null, accView = '', accT = 0, accWays = null, accCloud = null, accBusy = false;
try { acc = JSON.parse(localStorage.getItem(ACC_KEY)); if (!acc?.tok) acc = null; } catch { }
const accOk = () => meTeen(), accNo = () => _('ربط الحساب لمن عمره ١٣ سنة فما فوق. تقدّمك محفوظ على هذا الجهاز.');
const accKeep = () => { try { if (acc) localStorage.setItem(ACC_KEY, JSON.stringify(acc)); else localStorage.removeItem(ACC_KEY); } catch { } };
const accApi = async (path, { method = 'GET', body, tok = acc?.tok } = {}) => {
  const r = await fetch(`${SERVER}/acc/${path}`, { method, headers: { ...(tok ? { authorization: 'Bearer ' + tok } : {}), ...(body ? { 'content-type': 'application/json' } : {}) }, body: body && JSON.stringify(body) });
  const o = await r.json().catch(() => ({})); if (!r.ok) throw Object.assign(Error(o.error || 'net'), { status: r.status, body: o }); return o;
};
const sizeOf = d => _('الحيوانات: {0}، النقاط: {1}، المراحل: {2}', num(Object.keys(d?.pets || {}).length), num(d?.pts || 0), num(Object.keys(d?.lv || {}).length));
const isEmpty = d => !Object.keys(d?.pets || {}).length && !Object.keys(d?.lv || {}).length && !d?.pts;

// ----- الرفع: بعد كل تغيير بثوانٍ، وعند الخروج من التطبيق -----
function accTouch() { if (!acc) return; if (!acc.dirty) { acc.dirty = true; accKeep(); } accT ||= setTimeout(accUp, 8000); }
async function accUp(force) {
  clearTimeout(accT); accT = 0; if (!acc || !accOk() || !SERVER || accBusy || (!acc.dirty && !force)) return true; const a = acc; accBusy = true; a.dirty = false;
  try { const r = await accApi('save', { method: 'PUT', body: { rev: a.rev || 0, data: save } }); a.rev = r.rev; a.at = r.at; accKeep(); return true; }
  catch (e) { a.dirty = true; if (e.status === 401) accOut(); else if (e.status === 409) accAsk(e.body); else accT = setTimeout(accUp, 60000); accKeep(); return false; } // ٤٠٩: لُعب على جهاز آخر بعد آخر رفع
  finally { accBusy = false; if (!$('acc').hidden && accView === 'on') drawAcc(); }
}
// ----- النزول: عند الربط وعند فتح اللعبة -----
async function accDown(linking) {
  if (!acc || !accOk() || !SERVER) return; let c; try { c = await accApi('save'); } catch (e) { if (e.status === 401) accOut(); return; }
  if (!c.data) { acc.rev = c.rev || 0; return accUp(true); } if (!linking && c.rev === acc.rev) { if (acc.dirty) accUp(); return; }
  if (isEmpty(save) || (!linking && !acc.dirty)) return accTake(c); accAsk(c);
}
function accTake(c) { palStop(); const sound = save.sound, set = save.set; for (const k in save) delete save[k]; Object.assign(save, NEW(), { sound, set }); adopt(c.data); applySet(); acc.rev = c.rev; acc.at = c.at; store(); acc.dirty = false; accKeep(); $('pts').textContent = num(save.pts); go(save.cur ? 'home' : 'street'); palStart(); sfx.friend(); toast(_('عاد كل شيء!'), 2600); }
function accAsk(c) { accCloud = c; accView = 'pick'; if (mode === 'off' && !busy && $('clinic').hidden) { $('acc').hidden = false; drawAcc(); } }
function accOut() { clearTimeout(accT); accT = 0; acc = null; accKeep(); if (!$('acc').hidden) { accView = 'off'; drawAcc(); } }

// ----- الدخول: يُفتح المتصفح، ثم يعود إلى التطبيق برمز لا ينفع إلا مع السر المحفوظ هنا -----
const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
const accWeb = SERVER === location.origin; // من الموقع: الدخول في الصفحة نفسها، ثم العودة إلى ‎/#login?s=…&c=…
async function accLogin(p) {
  if (!accOk()) return;
  const ver = rndHex(32), ch = hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(ver)));
  try { localStorage.setItem(ACC_KEY + '-go', JSON.stringify({ p, ver, at: Date.now() })); } catch { } if (accWeb) { store(); location.href = `${SERVER}/acc/start?p=${p}&ch=${ch}&web=1`; return; } accView = 'wait'; drawAcc(); window.open(`${SERVER}/acc/start?p=${p}&ch=${ch}`, '_blank');
}
async function accBack(url) { // com.hayawanatlatifa.game://login?s=…&c=…
  let go; try { go = JSON.parse(localStorage.getItem(ACC_KEY + '-go')); localStorage.removeItem(ACC_KEY + '-go'); } catch { } const q = new URLSearchParams(url.split('?')[1] || ''); if (!/(:\/\/|#)login\?/.test(url) || !go || Date.now() - go.at > 6e5 || !accOk()) return;
  try { const r = await accApi('finish', { method: 'POST', tok: '', body: { s: q.get('s'), c: q.get('c'), ver: go.ver } }); accLinked(go.p, r.tok); } catch { accFail(); }
}
function accFail(e) { accView = acc ? 'on' : 'off'; drawAcc(); toast(e?.message === 'none' ? _('لا يوجد تقدّم محفوظ بهذا الرمز.') : _('لم ينجح الربط. تأكد من الإنترنت ثم حاول مرة أخرى.'), 3000); }
function accLinked(p, tok, code) { acc = { p, tok, rev: 0, at: 0, code }; accKeep(); accView = code ? 'on' : 'done'; $('acc').hidden = false; drawAcc(); return accDown(true).then(() => { if (accView === 'on' || accView === 'done') drawAcc(); }); }
const newCode = () => [...crypto.getRandomValues(new Uint8Array(16))].map(b => 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'[b & 31]).join(''), fourBy = s => s.match(/.{1,4}/g).join('-');

// ----- الشاشة -----
const LOGO = {
  google: '<svg viewBox="0 0 48 48"><path fill="#4285F4" d="M45 24.500c0-1.600-.1-2.800-.4-4H24v7.400h12c-.3 2-1.600 5-4.600 7l7 5.400c4.200-3.900 6.600-9.600 6.600-15.800z"/><path fill="#34A853" d="M24 46c6 0 11-2 14.500-5.400l-7-5.400c-1.900 1.300-4.400 2.200-7.500 2.200-5.800 0-10.700-3.800-12.500-9.100l-7.200 5.600C7.900 41 15.300 46 24 46z"/><path fill="#FBBC05" d="M11.500 28.300a13.600 13.600 0 0 1 0-8.600l-7.200-5.600a22 22 0 0 0 0 19.800z"/><path fill="#EA4335" d="M24 10.600c4.100 0 6.900 1.800 8.500 3.300l6.200-6C35 4.300 30 2 24 2 15.300 2 7.900 7 4.300 14.100l7.200 5.600C13.300 14.400 18.200 10.600 24 10.600z"/></svg>',
  apple: '<svg viewBox="0 0 24 24"><path fill="currentColor" d="M16.400 12.600c0-2.300 1.900-3.400 2-3.500-1.100-1.600-2.800-1.800-3.400-1.800-1.400-.1-2.800.9-3.500.9s-1.800-.8-3-.8c-1.500 0-3 .9-3.800 2.300-1.600 2.800-.4 7 1.200 9.300.8 1.100 1.700 2.400 2.900 2.300 1.200 0 1.600-.7 3-.7s1.800.7 3 .7c1.300 0 2.100-1.100 2.800-2.200.9-1.300 1.300-2.500 1.300-2.600-.1 0-2.500-1-2.500-3.900zM14.100 5.700c.6-.8 1.100-1.900 1-2.900-.9 0-2.100.6-2.700 1.400-.6.7-1.100 1.800-1 2.800 1 .1 2.100-.5 2.700-1.300z"/></svg>',
  facebook: '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#1877F2"/><path fill="#fff" d="M15.700 15.200l.5-3.200H13.100v-2c0-.9.4-1.700 1.800-1.700h1.400V5.600s-1.300-.2-2.500-.2c-2.500 0-4.200 1.500-4.200 4.300V12H6.800v3.200h2.800V23h3.500v-7.800z"/></svg>',
  code: '<svg viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="2.400" stroke-linecap="round" stroke-linejoin="round"><circle cx="8" cy="14" r="5"/><path d="M12 10.500L20 3M16.500 6.500l3 3"/></g></svg>' };
const accB = (k, t, c = 'sRow') => `<button class="${c}" data-a="${k}">${t}</button>`;
function drawAcc() {
  const V = {
    off: () => !accOk() ? `<p>${accNo()}</p>` : `<p>${_('اربط اللعبة بحسابك، فيعود كل شيء إذا حذفتها أو غيّرت هاتفك.')}</p>${SERVER ? '' : `<p class="note">${_('الربط لم يُشغَّل بعد في هذه النسخة.')}</p>`}`
      + Object.keys(ACC_NAME).filter(k => !SERVER || accWays?.includes(k)).map(k => accB(k, `${LOGO[k]}<b>${_('المتابعة بحساب {0}', ACC_NAME[k])}</b>`)).join('') + accB('make', `${LOGO.code}<b>${_('رمز استرجاع بلا حساب')}</b>`) + accB('have', `${setIc('again')}<b>${_('عندي رمز استرجاع')}</b>`),
    wait: () => `<p>${_('أكمل الدخول في المتصفح، ثم ارجع إلى اللعبة.')}</p>` + accB('back', _('رجوع'), 'btn'),
    have: () => `<p>${_('اكتب رمز الاسترجاع:')}</p><input id="aIn" class="aCode" maxlength="24" autocapitalize="characters" autocomplete="off" placeholder="XXXX-XXXX-XXXX-XXXX" aria-label="${_('عندي رمز استرجاع')}">` + accB('use', _('أعد تقدّمي'), 'big') + accB('back', _('رجوع'), 'btn'),
    pick: () => `<h3>${_('وجدنا تقدّمين. أيهما تريد؟')}</h3><p>${_('الآخر سيُحذف.')}</p><button class="sRow aPick" data-a="cloud"><b>${_('المحفوظ في الحساب')}</b><span>${sizeOf(accCloud.data)}</span></button><button class="sRow aPick" data-a="mine"><b>${_('الذي على هذا الجهاز')}</b><span>${sizeOf(save)}</span></button>`,
    done: () => `<div class="aOn aDone"><span class="aTick">${LOGO[acc.p]}</span><h3>${_('تم الربط.')}</h3><p>${_('تقدّمك محفوظ الآن في حسابك. يعود كل شيء إذا حذفت اللعبة أو غيّرت هاتفك.')}</p></div>` + accB('back', _('حسنًا'), 'big'),
    on: () => `<div class="aOn"><span class="aTick">${LOGO[acc.p]}</span><b>${acc.p === 'code' ? _('تقدّمك محفوظ برمز') : _('مرتبط بحساب {0}', ACC_NAME[acc.p])}</b><small>${acc.at ? _('آخر حفظ: {0}', new Date(acc.at).toLocaleString(LOC, { dateStyle: 'medium', timeStyle: 'short' })) : _('جارٍ الاتصال…')}</small></div>`
      + (acc.code ? `<p>${_('اكتب هذا الرمز على ورقة. تحتاج إليه إذا حذفت اللعبة:')}</p><div class="nCode aCode">${fourBy(acc.code)}</div>` : '') + (accOk() ? accB('now', _('احفظ الآن'), 'big') : `<p>${accNo()}</p>`) + accB('out', _('تسجيل الخروج'), 'btn') + accB('others', _('أخرج الأجهزة الأخرى'), 'btn') + accB('del', `${setIc('bin')}<b>${_('حذف الحساب')}</b>`, 'sRow warn'),
    del: () => `<p>${_('سيُحذف حسابك وما حُفظ فيه، ورمزك وأصدقاؤك. يبقى تقدّمك على هذا الجهاز. هل أنت متأكد؟')}</p>` + accB('back', _('لا، أبقِ كل شيء'), 'big') + accB('delYes', `${setIc('bin')}<b>${_('نعم، احذف الحساب')}</b>`, 'sRow warn'),
    none: () => `<p>${_('لا يوجد حساب لحذفه. لم تربط اللعبة بحساب بعد.')}</p>` + accB('back', _('رجوع'), 'btn'),
  };
  $('aBody').innerHTML = V[accView]();
}
function openAcc() {
  if (busy) return; audio(); sfx.pop(); $('acc').hidden = false; if (accView !== 'pick' || !accCloud) accView = acc ? 'on' : 'off'; drawAcc();
  if (SERVER && !accWays) accApi('ways').then(r => { accWays = r.ways; if (accView === 'off') drawAcc(); }, () => { });
}
function accDel() { sfx.pop(); $('acc').hidden = false; accView = acc || save.pal?.reg ? 'del' : 'none'; drawAcc(); } // من الإعدادات
for (const b of document.querySelectorAll('.accBtn')) b.onclick = openAcc;
$('aX').onclick = () => { sfx.pop(); $('acc').hidden = true; if (view === 'home') drawHome(); };
$('aBody').onclick = async e => {
  const b = e.target.closest('button'); if (!b) return; const k = b.dataset.a; audio(); sfx.pop();
  if (k === 'back') { accView = acc ? 'on' : 'off'; return drawAcc(); }
  if (!accOk() && (ACC_NAME[k] || ['make', 'have', 'use', 'cloud', 'mine', 'now'].includes(k))) return toast(accNo(), 2600);
  if (ACC_NAME[k] || k === 'make' || k === 'have') { if (!SERVER) return toast(_('الربط لم يُشغَّل بعد في هذه النسخة.')); if (k === 'have') { accView = 'have'; return drawAcc(); } if (k !== 'make') return accLogin(k); const code = newCode(); try { const r = await accApi('code', { method: 'POST', tok: '', body: { code, make: true } }); return accLinked('code', r.tok, code); } catch (e) { return accFail(e); } }
  if (k === 'use') { const code = $('aIn').value.toUpperCase().replace(/[^A-Z2-9]/g, ''); if (code.length !== 16) return toast(_('الرمز ستة عشر حرفًا ورقمًا.')); try { const r = await accApi('code', { method: 'POST', tok: '', body: { code } }); return accLinked('code', r.tok, code); } catch (e) { return accFail(e); } }
  if (k === 'cloud') { $('acc').hidden = true; accView = 'on'; const c = accCloud; accCloud = null; return accTake(c); }
  if (k === 'mine') { acc.rev = accCloud.rev; accCloud = null; accView = 'done'; drawAcc(); return accUp(true); }
  if (k === 'now') { toast(await accUp(true) ? _('حُفظ تقدّمك.') : _('انقطع الاتصال. حاول مرة أخرى.')); return; }
  if (k === 'out') { if (acc.dirty && !await accUp()) return toast(_('انقطع الاتصال. حاول مرة أخرى.')); accApi('out', { method: 'POST' }).catch(() => { }); return accOut(); }
  if (k === 'others') { b.disabled = true; try { await accApi('others', { method: 'POST' }); toast(_('خرجت كل الأجهزة الأخرى من حسابك.'), 2600); } catch (e) { if (e.status === 401) accOut(); toast(_('انقطع الاتصال. حاول مرة أخرى.')); } b.disabled = false; return; } // لمن ضاع هاتفه أو دخل من جهاز غيره
  if (k === 'del') { accView = 'del'; return drawAcc(); }
  if (k === 'delYes') { b.disabled = true; try { if (save.pal?.reg && !palUp) throw 0; if (acc) await accApi('me', { method: 'DELETE' }).catch(e => { if (e.status !== 401) throw e; }); accOut(); if (save.pal) palWipe(); store(); accView = 'off'; drawAcc(); toast(_('حُذف حسابك.')); } catch { b.disabled = false; toast(_('انقطع الاتصال. حاول مرة أخرى.')); } }
};
document.addEventListener('visibilitychange', () => { if (document.hidden) accUp(); else if (mode === 'off' && !busy) accDown(); });
if (accWeb && location.hash.startsWith('#login?')) { const u = location.href; history.replaceState(null, '', '/'); setTimeout(() => accBack(u), 400); } else if (acc) setTimeout(accDown, 600);
