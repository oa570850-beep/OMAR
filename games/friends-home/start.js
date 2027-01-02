// ===== الواجهة الرئيسية: أول ما يراه اللاعب، ومنها يختار أين يذهب. وفي أول مرة يكتب لقبه وعمره =====
// me0: {n: اللقب، y: سنة الميلاد التقريبية}. يُحفظ على الجهاز وحده ولا يدخل في نسخة الحساب
// العمر لا يخرج من الجهاز أبدًا. واللقب يراه الأصدقاء المقبولون وحدهم، ولمن عمره ١٣ فما فوق (palMe)
const ME_KEY = 'friends-home-me', cleanName = s => String(s).replace(/[\p{C}<>]/gu, ' ').replace(/\s+/g, ' ').trim().slice(0, 14);
const nameSay = n => nameBad(n) === 'bad' ? _('هذا الاسم غير مناسب. اختر اسمًا آخر.') : _('لا تكتب رقم هاتف أو رابطًا في الاسم.'); // الفحص في names.js، ويعيده الخادم
let me0 = null, mePic = 0;
try { const m = JSON.parse(localStorage.getItem(ME_KEY)); if (m && cleanName(m.n) && Number.isInteger(m.y)) me0 = { n: cleanName(m.n), y: m.y }; } catch { }
const meAge = () => me0 ? clamp(new Date().getFullYear() - me0.y, 1, 120) : 0, meTeen = () => meAge() >= 13;
const meKeep = () => { try { if (me0) localStorage.setItem(ME_KEY, JSON.stringify(me0)); else localStorage.removeItem(ME_KEY); } catch { } };
const palMe = () => ({ t: 'me', a: palA(), chat: chatOk(), msg: chat.on, n: meTeen() && !nameBad(me0.n) ? me0.n : '' });
function meGate() { const a = me0 ? meTeen() ? 't' : 'k' : ''; if (a && chat.age !== a) { chat.age = a; chatKeep(); } } // الصوت من ١٣ سنة
function meForget() { me0 = null; meKeep(); chat.age = ''; chatKeep(); }

const startUp = () => !$('start').hidden;
function openStart() { if (busy) return; closeNet(); $('net').hidden = $('sets').hidden = true; $('start').hidden = false; $('stForm').hidden = !!me0; $('stMenu').hidden = !me0; drawStart(); }
function drawStart() {
  if (me0) $('stHi').textContent = _('أهلًا {0}!', me0.n); $('stGo').textContent = _('العب'); document.querySelector('.stLob').hidden = !SERVER;
  const own = Object.keys(save.pets), l = [...new Set([save.cur, ...own, 'panda', 'rabbit', 'fox', 'cow', 'chick', 'penguin', 'lion'])].filter(Boolean).slice(0, 7), at = [3, 1, 5, 0, 6, 2, 4]; const row = []; l.forEach((id, i) => { row[at[i]] = id; });
  $('stCast').innerHTML = row.filter(Boolean).map((id, i) => `<div style="--i:${i}">${save.pets[id] ? petSvg(id, { ...save.pets[id], mud: [0, 0, 0, 0, 0] }) : face(id)}</div>`).join(''); startPic();
}
function startPic() { // الخلفية من رسّام الألعاب نفسه
  if (G || mode !== 'off') return; const e = $('stCv'); resize(); e.width = cv.width; e.height = cv.height; try { g.save(); drawBack(MAPS[0], 260, VH * (VW > VH ? .62 : .5), 0); g.restore(); e.getContext('2d').drawImage(cv, 0, 0); g.clearRect(0, 0, VW, VH); } catch { }
}
addEventListener('resize', () => { if (startUp()) { clearTimeout(mePic); mePic = setTimeout(startPic, 120); } });
$('stForm').onsubmit = e => {
  e.preventDefault(); audio(); const n = cleanName($('meN').value), a = +digits($('meA').value); if ([...n].length < 2) return toast(_('اكتب اسمًا من حرفين على الأقل.')); if (nameBad(n)) return toast(nameSay(n), 2600); if (!Number.isInteger(a) || a < 2 || a > 120) return toast(_('اكتب عمرك بالأرقام.'));
  me0 = { n, y: new Date().getFullYear() - a }; meKeep(); meGate(); palNet?.say(palMe()); document.activeElement?.blur(); sfx.friend(); openStart();
};
$('stMenu').onclick = e => {
  const b = e.target.closest('button'), k = b?.dataset.m; if (!k) return; if (k === 'pals') return openPals(); if (k === 'lobby') return openLobby(); if (k === 'acc') return openAcc(); if (k === 'sets') return openSet(); audio(); sfx.pop(); if (k === 'name') return openMe();
  if (k === 'games') return openNet(); if (k === 'shop' && !save.cur) return toast(_('خذ حيوانًا إلى البيت أولًا.')); go(k === 'play' ? save.cur ? 'home' : 'street' : k);
};
$('stLang').onclick = () => openLangs();
// تغيير اللقب. العمر لا يتغير بعد حفظه، حتى لا يفتح الطفل المحادثة بنفسه
function openMe() { if (!me0) return openStart(); $('meEd').value = me0.n; $('meDlg').hidden = false; }
$('meForm').onsubmit = e => { e.preventDefault(); const n = cleanName($('meEd').value); if ([...n].length < 2) return toast(_('اكتب اسمًا من حرفين على الأقل.')); if (nameBad(n)) return toast(nameSay(n), 2600); me0.n = n; meKeep(); palNet?.say(palMe()); sfx.pop(); $('meDlg').hidden = true; if (startUp()) drawStart(); if (!$('sets').hidden) drawSet(); };
$('meDlg').onclick = e => { if (e.target === $('meDlg')) $('meDlg').hidden = true; };
meGate();
