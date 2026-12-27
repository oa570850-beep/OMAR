// تجربة اللعب الجماعي بمتصفحات حقيقية: لاعبان وثلاثة وأربعة، مع الخادم وبلا خادم (قناة وهمية تشبه room)
// NODE_PATH=$(npm root -g) node test-online.mjs [--shots]
import { createRequire } from 'node:module'; import { createServer } from 'node:http'; import { readFile } from 'node:fs/promises'; import { spawn } from 'node:child_process'; import { mkdirSync } from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright'), HERE = new URL('./', import.meta.url).pathname, shots = process.argv.includes('--shots'), O = HERE + 'shots/'; if (shots) mkdirSync(O, { recursive: true });
const TY = { html: 'text/html', js: 'text/javascript', css: 'text/css', png: 'image/png', webp: 'image/webp', svg: 'image/svg+xml' };
const web = createServer(async (q, r) => { try { const p = new URL(q.url, 'http://x').pathname, d = await readFile(HERE + (p === '/' ? 'index.html' : p.slice(1))); r.writeHead(200, { 'content-type': TY[p.split('.').pop()] || 'text/html' }); r.end(d); } catch { r.writeHead(404); r.end(); } }).listen(0); const URL0 = `http://127.0.0.1:${web.address().port}/`;
const srv = spawn('npx', ['wrangler', 'dev', '--port', '8788', '--inspector-port', '0', '--var', 'RACE_SECONDS:12'], { cwd: HERE + '../../apps/friends-server', detached: true, stdio: 'ignore', env: { ...process.env, WRANGLER_SEND_METRICS: 'false' } });
// room وهمية بالعقد نفسه: presence وpeers وonPeers وjoin
const mock = () => {
  const me = Math.random().toString(36).slice(2, 14);
  const mk = name => {
    const ch = new BroadcastChannel('room-' + name), ps = new Map([[me, { peer: me, sameTab: true, presence: {} }]]), L = new Set(); let c = null, live = true;
    const list = () => [...ps.values()], ping = (k, p) => { if (!c) { c = { joined: [], left: [], updated: [] }; setTimeout(() => { const d = c; c = null; for (const f of L) f({ ...d, peers: list() }); }, 16); } c[k].push(p); };
    ch.onmessage = ({ data: d }) => { if (d.bye) { const p = ps.get(d.id); if (p) { ps.delete(d.id); ping('left', p); } return; } const had = ps.has(d.id), p = { peer: d.id, sameTab: false, presence: d.p }; ps.set(d.id, p); ping(had ? 'updated' : 'joined', p); if (d.hi) tell(); };
    const tell = hi => live && ch.postMessage({ id: me, p: ps.get(me).presence, hi }), bye = () => { if (live) ch.postMessage({ id: me, bye: 1 }); live = false; }; addEventListener('pagehide', bye); tell(1);
    return { name, peers: list, connected: () => true, onConnection: () => () => { }, onPeers: f => { L.add(f); setTimeout(() => f({ peers: list(), joined: list(), left: [], updated: [] })); return () => L.delete(f); }, async presence(o) { const n = { ...ps.get(me).presence }; for (const k in o) if (o[k] === null) delete n[k]; else n[k] = o[k]; const p = { peer: me, sameTab: true, presence: JSON.parse(JSON.stringify(n)) }; ps.set(me, p); tell(); ping('updated', p); }, async leave() { bye(); L.clear(); ch.close(); } };
  };
  const R = mk('lobby'); R.join = async n => { await new Promise(r => setTimeout(r, 60)); return mk(n); }; window.claude = { use: async k => k === 'room' ? R : null };
};
let bad = 0; const is = (n, ok, x = '') => { console.log(ok ? 'نجح' : 'فشل', n, ok ? '' : x); if (!ok) bad = 1; }, sleep = ms => new Promise(r => setTimeout(r, ms));
const b = await chromium.launch(), errs = [];
async function pages(n, mode, vp = {}) {
  const c = await b.newContext({ viewport: { width: 360, height: 700 }, locale: 'ar' }); await c.addInitScript(mode === 'ws' ? () => { window.GAME_SERVER = 'http://127.0.0.1:8788'; } : mock);
  return Promise.all(Array.from({ length: n }, async (_, i) => { const p = await c.newPage(); if (i === 1) await p.setViewportSize({ width: 800, height: 380 }); p.setDefaultTimeout(9000); p.on('pageerror', e => errs.push(mode + n + ' ' + e.message)); await p.goto(URL0); await p.waitForFunction(() => online.ok && !$('street').hidden); await p.evaluate(id => { RACE.cut = 12; save.pets.panda = FRESH(); save.cur = 'panda'; go('home'); $('tools').querySelector('[data-t=jump]').click(); ns.a = id; ns.view = 'pick'; drawNet(); }, ['panda', 'cow', 'dino', 'fox'][i]); return p; }));
}
const bot = p => p.evaluate(() => { window.bot = setInterval(() => { if (mode !== 'play' || G.race?.hold) return; const q = G.plats.filter(q => q.y < G.p.y - 10 && q.y > G.p.y - 190 && q.k !== 'weak').sort((a, b) => a.y - b.y)[0] || G.plats.filter(q => q.y > G.p.y).sort((a, b) => a.y - b.y)[0]; if (q) aim = q.x; }, 30); });
const see = p => p.evaluate(() => ({ view: ns.view, n: ns.room?.ps.length, hold: G?.race?.hold, others: G?.race && [...G.race.others.values()].map(o => ({ a: o.a, h: o.h, x: o.x })), map: G?.race && G.plats.filter(q => q.x0 !== undefined && q.y < -150 && q.y > -480).map(q => [Math.round(q.x0), Math.round(q.y)]).join(), rank: ns.rank?.map(r => [r.a, r.h, r.r, r.f].join(':')).join() }));
async function match(mode, n, priv) {
  const T = `${mode === 'ws' ? 'خادم' : 'بلا خادم'}، ${n} لاعبين${priv ? '، غرفة برمز' : ''}`, P = await pages(n, mode);
  if (priv) {
    await P[0].evaluate(s => { ns.size = s; drawNet(); }, 4); await P[0].click('[data-n=make]'); await P[0].waitForSelector('.nCode'); const code = await P[0].textContent('.nCode');
    await P[1].fill('#nCodeIn', code === '12345' ? '54321' : '12345'); await P[1].click('[data-n=join]'); await P[1].waitForFunction(() => $('toast').className === 'show' && ns.view === 'pick'); is(T + ': رمز خاطئ يُرفض', /لا توجد غرفة/.test(await P[1].textContent('#toast')));
    for (const p of P.slice(1)) { await p.fill('#nCodeIn', code.replace(/\d/g, d => '٠١٢٣٤٥٦٧٨٩'[d])); await p.click('[data-n=join]'); await p.waitForFunction(() => ns.view === 'room'); }
    await P[0].waitForFunction(n => ns.room.ps.length === n, n); if (shots) await P[0].screenshot({ path: O + mode + '-room.png' }); is(T + ': زر البدء لصاحب الغرفة وحده', await P[1].locator('[data-n=start]').count() === 0); await P[0].click('[data-n=start]');
  } else { if (shots && n === 2) await P[0].screenshot({ path: O + 'pick.png' }); await Promise.all(P.map(async p => { await p.click(`[data-size="${n}"]`); await p.click('[data-n=quick]'); })); }
  await Promise.all(P.map(p => p.waitForFunction(() => G?.race, null, { timeout: 15000 }))); await sleep(500); const a = await Promise.all(P.map(see)); is(T + ': المرحلة واحدة', new Set(await Promise.all(P.map(p => p.evaluate(() => G.lv.n)))).size === 1); is(T + ': الكل في سباق واحد وخريطة واحدة', a.every(x => x.others.length === n - 1 && x.map === a[0].map), JSON.stringify(a));
  if (shots) await P[0].screenshot({ path: `${O}${mode}${n}-count.png` }); await Promise.all(P.map(bot)); await sleep(priv ? 5000 : 9000); const m = await Promise.all(P.map(see)); is(T + ': مواضع الآخرين تصل', m.every(x => x.others.every(o => o.h > 5 && o.x !== undefined)), JSON.stringify(m)); if (shots) { await P[0].screenshot({ path: `${O}${mode}${n}-race.png` }); await P[1].screenshot({ path: `${O}${mode}${n}-wide.png` }); }
  if (priv) { // الكل يصل إلى خط النهاية: الأول أسرع، والمرحلة التالية تُفتح للجميع
    const up = p => p.evaluate(() => { G.p.y = -G.lv.goal * 10 + 60; G.p.vy = -900; G.cam = G.p.y - 300; spawn(); }), n0 = await P[0].evaluate(() => G.lv.n); await up(P[1]); await sleep(350); is(T + ': ينتظر من وصل بقية اللاعبين', await P[1].evaluate(() => !!G?.race?.won)); for (const p of P) if (p !== P[1]) await up(p);
    await Promise.all(P.map(p => p.waitForFunction(() => ns.view === 'end' && ns.room.l > 1, null, { timeout: 2500 }))); is(T + ': ختم المرحلة معًا', (await Promise.all(P.map(p => p.evaluate(n => ns.rank[0].a === 'cow' && ns.rank.every(r => r.f > 0) && save.lv[n] > 0 && ns.room.l === n + 1, n0)))).every(Boolean), JSON.stringify(await see(P[0])));
  }
  await Promise.all(P.map(p => p.waitForFunction(() => ns.view === 'end', null, { timeout: 12000 }))); await sleep(200); const e = await Promise.all(P.map(see)); is(T + ': الترتيب واحد عند الجميع', e.every(x => x.rank.split(',').length === n && x.rank === e[0].rank), JSON.stringify(e.map(x => x.rank))); if (shots) await P[0].screenshot({ path: `${O}${mode}${n}-end.png` });
  await Promise.all(P.map(p => p.click('[data-n=again]'))); if (priv) await P[0].click('[data-n=start]'); await Promise.all(P.map(p => p.waitForFunction(() => G?.race?.hold, null, { timeout: 8000 }))); is(T + ': سباق آخر معًا', true);
  await sleep(4200); await P[n - 1].close(); await sleep(700); const l = await see(P[0]); is(T + ': خروج لاعب', n === 2 ? l.view === 'end' && !l.others : l.others.length === n - 2, JSON.stringify(l)); await P[0].context().close();
}
try {
  const only = process.argv.find(a => a.startsWith('--only='))?.slice(7);
  if (only !== 'room') for (let i = 0; i < 60 && !await fetch('http://127.0.0.1:8788/health').then(r => r.ok, () => 0); i++) await sleep(400);
  const run = l => l.filter(a => !only || a[0] === only).reduce((p, a) => p.then(() => match(...a).catch(e => is(a.join(' '), false, e.message.slice(0, 300)))), Promise.resolve());
  await Promise.all([run([['ws', 2], ['ws', 3, true]]), run([['room', 3], ['room', 2, true]])]); await Promise.all([run([['ws', 4]]), run([['room', 4]])]);
  const p = await (await b.newContext()).newPage(); await p.goto(URL0); await sleep(500); is('بلا اتصال تبقى النزهة الفردية', !await p.evaluate(() => online.ok)); is('بلا أخطاء', !errs.length, errs.join('\n'));
} finally { await b.close(); web.close(); try { process.kill(-srv.pid); } catch { } process.exit(bad); }
