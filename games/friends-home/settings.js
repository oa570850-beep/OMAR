// ===== الإعدادات: اللغة والصوت والسرعة والحركة والبدء من جديد =====
// لإضافة خيار: ضع قيمته في save.set هنا، وطبّقها في applySet، وأضف سطره في drawSet
const SPEEDS = [[.45, .8], [.28, .55], [.18, .38]]; // [pace، night] للسرعات: هادئة وعادية وسريعة
let asking = false;
// سؤال للكبار قبل إيقاف الرسائل أو تشغيلها: ضرب لا يعرفه الطفل الصغير. بعد ثلاث إجابات خاطئة ننتظر دقيقة. لا يُحفظ شيء ولا يُرسل
let gate = null, gateBad = 0, gateWait = 0;
function gateOpen() { if (Date.now() < gateWait) return toast(_('محاولات كثيرة. انتظر دقيقة.'), 2600); gate = [int(rnd(12, 20), 12, 19), int(rnd(6, 10), 6, 9)]; drawSet(); }
function gateTry() {
  if (+digits($('gIn').value) === gate[0] * gate[1]) { gate = null; gateBad = 0; chatSet(!chat.on); sfx.star(); return drawSet(); }
  if (++gateBad >= 3) { gateBad = 0; gateWait = Date.now() + 60000; gate = null; toast(_('محاولات كثيرة. انتظر دقيقة.'), 2600); return drawSet(); } toast(_('الجواب غير صحيح.')); gateOpen();
}
function applySet() {
  const s = save.set = { vol: 1, music: true, speed: 1, calm: false, ...save.set }; [pace, night] = SPEEDS[s.speed] || SPEEDS[1];
  calm = s.calm || matchMedia('(prefers-reduced-motion:reduce)').matches; document.documentElement.classList.toggle('calm', calm);
}
const LINE = { chat: '<path d="M4 5h16v11H11l-5 4v-4H4zM8.500 10.500h.01M12 10.500h.01M15.500 10.500h.01"/>', home: '<path d="M3 11.500L12 4l9 7.500M6 10v10h12V10M10 20v-6h4v6"/>', pad: '<path d="M7 7h10a5 5 0 0 1 0 10q-2 0-3.500-2h-3Q9 17 7 17A5 5 0 0 1 7 7M7.500 10.200v3.600M5.700 12h3.600M16 12h.01"/>', note: '<path d="M9 18V5l11-2v13"/><circle cx="6.500" cy="18" r="2.500"/><circle cx="17.500" cy="16" r="2.500"/>', user: '<circle cx="12" cy="8" r="4.500"/><path d="M3.500 21q0-7 8.500-7t8.500 7"/>', globe: '<path d="M12 3a9 9 0 1 0 0 18a9 9 0 0 0 0-18M3 12h18M12 3c-5 5-5 13 0 18c5-5 5-13 0-18"/>', sound: '<path d="M4 9.500v5h3.500L12 18V6L7.5 9.500z" fill="currentColor"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11"/>', speed: '<path d="M4 17a9 9 0 1 1 16 0M12 14l4-5"/>', calm: '<path d="M3 9q4.500-5 9 0t9 0M3 15q4.500-5 9 0t9 0"/>', again: '<path d="M5 12a7 7 0 1 0 2.500-5.400M8 2.500V7H3.500"/>', bin: '<path d="M4 7h16M9 7V4h6v3M6.500 7l1 13h9l1-13M10 11v5M14 11v5"/>', lock: '<path d="M6 11h12v9H6zM8.500 11V8a3.500 3.500 0 0 1 7 0v3"/>' };
const setIc = k => `<svg viewBox="0 0 24 24">${LINE[k]}</svg>`;
function drawSet() {
  const s = save.set, sw = (k, ic, name, on) => `<button class="sRow" data-s="${k}" role="switch" aria-checked="${on}">${setIc(ic)}<b>${name}</b><i class="sw"></i></button>`;
  if (gate) return void ($('sBody').innerHTML = `<p><b>${_('للكبار فقط')}</b><br>${_('كم يساوي {0} × {1}؟', num(gate[0]), num(gate[1]))}</p><form class="nJoin" id="gForm"><input id="gIn" inputmode="numeric" maxlength="4" autocomplete="off" aria-label="${_('للكبار فقط')}"><button class="btn go">${_('تابع')}</button></form><button class="sRow" data-s="nogate"><b>${_('رجوع')}</b></button>`);
  $('sBody').innerHTML = asking ? `<p>${_('سيُحذف كل شيء: الحيوانات والنقاط والمراحل والأصدقاء. هل أنت متأكد؟')}</p><button class="big" data-s="keep">${_('لا، أبقِ كل شيء')}</button><button class="sRow warn" data-s="wipe">${setIc('again')}<b>${_('نعم، احذف كل شيء')}</b></button>`
    : `<button class="sRow" data-s="main">${setIc('home')}<b>${_('الواجهة الرئيسية')}</b></button>${me0 ? `<button class="sRow" data-s="me">${setIc('user')}<b>${_('اسم المستخدم')}</b><span>${safe(me0.n)}</span></button>` : ''}<button class="sRow" data-s="pads">${setIc('pad')}<b>${_('أزرار اللعب')}</b></button><button class="sRow" data-s="acc">${setIc('user')}<b>${_('الحساب')}</b><span>${acc ? ACC_NAME[acc.p] || _('رمز') : _('غير مرتبط')}</span></button><button class="sRow" data-s="lang">${setIc('globe')}<b>${_('اللغة')}</b><span>${LANGS[lang]}</span></button>` + sw('sound', 'sound', _('الصوت'), save.sound) + sw('music', 'note', _('الموسيقى'), save.sound && s.music)
      + `<label class="sRow ${save.sound ? '' : 'off'}">${setIc('sound')}<b>${_('مستوى الصوت')}</b><input id="sVol" type="range" min="1" max="10" value="${Math.round(s.vol * 10)}" ${save.sound ? '' : 'disabled'}></label>`
      + `<div class="sRow sSpeed">${setIc('speed')}<b>${_('سرعة اللعبة')}</b><div>${[_('هادئة'), _('عادية'), _('سريعة')].map((n, i) => `<button data-speed="${i}" aria-pressed="${i === s.speed}">${n}</button>`).join('')}</div></div>` + sw('calm', 'calm', _('تقليل الحركة'), s.calm) + (SERVER ? sw('msg', 'chat', _('الرسائل مع الأصدقاء'), chat.on) : '')
      + (SERVER ? `<a class="sRow" href="${SERVER}/privacy" target="_blank" rel="noopener">${setIc('lock')}<b>${_('سياسة الخصوصية')}</b></a>` : '') + `<button class="sRow warn" data-s="reset">${setIc('again')}<b>${_('ابدأ من جديد')}</b></button><button class="sRow warn" data-s="del">${setIc('bin')}<b>${_('حذف الحساب')}</b></button>`;
}
function openSet() { if (busy) return; audio(); sfx.pop(); asking = false; gate = null; drawSet(); $('sets').hidden = false; }
$('bSet').onclick = openSet; $('sX').onclick = () => { sfx.pop(); $('sets').hidden = true; if (view === 'home') drawHome(); };
$('sBody').addEventListener('input', e => { if (e.target.id === 'sVol') { save.set.vol = e.target.value / 10; store(); } });
$('sBody').addEventListener('change', e => { if (e.target.id === 'sVol') { audio(); sfx.star(); } });
$('sBody').addEventListener('submit', e => { e.preventDefault(); if (gate) gateTry(); });
$('sBody').onclick = e => {
  const b = e.target.closest('button'); if (!b) return; const k = b.dataset.s, s = save.set; audio(); if (k === 'msg') { sfx.pop(); return gateOpen(); } if (k === 'nogate') { gate = null; sfx.pop(); return drawSet(); } if (gate) return;
  if (k === 'main') return openStart(); if (k === 'me') return openMe(); if (k === 'pads') return void openPads(); if (k === 'lang') return openLangs(); if (k === 'del') { $('sets').hidden = true; return accDel(); } if (k === 'acc') { $('sets').hidden = true; return openAcc(); }
  if (b.dataset.speed) s.speed = +b.dataset.speed; if (k === 'sound') save.sound = !save.sound; if (k === 'music') { s.music = !(save.sound && s.music); if (s.music) save.sound = true; } if (k === 'calm') s.calm = !s.calm; if (k === 'reset') asking = true; if (k === 'keep') asking = false;
  if (k === 'wipe') { if (save.pal && !palNet) return toast(_('انقطع الاتصال. حاول مرة أخرى.')); palWipe(); if (acc) accOut(); const keep = { sound: save.sound, set: s }; for (const x in save) delete save[x]; Object.assign(save, NEW(), keep); asking = false; streetId = null; $('pts').textContent = num(0); store(); $('sets').hidden = true; meForget(); go('street'); return openStart(); }
  applySet(); store(); sfx.pop(); drawSet();
};
