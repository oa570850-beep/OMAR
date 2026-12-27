// عناوين ومؤثرات متحركة بـ GSAP فوق الريلز.
// الاستعمال: node titles.cjs <مجلد المشروع> [اسم الملف الناتج]
// معاينة سريعة بالصور فوق final.mp4: node titles.cjs <مجلد المشروع> --stills 26.5,52.3 <صورة ناتجة>
// يقرأ أسطر Title من subs.ass، ويرسم اللوحات إطارًا إطارًا بخلفية شفافة، ثم يركّبها فوق
// scenes/*.mp4 مع الترجمة، ويأخذ الصوت من final.mp4. لا يغيّر final.mp4.
// إن وُجد motion.js في المشروع أضاف مؤثراته، ويعرّف window.motion = {titleShift, css, build(tl, add)}،
// وترجع build قائمة أزمنة ضربات الختم ليُضاف لها صوت.
const fs = require('fs'), os = require('os'), path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

const FPS = 30, W = 1080, H = 1920;
const proj = path.resolve(process.argv[2]);
const stills = process.argv[3] === '--stills' && process.argv[4].split(',').map(Number);
const out = stills ? path.resolve(process.argv[5]) : path.join(proj, process.argv[3] || 'final_gsap.mp4');
const secs = t => t.split(':').reduce((a, x) => a * 60 + parseFloat(x), 0);

const ass = fs.readFileSync(path.join(proj, 'subs.ass'), 'utf8').split('\n');
const isTitle = l => /^Dialogue:[^,]*,[^,]*,[^,]*,Title,/.test(l);
const titles = ass.filter(isTitle).map(l => {
  const p = l.split(',');
  return { from: secs(p[1]), to: secs(p[2]), text: p.slice(9).join(',').replace(/\{[^}]*\}|\u200f/g, '').replace(/\\N/g, ' ').trim() };
});
if (!titles.length) throw new Error('لا توجد أسطر Title في subs.ass');

const html = `<!doctype html><html><meta charset="utf-8"><style>
*{margin:0;box-sizing:border-box}body{width:${W}px;height:${H}px;background:transparent;overflow:hidden;
 font:700 60px/1.75 "Noto Kufi Arabic"}
#stage{position:fixed;inset:0;overflow:hidden}
.card{position:absolute;top:136px;left:50%;height:116px;white-space:nowrap;visibility:hidden}
.plate{position:absolute;inset:0;background:#14181f;border-radius:22px;border:4px solid #ffd778}
.text{position:relative;display:flex;gap:18px;align-items:center;height:100%;padding:0 46px;color:#ffd778;overflow:hidden}
.fx{position:absolute;visibility:hidden}</style><div id="stage"></div></html>`;

