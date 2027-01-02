// ===== اللوبي والتحدث المباشر: زر الميكروفون وزر السماعة في كل الألعاب، ومكان يجتمع فيه حتى أربعة أصدقاء =====
// الصوت يمر من الخادم (apps/friends-server/src/talk.js) في لحظته، ولا يُسجَّل ولا يُحفظ. ولا يسمعك إلا أصدقاؤك المقبولون الموجودون معك
// القنوات: اللوبي يبقى مفتوحًا حيثما ذهبت، وغرفة السباق الخاصة والبيت لهما قناتان تُفتحان وتُغلقان وحدهما. من كان في قناتين مع صديقه يُسمع من واحدة
// قطعة الصوت: عُشر ثانية، ١٦ ألف عيّنة في الثانية، ADPCM بأربعة بتات (نحو ٨ كيلوبايت في الثانية)، ولا يُرسل شيء أثناء السكوت
const talk = { mic: false, nets: {}, party: '', src: {}, mute: new Set(), hot: 0, cap: null, sel: null, go: null, wait: 0, next: 0 };
const TALK_HZ = 16000, TALK_N = 1600;

// ----- ضغط الصوت وفكّه (IMA ADPCM). أول ثلاثة بايتات حالة البداية، فكل قطعة تُفكّ وحدها -----
const ADX = [-1, -1, -1, -1, 2, 4, 6, 8], ADS = (() => { const l = [7]; while (l.length < 89) l.push(0); const s = '7 8 9 10 11 12 13 14 16 17 19 21 23 25 28 31 34 37 41 45 50 55 60 66 73 80 88 97 107 118 130 143 157 173 190 209 230 253 279 307 337 371 408 449 494 544 598 658 724 796 876 963 1060 1166 1282 1411 1552 1707 1878 2066 2272 2499 2749 3024 3327 3660 4026 4428 4871 5358 5894 6484 7132 7845 8630 9493 10442 11487 12635 13899 15289 16818 18500 20350 22385 24623 27086 29794 32767'; return s.split(' ').map(Number); })();
function adStep(st, n) { const s = ADS[st.i]; let d = s >> 3; if (n & 4) d += s; if (n & 2) d += s >> 1; if (n & 1) d += s >> 2; st.p = clamp(st.p + (n & 8 ? -d : d), -32768, 32767); st.i = clamp(st.i + ADX[n & 7], 0, 88); return st.p; }
function adPack(f, st) { const b = new Uint8Array(3 + f.length / 2), v = new DataView(b.buffer); v.setInt16(0, st.p, true); b[2] = st.i; for (let k = 0; k < f.length; k++) { const x = clamp(Math.round(f[k] * 32767), -32768, 32767); let d = x - st.p, n = 0, s = ADS[st.i]; if (d < 0) { n = 8; d = -d; } if (d >= s) { n |= 4; d -= s; } s >>= 1; if (d >= s) { n |= 2; d -= s; } s >>= 1; if (d >= s) n |= 1; adStep(st, n); b[3 + (k >> 1)] |= k & 1 ? n << 4 : n; } return b; }
function adOpen(b) { const st = { p: new DataView(b.buffer, b.byteOffset).getInt16(0, true), i: clamp(b[2], 0, 88) }, f = new Float32Array((b.length - 3) * 2); for (let k = 0; k < f.length; k++) f[k] = adStep(st, k & 1 ? b[3 + (k >> 1)] >> 4 : b[3 + (k >> 1)] & 15) / 32768; return f; }

