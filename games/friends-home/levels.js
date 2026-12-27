// ===== مراحل القفز: لكل مرحلة خريطة ثابتة وخط نهاية، ويمكن ختمها وحدك أو مع الأصدقاء =====
// لإضافة مراحل غيّر العدد في length. العوالم: [أول مرحلة، الاسم، ارتفاع السماء الذي تبدأ منه الألوان]
const WORLDS = [[1, 'الحديقة', 0], [11, 'السماء', 380], [21, 'الفضاء', 900]];
const LEVELS = Array.from({ length: 30 }, (x, i) => ({ n: i + 1, goal: 150 + i * 25, seed: (i + 1) * 7919, hard: i * 25, sky: WORLDS.findLast(w => i + 1 >= w[0])[2], time: 45 + i * 3 })); // goal بالمتر، وtime بالثواني مع الأصدقاء
const levelOpen = () => { let n = 1; while (save.lv?.[n] && n < LEVELS.length) n++; return n; }; // أبعد مرحلة مفتوحة
// تسجيل المرحلة المكتملة. يعيد النقاط المكسوبة، والنجوم الأفضل فقط تبقى
function winLevel(n, stars) { save.lv ||= {}; const old = save.lv[n] || 0, got = old ? Math.max(0, stars - old) * 5 : 10 + stars * 5; save.lv[n] = Math.max(old, stars); store(); if (got) gain(got); return got; }
const starRow = k => `<span class="st" aria-label="${num(k)}/${num(3)}">${'★'.repeat(k)}<i>${'★'.repeat(3 - k)}</i></span>`;
function startLevel(n) { const lv = LEVELS[n - 1], c = byId[ns.a]; audio(); return spriteOf(c, save.pets[c.id]?.wear || {}).then(s => { sprite = s; $('net').hidden = true; startJump(c, null, lv); toast(_('المرحلة {0}', num(n))); }).catch(() => toast(_('تعذر بدء النزهة، حاول مرة أخرى.'))); }
function levelEnd(won) { // نهاية مرحلة فردية
  const lost = G.max - G.hearts, stars = won ? (lost <= 0 ? 3 : lost === 1 ? 2 : 1) : 0, n = G.lv.n, first = won && !save.lv?.[LEVELS.length];
  if (won) winLevel(n, stars); if (G.stars) gain(G.stars); ns.lv = { n, won, stars, all: first && n === LEVELS.length };
  $('toast').className = ''; jumpMode('off'); ns.view = 'lvEnd'; $('net').hidden = false; drawNet(); if (won) { sfx.friend(); for (let i = 0; i < (ns.lv.all ? 8 : 3); i++) setTimeout(() => fx(i % 2 ? 'heart' : 'star', innerWidth * rnd(.2, .8), innerHeight * rnd(.2, .5), 7), i * 260); }
}
const levelViews = {
  menu: () => `<p>${_('اختر حيوانك')}</p><div id="nWho">${CAST.map(c => `<button data-who="${c.id}" aria-label="${c.name}" aria-pressed="${c.id === ns.a}">${face(c.id)}</button>`).join('')}</div><button class="big" data-n="levels">${_('المراحل')} ${num(levelOpen())}/${num(LEVELS.length)}</button>${online.ok ? `<button class="big" data-n="friends">${_('مع الأصدقاء')}</button>` : ''}<button class="btn" data-n="solo">${_('نزهة حرة')}</button>`,
  levels: () => { const open = levelOpen(); return WORLDS.map(([a, name], i) => `<h3>${name}</h3><div class="nLv">${LEVELS.slice(a - 1, (WORLDS[i + 1]?.[0] || LEVELS.length + 1) - 1).map(l => `<button class="btn" data-lv="${l.n}" ${l.n > open ? 'disabled' : ''} aria-pressed="${l.n === open}"><b>${num(l.n)}</b>${starRow(save.lv?.[l.n] || 0)}</button>`).join('')}</div>`).join('') + `<button class="btn" data-n="menu">${_('رجوع')}</button>`; },
  lvEnd: () => { const { n, won, stars, all } = ns.lv; return `<h2>${all ? _('ختمت كل المراحل! أنت بطل!') : won ? _('أكملت المرحلة {0}!', num(n)) : _('حاول مرة أخرى!')}</h2><div class="pic">${face(ns.a)}</div><p class="big3">${starRow(stars)}</p>${won && stars < 3 ? `<p>${_('أكملها دون خسارة أي قلب لتكسب ثلاث نجوم.')}</p>` : ''}${won && n < LEVELS.length ? `<button class="big" data-lv="${n + 1}">${_('المرحلة التالية')}</button>` : ''}<button class="${won ? 'btn' : 'big'}" data-lv="${n}">${_('أعد المرحلة')}</button><button class="btn" data-n="levels">${_('كل المراحل')}</button>`; },
};
