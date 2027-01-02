// لقطات المتجرين بالمقاسات المطلوبة: node shots.mjs [رمز اللغة]   (العربية في store، وغيرها في store/<اللغة> ولأندرويد فقط)
import { createRequire } from 'node:module'; import { mkdirSync } from 'node:fs'; import BOT from '../../games/friends-home/bot.mjs'; import { D, draw } from './cover.mjs';
const { chromium } = createRequire(import.meta.url)('playwright'), root = new URL('./', import.meta.url).pathname, b = await chromium.launch();
const sizes = { 'android-phone': [360, 640, 3], 'android-tablet': [720, 1280, 2], 'iphone-6.9': [440, 956, 3], 'ipad-13': [1032, 1376, 2] };
const z = [0, 0, 0, 0, 0], done = [1, 1, 1], ok = { wound: false, cure: done, cuts: [done, done, done, done], mud: z, foam: z, wet: z };
const S = (cur, pet, pts = 120) => ({ pts, cur, own: {}, pets: { [cur]: pet } });
// لقطة من لعبة: رقمها والخريطة والمرحلة والحيوان، وكم ثانية يلعب اللاعب الآلي قبل التصوير
const GAME = (...a) => `async () => { ${BOT}; const [gi, w, k, id, sec] = ${JSON.stringify(a)}; save.sound = false; levelEnd = () => { }; sprite = await spriteOf(byId[id], {}); $('street').hidden = true; startPlay({ ...byId[id], pow: {} }, lvOf(lvAt(gi, w, k))); for (let i = 0; i < sec * 120; i++) { if (i % 4 === 0) BOT(); step(1 / 120); clock += 1 / 120; } G.inv = 0; G.bits = []; mode = 'still'; setTimeout(() => { $('toast').className = ''; $('toast').style.transition = 'none'; }, 300); }`;
const scenes = [
  ['1-street', null, () => {}], ['2-home', S('penguin', { hp: 20, food: 40, mud: z, ...{} }), () => {}],
  ['3-bath', S('panda', { ...ok, hp: 40, food: 50, mud: [0, 1, 1, 1, 1], foam: [1, .8, .5, .7, .4] }), () => { setTool('wash'); drawHome(); const [x, y] = toScreen([215, 330]); ghost('sponge', x, y); bathT = 1e12; }],
  ['4-tooth', S('panda', { hp: 40, food: 50, mud: z, cure: [.5, 0, 0], cuts: ok.cuts }), async () => { await openClinic(-1); clT = 1e12; ghost('brush', innerWidth / 2 + 14, $('clZoom').getBoundingClientRect().height * .47); }],
  ['5-food', S('chick', { ...ok, hp: 60, food: 45 }), () => { save.food.apple = 2; setTool('food'); drawHome(); use('apple'); }],
  ['6-sleep', S('cow', { ...ok, hp: 60, food: 90, done: { syrup: 1, cuddle: 1 } }), () => { sleep(true); }],
  ['7-race', S('panda', { ...ok, hp: 100, food: 90 }), GAME(5, 0, 20, 'panda', 4.2)], ['8-snow', S('fox', { ...ok, hp: 100, food: 90 }), GAME(8, 3, 30, 'fox', 7)],
];
const L = process.argv[2] || 'ar', out = `${root}store/${L === 'ar' ? '' : L + '/'}`;
await Promise.all(Object.entries(sizes).filter(([d]) => L === 'ar' || d.startsWith('android')).map(async ([dir, [w, h, k]]) => {
  mkdirSync(`${out}${dir}`, { recursive: true });
  for (const [name, save0, act] of scenes) {
    const c = await b.newContext({ viewport: /race|snow/.test(name) ? { width: h, height: w } : { width: w, height: h }, deviceScaleFactor: k, locale: L }), p = await c.newPage(); p.on('pageerror', e => console.log(dir, name, e.message));
    if (save0) await p.addInitScript(d => localStorage.setItem('friends-home-1', JSON.stringify(d)), save0);
    await p.goto('file://' + root + 'www/index.html#play'); await p.waitForTimeout(600); await p.evaluate(`(${act})()`); await p.waitForTimeout(name === '6-sleep' ? 3200 : 1100);
    await p.screenshot({ path: `${out}${dir}/${name}.png` }); await c.close();
  }
}));
// الصورة الترويجية باسم اللعبة بهذه اللغة
const NAME = { en: 'Cute Animals', tr: 'Sevimli Hayvanlar' }[L];
if (NAME) await draw(`${out}feature-1024x500.png`, 1024, 500, D.c[1].replace('الحيوانات اللطيفة', NAME), b);
await b.close();