// ----- الاتصال بقناة -----
function talkOpen(ch) {
  const n = talk.nets[ch] = { ch, ps: [], me: -1, host: -1, l: 1, sig: '' }, P = save.pal, w = n.w = new WebSocket(`${SERVER.replace(/^http/, 'ws')}/talk/${ch}?v=1&p=${P.id}&a=${palA()}&at=${talkAt()}`, ['k' + P.key]); w.binaryType = 'arraybuffer';
  const beat = setInterval(() => { if (w.readyState === 1) w.send('hi'); }, 25000), end = why => { clearInterval(beat); if (n.over) return; n.over = true; delete talk.nets[ch]; talkLost(n, why); };
  n.say = o => { if (w.readyState === 1) w.send(o instanceof Uint8Array ? o : JSON.stringify(o)); }; n.close = () => { n.over = true; clearInterval(beat); if (talk.nets[ch] === n) delete talk.nets[ch]; w.close(); };
  w.onmessage = e => { if (n.over || e.data === 'ok') return; if (typeof e.data !== 'string') return talkHear(n, new Uint8Array(e.data)); let m; try { m = JSON.parse(e.data); } catch { return; } if (m.t === 'no') return end(m.why); talkMsg(n, m); }; w.onclose = w.onerror = () => end('lost');
}
function talkLost(n, why) {
  talk.wait = performance.now() + (why === 'lost' ? 2500 : 30000); if (n.ch !== 'p' + talk.party) return talkDraw();
  if (why === 'lost' && n.sig) return lobbyDraw(); talk.party = ''; if (lobbyOn()) $('lobby').hidden = true; toast({ full: _('اللوبي ممتلئ.'), friend: _('هذا اللوبي لأصدقاء صاحبه فقط.') }[why] || _('انقطع الاتصال. حاول مرة أخرى.'), 2800); talkDraw();
}
const talkMine = () => talk.nets['p' + talk.party], talkAt = () => mode === 'play' && G ? G.id : lobbyOn() ? 'lobby' : 'home';
const talkCan = () => !!SERVER && palUp && !!save.pal?.reg, talkOthers = () => Object.values(talk.nets).flatMap(n => n.ps.filter(p => p.i !== n.me));
function talkWant() { // القنوات التي يجب أن تكون مفتوحة الآن
  if (!talkCan()) return Object.keys(talk.nets); const l = []; if (talk.party) l.push('p' + talk.party); if (chatOk()) { if (ns?.room && !ns.room.pub && net) l.push('r' + ns.room.code); if (vs?.code && vs.net) l.push('h' + vs.code); } return l;
}
function talkTick() {
  if (!SERVER) return; const want = talkWant(); for (const ch in talk.nets) if (!want.includes(ch)) talk.nets[ch].close(); if (performance.now() > talk.wait) for (const ch of want) if (/^[prh]\d{5}$/.test(ch) && !talk.nets[ch]) talkOpen(ch);
  if (talk.mic && (!want.length || !chatOk())) talkMic(false);
  const set = { t: 'set', mic: talk.mic ? 1 : 0, ear: save.set.ear === false ? 0 : 1, at: talkAt(), a: palA() }, sig = JSON.stringify([set, chatOk(), save.pal?.list.filter(p => p.ok).map(p => p.c)]); for (const n of Object.values(talk.nets)) if (n.sig && n.sig !== sig) { n.sig = sig; n.say(set); }
  talkDraw();
}
setInterval(talkTick, 400);
function talkMsg(n, m) {
  if (m.t === 'in' && Array.isArray(m.ps)) {
    const old = n.ps.length; n.sig ||= '-'; n.me = m.me; n.host = m.host; n.l = okLv(m.l); n.ps = m.ps.slice(0, 4).map(p => ({ i: int(p.i, 0, 3), a: animal(p.a), at: String(p.at), mic: !!p.mic, ear: !!p.ear, f: !!p.f, c: isPal(p.c) ? p.c : '', n: typeof p.n === 'string' ? cleanName(p.n) : '' }));
    if (n.ch[0] === 'p' && old && n.ps.length > old) snd('door', .4) || sfx.friend(); if (n.ch === 'p' + talk.party) { for (const c of talk.first?.splice(0) || []) lobbyAsk(c); lobbyDraw(); } talkDraw();
  }
  if (m.t === 'mute') { talkMic(false); toast(_('العبارات والصوت متوقفة عندك لأيام بسبب بلاغات.'), 3000); }
  if (n.ch !== 'p' + talk.party) return; const p = n.ps.find(p => p.i === m.i); if (!p) return;
  if (m.t === 'e' && chat.on && EMOTES[m.k]) lobbyEmote(m.i, EMOTES[m.k]);
  if (m.t === 'go' && /^\d{5}$/.test(m.r)) { // صاحب اللوبي بدأ اللعب، أو أحدنا فتح بيته: ندخل معه. ومن كان في وسط لعبة تصله دعوة
    const k = m.k === 'home' ? 'home' : 'race'; if (mode !== 'off' || busy) return palLater(palOf(p.c) || { c: p.c, a: p.a, n: '' }, m.r, k); lobbyHide(); if (k === 'home') return void enterHouse({ code: m.r }); leaveHouse(); openNet(); connect({ code: m.r });
  }
}
const talkName = (n, p) => p.i === n.me ? _('أنت') : (palOf(p.c)?.n || p.n || byId[p.a].name);

