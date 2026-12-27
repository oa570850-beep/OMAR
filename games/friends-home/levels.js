// ===== مراحل القفز: كل خريطة في maps.js لها ستون مرحلة، ولكل مرحلة طريق ثابت وخط نهاية =====
// رقم المرحلة n من ١ إلى LEVELS.length على كل الخرائط: مراحل الخريطة الأولى ١–٦٠ والثانية ٦١–١٢٠ وهكذا
const PER = 60, NEXT_MAP = 15; // عدد مراحل الخريطة، وكم مرحلة تُختم لتفتح الخريطة التالية
const LEVELS = Array.from({ length: MAPS.length * PER }, (x, i) => { const w = Math.floor(i / PER), k = i % PER, goal = 120 + k * 8 + w * 15; return { n: i + 1, w, k: k + 1, map: MAPS[w], goal, seed: (i + 1) * 7919, hard: w * 70 + k * 9, time: Math.round(45 + goal * .12) }; }); // goal بالمتر، وtime بالثواني مع الأصدقاء، ومعادلتاهما أيضًا في الخادم
const lvDone = w => { let c = 0; for (let n = w * PER + 1; n <= (w + 1) * PER; n++) if (save.lv?.[n]) c++; return c; };
const mapOpen = w => w === 0 || lvDone(w) > 0 || lvDone(w - 1) >= NEXT_MAP;
const lvOpen = n => { const l = LEVELS[n - 1]; return !!l && mapOpen(l.w) && (l.k === 1 || !!save.lv?.[n] || !!save.lv?.[n - 1]); };
const lvNext = w => { let n = w * PER + 1; while (save.lv?.[n] && n < (w + 1) * PER) n++; return n; }; // أول مرحلة لم تُختم في الخريطة
const lvName = n => `${LEVELS[n - 1].map.name} · ${_('المرحلة {0}', num(LEVELS[n - 1].k))}`;
// تسجيل المرحلة المكتملة. يعيد النقاط المكسوبة، والنجوم الأفضل فقط تبقى
function winLevel(n, stars) { save.lv ||= {}; const old = save.lv[n] || 0, got = old ? Math.max(0, stars - old) * 5 : 10 + stars * 5; save.lv[n] = Math.max(old, stars); store(); if (got) gain(got); return got; }
const starRow = k => `<span class="st" aria-label="${num(k)}/${num(3)}">${'★'.repeat(k)}<i>${'★'.repeat(3 - k)}</i></span>`;
function startLevel(n) { if (!lvOpen(n)) return; const lv = LEVELS[n - 1], c = byId[ns.a]; ns.map = lv.w; audio(); return spriteOf(c, save.pets[c.id]?.wear || {}).then(s => { sprite = s; $('net').hidden = true; startJump(c, null, lv); toast(lvName(n)); }).catch(() => toast(_('تعذر بدء النزهة، حاول مرة أخرى.'))); }
function levelEnd(won) { // نهاية مرحلة فردية
  const lost = G.max - G.hearts, stars = won ? (lost <= 0 ? 3 : lost === 1 ? 2 : 1) : 0, { n, w } = G.lv, was = lvDone(w), open = w + 1 < MAPS.length && mapOpen(w + 1);
  if (won) winLevel(n, stars); if (G.stars) gain(G.stars); const now = lvDone(w), all = now > was && now === PER; ns.lv = { n, won, stars, all, fresh: !open && w + 1 < MAPS.length && mapOpen(w + 1) ? w + 1 : 0 };
  $('toast').className = ''; jumpMode('off'); ns.view = 'lvEnd'; $('net').hidden = false; drawNet(); if (won) { sfx.friend(); for (let i = 0; i < (all ? 8 : 3); i++) setTimeout(() => fx(i % 2 ? 'heart' : 'star', innerWidth * rnd(.2, .8), innerHeight * rnd(.2, .5), 7), i * 260); }
}
// صورة صغيرة لكل خريطة، مرسومة برسّام اللعبة نفسه
const pics = {};
function mapPic(w) {
  if (pics[w] || G || mode !== 'off') return pics[w] || ''; const lv = LEVELS[w * PER], k = 320 / cv.width, e = document.createElement('canvas'); e.width = 320; e.height = 180;
  G = { lv, cam: -VH * .8, plats: [{ x: FW * .3, y: -150, w: 104, vx: 0 }, { x: FW * .74, y: -210, w: 98, vx: 1 }], items: [{ k: 'star', x: FW * .3, y: -185 }], foes: [], bits: [], p: { x: -999, y: 0, vx: 0, vy: 0, boost: 0, inv: 0, sq: 0 } };
  try { draw(); e.getContext('2d').drawImage(cv, 0, cv.height * .5, cv.width, cv.width * 180 / 320, 0, 0, 320, 180); pics[w] = e.toDataURL('image/jpeg', .8); } catch { } G = null; g.clearRect(0, 0, VW, VH); return pics[w] || '';
}
const picBg = w => { const s = MAPS[w].sky, p = mapPic(w); return `background:${p ? `url(${p}) center/cover` : `linear-gradient(${s[0]},${s[1]})`}`; };
const levelViews = {
  menu: () => `<p>${_('اختر حيوانك')}</p><div id="nWho">${CAST.map(c => `<button data-who="${c.id}" aria-label="${c.name}" aria-pressed="${c.id === ns.a}">${face(c.id)}</button>`).join('')}</div><button class="big" data-n="maps">${_('الخرائط والمراحل')}</button><button class="big" data-n="friends">${_('مع الأصدقاء')}</button><button class="btn" data-n="solo">${_('نزهة حرة')}</button>`,
  maps: () => `<h3>${_('الخرائط')}</h3><div id="maps">${MAPS.map((m, w) => { const open = mapOpen(w), d = lvDone(w); return `<button class="mCard" data-map="${w}" ${open ? '' : 'disabled'}><i style="${picBg(w)}"></i><b>${m.name}</b><small>${open ? `${num(d)}/${num(PER)}` : _('اختم {0} مرحلة من: {1}', num(NEXT_MAP), MAPS[w - 1].name)}</small>${open ? `<u><s style="width:${d / PER * 100}%"></s></u>` : `<em>${setIc('lock')}</em>`}</button>`; }).join('')}</div><button class="btn" data-n="menu">${_('رجوع')}</button>`,
  levels: () => { const w = ns.map ?? 0, next = lvNext(w); return `<div class="mTop" style="${picBg(w)}"><b>${MAPS[w].name}</b></div><button class="btn" data-n="maps">${_('كل الخرائط')}</button><div class="nLv">${LEVELS.slice(w * PER, (w + 1) * PER).map(l => `<button class="btn" data-lv="${l.n}" ${lvOpen(l.n) ? '' : 'disabled'} aria-pressed="${l.n === next}"><b>${num(l.k)}</b>${starRow(save.lv?.[l.n] || 0)}</button>`).join('')}</div>`; },
  lvEnd: () => { const { n, won, stars, all, fresh } = ns.lv, l = LEVELS[n - 1]; return `<h2>${all ? _('ختمت الخريطة كلها! أنت بطل!') : won ? _('أكملت المرحلة {0}!', num(l.k)) : _('حاول مرة أخرى!')}</h2><p>${l.map.name}</p><div class="pic">${face(ns.a)}</div><p class="big3">${starRow(stars)}</p>${fresh ? `<p class="fresh">${_('فُتحت خريطة جديدة: {0}', MAPS[fresh].name)}</p>` : won && stars < 3 ? `<p>${_('أكملها دون خسارة أي قلب لتكسب ثلاث نجوم.')}</p>` : ''}${won && lvOpen(n + 1) ? `<button class="big" data-lv="${n + 1}">${_('المرحلة التالية')}</button>` : ''}<button class="${won ? 'btn' : 'big'}" data-lv="${n}">${_('أعد المرحلة')}</button><button class="btn" data-n="levels">${_('كل المراحل')}</button>`; },
};
const lvShow = () => $('nBody').querySelector('.nLv [aria-pressed=true]')?.scrollIntoView({ block: 'center' });
