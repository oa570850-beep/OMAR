// لاعب آلي بسيط يلعب كل مراحل كل الخرائط ويتأكد أن كل مرحلة يمكن ختمها، ثم يفحص فتح المراحل والخرائط
// NODE_PATH=$(npm root -g) node test-levels.mjs [رقم الخريطة، من ٠]
import { createRequire } from 'node:module'; const { chromium } = createRequire(import.meta.url)('playwright');
const b = await chromium.launch(), url = new URL('index.html', import.meta.url).href, one = process.argv[2]; let bad = 0;
const open = async () => { const p = await b.newPage({ viewport: { width: 360, height: 700 }, locale: 'ar' }); p.on('pageerror', e => { bad = 1; console.log(e.message); }); await p.goto(url); await p.waitForTimeout(500); return p; };
async function map(p, w) {
  const r = await p.evaluate(w => {
    save.sound = false; const out = [], real = levelEnd; let won = null; levelEnd = x => { won = x; }; sprite = { im: document.createElement('canvas'), w: 1, h: 1, m: 0 };
    for (const lv of LEVELS.filter(l => l.w === w)) for (let tries = 1; tries <= 40; tries++) {
      won = null; startJump(CAST[(lv.n + tries) % CAST.length], null, lv); mode = 'off'; let t = 0;
      while (won === null && t++ < 120 * 200) { if (t % 3 === 0) { const y = G.p.y, v = G.p.vy, up = v < 0 ? v * v / 3000 : 0, q = G.plats.filter(q => !q.fall && q.y > y - up + 14 && (v > 0 ? q.y > y : true) && q.k !== 'weak' && !G.foes.some(f => Math.hypot(f.x - q.x, f.y - q.y) < 95)).sort((a, b) => a.y - b.y)[0]; aim = q ? q.x : null; } step(1 / 120); }
      if (won) { out.push([lv.k, tries, Math.round(t / 120)]); break; } if (tries === 40) out.push([lv.k, 'لم تُختم']);
    }
    levelEnd = real; jumpMode('off'); return { name: MAPS[w].name, out };
  }, w), lost = r.out.filter(x => x.length < 3); if (lost.length || r.out.length !== 60) bad = 1;
  console.log(lost.length ? 'فشل' : 'نجح', r.name, lost.length ? JSON.stringify(lost) : `أطول مرحلة ${Math.max(...r.out.map(x => x[2]))} ث، أكثر محاولات ${Math.max(...r.out.map(x => x[1]))}`);
}
const todo = one ? [+one] : [...Array(10).keys()];
await Promise.all([0, 1, 2, 3].map(async () => { const p = await open(); for (let w; (w = todo.shift()) !== undefined;) await map(p, w); }));
const p = await open(), ok = await p.evaluate(async () => { // قواعد الفتح
  save.pets.panda = FRESH(); save.cur = 'panda'; go('home'); openNet(); const a = [lvOpen(1), !lvOpen(2), !lvOpen(61), !mapOpen(1)]; for (let n = 1; n <= 14; n++) save.lv[n] = 3; a.push(lvOpen(15), !mapOpen(1));
  await startLevel(15); levelEnd(true); a.push(ns.lv.fresh === 1, save.lv[15] === 3, mapOpen(1), lvOpen(61), !lvOpen(62), !!document.querySelector('.fresh'), !!document.querySelector('[data-lv="16"]'));
  await startLevel(16); G.hearts = 0; levelEnd(false); a.push(!save.lv[16], !!document.querySelector('.big[data-lv="16"]')); for (let n = 1; n < 60; n++) save.lv[n] = 3; await startLevel(60); levelEnd(true); a.push(ns.lv.all, !!document.querySelector('[data-lv="61"]')); return a;
}); if (!ok.every(Boolean)) bad = 1; console.log(ok.every(Boolean) ? 'نجح' : 'فشل', 'فتح المراحل والخرائط', ok.every(Boolean) ? '' : ok.join()); await b.close(); process.exit(bad);