// ----- الميكروفون -----
// تحويل الصوت إلى ١٦ ألف عيّنة في الثانية. تعمل داخل AudioWorklet، وعند تعذّره في الصفحة نفسها
function talkCut(rate, out) { const r = rate / 16000; let b = new Float32Array(1600), n = 0, p = 0, l = 0; return x => { while (p < x.length) { const i = Math.floor(p), a = i ? x[i - 1] : l; b[n++] = a + (x[i] - a) * (p - i); if (n === 1600) { out(b); b = new Float32Array(1600); n = 0; } p += r; } p -= x.length; l = x[x.length - 1]; }; }
async function talkCap() {
  const s = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true, autoGainControl: true, channelCount: 1 } }), c = { s, nodes: [], st: { p: 0, i: 0 }, floor: .004, keep: 0, last: null };
  try {
    const src = ac.createMediaStreamSource(s), f = ac.createBiquadFilter(), mute = ac.createGain(); f.type = 'lowpass'; f.frequency.value = 7000; mute.gain.value = 0; let w; const got = b => { if (talk.cap === c) talkSend(c, b); };
    try { const u = URL.createObjectURL(new Blob([`${talkCut};registerProcessor('cut',class extends AudioWorkletProcessor{constructor(){super();this.f=talkCut(sampleRate,b=>this.port.postMessage(b,[b.buffer]))}process([[x]]){if(x)this.f(x);return true}})`], { type: 'text/javascript' })); await ac.audioWorklet.addModule(u); URL.revokeObjectURL(u); w = new AudioWorkletNode(ac, 'cut'); w.port.onmessage = e => got(e.data); }
    catch { w = ac.createScriptProcessor(2048, 1, 1); const cut = talkCut(ac.sampleRate, got); w.onaudioprocess = e => cut(e.inputBuffer.getChannelData(0)); }
    src.connect(f).connect(w).connect(mute).connect(ac.destination); c.nodes = [src, f, w, mute]; s.getAudioTracks()[0].onended = () => { if (talk.cap === c) talkMic(false); }; return c;
  } catch (e) { s.getTracks().forEach(t => t.stop()); throw e; }
}
function talkSend(c, f) { // لا نرسل السكوت: الحد يتبع ضجيج المكان
  let e = 0; for (const x of f) e += x * x; e = Math.sqrt(e / f.length); c.floor = clamp(c.floor + (e - c.floor) * (e < c.floor ? .3 : .008), .0008, .03); if (e > Math.max(.006, c.floor * 2.2)) { if (!c.keep && c.last) out(c.last); c.keep = 6; } c.last = c.keep ? null : f; if (!c.keep) return; c.keep--; talk.me = performance.now(); out(f);
  function out(f) { const b = adPack(f, c.st); for (const n of Object.values(talk.nets)) if (n.ps.some(p => p.i !== n.me && p.f && p.ear)) n.say(b); }
}
async function talkMic(on) {
  if (!on) { const c = talk.cap; talk.cap = null; talk.mic = false; if (c) { c.s.getTracks().forEach(t => t.stop()); for (const x of c.nodes) x.disconnect(); if (c.nodes[2]?.port) c.nodes[2].port.onmessage = null; } return talkDraw(); }
  if (talk.mic || talk.busy) return; talk.busy = true; audio(); sound.mic = true; soundMode(); let c; try { c = await talkCap(); } catch { toast(_('لم نستطع تشغيل الميكروفون. اسمح به من إعدادات المتصفح أو الهاتف.'), 3600); } talk.busy = sound.mic = false; if (!c) return;
  talk.cap = c; talk.mic = true; talkTick(); const l = talkOthers(); toast(l.length && !l.some(p => p.f) ? _('لا يسمعك إلا أصدقاؤك. أضف من معك صديقًا أولًا.') : _('الميكروفون يعمل. يسمعك أصدقاؤك الذين معك فقط.'), 2600);
}
function talkMicTap() {
  audio(); if (talk.mic) { sfx.pop(); return talkMic(false); } if (!chat.on) return toast(_('الرسائل متوقفة. يشغّلها شخص بالغ من الإعدادات.'), 2800); if (!chatOk()) return toast(_('التحدث بالصوت لمن عمره ١٣ سنة فما فوق.'), 2600);
  if (!talkWant().length || !talkCan()) { if (mode === 'play') return toast(_('افتح اللوبي واجتمع بأصدقائك لتتحدثوا.'), 2600); return openLobby(); } talkMic(true);
}
function talkEarTap() { audio(); const on = save.set.ear === false; save.set.ear = on; store(); if (!on) for (const c in talk.src) talkCutOff(c); sfx.pop(); toast(on ? _('السماعة تعمل.') : _('السماعة مغلقة. لن تسمع أصدقاءك.')); talkTick(); }
document.addEventListener('visibilitychange', () => { if (document.hidden && talk.mic) talkMic(false); }); // لا نسمع اللاعب واللعبة في الخلفية

