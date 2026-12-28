// لاعب آلي يلعب كل الألعاب على كل الخرائط ويتأكد أن المراحل يمكن ختمها، ثم يفحص فتح المراحل والخرائط
// NODE_PATH=$(npm root -g) node test-levels.mjs [run|car|fly|catch|pop] [--all]   بلا --all يجرّب سبع مراحل من كل خريطة
import { createRequire } from 'node:module'; import BOT from './bot.mjs'; const { chromium } = createRequire(import.meta.url)('playwright');
const b = await chromium.launch(), url = new URL('index.html#play', import.meta.url).href, one = process.argv.slice(2).find(a => !a.startsWith('--')), every = process.argv.includes('--all'); let bad = 0;
const open = async () => { const p = await b.newPage({ viewport: { width: 360, height: 700 }, locale: 'ar' }); p.on('pageerror', e => { bad = 1; console.log(e.message); }); await p.goto(url); await p.waitForTimeout(400); await p.evaluate(BOT); return p; };
async function map(p, [gi, w]) {
  const r = await p.evaluate(([gi, w, every]) => {
    save.sound = false; const out = [], real = levelEnd; let won = null; levelEnd = x => { won = x; }; sprite = { im: document.createElement('canvas'), w: 1, h: 1, m: 0 };
    for (const k of every ? Array.from({ length: 60 }, (x, i) => i + 1) : [1, 2, 15, 30, 45, 59, 60]) for (let tries = 1, hurts = 0; tries <= 12; tries++) {
      won = null; startPlay(CAST[(k + tries) % CAST.length], lvOf(lvAt(gi, w, k))); mode = 'off'; let t = 0; while (won === null && t++ < 120 * 240) { if (t % 4 === 0) BOT(); step(1 / 120); }
      if (won) { out.push([k, tries, Math.round(t / 120), G.max - G.hearts]); break; } if (tries === 12) out.push([k, 'لم تُختم']);
    }
    levelEnd = real; playMode('off'); keys = {}; return { name: GAMES[gi].name + ' · ' + MAPS[w].name, out };
  }, [gi, w, every]), lost = r.out.filter(x => x.length < 3); if (lost.length) bad = 1; const m = i => Math.max(...r.out.map(x => x[i] || 0));
  console.log(lost.length ? 'فشل' : 'نجح', r.name, lost.length ? JSON.stringify(lost) : `المدة ${Math.min(...r.out.map(x => x[2]))}–${m(2)} ث، أكثر محاولات ${m(1)}`);
}
const pages = await Promise.all([0, 1, 2, 3].map(open)), [G_, M_] = await pages[0].evaluate(() => [GAMES.map(g => g.id), MAPS.length]);
const todo = G_.flatMap((id, gi) => one && id !== one ? [] : Array.from({ length: M_ }, (x, w) => [gi, w])); await Promise.all(pages.map(async p => { for (let j; (j = todo.shift());) await map(p, j); }));
const p = await open(), ok = await p.evaluate(async () => { // قواعد الفتح
  save.pets.panda = FRESH(); save.cur = 'panda'; go('home'); openNet(); const a = [lvOpen(1), !lvOpen(2), lvOpen(181), !lvOpen(241), !mapOpen(0, 4), lvOpen(6001), !isLv(961), !isLv(0)]; for (let n = 181; n <= 189; n++) save.lv[n] = 3; a.push(lvOpen(190), !mapOpen(0, 4));
  await startLevel(190); levelEnd(true); a.push(ns.lv.fresh === 4, save.lv[190] === 3, mapOpen(0, 4), !mapOpen(1, 4), lvOpen(241), !!document.querySelector('.fresh'), !!document.querySelector('[data-lv="191"]'));
  await startLevel(191); G.hearts = 0; levelEnd(false); a.push(!save.lv[191], !!document.querySelector('.big[data-lv="191"]')); for (let n = 181; n < 240; n++) save.lv[n] = 3; await startLevel(240); levelEnd(true); a.push(ns.lv.all, !!document.querySelector('[data-lv="241"]')); await startLevel(24001); a.push(G.id === 'pop'); playMode('off'); return a;
}); if (!ok.every(Boolean)) bad = 1; console.log(ok.every(Boolean) ? 'نجح' : 'فشل', 'فتح المراحل والخرائط', ok.every(Boolean) ? '' : ok.join()); await b.close(); process.exit(bad);