(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'gsap-titles-'));
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: W, height: H } });
  page.on('pageerror', e => { console.error(e); process.exit(1); });
  await page.setContent(html);
  await page.addScriptTag({ path: path.join(__dirname, 'gsap.min.js') });
  const fx = path.join(proj, 'motion.js');
  if (fs.existsSync(fx)) await page.addScriptTag({ path: fx });
  const hits = await page.evaluate(async ({ titles, W }) => {
    await document.fonts.load('700 60px "Noto Kufi Arabic"', 'ا');
    if (!document.fonts.check('700 60px "Noto Kufi Arabic"')) throw new Error('خط Noto Kufi Arabic غير مثبّت');
    const m = window.motion || {};
    if (m.css) document.head.append(Object.assign(document.createElement('style'), { textContent: m.css }));
    const add = (cls, inner) => {
      const e = Object.assign(document.createElement('div'), { className: cls, innerHTML: inner, dir: 'rtl' });
      document.getElementById('stage').append(e);
      return e;
    };
    const tl = window.tl = gsap.timeline({ paused: true });
    titles.forEach((t, i) => {
      const c = add('card', '<div class="plate"></div><div class="text"></div>'), q = gsap.utils.selector(c);
      q('.text')[0].append(...t.text.split(/\s+/).map(w => Object.assign(document.createElement('span'), { textContent: w })));
      const k = Math.min(1, W * 0.9 / c.offsetWidth);
      gsap.set(c, { xPercent: -50, y: m.titleShift?.[i] || 0, scale: k });
      tl.set(c, { autoAlpha: 1 }, t.from)
        .fromTo(q('.plate'), { scaleX: 0 }, { scaleX: 1, duration: 0.4, ease: 'back.out(1.5)' }, t.from)
        .fromTo(q('.text span'), { y: 90, autoAlpha: 0 },
          { y: 0, autoAlpha: 1, duration: 0.4, ease: 'power3.out', stagger: { amount: 0.2 } }, t.from + 0.18)
        .to(c, { y: '-=60', scale: 0.9 * k, autoAlpha: 0, duration: 0.4, ease: 'power2.in' }, t.to - 0.4);
    });
    return m.build?.(tl, inner => add('fx', inner)) || [];
  }, { titles, W });

  const total = parseFloat(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path.join(proj, 'final.mp4')]));
  if (stills) {
    const noTitles = path.join(tmp, 'caps.ass');
    fs.writeFileSync(noTitles, ass.filter(l => !isTitle(l)).join('\n'));
    for (const [i, t] of stills.entries()) {
      await page.evaluate(t => { tl.time(t); }, t);
      await page.screenshot({ path: path.join(tmp, 'o.png'), omitBackground: true });
      execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-ss', String(t), '-copyts', '-f', 'concat', '-safe', '0', '-i', path.join(proj, 'scenes/list.txt'),
        '-i', path.join(tmp, 'o.png'), '-filter_complex', `[0:v]ass=${noTitles}[v];[v][1:v]overlay=0:0:eof_action=repeat,scale=360:-1`, '-frames:v', '1', path.join(tmp, `p${i}.png`)]);
    }
    await b.close();
    const cols = Math.min(6, stills.length);
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', path.join(tmp, 'p%d.png'), '-vf', `tile=${cols}x${Math.ceil(stills.length / cols)}`, '-frames:v', '1', out]);
    fs.rmSync(tmp, { recursive: true });
    return;
  }
  // الإطارات المتطابقة تُصوَّر مرة واحدة
  const seen = new Map(), frames = Math.ceil(total * FPS);
  for (let k = 0; k < frames; k++) {
    const sig = await page.evaluate(t => { tl.time(t); return document.body.innerHTML; }, k / FPS);
    if (!seen.has(sig)) {
      seen.set(sig, `s${seen.size}.png`);
      await page.screenshot({ path: path.join(tmp, seen.get(sig)), omitBackground: true });
    }
    fs.symlinkSync(seen.get(sig), path.join(tmp, `seq${String(k).padStart(5, '0')}.png`));
  }
  await b.close();
  fs.writeFileSync(path.join(tmp, 'caps.ass'), ass.filter(l => !isTitle(l)).join('\n'));

  let audio = '', amap = ['-map', '2:a', '-c:a', 'copy'];
  if (hits.length) {
    audio = ';aevalsrc=0.5*sin(2*PI*(60+90*exp(-t*30))*t)*exp(-t*14)+0.22*(random(0)*2-1)*exp(-t*45):s=48000:d=0.5,'
      + `aformat=channel_layouts=stereo,asplit=${hits.length}${hits.map((_, i) => `[h${i}]`).join('')};`
      + hits.map((t, i) => `[h${i}]adelay=${Math.round(t * 1000)}:all=1[d${i}];`).join('')
      + `[2:a]${hits.map((_, i) => `[d${i}]`).join('')}amix=inputs=${hits.length + 1}:duration=first:normalize=0,alimiter=limit=0.9:level=0[a]`;
    amap = ['-map', '[a]', '-c:a', 'aac', '-b:a', '192k'];
  }
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(proj, 'scenes/list.txt'),
    '-framerate', String(FPS), '-i', path.join(tmp, 'seq%05d.png'), '-i', path.join(proj, 'final.mp4'),
    '-filter_complex', `[0:v]ass=${path.join(tmp, 'caps.ass')}[v];[v][1:v]overlay=0:0,format=yuv420p[o]${audio}`,
    '-map', '[o]', ...amap, '-c:v', 'libx264', '-preset', 'fast', '-crf', '20',
    '-movflags', '+faststart', '-t', String(total), out], { stdio: 'inherit' });
  fs.rmSync(tmp, { recursive: true });
  console.log(out, `${seen.size} إطارًا مرسومًا`);
})().catch(e => { console.error(e); process.exit(1); });