// ----- السماعة: مهلة قصيرة تعوّض تفاوت الشبكة -----
function talkHear(n, b) {
  const p = n.ps.find(p => p.i === b[0]), now = performance.now(); if (!p?.f || p.i === n.me || !palOf(p.c)?.ok || save.set.ear === false || !chatOk() || talk.mute.has(p.c) || b.length < 8 || b.length > 1500) return;
  let s = talk.src[p.c]; if (s && s.ch !== n.ch && now - s.t < 1000) return; if (!s) s = talk.src[p.c] = { next: 0, l: 0 }; s.ch = n.ch; s.t = now; talk.hot = now; if (ac?.state !== 'running' || document.hidden) return;
  if (!s.g) { s.g = ac.createGain(); s.g.gain.value = 1; s.f = ac.createBiquadFilter(); s.f.type = 'lowpass'; s.f.frequency.value = 7200; s.f.connect(s.g).connect(ac.destination); }
  const f = adOpen(b.slice(1)), R = ac.sampleRate, r = TALK_HZ / R, len = Math.round(f.length / r), a = ac.createBuffer(1, len, R), d = a.getChannelData(0), t = ac.currentTime; if (s.next < t) { s.next = t + .14; s.l = 0; } if (s.next > t + .6) return; // تأخر كثيرًا: نترك قطعة لنلحق
  for (let k = 0; k < len; k++) { const q = (k + 1) * r - 1, i = Math.floor(q), x = i < 0 ? s.l : f[i], y = f[Math.min(i + 1, f.length - 1)]; d[k] = x + (y - x) * (q - i); } s.l = f.at(-1);
  const o = ac.createBufferSource(); o.buffer = a; o.connect(s.f); o.start(Math.round(s.next * R) / R); s.next += len / R;
}
function talkCutOff(c) { const s = talk.src[c]; if (s?.g) s.g.disconnect(); delete talk.src[c]; }
const talkLoud = c => performance.now() - (talk.src[c]?.t || -9e3) < 450;

