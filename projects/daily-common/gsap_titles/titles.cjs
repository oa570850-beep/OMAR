// عناوين متحركة بـ GSAP بدل عناوين ASS الثابتة في الريلز.
// الاستعمال: node titles.cjs <مجلد المشروع> [اسم الملف الناتج]
// يقرأ أسطر Title من subs.ass، ويرسم اللوحات إطارًا إطارًا بخلفية شفافة، ثم يركّبها فوق
// scenes/*.mp4 مع الترجمة، ويأخذ الصوت كما هو من final.mp4. لا يغيّر final.mp4.
const fs = require('fs'), os = require('os'), path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

const FPS = 30, W = 1080, H = 300, IN = 0.8, OUT = 0.4;
const proj = path.resolve(process.argv[2]);
const out = path.join(proj, process.argv[3] || 'final_gsap.mp4');
const secs = t => t.split(':').reduce((a, x) => a * 60 + parseFloat(x), 0);

const ass = fs.readFileSync(path.join(proj, 'subs.ass'), 'utf8').split('\n');
const isTitle = l => /^Dialogue:[^,]*,[^,]*,[^,]*,Title,/.test(l);
const titles = ass.filter(isTitle).map(l => {
  const p = l.split(',');
  return { from: secs(p[1]), to: secs(p[2]), text: p.slice(9).join(',').replace(/\{[^}]*\}|\u200f/g, '').trim() };
});
if (!titles.length) throw new Error('لا توجد أسطر Title في subs.ass');

const html = `<!doctype html><html dir="rtl"><meta charset="utf-8"><style>
*{margin:0;box-sizing:border-box}body{width:${W}px;height:${H}px;background:transparent;overflow:hidden}
#card{position:absolute;top:136px;left:50%;height:116px;white-space:nowrap}
#plate{position:absolute;inset:0;background:#14181f;border-radius:22px;border:4px solid #ffd778}
#text{position:relative;display:flex;gap:18px;align-items:center;height:100%;padding:0 46px;
 font:700 60px/1.75 "Noto Kufi Arabic";color:#ffd778;overflow:hidden}
#text span{display:block}</style>
<div id="card"><div id="plate"></div><div id="text"></div></div></html>`;

(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'gsap-titles-'));
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: W, height: H } });
  await page.setContent(html);
  await page.addScriptTag({ path: path.join(__dirname, 'gsap.min.js') });
  await page.evaluate(async () => { await document.fonts.ready; });
  const shot = f => page.screenshot({ path: path.join(tmp, f), omitBackground: true });
  await page.evaluate(() => { gsap.set('#card', { autoAlpha: 0 }); });
  await shot('empty.png');

  const total = parseFloat(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path.join(proj, 'final.mp4')]));
  const frames = Array(Math.ceil(total * FPS)).fill('empty.png');
  for (const [i, t] of titles.entries()) {
    const n = Math.round((t.to - t.from) * FPS), first = Math.round(t.from * FPS);
    const fits = await page.evaluate(({ t, dur, IN, OUT, W }) => {
      const box = document.getElementById('text');
      box.replaceChildren(...t.split(/\s+/).map(w => Object.assign(document.createElement('span'), { textContent: w })));
      window.tl?.kill();
      gsap.set('#card', { xPercent: -50, autoAlpha: 1, y: 0, scale: 1 });
      gsap.set('#plate', { scaleX: 1 });
      gsap.set('#text span', { y: 0, autoAlpha: 1 });
      const fits = document.getElementById('card').offsetWidth <= W * 0.9;
      window.tl = gsap.timeline({ paused: true })
        .fromTo('#plate', { scaleX: 0 }, { scaleX: 1, duration: 0.42, ease: 'back.out(1.5)' }, 0)
        .fromTo('#text span', { y: 90, autoAlpha: 0 },
          { y: 0, autoAlpha: 1, duration: 0.4, ease: 'power3.out', stagger: { amount: 0.2 } }, 0.18)
        .to('#card', { y: -60, scale: 0.9, autoAlpha: 0, duration: OUT, ease: 'power2.in' }, dur - OUT);
      return fits;
    }, { t: t.text, dur: n / FPS, IN, OUT, W });
    if (!fits) throw new Error(`العنوان أطول من الشاشة: ${t.text}`);
    for (let k = 0; k < n && first + k < frames.length; k++) {
      const s = k / FPS, still = s > IN && s < n / FPS - OUT;
      const f = still ? `t${i}_hold.png` : `t${i}_${k}.png`;
      if (!fs.existsSync(path.join(tmp, f))) {
        await page.evaluate(x => { tl.time(x); }, still ? IN : s);
        await shot(f);
      }
      frames[first + k] = f;
    }
  }
  await b.close();
  frames.forEach((f, k) => fs.symlinkSync(f, path.join(tmp, `seq${String(k).padStart(5, '0')}.png`)));
  fs.writeFileSync(path.join(tmp, 'caps.ass'), ass.filter(l => !isTitle(l)).join('\n'));
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(proj, 'scenes/list.txt'),
    '-framerate', String(FPS), '-i', path.join(tmp, 'seq%05d.png'), '-i', path.join(proj, 'final.mp4'),
    '-filter_complex', `[0:v]ass=${path.join(tmp, 'caps.ass')}[v];[v][1:v]overlay=0:0,format=yuv420p[o]`,
    '-map', '[o]', '-map', '2:a', '-c:v', 'libx264', '-preset', 'fast', '-crf', '20', '-c:a', 'copy',
    '-movflags', '+faststart', '-t', String(total), out], { stdio: 'inherit' });
  fs.rmSync(tmp, { recursive: true });
  console.log(out);
})().catch(e => { console.error(e); process.exit(1); });
