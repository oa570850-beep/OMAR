// ===== ألعاب المدينة ومراحلها: لكل لعبة كل الخرائط، ولكل خريطة ستون مرحلة، ولكل مرحلة طريق ثابت وهدف =====
// رقم المرحلة n: كل لعبة تبدأ من مضاعفات SPAN، ثم الخريطة ثم المرحلة. لا يتغير الرقم إذا زادت الخرائط، فلا يضيع تقدّم أحد
// لإضافة لعبة: ملف جديد يسجّل PLAY[id]، وسطر في آخر GAMES، وRULES.games في الخادم. goal: [البداية، زيادة كل مرحلة، زيادة كل خريطة]
const PER = 60, SPAN = 6000, NEXT_MAP = 10, OPEN_MAPS = 4; // المراحل في الخريطة، وكم مرحلة تفتح الخريطة التالية، وكم خريطة مفتوحة من البداية
const GAMES = [
  { name: 'سباق الجري', id: 'run', goal: [230, 5, 6], how: 'اسحب يمينًا أو يسارًا لتغيّر الطريق، واسحب إلى أعلى لتقفز.' },
  { name: 'سيارة التلال', id: 'car', goal: [170, 4, 5], how: 'اضغط يمين الشاشة لتسرع، ويسارها لتبطئ. اجمع الوقود ولا تنقلب!' },
  { name: 'الطائرة الصغيرة', id: 'fly', goal: [130, 3, 4], how: 'اضغط مطوّلًا لترتفع، واترك لتنزل.' },
  { name: 'سلة الطعام', id: 'catch', goal: [15, .5, 1], how: 'حرّك السلة والتقط الطعام، وابتعد عن الأشواك.' },
  { name: 'فرقعة الفقاعات', id: 'pop', goal: [40, 1.5, 2], how: 'صوّب ثم ارفع إصبعك. ثلاث فقاعات من لون واحد تنفجر.' },
  { name: 'سباق السيارات', id: 'gp', goal: [420, 6, 8], how: 'اضغط السهم الأخضر لتسير، والأحمر لتتوقف وترجع، ووجّه السيارة بزرّي اليسار واليمين. مرّ على الأسهم الزرقاء لتنطلق، وابتعد عن الزيت!' },
  { name: 'برج الكعك', id: 'stack', goal: [12, .25, .6], how: 'المس الشاشة لتسقط الطبقة فوق البرج تمامًا.' },
  { name: 'أمسك العابس', id: 'tap', goal: [20, .6, 1], how: 'المس العابسين بسرعة، والذهبي بثلاث نقاط. لا تلمس أصدقاءك!' },
  { name: 'معركة الثلج', id: 'snow', goal: [6, .16, .3], how: 'حرّك شخصيتك بإصبعك الأيسر. اجمع الثلج وارمِ الكرات على الخصم، وتدحرج لتهرب منها، وابنِ رجل ثلج يحميك!' },
];
const SHOW = [8, 5, 0, 1, 7, 6, 2, 3, 4]; // ترتيب ظهور الألعاب. أما أرقامها في GAMES فلا تتغير
const isLv = n => Number.isInteger(n) && n > 0 && n <= GAMES.length * SPAN && (n - 1) % SPAN < MAPS.length * PER, okLv = n => isLv(n) ? n : 1, lvAt = (gi, w, k) => gi * SPAN + w * PER + k;
function lvOf(n) { const gi = Math.floor((n - 1) / SPAN), i = (n - 1) % SPAN, w = Math.floor(i / PER), k = i % PER, game = GAMES[gi], [a, b, c] = game.goal; return { n, gi, game, w, k: k + 1, map: MAPS[w], goal: Math.round(a + k * b + w * c), hard: w * .026 + k * .0075, seed: n * 7919, time: 60 + k }; } // time بالثواني مع الأصدقاء، ومعادلته أيضًا في الخادم
const lvDone = (gi, w) => { let c = 0; for (let k = 1; k <= PER; k++) if (save.lv?.[lvAt(gi, w, k)]) c++; return c; };
const mapOpen = (gi, w) => w < OPEN_MAPS || lvDone(gi, w) > 0 || lvDone(gi, w - 1) >= NEXT_MAP;
const lvOpen = n => { if (!isLv(n)) return false; const l = lvOf(n); return mapOpen(l.gi, l.w) && (l.k === 1 || !!save.lv?.[n] || !!save.lv?.[n - 1]); };
const lvNext = (gi, w) => { let k = 1; while (save.lv?.[lvAt(gi, w, k)] && k < PER) k++; return lvAt(gi, w, k); }; // أول مرحلة لم تُختم في الخريطة
const lvName = l => `${l.map.name} · ${_('المرحلة {0}', num(l.k))}`;
// لعب حر بلا نهاية: يزداد صعوبة مع الوقت، على خريطة عشوائية
const freeLv = gi => ({ n: 0, gi, game: GAMES[gi], w: 0, k: 0, map: MAPS[Math.random() * MAPS.length | 0], goal: Infinity, hard: 0, seed: Math.random() * 1e9 | 0, free: true });
// تسجيل المرحلة المكتملة. يعيد النقاط المكسوبة، والنجوم الأفضل فقط تبقى
function winLevel(n, stars) { save.lv ||= {}; const old = save.lv[n] || 0, got = old ? Math.max(0, stars - old) * 5 : 10 + stars * 5; save.lv[n] = Math.max(old, stars); store(); if (got) gain(got); return got; }
const starRow = k => `<span class="st" aria-label="${num(k)}/${num(3)}">${'★'.repeat(k)}<i>${'★'.repeat(3 - k)}</i></span>`;
function startLevel(n) { if (!lvOpen(n)) return; const lv = lvOf(n), c = byId[ns.a]; ns.gi = lv.gi; ns.map = lv.w; audio(); return spriteOf(c, save.pets[c.id]?.wear || {}).then(s => { sprite = s; $('net').hidden = true; startPlay(c, lv); toast(lv.k === 1 ? lv.game.how : lvName(lv), lv.k === 1 ? 3200 : undefined); }).catch(() => toast(_('تعذر بدء النزهة، حاول مرة أخرى.'))); }
function levelEnd(won) { // نهاية مرحلة فردية
  const lost = G.place ? G.place - 1 : G.max - G.hearts, place = G.place; if (place > 3) won = false; const stars = won ? (lost <= 0 ? 3 : lost === 1 ? 2 : 1) : 0, { n, gi, w } = G.lv, was = lvDone(gi, w), next = w + 1 < MAPS.length, open = next && mapOpen(gi, w + 1);
  if (won) winLevel(n, stars); if (G.stars) gain(G.stars); const now = lvDone(gi, w), all = now > was && now === PER; ns.lv = { n, place, won, stars, all, fresh: next && !open && mapOpen(gi, w + 1) ? w + 1 : 0 };
  $('toast').className = ''; playMode('off'); ns.view = 'lvEnd'; $('net').hidden = false; drawNet(); if (won) { sfx.friend(); snd('cheer', .4, 1, .3); for (let i = 0; i < (all ? 8 : 3); i++) setTimeout(() => fx(i % 2 ? 'heart' : 'star', innerWidth * rnd(.2, .8), innerHeight * rnd(.2, .5), 7), i * 260); }
}
// صورة صغيرة لكل خريطة، مرسومة برسّام اللعبة نفسه
const pics = {};
function mapPic(w) {
  if (pics[w] || G || mode !== 'off') return pics[w] || ''; const e = document.createElement('canvas'), old = [VW, VH], T = MAPS[w]; e.width = 320; e.height = 180; VW = 400; VH = 720;
  try { g.save(); g.setTransform(.8, 0, 0, .8, 0, 0); drawBack(T, 200, 330); grump(300, 345, 70, 74, T); starAt(110, 215, 17); starAt(152, 200, 17); g.restore(); e.getContext('2d').drawImage(cv, 0, 108, 320, 180, 0, 0, 320, 180); pics[w] = e.toDataURL('image/jpeg', .8); } catch { } [VW, VH] = old; g.clearRect(0, 0, VW, VH); return pics[w] || '';
}
const picBg = w => { const s = MAPS[w].sky, p = mapPic(w); return `background:${p ? `url(${p}) center/cover` : `linear-gradient(${s[0]},${s[1]})`}`; };
const gamePic = gi => `background:url(img/g-${GAMES[gi].id}.webp) center/cover`;
const levelViews = {
  menu: () => `<p>${_('اختر حيوانك')}</p><div id="nWho">${CAST.map(c => `<button data-who="${c.id}" aria-label="${c.name}" aria-pressed="${c.id === ns.a}">${face(c.id)}</button>`).join('')}</div><h3>${_('اختر لعبة')}</h3><div id="maps" class="games">${SHOW.map(i => { const m = GAMES[i]; let d = 0; for (let w = 0; w < MAPS.length; w++) d += lvDone(i, w); return `<button class="mCard" data-game="${i}"><i style="${gamePic(i)}"></i><b>${m.name}</b><small><span class="st">★</span> ${num(d)}/${num(MAPS.length * PER)}</small></button>`; }).join('')}</div><button class="big" data-n="friends">${_('مع الأصدقاء')}</button>`,
  maps: () => { const gi = ns.gi ||= 0, G0 = GAMES[gi], hi = save.hi?.[G0.id]; return `<div class="mTop" style="${gamePic(gi)}"><b>${G0.name}</b></div><p>${G0.how}</p><button class="big" data-n="solo">${_('لعب حر')}</button><button class="big go" data-n="with">${_('مع الأصدقاء')}</button>${PADS.includes(G0.id) ? `<button class="btn" data-n="pads">${_('أزرار اللعب')}</button>` : ''}${hi ? `<p>${_('أفضل نتيجة: {0}', num(hi))}</p>` : ''}<h3>${_('الخرائط')}</h3><div id="maps">${MAPS.map((m, w) => { const open = mapOpen(gi, w), d = lvDone(gi, w); return `<button class="mCard" data-map="${w}" ${open ? '' : 'disabled'}><i style="${picBg(w)}"></i><b>${m.name}</b><small>${open ? `${num(d)}/${num(PER)}` : _('اختم {0} مرحلة من: {1}', num(NEXT_MAP), MAPS[w - 1].name)}</small>${open ? `<u><s style="width:${d / PER * 100}%"></s></u>` : `<em>${setIc('lock')}</em>`}</button>`; }).join('')}</div><button class="btn" data-n="menu">${_('رجوع')}</button>`; },
  levels: () => { const gi = ns.gi ||= 0, w = ns.map ?? 0, next = lvNext(gi, w); return `<div class="mTop" style="${picBg(w)}"><b>${MAPS[w].name}</b></div><button class="btn" data-n="maps">${_('كل الخرائط')}</button><button class="big go" data-n="with">${_('مع الأصدقاء')}</button><div class="nLv">${Array.from({ length: PER }, (x, i) => { const n = lvAt(gi, w, i + 1); return `<button class="btn" data-lv="${n}" ${lvOpen(n) ? '' : 'disabled'} aria-pressed="${n === next}"><b>${num(i + 1)}</b>${starRow(save.lv?.[n] || 0)}</button>`; }).join('')}</div>`; },
  lvEnd: () => { const { n, won, stars, all, fresh } = ns.lv, l = lvOf(n), next = l.k < PER; return `<h2>${all ? _('ختمت الخريطة كلها! أنت بطل!') : won ? _('أكملت المرحلة {0}!', num(l.k)) : _('حاول مرة أخرى!')}</h2><p>${l.game.name} · ${l.map.name}</p><div class="pic">${face(ns.a)}</div>${ns.lv.place ? `<p><b>${_('مركزك في السباق: {0}', num(ns.lv.place))}</b></p>` : ''}<p class="big3">${starRow(stars)}</p>${fresh ? `<p class="fresh">${_('فُتحت خريطة جديدة: {0}', MAPS[fresh].name)}</p>` : won && stars < 3 && !ns.lv.place && l.game.id !== 'snow' ? `<p>${_('أكملها دون خسارة أي قلب لتكسب ثلاث نجوم.')}</p>` : ''}${won && (next || lvOpen(n + 1)) ? `<button class="big" data-lv="${n + 1}">${_('المرحلة التالية')}</button>` : ''}<button class="${won ? 'btn' : 'big'}" data-lv="${n}">${_('أعد المرحلة')}</button><button class="btn" data-n="levels">${_('كل المراحل')}</button>`; },
};
const lvShow = () => $('nBody').querySelector('.nLv [aria-pressed=true]')?.scrollIntoView({ block: 'center' });