// ----- الزران فوق كل شاشة، ومعهما وجه من يتكلم الآن -----
const TK = { mic: '<path d="M12 3a3 3 0 0 0-3 3v6a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3zM5 11.500a7 7 0 0 0 14 0M12 18.500V22"/>', ear: '<path d="M4 9.500v5h4l5 4.500V5L8 9.500zM16.500 9q2 3 0 6M19 6.500q4 5.500 0 11"/>', off: '<path d="M4 3l16 18" stroke="#ff3b57" stroke-width="3.600"/>' }, tkIc = (k, on) => `<svg viewBox="0 0 24 24">${TK[k]}${on ? '' : TK.off}</svg>`;
const talkBtn = (k, on) => `<button class="round${on ? ' on' : ''}" data-tk="${k}" aria-pressed="${on}" aria-label="${k === 'mic' ? _('الميكروفون') : _('السماعة')}">${tkIc(k, on)}</button>`;
function talkDraw() {
  const e = $('talk'); if (!SERVER || !e) return; const on = Object.keys(talk.nets).length > 0, play = mode === 'play' || mode === 'pause', lob = lobbyOn(), sheet = [...document.querySelectorAll('.sheet:not([hidden]) .ph')].at(-1);
  e.hidden = !((play || on || !!vs || !!sheet && ns?.view === 'room') && !lob && $('chat').hidden && mode !== 'pads' && (play || !!vs || !!sheet || !startUp())); if (lob) lobbyLoud(); if (e.hidden) return;
  // داخل النوافذ والبيت: في السطر الأعلى بين العنوان وزر الإغلاق. وفي غيرها: في مكان فارغ
  const row = sheet || (vs && !play ? document.querySelector('#visit .vTop') : null), home = row || (play ? $('play') : document.body); if (e.parentNode !== home) { talk.spot = null; row ? home.insertBefore(e, home.lastElementChild) : home.append(e); } e.className = row ? 'inRow' : play ? 'inPlay' : 'inHome';
  const say = [...new Map(talkOthers().filter(p => p.c && talkLoud(p.c)).map(p => [p.c, p])).values()], pals = talkMine()?.ps.length || 0, ear = save.set.ear !== false, door = talk.party && !play && (row || innerHeight > 620 || innerWidth > innerHeight), sig = [talk.mic, ear, lang, door ? pals : '', say.map(p => p.a)].join('|');
  if (sig !== e.dataset.s) { // من يتكلم يظهر وجهه داخل زر السماعة، فلا نحتاج إلى مكان آخر
    e.dataset.s = sig; e.innerHTML = talkBtn('mic', talk.mic) + talkBtn('ear', ear) + (door ? `<button class="round lob" data-tk="lob" aria-label="${_('اللوبي')}">${LOB_IC}<i>${num(pals)}</i></button>` : ''); if (ear && say.length) { const b = e.querySelector('[data-tk=ear]'); b.classList.add('tkF'); b.innerHTML = `<span>${face(say[0].a)}</span>${say.length > 1 ? `<i>${num(say.length)}</i>` : ''}`; }
  }
  e.classList.toggle('me', talk.mic && performance.now() - (talk.me || -9e3) < 350); if (row) e.style.cssText = ''; else talkPlace(e, play);
}
// يبحث عن أقرب مكان فارغ لا يغطي زرًا ولا رقمًا، ويبقى فيه ما دام فارغًا. القياس بإحداثيات الشاشة، وفي اللعبة المقلوبة بإحداثياتها
function talkBoxes(play) {
  const root = play ? $('play') : !$('clinic').hidden ? $('clinic') : $('home').hidden ? $('street') : $('home'), box = r => play && turned ? [r.top, innerWidth - r.right, r.bottom, innerWidth - r.left] : [r.left, r.top, r.right, r.bottom], hard = [], soft = [];
  for (const x of [...root.querySelectorAll('button,input,.pill,.card,#hR,#meters>*,#act,h1,h2,#dy,#clSay'), ...(play || root.id === 'clinic' ? [] : document.querySelectorAll('#ptsBox,#nav button,#bSet'))]) { if (x.closest('#talk,.spot') || x.id === 'spot') continue; const r = x.getBoundingClientRect(); if (r.width > 3 && getComputedStyle(x).visibility !== 'hidden') hard.push(box(r)); }
  if (play && G) { if (PLAY[G.id].pads0) for (const [, x, y, r] of padList()) hard.push([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S]); if (G.id === 'car') for (const x of [26, VW - 122]) hard.push([x * S, (VH - 106) * S, (x + 96) * S, (VH - 20) * S]); if (G.id === 'car') hard.push([(VW / 2 - 105) * S, (VH - 156) * S, (VW / 2 + 80) * S, (VH - 116) * S]); if (G.id === 'pop') hard.push([(VW / 2 - 40) * S, (VH - 150) * S, (VW / 2 + 90) * S, (VH - 62) * S]); }
  else for (const x of root.querySelectorAll('#petBox,#say,#spot,.spot')) { const r = x.getBoundingClientRect(); if (r.width > 3) { const q = box(r), i = x.id === 'petBox' ? r.width * .35 : 0; q[0] -= i; q[2] += i; soft.push(q); } } return { hard, soft };
}
const boxHit = (a, b, m) => a[0] < b[2] + m && a[2] > b[0] - m && a[1] < b[3] + m && a[3] > b[1] - m;
function talkPlace(e, play) {
  const W = play && turned ? innerHeight : innerWidth, H = play && turned ? innerWidth : innerHeight, n = e.children.length, L = n * 48 - 6, { hard, soft } = talkBoxes(play), key = [W, H, n, play && G?.id, view].join(), o = talk.spot, at = (x, y, c) => [x, y, x + (c ? 42 : L), y + (c ? L : 42)];
  if (o && o.key === key && !hard.some(b => boxHit(at(o.x, o.y, o.col), b, 1)) && !soft.some(b => boxHit(at(o.x, o.y, o.col), b, 0))) return; const wide = W > H, [px, py] = play ? wide ? [66, 12] : [(W - L) / 2, H - 52] : [W - 56, H * .42]; let best = null;
  for (const m of [7, 2]) { for (const col of play ? [false, true] : [true, false]) for (let y = m; y <= H - (col ? L : 42) - m; y += 6) for (let x = W - (col ? 42 : L) - m; x >= m; x -= 6) { const b = at(x, y, col); let c = Math.hypot(x - px, y - py) + (col === !play ? 0 : 70); if (play) c += Math.max(0, Math.min(x, y, W - b[2], H - b[3]) - 14) * 2; if (best && c >= best.c || hard.some(q => boxHit(b, q, m))) continue; for (const q of soft) if (boxHit(b, q, 0)) c += 150 + 900 * (Math.min(b[2], q[2]) - Math.max(b[0], q[0])) * (Math.min(b[3], q[3]) - Math.max(b[1], q[1])) / (42 * L); if (!best || c < best.c) best = { x, y, col, c, key }; } if (best) break; }
  talk.spot = best; if (!best) { e.hidden = true; return; } e.style.cssText = `left:${best.x}px;top:${best.y}px;flex-direction:${best.col ? 'column' : 'row'}`;
}
const LOB_IC = '<svg viewBox="0 0 24 24"><circle cx="8" cy="8" r="3.500"/><circle cx="17" cy="9.500" r="2.700"/><path d="M2 20q0-6.500 6-6.500t6 6.500zM14.500 14.500q6.500-1.500 7 5.500h-5"/></svg>';
function talkTap(e) { const k = e.target.closest('[data-tk]')?.dataset.tk; if (!k) return; e.stopPropagation(); if (k === 'mic') talkMicTap(); if (k === 'ear') talkEarTap(); if (k === 'lob') { audio(); sfx.pop(); leaveHouse(); openLobby(); } }
$('talk').onclick = talkTap;

