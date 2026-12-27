// يرسم الأيقونة وشاشة البداية والصورة الترويجية من رسوم اللعبة نفسها: node art.mjs
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
const b = await chromium.launch(), root = new URL('./', import.meta.url).pathname;
const shot = async (file, w, h, body, clear) => {
  const p = await b.newPage({ viewport: { width: w, height: h } }); await p.goto('file://' + root + 'www/index.html'); await p.waitForTimeout(300);
  await p.evaluate(([body, w, h, clear, fill]) => {
    const ok = id => petSvg(id, { ...FRESH(), hp: 100, wound: false, mud: [0, 0, 0, 0, 0], wear: {} });
    document.body.style.cssText = `background:none;margin:0;width:${w}px;height:${h}px`; document.documentElement.style.cssText = `overflow:hidden;background:${clear ? 'none' : fill}`;
    document.body.innerHTML = body.replace(/\{(\w+)\}/g, (m, id) => ok(id));
    document.querySelectorAll('.pet').forEach(s => { s.style.cssText = 'height:100%;width:auto;animation:none;display:block;overflow:visible'; }); document.querySelectorAll('.blink').forEach(e => e.remove());
  }, [body, w, h, clear, file.includes('splash') ? '#ffe3b8' : '#ffc928']);
  await p.waitForTimeout(400); await p.screenshot({ path: root + file, omitBackground: !!clear }); await p.close();
};
const sun = 'position:absolute;inset:-6px;background:repeating-conic-gradient(from 0deg at 50% 62%,#ffd447 0 12deg,#ffc21f 12deg 24deg)';
const at = (id, x, y, h) => `<div style="position:absolute;left:${x}px;top:${y}px;height:${h}px;transform:translateX(-50%)">{${id}}</div>`;
await shot('assets/icon-only.png', 1024, 1024, `<div style="${sun}"></div>` + at('panda', 512, 120, 1290));
await shot('assets/icon-background.png', 1024, 1024, `<div style="${sun}"></div>`);
await shot('assets/icon-foreground.png', 1024, 1024, at('panda', 512, 232, 560), true);
await shot('assets/splash.png', 2732, 2732, '<div style="position:absolute;inset:0;background:#ffe3b8"></div>' + at('panda', 1366, 866, 1000));
await shot('assets/splash-dark.png', 2732, 2732, '<div style="position:absolute;inset:0;background:#ffe3b8"></div>' + at('panda', 1366, 866, 1000));
await shot('store/feature-1024x500.png', 1024, 500, `<div style="${sun}"></div><h1 style="position:absolute;top:26px;left:0;right:0;margin:0;text-align:center;font:400 104px Lalezar;color:#fff;-webkit-text-stroke:16px #120c10;paint-order:stroke fill;line-height:1.1">بيت الأصدقاء</h1>`
  + at('rabbit', 130, 210, 300) + at('cow', 330, 215, 300) + at('panda', 540, 195, 320) + at('penguin', 735, 210, 300) + at('chick', 905, 235, 270));
await b.close();
