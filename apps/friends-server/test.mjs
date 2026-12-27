// تجربة الخادم محليًا بلاعبين آليين: npm test
import { spawn } from 'node:child_process'; import WebSocket from 'ws';
const srv = spawn('npx', ['wrangler', 'dev', '--port', '8787', '--var', 'RACE_SECONDS:12'], { cwd: new URL('./', import.meta.url).pathname, detached: true, env: { ...process.env, WRANGLER_SEND_METRICS: 'false' } });
let log = ''; srv.stdout.on('data', d => log += d); srv.stderr.on('data', d => log += d);
const H = 'http://127.0.0.1:8787', wait = ms => new Promise(r => setTimeout(r, ms)), get = async p => (await fetch(`${H}${p}${p.includes('?') ? '&' : '?'}v=1`)).json();
const join = (code, a) => new Promise(ok => { const w = new WebSocket(`ws://127.0.0.1:8787/room/${code}?v=1&a=${a}`), c = { w, got: [], last: t => c.got.filter(m => m.t === t).at(-1), say: o => w.send(JSON.stringify(o)) }; w.on('message', d => c.got.push(JSON.parse(d))); w.on('open', () => setTimeout(() => ok(c), 150)); w.on('error', () => ok(c)); });
const quick = async (n, a) => join((await get(`/quick?size=${n}`)).code, a); let bad = 0; const is = (name, ok) => { console.log(ok ? 'نجح' : 'فشل', name); if (!ok) bad = 1; };
try {
  for (let i = 0; i < 80 && !await fetch(H + '/health').then(r => r.ok, () => 0); i++) await wait(500);
  is('إصدار قديم يُرفض', (await fetch(H + '/quick?size=2&v=0')).status === 409);
  is('صفحة الخصوصية', /سياسة الخصوصية/.test(await (await fetch(H + '/privacy')).text()));
  const two = [await quick(2, 'panda'), await quick(2, 'cow')], three = [await quick(3, 'fox'), await quick(3, 'cat'), await quick(3, '<b>')], four = await Promise.all([1, 2, 3, 4].map(() => quick(4, 'lion')));
  for (const [n, g] of [[2, two], [3, three], [4, four]]) is(`مباراة سريعة لـ${n}`, g.every(c => c.last('go')?.ps.length === n && c.last('go').l >= 1 && c.last('go').l === g[0].last('go').l));
  is('اسم حيوان غير صالح يصير باندا', three[0].last('go').ps.some(p => p.a === 'panda'));
  const { code } = await get('/create?size=4'), host = await join(code, 'panda'), pal = await join(code, 'dino'); is('غرفة خاصة تنتظر', host.last('room').ps.length === 2 && !host.last('go'));
  pal.say({ t: 'level', l: 9 }); host.say({ t: 'level', l: 99 }); host.say({ t: 'level', l: 7 }); await wait(150); is('المضيف وحده يختار المرحلة', pal.last('room').l === 7); pal.say({ t: 'start' }); await wait(150); is('الضيف لا يبدأ', !host.last('go')); host.say({ t: 'start' }); await wait(200); is('المضيف يبدأ باثنين', pal.last('go')?.ps.length === 2);
  is('لا دخول بعد البدء', (await join(code, 'cow')).last('no')?.why === 'started'); is('رمز غير موجود', (await join('00001', 'cow')).last('no')?.why === 'none');
  const p2 = (await get('/create?size=2')).code; await join(p2, 'cow'); const alone = (await get('/create?size=3')).code, a1 = await join(alone, 'cow'), a2 = await join(alone, 'fox'); a2.w.close(); await wait(200); is('خروج لاعب من الانتظار', a1.last('room').ps.length === 1);
  await wait(3600); two[0].say({ t: 's', x: 100, y: -5000, v: -300, f: 0 }); two[1].say({ t: 's', x: 90, y: -900, v: 1, f: 0 }); two[1].w.send('{bad'); two[1].w.send('x'.repeat(999)); await wait(200);
  is('الموضع يصل إلى الآخر', two[1].last('p')?.h === 500 && two[1].last('p').x === 100 && !two[0].got.some(m => m.t === 'p' && m.i === two[0].last('room').me));
  host.say({ t: 's', x: 1, y: -3000, v: 0, f: 0, d: 9000 }); await wait(100); is('لا ينتهي قبل وصول الجميع', !host.last('end')); pal.say({ t: 's', x: 1, y: -3000, v: 0, f: 0, d: 8000 }); await wait(150); is('وصل الجميع: الأسرع أولًا والمرحلة التالية', host.last('end')?.rank[0].f === 8000 && host.last('room').l === 8);
  three[0].say({ t: 's', x: 1, y: -700, v: 0, f: 0 }); three[2].w.close(); await wait(150); is('سباق ثلاثة يستمر باثنين', !three[0].last('end')); three[1].w.close(); await wait(200); is('الأخير الباقي ينهي السباق', three[0].last('end')?.rank.length === 1);
  const beat = setInterval(() => { for (const c of [...two, ...four]) c.say({ t: 's', x: 1, y: -100, v: 0, f: 0 }); }, 900); await wait(12000); clearInterval(beat);
  const e = two[0].last('end'); is('ترتيب السباق عند انتهاء الوقت', e?.rank[0].h === 500 && e.rank[0].r === 1 && e.rank[1].r === 2); is('التعادل', four[0].last('end')?.rank.every(x => x.r === 1));
  const n = two[0].got.length; two[0].say({ t: 'again' }); await wait(150); is('لا إعادة بلاعب واحد', !two[0].got.slice(n).some(m => m.t === 'go')); two[1].say({ t: 'again' }); await wait(200); is('الإعادة معًا', two[0].got.slice(n).some(m => m.t === 'go'));
} catch (e) { console.log('فشل', e.message, log.slice(-1500)); bad = 1; } finally { try { process.kill(-srv.pid); } catch { } process.exit(bad); }