// ----- شاشة اللوبي -----
const lobbyOn = () => !$('lobby').hidden;
const lobbyHide = () => { $('lobby').hidden = true; talkDraw(); };
function openLobby(code, first) {
  if (busy) return; if (!SERVER) return toast(_('اللعب مع الأصدقاء لم يُشغَّل بعد في هذه النسخة.')); audio(); if (mode !== 'off') playMode('off'); closeNet(); $('net').hidden = $('sets').hidden = true; closeChat();
  if (!save.pal) { save.pal = newPal(); store(); } palWait = 0; palStart(); if (code && code !== talk.party) { talk.nets['p' + talk.party]?.close(); talk.party = code; } talk.party ||= String(10000 + crypto.getRandomValues(new Uint32Array(1))[0] % 90000); talk.first = first ? [first] : []; talk.wait = 0; talk.sel = talk.go = null; talk.asked ||= {};
  $('lobby').hidden = false; lobbyPic(); lobbyDraw(); talkTick();
}
function leaveLobby() { const n = talkMine(); talk.party = ''; talk.asked = {}; n?.close(); if (!talkWant().length) talkMic(false); lobbyHide(); }
function lobbyAsk(c) { const p = palOf(c); if (!p || !talk.party) return; talk.asked[c] = Date.now(); palNet?.say({ t: 'inv', c, r: talk.party, k: 'lobby' }); toast(_('أُرسلت الدعوة إلى {0}.', palName(p))); lobbyDraw(); setTimeout(lobbyDraw, 15100); }
function lobbyPic() { if (G || mode !== 'off') return; const e = $('loCv'); resize(); e.width = cv.width; e.height = cv.height; try { g.save(); drawBack(MAPS[0], 620, VH * (VW > VH ? .8 : .37), 0); g.restore(); e.getContext('2d').drawImage(cv, 0, 0); g.clearRect(0, 0, VW, VH); } catch { } }
addEventListener('resize', () => { if (lobbyOn()) setTimeout(lobbyPic, 150); });
const AT_NAME = a => a === 'lobby' ? _('في اللوبي') : a === 'home' ? _('في البيت') : GAMES.find(m => m.id === a)?.name || _('في البيت');
function lobbyDraw() {
  if (!lobbyOn()) return; const n = talkMine(), ps = n?.ps || [], boss = n && n.host === n.me, up = palUp && n?.sig, list = (save.pal?.list || []).filter(p => p.ok), free = list.filter(p => !ps.some(q => q.c === p.c)), sel = ps.find(p => p.i === talk.sel && p.i !== n.me), y = $('loBody').scrollTop;
  const shape = p => { const o = p.i === n.me ? pet() : null; return petSvg(p.a, { ...WELL, wear: o?.wear || {} }, { happy: true }); };
  const sig = JSON.stringify([ps.map(p => [p.i, p.a, p.c]), ps.length, lang, up]); if (sig !== $('loCast').dataset.s) { $('loCast').dataset.s = sig; $('loCast').innerHTML = up ? ps.map(p => `<button data-i="${p.i}"><span class="lp">${shape(p)}</span><b></b><small></small></button>`).join('') + '<i class="lx">+</i>'.repeat(4 - ps.length) : `<p>${_('جارٍ الاتصال…')}</p>`; }
  for (const p of ps) { const e = $('loCast').querySelector(`[data-i="${p.i}"]`); if (!e) continue; e.querySelector('b').innerHTML = `${p.i === n.host ? '<svg viewBox="0 0 24 24" class="cr"><path d="M4 18V8l4.500 4L12 5l3.500 7L20 8v10z" fill="#ffc928" stroke="#120c10" stroke-width="2" stroke-linejoin="round"/></svg>' : ''}<span>${safe(talkName(n, p))}</span>`; e.querySelector('small').innerHTML = tkIc('mic', p.i === n.me ? talk.mic : p.mic && !talk.mute.has(p.c)) + (p.ear ? '' : tkIc('ear', false)) + (p.at === 'lobby' ? '' : `<span>${AT_NAME(p.at)}</span>`); e.classList.toggle('sel', p.i === talk.sel); }
  const l = n?.l || 1; $('loBody').innerHTML = (sel ? `<div class="loSel"><b>${safe(talkName(n, sel))}</b>${sel.f ? `<button class="btn" data-l="mute">${talk.mute.has(sel.c) ? _('اسمع صوته') : _('اكتم صوته')}</button><button class="btn" data-l="chat">${_('تحدث')}</button>` : `<button class="btn go" data-l="add">${_('أضف صديقًا')}</button>`}</div>` : '')
    + `<div class="loTk">${talkBtn('mic', talk.mic)}${talkBtn('ear', save.set.ear !== false)}<div class="loE">${EMOTES.slice(0, 4).map((k, i) => `<button data-e="${i}" aria-label="${k}">${wrap(EMO[k])}</button>`).join('')}</div></div>`
    + (up && list.length === 0 ? `<p>${_('أضف أول صديق لك برمزه، ثم ادعه إلى اللعب.')}</p><button class="big" data-l="pals">${_('أضف صديقًا')}</button>` : '')
    + (up && ps.length < 4 && free.length ? `<p>${_('ادعُ أصدقاءك:')}</p><div class="pInv">${free.sort((a, b) => b.on - a.on).slice(0, 12).map(p => `<button class="btn${p.on ? '' : ' away'}" data-c="${p.c}" ${!p.on || Date.now() - (talk.asked?.[p.c] || 0) < 15000 ? 'disabled' : ''}>${face(animal(p.a))}<span>${safe(palName(p))}</span></button>`).join('')}</div>` : '')
    + (up ? (boss ? pickLevel({ l, pub: false }, true) : `<div class="nMap" style="${gamePic(lvOf(l).gi)}"><b>${lvOf(l).game.name}</b></div><p>${lvOf(l).map.name} · ${_('المرحلة {0}', num(lvOf(l).k))}</p>`)
      + (ps.length > 1 ? boss ? `<button class="big" data-l="start">${_('ابدؤوا اللعب معًا')}</button>` : `<p>${_('صاحب اللوبي يختار اللعبة ويبدأ.')}</p>` : `<p>${_('اجتمع بأصدقائك هنا، وتحدثوا والعبوا معًا.')}</p>`) + (ps.length > 1 && pet() ? `<button class="btn" data-l="home">${_('اجتمعوا في بيتي')}</button>` : '') : '')
    + `<button class="btn" data-l="out">${_('اخرج من اللوبي')}</button>`; $('loBody').scrollTop = y; lobbyLoud();
}
function lobbyLoud() { const n = talkMine(); if (n) for (const e of $('loCast').querySelectorAll('[data-i]')) { const p = n.ps.find(p => p.i === +e.dataset.i); e.classList.toggle('spk', !!p && (p.i === n.me ? talk.mic && performance.now() - (talk.me || -9e3) < 350 : talkLoud(p.c))); } }
function lobbyEmote(i, k) { const e = $('loCast').querySelector(`[data-i="${i}"]`); if (!e || !lobbyOn()) return; const b = document.createElement('span'); b.className = 'vEmo'; b.innerHTML = wrap(EMO[k]); e.append(b); setTimeout(() => b.remove(), 1900); k === 'laugh' ? haha() : sfx.star(); if (!calm) e.querySelector('.lp').animate([{ transform: 'none' }, { transform: 'translateY(-12%) rotate(-5deg)' }, { transform: 'none' }], { duration: 420, iterations: k === 'dance' ? 4 : 2 }); }
$('loX').onclick = () => { sfx.pop(); lobbyHide(); };
$('loCast').onclick = e => { const b = e.target.closest('[data-i]'), n = talkMine(); if (!b || !n) return; audio(); sfx.pop(); const i = +b.dataset.i; if (i === n.me) { n.say({ t: 'e', k: 1 }); return lobbyEmote(i, 'hello'); } talk.sel = talk.sel === i ? null : i; lobbyDraw(); };
$('loBody').onclick = e => {
  const b = e.target.closest('button'), n = talkMine(); if (!b) return; if (b.dataset.tk) { talkTap(e); return void setTimeout(lobbyDraw, 60); } audio(); sfx.pop(); const k = b.dataset.l, d = b.dataset, sel = n?.ps.find(p => p.i === talk.sel);
  if (k === 'out') return leaveLobby(); if (k === 'pals') { lobbyHide(); openNet(); return showPals(); } if (!n) return;
  if (d.set) return n.say({ t: 'pick', l: +d.set }); if (d.c) return lobbyAsk(d.c); if (d.e && Date.now() - talk.next > 350) { talk.next = Date.now(); n.say({ t: 'e', k: +d.e }); return lobbyEmote(n.me, EMOTES[+d.e]); }
  if (k === 'mute' && sel) { talk.mute.has(sel.c) ? talk.mute.delete(sel.c) : (talk.mute.add(sel.c), talkCutOff(sel.c)); return lobbyDraw(); } if (k === 'chat' && sel) return openChat(sel.c); if (k === 'add' && sel) { palNet?.say({ t: 'add', c: sel.c }); talk.sel = null; return lobbyDraw(); }
  if (k === 'home') { lobbyHide(); talk.go = 'home'; return void enterHouse({}); }
  if (k === 'start') { const l = n.l, s = clamp(n.ps.length, 2, 4); lobbyHide(); openNet(); ns.size = s; talk.go = 'race'; connect({ size: s }).catch(() => { }); ns.want = l; } // الغرفة بعدد الحاضرين، فيبدأ السباق حين يصل آخرهم
};
// فُتحت الغرفة أو البيت: نخبر من في اللوبي
function talkGo(k, r) { if (talk.go !== k) return; talk.go = null; setTimeout(() => talkMine()?.say({ t: 'go', k, r }), k === 'race' ? 500 : 0); }
const talkBack = () => { if (!talk.party || mode !== 'off') return false; $('net').hidden = true; openLobby(); return true; }; // بعد السباق أو الزيارة نعود إلى اللوبي
