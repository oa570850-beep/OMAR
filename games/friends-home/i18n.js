// ===== اللغات =====
// العربية هي الأصل ومفتاح الترجمة، وملفات lang/*.js فيها ترجمة كل نص. النص بلا ترجمة يظهر بالإنجليزية ثم بالعربية
const LANG = { ar: {} };
const LANGS = { ar: 'العربية', en: 'English', tr: 'Türkçe', fr: 'Français', es: 'Español', de: 'Deutsch', pt: 'Português', it: 'Italiano', ru: 'Русский', fa: 'فارسی', ur: 'اردو', hi: 'हिन्दी', id: 'Indonesia', zh: '中文', ja: '日本語', ko: '한국어' };
const LKEY = 'friends-home-lang';
let lang = 'en', LOC = 'en';
const _ = (s, ...a) => (lang === 'ar' ? s : LANG[lang][s] ?? LANG.en?.[s] ?? s).replace(/\{(\d)\}/g, (m, i) => a[i]);
// صيغة المذكر والمؤنث في العربية وحدها، وبقية اللغات تترجم صيغة المذكر
const _g = (f, m, w, ...a) => f && lang === 'ar' ? _(w, ...a) : _(m, ...a);
const pickLang = () => { try { const s = localStorage.getItem(LKEY); if (LANGS[s]) return s; } catch { } for (const l of navigator.languages || []) { const k = l.toLowerCase().split('-')[0].replace(/^in$/, 'id'); if (LANGS[k]) return k; } return 'en'; };
// يُحمّل ملف اللغة عند الحاجة إليه فقط
const loadLang = async l => (l === 'ar' || l === 'en' || await loadFile('en'), loadFile(l));
const loadFile = l => LANG[l] ? Promise.resolve(true) : new Promise(done => { const s = document.createElement('script'); s.src = `lang/${l}.js`; s.onload = () => done(!!LANG[l]); s.onerror = () => done(false); document.head.append(s); });
const statics = [], ARA = /[\u0621-\u064a]/;
function setLang(l) {
  lang = l; LOC = { ar: 'ar-EG', fa: 'fa-IR', ur: 'en', hi: 'en' }[l] || l; const h = document.documentElement; h.lang = l; h.dir = ['ar', 'fa', 'ur'].includes(l) ? 'rtl' : 'ltr';
  if (!statics.length) { // نصوص الصفحة الثابتة تُحفظ بالعربية مرة واحدة ثم تُترجم في كل مرة
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); for (let n; (n = w.nextNode());) if (ARA.test(n.data) && !/SCRIPT|STYLE/.test(n.parentNode.tagName)) { const s = n.data.trim(); statics.push(() => { n.data = _(s); }); }
    for (const e of document.body.querySelectorAll('[aria-label],[placeholder]')) for (const k of ['aria-label', 'placeholder']) { const s = e.getAttribute(k); if (s && ARA.test(s)) statics.push(() => e.setAttribute(k, _(s))); }
    const own = (o, k) => { const s = o[k]; if (typeof s === 'string' && ARA.test(s)) statics.push(() => { o[k] = _(s); }); };
    for (const c of CAST) own(c, 'name'); for (const w of MAPS) own(w, 'name'); for (const g of GOODS) own(g, 'name'); for (const m of GAMES) { own(m, 'name'); own(m, 'how'); }
    for (const I of [...Object.values(ILL), ...CUTS, TEETH]) { for (const k of ['part', 'st', 'say', 'done']) own(I, k); for (const s of I.steps) for (const k of [1, 2, 4]) own(s, k); }
  }
  for (const f of statics) f(); document.title = _('الحيوانات اللطيفة'); fitLabels();
}
// تصغير الكلمة الطويلة حتى تتسع لها كبستها، لأن أطوال الكلمات تختلف بين اللغات
const FIT = '.stGrid span,.stLob span,#loBody .btn[data-l],.pdB .btn,#padEd .pTabs button,.palBtn span,.accBtn span,.sSpeed div button,#tools span,#nav span,#quick span,#tray span,#clSteps span,#cActs span,.pRow .btn,#tabs button,#meters span,.mCard b,.mTop b,.nMap b', fitted = new WeakMap(); let fitT = 0;
function fitLabels() {
  fitT = 0; const r = document.createRange();
  for (const e of document.querySelectorAll(FIT)) {
    const box = e.closest('button') || e.parentNode, room = box.clientWidth - 5, key = e.textContent + room + lang; if (room < 9 || fitted.get(e) === key) continue;
    e.style.fontSize = ''; e.style.whiteSpace = 'nowrap'; r.selectNodeContents(e); const w = r.getBoundingClientRect().width; if (!w) continue;
    if (w > room) e.style.fontSize = Math.max(9, parseFloat(getComputedStyle(e).fontSize) * room / w) + 'px'; fitted.set(e, key);
  }
}
new MutationObserver(() => { fitT ||= requestAnimationFrame(fitLabels); }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden'] });
addEventListener('resize', () => { fitT ||= requestAnimationFrame(fitLabels); }); const refit = () => { for (const e of document.querySelectorAll(FIT)) fitted.delete(e); fitLabels(); }; document.fonts?.ready.then(refit); document.fonts?.addEventListener?.('loadingdone', refit); // وصل خط متأخر، فتغيّر عرض الكلمات
