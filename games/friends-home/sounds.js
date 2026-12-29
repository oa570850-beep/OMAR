// ===== المؤثرات المسجّلة: ملفان في snd/، وفي هذا الجدول موضع كل صوت ومدته بالثواني =====
// snd('win') يشغّل صوتًا ويعيد false إذا لم يجهز الملف بعد، فيعزف المستدعي نغمته القديمة: snd('win') || tone(…)
// hold('scrub') صوت مستمر: يبقى ما دام يُستدعى، ويخفت وحده بعد توقف الاستدعاء. وcry('cat', true) صوت حيوان حزين
// الأوصاف التي وُلّدت بها الأصوات، وطريقة استبدال صوت، في snd/README.md
const SND = {
  // عام
  pop: [0, 0.066], tap: [0.146, 0.052], no: [0.278, 0.441], crunch: [0.799, 0.248], gulp: [1.127, 0.35], jump: [1.557, 0.45], bump: [2.087, 0.23], splat: [2.397, 0.325], snowhit: [2.803, 0.117], throw: [3, 0.115], scoop: [3.195, 0.5], slap: [3.775, 0.104], spray: [3.959, 0.346], beep: [4.386, 0.35], plop: [4.815, 0.261], whack: [5.156, 0.11], win: [5.346, 0.652], laugh: [6.078, 1.2], hug: [7.358, 1.307], buy: [8.746, 0.643], go: [9.468, 0.995], boom: [10.544, 0.825], zap: [11.448, 0.776], drink: [12.304, 1.3], bath: [13.684, 1.072], tape: [14.835, 1.2], yawn: [16.115, 1.258], door: [17.453, 1.482], roll: [19.015, 0.975], cheer: [20.07, 1.421], star: [21.571, 0.5], coin: [22.151, 0.928], boing: [23.159, 0.8], skid: [24.039, 1], lose: [25.119, 0.954], magic: [26.153, 1.045], rocket: [27.278, 0.685], nitro: [28.043, 1.054], kiss: [29.177, 0.8],
  // أصوات الحيوانات: h_ فرِح، وs_ حزين
  h_panda: [30.057, 0.635], h_penguin: [30.772, 0.915], h_cow: [31.767, 0.979], h_chick: [32.826, 1.2], h_rabbit: [34.106, 0.349], h_cat: [34.535, 0.762], h_fox: [35.377, 0.657], h_frog: [36.114, 0.398], h_koala: [36.591, 1.2], h_lion: [37.871, 0.942], h_elephant: [38.893, 0.676], h_dino: [39.649, 0.827],
  s_panda: [40.557, 1.296], s_penguin: [41.932, 1.41], s_cow: [43.422, 1.5], s_chick: [45.002, 1.12], s_rabbit: [46.202, 1.296], s_cat: [47.578, 1.085], s_fox: [48.743, 1.195], s_frog: [50.018, 0.544], s_koala: [50.642, 0.744], s_lion: [51.466, 1.424], s_elephant: [52.971, 0.908], s_dino: [53.958, 1.256],
};
const LOOPS = { shower: [0.1, 3.88], scrub: [4.26, 3.88], towel: [8.42, 3.88], brush: [12.58, 3.88], street: [16.74, 11.88], park: [28.9, 11.88], wind: [41.06, 11.88], night: [53.22, 11.88] };
const sound = { fx: null, loop: null, on: false, last: {}, held: {} };
// الآيفون يعدّ صوت الصفحة رنينًا، فيكتمه زر الصامت. نطلب منه نوع «التشغيل» كما في الأغاني والفيديو، ونوع التسجيل ما دام الميكروفون مفتوحًا، وإلا منعه
// الأجهزة القديمة بلا audioSession: ملف صامت يدور في الخلفية يؤدي الغرض نفسه
const IOS = /iP(hone|ad|od)/.test(navigator.userAgent) || /Mac/.test(navigator.userAgent) && navigator.maxTouchPoints > 1;
function soundMode(tap) {
  const mic = sound.mic || talk.cap || chat.rec, want = mic ? 'play-and-record' : save.sound || performance.now() - talk.hot < 3e4 ? 'playback' : 'ambient', s = navigator.audioSession;
  if (s) { try { if (s.type !== want) s.type = want; } catch { } return; } if (!IOS) return;
  if (want !== 'playback' || document.hidden) return sound.mute?.pause(); if (!tap || sound.mute && !sound.mute.paused) return;
  if (!sound.mute) { const n = 4000, d = new DataView(new ArrayBuffer(44 + n)), w = (o, t) => [...t].forEach((c, i) => d.setUint8(o + i, c.charCodeAt(0))); w(0, 'RIFF'); d.setUint32(4, 36 + n, true); w(8, 'WAVEfmt '); d.setUint32(16, 16, true); d.setUint16(20, 1, true); d.setUint16(22, 1, true); d.setUint32(24, 8000, true); d.setUint32(28, 8000, true); d.setUint16(32, 1, true); d.setUint16(34, 8, true); w(36, 'data'); d.setUint32(40, n, true); for (let i = 0; i < n; i++) d.setUint8(44 + i, 128); sound.mute = new Audio(URL.createObjectURL(new Blob([d], { type: 'audio/wav' }))); sound.mute.loop = true; }
  sound.mute.play().catch(() => { });
}
function soundLoad() { // بعد أول لمسة، حتى لا يبطئ فتح اللعبة
  if (sound.on || !ac) return; sound.on = true;
  const get = async (k, f, n = 0) => { try { const r = await fetch(f); if (!r.ok) throw 0; const b = await r.arrayBuffer(); sound[k] = await new Promise((ok, no) => ac.decodeAudioData(b, ok, no)); } catch { if (n < 2 && !location.protocol.startsWith('file')) setTimeout(() => get(k, f, n + 1), 4000 * (n + 1)); } };
  get('fx', 'snd/fx.mp3'); get('loop', 'snd/loop.mp3');
}
const soundOk = () => save.sound && ac && (ac.state === 'running' || performance.now() - woke < 400);
function snd(k, vol = .5, rate = 1, wait = 0) {
  if (!save.sound) return true; const at = SND[k], now = performance.now(); if (!sound.fx || !at || !soundOk()) return false;
  if (now - (sound.last[k] || -99) < 45 && !wait) return true; sound.last[k] = now; // الصوت نفسه مرتين في اللحظة ذاتها ضجيج
  const s = ac.createBufferSource(), g = ac.createGain(); s.buffer = sound.fx; s.playbackRate.value = rate; g.gain.value = vol * (save.set.vol ?? 1); s.connect(g).connect(ac.destination); s.start(ac.currentTime + wait, at[0], at[1]); return true;
}
function hold(k, vol = .3, ms = 220) {
  if (!sound.loop || !soundOk() || document.hidden) return false; const L = LOOPS[k], now = ac.currentTime; let h = sound.held[k];
  if (!h) { const s = ac.createBufferSource(), g = ac.createGain(); s.buffer = sound.loop; s.loop = true; s.loopStart = L[0]; s.loopEnd = L[0] + L[1]; g.gain.value = 0; s.connect(g).connect(ac.destination); s.start(now, L[0] + Math.random() * L[1] * .8); h = sound.held[k] = { s, g }; }
  h.end = performance.now() + ms; h.g.gain.setTargetAtTime(vol * (save.set.vol ?? 1), now, ms > 400 ? .5 : .05); return true;
}
function soundTick() { // يوقف ما لم يعد أحد يطلبه
  const t = performance.now(); for (const k in sound.held) { const h = sound.held[k]; if (t < h.end && save.sound) continue; delete sound.held[k]; h.g.gain.cancelScheduledValues(ac.currentTime); h.g.gain.setTargetAtTime(0, ac.currentTime, .06); h.s.stop(ac.currentTime + .5); }
}
const cry = (id, sad, vol = .45) => snd((sad ? 's_' : 'h_') + id, vol, .96 + Math.random() * .1); // اختلاف بسيط كل مرة
// صوت المكان تحت الموسيقى. يُستدعى من musicTick، فيتبع زر الموسيقى والاستراحة وتسجيل الصوت
const PLACE = { street: ['street', .3], park: ['park', .2], sleep: ['night', .28], snow: ['wind', .3], run: ['park', .12], fly: ['wind', .16] };
