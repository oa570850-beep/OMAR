// يلعب مراحل القفز كلها بلاعب آلي، ويتأكد أن كل مرحلة يمكن ختمها. NODE_PATH=$(npm root -g) node test-levels.mjs
import { createRequire } from 'node:module'; const { chromium } = createRequire(import.meta.url)('playwright');
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 360, height: 700 }, locale: 'ar' }), errs = []; p.on('pageerror', e => errs.push(e.message));
await p.goto(new URL('index.html', import.meta.url).href); await p.waitForTimeout(500);
const r = await p.evaluate(async () => {
  save.pets.panda = FRESH(); save.cur = 'panda'; go('home'); openNet(); const out = []; save.sound = false; const real = levelEnd; let won = null; levelEnd = w => { won = w; real(w); };
  for (const lv of LEVELS) for (let tries = 1; tries <= 25; tries++) { // اللاعب الآلي بسيط ويخطئ، فله عدة محاولات
    if (levelOpen() !== lv.n && !save.lv?.[lv.n]) return [...out, 'المرحلة مقفلة ' + lv.n];
    ns.a = CAST[(lv.n + tries) % CAST.length].id; won = null; await startLevel(lv.n); let t = 0;
    while (won === null && t++ < 120 * 200) { if (t % 3 === 0) { const y = G.p.y, v = G.p.vy, up = v < 0 ? v * v / 3000 : 0, q = G.plats.filter(q => !q.fall && q.y > y - up + 14 && (v > 0 ? q.y > y : true) && q.k !== 'weak' && !G.foes.some(f => Math.hypot(f.x - q.x, f.y - q.y) < 95)).sort((a, b) => a.y - b.y)[0]; aim = q ? q.x : null; } step(1 / 120); }
    if (won) { out.push([lv.n, tries, Math.round(t / 120)]); break; } if (tries === 25) out.push([lv.n, 'لم تُختم']);
  }
  return { out, stars: Object.keys(save.lv).length, title: $('nBody').querySelector('h2').textContent };
});
console.log(JSON.stringify(r), errs); await b.close(); process.exit(r.stars === 30 && !errs.length ? 0 : 1);
