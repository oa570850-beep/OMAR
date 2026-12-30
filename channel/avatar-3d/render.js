// node render.js ← avatar.png (تحتاج إلى npm install في projects/moon-keeper)
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), R = path.join(__dirname, '../..');
const s = http.createServer((q, r) => fs.readFile(path.join(R, q.url), (e, b) => { r.writeHead(e ? 404 : 200, { 'content-type': q.url.endsWith('.js') ? 'text/javascript' : 'text/html' }); r.end(b); })).listen(0, async () => {
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage(); p.on('console', (m) => m.type() === 'error' && console.log(m.text())); p.on('pageerror', (e) => console.log('ERR', e.message));
  await p.goto(`http://localhost:${s.address().port}/channel/avatar-3d/index.html`); await p.waitForFunction('window.avatarReady', null, { timeout: 55000 });
  fs.writeFileSync(path.join(__dirname, 'avatar.png'), Buffer.from((await p.evaluate(() => document.getElementById('av').toDataURL())).split(',')[1], 'base64')); await b.close(); s.close(); });
