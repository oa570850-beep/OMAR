// ===== الموسيقى: ألحان أصلية تعزفها اللعبة نفسها بلا ملفات، ولكل مكان ولعبة لحن =====
// mel: كل حرف ثُمن نغمة. a–g درجات السلم من الأولى إلى السابعة، والحرف الكبير أعلى بثمانية، و- يمد النغمة، و. سكوت
// prog: درجة التآلف لكل مقطع من ثمانية أحرف. وbeat الإيقاع: 0 بلا طبول، 1 خفيف، 2 سريع
const SONGS = {
  home: { bpm: 92, key: 60, prog: [1, 6, 4, 5, 1, 6, 4, 1], beat: 0, mel: 'c-e-g-e- f-e-c-.. d-f-a-f- e-d-b-.. c-e-g-C- B-a-e-.. f-a-g-d- c---....'.replace(/ /g, '') },
  street: { bpm: 84, key: 57, prog: [1, 4, 1, 5, 6, 4, 5, 1], beat: 0, mel: 'e-g-e-c- a-f-d-.. c-e-g-e- d---b-.. c-e-a-g- f-a-f-.. d-g-f-d- c---....'.replace(/ /g, '') },
  sleep: { bpm: 60, key: 60, prog: [1, 4, 1, 5], beat: 0, mel: 'e---g--- f---c--- e---c--- d-------'.replace(/ /g, '') },
  park: { bpm: 126, key: 65, prog: [1, 1, 4, 4, 5, 5, 1, 1], beat: 1, mel: 'c.eeg.ee C.gge.c. f.aaC.aa a.ffd.f. g.bbd.bb g.ffd.b. c.egC.ge c-..c-..'.replace(/ /g, '') },
  run: { bpm: 148, key: 62, prog: [1, 5, 6, 4, 1, 5, 4, 1], beat: 2, mel: 'c.ceg.eg b.gdg-.. a.aCe.Ca f.aCa-.. g.gCE.Cg d.gbg-.. a.fac.fa g.ecc-..'.replace(/ /g, '') },
  car: { bpm: 120, key: 55, prog: [1, 1, 4, 1, 5, 4, 1, 5], beat: 2, mel: 'cce.g.e. g.a.g-.. ffa.C.a. g.e.c-.. ddg.b.g. aaf.a-.. cceg.age d.b.g-..'.replace(/ /g, '') },
  fly: { bpm: 104, key: 67, prog: [4, 5, 3, 6, 4, 5, 1, 1], beat: 1, mel: 'a--fa-C- b--gb-.. g--eg-b- a---e-.. f--af-C- d--gb-.. C-g-e-g- c---....'.replace(/ /g, '') },
  catch: { bpm: 132, key: 60, prog: [1, 4, 5, 1, 6, 2, 5, 1], beat: 1, mel: 'e.g.c.e. f.a.f-.. d.g.b.g. e.c.e-.. a.C.a.e. f.d.a-.. g.f.d.b. c.c.c-..'.replace(/ /g, '') },
  pop: { bpm: 108, key: 63, prog: [1, 6, 2, 5, 3, 6, 4, 5], beat: 1, mel: 'g.e.c.e. a-e-C-.. f.d.a.f. g-d-b-.. b.g.e.g. C-a-e-.. a.f.c.f. g-f-d-..'.replace(/ /g, '') },
  snow: { bpm: 138, key: 67, prog: [1, 4, 5, 1, 6, 4, 5, 1], beat: 2, mel: 'e.e.e-.. f.a.f-a. g.b.d-.. e.g.c-.. a.C.E-C. f.a.C-.. b.b.g.d. c.e.c-..'.replace(/ /g, '') },
  gp: { bpm: 156, key: 57, prog: [6, 6, 4, 4, 1, 1, 5, 5], beat: 2, mel: 'a.aaC.aa e.a.C.E. f.ffa.ff C.a.f.a. c.cce.cc g.e.c.e. d.ddg.dd b.g.d.b.'.replace(/ /g, '') },
  stack: { bpm: 112, key: 65, prog: [1, 3, 4, 5, 1, 6, 4, 5], beat: 1, mel: 'c.e.g-e. g.b.g-.. a.f.C-a. g-f-d-.. e.g.C-g. a.C.a-e. f.a.f.d. b-d-g-..'.replace(/ /g, '') },
  tap: { bpm: 140, key: 60, prog: [1, 1, 5, 5, 6, 4, 5, 1], beat: 2, mel: 'c.c.eg.. e.e.gC.. d.d.gb.. b.g.d-.. a.a.Ce.. f.f.ac.. g.b.d.g. C.g.c-..'.replace(/ /g, '') },
};
const music = { id: '', bus: null, at: 0, i: 0, hum: null };
function songNow() { // أي لحن يناسب ما يراه اللاعب الآن. ويسكت في الاستراحة، وعند تسجيل رسالة صوتية أو سماعها
  if (!save.sound || save.set.music === false || document.hidden || chat.rec || (chat.au && !chat.au.paused)) return '';
  if (mode === 'play') return G?.race?.hold && !G.race.won ? '' : G?.id || ''; if (mode !== 'off') return '';
  if (!$('net').hidden || startUp()) return 'park'; if ($('home').classList.contains('inBed') && view === 'home') return 'sleep'; return view === 'street' ? 'street' : 'home';
}
function note(m, t, len, type, vol, to) { const o = ac.createOscillator(), v = ac.createGain(); o.type = type; o.frequency.value = 440 * 2 ** ((m - 69) / 12); v.gain.setValueAtTime(.0001, t); v.gain.linearRampToValueAtTime(vol, t + .015); v.gain.exponentialRampToValueAtTime(.0008, t + len); o.connect(v).connect(to); o.start(t); o.stop(t + len + .02); }
function drum(t, hz, len, vol, to) { const o = ac.createOscillator(), v = ac.createGain(); o.type = hz > 999 ? 'square' : 'sine'; o.frequency.setValueAtTime(hz, t); o.frequency.exponentialRampToValueAtTime(hz > 999 ? hz : 45, t + len); v.gain.setValueAtTime(vol, t); v.gain.exponentialRampToValueAtTime(.0008, t + len); o.connect(v).connect(to); o.start(t); o.stop(t + len); }
const DEG = [0, 2, 4, 5, 7, 9, 11], pitch = (key, d) => key + DEG[d % 7] + 12 * Math.floor(d / 7);
function musicTick() {
  soundMode();
  if (!ac || ac.state !== 'running') return; const id = songNow(), now = ac.currentTime, loud = .55 * (save.set.vol ?? 1) * (performance.now() - talk.hot < 900 ? .3 : 1); // تخفت الموسيقى حين يتكلم صديق
  if (id !== music.id) { // اللحن القديم يخفت، والجديد يبدأ
    for (const k in sound.held) sound.held[k].end = 0; // وصوت المكان القديم أيضًا
    const old = music.bus; if (old) { old.gain.cancelScheduledValues(now); old.gain.setTargetAtTime(0, now, .09); setTimeout(() => old.disconnect(), 700); } music.id = id; music.bus = null; music.i = 0; music.at = now + .25;
    if (id) { music.bus = ac.createGain(); music.bus.gain.value = loud; music.bus.connect(ac.destination); }
  }
  motor(now); soundTick(); const P = PLACE[id]; if (P) hold(P[0], P[1], 900); if (!id) return; const B = music.bus, s = SONGS[id], step8 = 30 / s.bpm; B.gain.setTargetAtTime(loud, now, .1); if (music.at < now) music.at = now + .05; // تأخر المؤقّت: نتابع من الآن
  while (music.at < now + .45) {
    const i = music.i++ % s.mel.length, c = s.mel[i], t = music.at, root = s.prog[Math.floor(i / 8) % s.prog.length] - 1; music.at += step8;
    if (c !== '-' && c !== '.') { let n = 1; while (s.mel[i + n] === '-') n++; const up = c < 'a', d = c.toLowerCase().charCodeAt(0) - 97 + (up ? 7 : 0); note(pitch(s.key + 12, d), t, step8 * n + .12, 'triangle', .1, B); }
    if (i % 4 === 0) note(pitch(s.key - 12, root), t, step8 * 3, 'sine', .16, B); if (i % 4 === 2) for (const q of [2, 4]) note(pitch(s.key, root + q), t, step8 * 1.6, 'sine', .035, B);
    if (s.beat && i % 4 === 0) drum(t, 130, .12, .16, B); if (s.beat && i % 4 === 2) drum(t, 5200, .03, .022, B); if (s.beat > 1 && i % 2) drum(t, 7400, .02, .014, B);
  }
}
// صوت محرك السيارة والطائرة، يعلو مع السرعة
function motor(now) {
  const on = mode === 'play' && save.sound && !document.hidden && !G?.race?.hold && (G?.id === 'car' || G?.id === 'fly' || G?.id === 'gp'); if (!on) { if (music.hum) { const { o, v } = music.hum; v.gain.setTargetAtTime(0, now, .05); o.stop(now + .4); music.hum = null; } return; }
  if (!music.hum) { const o = ac.createOscillator(), f = ac.createBiquadFilter(), v = ac.createGain(); o.type = 'sawtooth'; f.type = 'lowpass'; f.frequency.value = 420; v.gain.value = 0; o.connect(f).connect(v).connect(ac.destination); o.start(); music.hum = { o, v }; }
  const car = G.id !== 'fly', p = G.p; music.hum.o.frequency.setTargetAtTime(car ? 48 + Math.abs(p.v) * (G.id === 'gp' ? .09 : .14) + (G.gas ? 14 : 0) : G.up ? 128 : 100, now, .07); music.hum.v.gain.setTargetAtTime((car ? G.gas ? .04 : .028 : .026) * (save.set.vol ?? 1), now, .06);
}
setInterval(musicTick, 90);
// المتصفحات لا تسمح بالصوت إلا بعد لمسة، والآيفون يوقفه بعد مكالمة أو تبديل التطبيق: كل لمسة تعيده. وفي الخلفية يسكت كل شيء
for (const t of ['pointerup', 'touchend', 'click', 'keydown']) addEventListener(t, audio, { capture: true, passive: true });
document.addEventListener('visibilitychange', () => { if (document.hidden) ac?.suspend().catch(() => { }); else if (ac) audio(); });
