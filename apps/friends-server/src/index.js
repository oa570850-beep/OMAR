// خادم اللعب الجماعي لـ«الحيوانات اللطيفة» على Cloudflare Workers
// الغرفة تعيش في الذاكرة وتختفي بخروج اللاعبين.
// من يفتح شاشة الأصدقاء يُحفظ له: رمز عشوائي، والحيوان المختار، ورموز أصدقائه ومن حظرهم، وعدد السباقات مع كل صديق. تُحذف بطلبه أو بعد ستة أشهر بلا دخول
import { DurableObject } from 'cloudflare:workers';
import { account } from './account.js';
import { site } from './site.js';
export { Login, Account } from './account.js';
export { Talk } from './talk.js';
import '../../../games/friends-home/names.js'; // nameBad: فحص الأسماء نفسه الذي في اللعبة
import remove from '../../friends-home/store/delete.html'; // صفحة حذف الحساب التي يطلب غوغل بلاي رابطها: <العنوان>/delete
import contact from '../../friends-home/store/contact.html'; // صفحة التواصل: <العنوان>/contact
import inbox from './inbox.html'; // صندوق البلاغات والرسائل لصاحب اللعبة، يفتحه المفتاح INBOX_KEY
import privacy from '../../friends-home/store/privacy.html'; // صفحة الخصوصية المطلوبة في المتجرين: <العنوان>/privacy
export const RULES = { version: 4, games: 9, maps: 16, perMap: 60, span: 6000, count: 3.5, fillWait: 15, silent: 20, pals: 30, keepDays: 180, maxMsg: 256, maxRate: 40, emotes: 12, acts: 6, phrases: 20, blocks: 200, reports: 3, muteDays: 7 }; // ثوانٍ
// مدة السباق، المعادلة نفسها في levels.js، وcheck.mjs يقارنهما
export const raceTime = n => 60 + (n - 1) % RULES.span % RULES.perMap;
export const okLevel = n => Number.isInteger(n) && n > 0 && n <= RULES.games * RULES.span && (n - 1) % RULES.span < RULES.maps * RULES.perMap; // رقم المرحلة: اللعبة ثم الخريطة ثم المرحلة
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json', 'access-control-allow-origin': '*' } });

const ids = (u, k) => (u.searchParams.get(k) || '').split(',').filter(x => /^[a-z]{2,12}$/.test(x)).slice(0, 8), pct = v => Number.isFinite(v) ? Math.max(0, Math.min(100, Math.round(v))) : 50;

// رؤوس الحماية لكل رد: اتصال مشفّر دائمًا، ولا تُعرض الصفحة داخل موقع آخر
export default {
  async fetch(req, env) {
    const r = await route(req, env); if (r.status === 101) return r;
    const o = new Response(r.body, r); for (const [k, v] of [['strict-transport-security', 'max-age=31536000'], ['x-content-type-options', 'nosniff'], ['x-frame-options', 'DENY'], ['referrer-policy', 'no-referrer']]) o.headers.set(k, v); return o;
  },
};
async function route(req, env) {
    const u = new URL(req.url), size = +u.searchParams.get('size'), okSize = [2, 3, 4].includes(size);
    const page = site(req, u.pathname); if (page) return page;
    if (u.pathname === '/privacy') return new Response(privacy, { headers: { 'content-type': 'text/html; charset=utf-8' } });
    const html = { '/contact': contact, '/inbox': inbox }[u.pathname];
    if (html && req.method === 'GET') return new Response(html, { headers: { 'content-type': 'text/html; charset=utf-8', 'referrer-policy': 'no-referrer', 'x-frame-options': 'DENY', 'cache-control': 'no-store' } });
    if (html && req.method === 'POST') {
      const t = await req.text(); let b; try { b = t.length < 5000 && JSON.parse(t); } catch { } if (!b) return json({ error: 'bad' }, 400); const box = env.LOBBY.get(env.LOBBY.idFromName('inbox'));
      if (html === contact) { const x = String(b.x || '').trim().slice(0, 1000), mail = String(b.mail || '').trim().slice(0, 120); return x ? json({ ok: await box.note({ k: 'msg', x, mail }) }) : json({ error: 'bad' }, 400); }
      if (!env.INBOX_KEY || typeof b.key !== 'string' || await hash(b.key) !== await hash(env.INBOX_KEY)) return json({ error: 'key' }, 403); return json({ list: await box.notes(typeof b.del === 'string' ? b.del : '') });
    }
    if (u.pathname === '/delete') return new Response(remove, { headers: { 'content-type': 'text/html; charset=utf-8', 'referrer-policy': 'no-referrer', 'x-frame-options': 'DENY' } });
    if (u.pathname.startsWith('/acc/')) return account(req, env, u);
    if (u.pathname === '/health') return json({ ok: true, version: RULES.version });
    if (+u.searchParams.get('v') !== (/^\/(quick|create|room)/.test(u.pathname) ? RULES.version : 1)) return json({ error: 'version' }, 409);
    const lobby = env.LOBBY.get(env.LOBBY.idFromName('main'));
    if (u.pathname === '/quick' && okSize) return json(await lobby.quick(size));
    if (u.pathname === '/create' && okSize) return json(await lobby.create(size, false));
    const m = u.pathname.match(/^\/room\/(\d{5})$/);
    if (m && req.headers.get('upgrade') === 'websocket') return env.ROOM.get(env.ROOM.idFromName(m[1])).fetch(req);
    if (u.pathname === '/house/new') return json(await lobby.house({ h: ids(u, 'h')[0] || 'box', d: ids(u, 'd') }));
    const hs = u.pathname.match(/^\/house\/(\d{5})$/);
    if (hs && req.headers.get('upgrade') === 'websocket') return env.HOUSE.get(env.HOUSE.idFromName(hs[1])).fetch(req);
    const tk = u.pathname.match(/^\/talk\/([prh]\d{5})$/); if (tk && req.headers.get('upgrade') === 'websocket') return env.TALK.get(env.TALK.idFromName(tk[1])).fetch(req);
    const c = u.pathname.match(/^\/pal\/([1-9]\d{7})$/);
    if (c && req.headers.get('upgrade') === 'websocket') return env.PAL.get(env.PAL.idFromName(c[1])).fetch(req);
    return json({ error: 'not found' }, 404);
}

// يوزّع اللاعبين على الغرف العامة، وينشئ رموز الغرف
export class Lobby extends DurableObject {
  open = new Map(); // رمز الغرفة العامة التي تنتظر لاعبين: {size, n, at}
  async create(size, pub) {
    for (let i = 0; i < 8; i++) {
      const code = String(10000 + crypto.getRandomValues(new Uint32Array(1))[0] % 90000);
      if (await this.env.ROOM.get(this.env.ROOM.idFromName(code)).init(code, size, pub)) return { code };
    }
    return { error: 'busy' };
  }
  async house(look) { for (let i = 0; i < 8; i++) { const code = String(10000 + crypto.getRandomValues(new Uint32Array(1))[0] % 90000); if (await this.env.HOUSE.get(this.env.HOUSE.idFromName(code)).open(code, look)) return { code }; } return { error: 'busy' }; }
  // طلب واحد في كل مرة، حتى لا تُفتح غرفة لكل لاعب إذا دخلوا في اللحظة نفسها
  quick(size) { return this.turn = (this.turn || Promise.resolve()).then(() => this.place(size)).catch(() => ({ error: 'busy' })); }
  async place(size) {
    const now = Date.now();
    for (const [code, r] of this.open) {
      if (now - r.at > 60000) { this.open.delete(code); continue; }
      if (r.size === size && r.n < size) { r.n++; return { code }; } // حجز المقعد، وتصحح الغرفة العدد بعد الدخول
    }
    const r = await this.create(size, true); if (r.code) this.open.set(r.code, { size, n: 1, at: now }); return r;
  }
  // ----- صندوق البلاغات والرسائل (نسخة منفصلة اسمها inbox). يُحذف كل شيء بعد ٩٠ يومًا -----
  async note(o) {
    const now = Date.now(); if (o.k === 'msg') { this.hour = (this.hour || []).filter(t => now - t < 36e5); if (this.hour.length >= 40) return false; this.hour.push(now); }
    const all = await this.ctx.storage.list({ prefix: 'n:' }); if (all.size >= 1000) await this.ctx.storage.delete([...all.keys()].slice(0, all.size - 999));
    await this.ctx.storage.put(`n:${String(now).padStart(15, '0')}:${crypto.randomUUID().slice(0, 8)}`, { ...o, at: now }); if (!await this.ctx.storage.getAlarm()) await this.ctx.storage.setAlarm(now + 864e5); return true;
  }
  // بلاغ عن لاعب. الجواب: هل أبلغ عنه ثلاثة لاعبين مختلفين خلال ٣٠ يومًا؟
  async report(by, c, why) { await this.note({ k: 'rep', by, c, why }); const who = new Set(); for (const o of (await this.ctx.storage.list({ prefix: 'n:' })).values()) if (o.k === 'rep' && o.c === c && Date.now() - o.at < 30 * 864e5) who.add(o.by); return who.size >= RULES.reports; }
  async notes(del) { if (/^n:[0-9a-f:]+$/.test(del)) await this.ctx.storage.delete(del); return [...await this.ctx.storage.list({ prefix: 'n:', reverse: true, limit: 300 })].map(([id, o]) => ({ id, ...o })); }
  async alarm() { const all = await this.ctx.storage.list({ prefix: 'n:' }), old = [...all].filter(([, o]) => Date.now() - o.at > 90 * 864e5).map(([k]) => k); for (let i = 0; i < old.length; i += 128) await this.ctx.storage.delete(old.slice(i, i + 128)); if (all.size > old.length) await this.ctx.storage.setAlarm(Date.now() + 864e5); }
  async update(code, size, n, waiting) { if (waiting && n > 0 && n < size) this.open.set(code, { size, n, at: Date.now() }); else this.open.delete(code); }
}

export class Room extends DurableObject {
  info = null; level = 1; seats = []; phase = 'wait'; timers = {};
  constructor(ctx, env) { super(ctx, env); this.cut = +env.RACE_SECONDS || 0; // يقصّر السباق في التجارب فقط
    ctx.blockConcurrencyWhile(async () => { this.info = await ctx.storage.get('info') || null; }); }
  async init(code, size, pub) {
    if (this.info && (this.seats.some(Boolean) || Date.now() - this.info.at < 60000)) return false;
    this.info = { code, size, pub, at: Date.now() }; this.seats = Array(size).fill(null); this.phase = 'wait'; this.level = pub ? 1 + Math.floor(Math.random() * RULES.games) * RULES.span + Math.floor(Math.random() * RULES.maps) * RULES.perMap + Math.floor(Math.random() * 5) : 1;
    await this.ctx.storage.put('info', this.info); await this.ctx.storage.setAlarm(Date.now() + 10 * 60000); return true;
  }
  async alarm() { if (this.seats.some(Boolean)) return this.ctx.storage.setAlarm(Date.now() + 10 * 60000); await this.close(); }
  async close() { for (const k in this.timers) clearTimeout(this.timers[k]); this.info = null; this.seats = []; this.phase = 'wait'; await this.ctx.storage.deleteAlarm(); await this.ctx.storage.deleteAll(); }

  async fetch(req) {
    const [client, ws] = Object.values(new WebSocketPair()), u = new URL(req.url), animal = u.searchParams.get('a') || ''; ws.accept();
    const deny = why => { ws.send(JSON.stringify({ t: 'no', why })); ws.close(4000, why); return new Response(null, { status: 101, webSocket: client }); };
    if (!this.info) return deny('none');
    if (!this.seats.length) this.seats = Array(this.info.size).fill(null);
    if (this.phase !== 'wait') return deny('started');
    const i = this.seats.indexOf(null); if (i < 0) return deny('full');
    const p = this.seats[i] = { ws, a: /^[a-z]{2,12}$/.test(animal) ? animal : 'panda', ready: true, pal: CODE(u.searchParams.get('p')) ? u.searchParams.get('p') : '', h: 0, f: 0, seen: Date.now(), n: 0, at: 0 };
    ws.addEventListener('message', e => this.hear(i, p, e.data));
    const gone = () => this.leave(i, p); ws.addEventListener('close', gone); ws.addEventListener('error', gone);
    this.roster(); this.maybeStart(); this.watch(); return new Response(null, { status: 101, webSocket: client });
  }
  list() { return this.seats.flatMap((p, i) => p ? [{ p, i }] : []); }
  send(p, o) { try { p.ws.send(JSON.stringify(o)); } catch { } }
  all(o, but = -1) { const s = JSON.stringify(o); for (const { p, i } of this.list()) if (i !== but) try { p.ws.send(s); } catch { } }
  host() { return this.seats.findIndex(Boolean); }
  roster() {
    const ps = this.list().map(({ p, i }) => ({ i, a: p.a, r: p.ready }));
    for (const { p, i } of this.list()) this.send(p, { t: 'room', code: this.info.code, size: this.info.size, pub: this.info.pub, l: this.level, host: this.host(), me: i, ps });
    if (this.info.pub) this.ctx.waitUntil(this.env.LOBBY.get(this.env.LOBBY.idFromName('main')).update(this.info.code, this.info.size, ps.length, this.phase === 'wait').catch(() => { }));
  }
  hear(i, p, data) {
    if (this.seats[i] !== p || typeof data !== 'string' || data.length > RULES.maxMsg) return;
    const now = Date.now(); if (now - p.at > 1000) { p.at = now; p.n = 0; } if (++p.n > RULES.maxRate) return; p.seen = now;
    let m; try { m = JSON.parse(data); } catch { return; }
    if (m?.t === 's' && this.phase === 'race') {
      const [x, y, v, f] = [m.x, m.y, m.v, m.f].map(n => Number.isFinite(n) ? Math.round(n) : 0); if (y > 500 || y < -200000 || Math.abs(x) > 1000) return;
      p.h = Math.max(p.h, Math.floor(-y / 10)); this.all({ t: 'p', i, x, y, v, f, h: p.h }, i);
      if (!p.f && Number.isFinite(m.d) && m.d > 0) p.f = Math.min(600000, Math.round(m.d));
      if (this.list().every(({ p }) => p.f)) this.finish();
    } else if (m?.t === 'again' && this.phase === 'wait') { p.ready = true; this.roster(); this.maybeStart(); }
    else if (m?.t === 'level' && this.phase === 'wait' && !this.info.pub && i === this.host() && okLevel(m.l)) { this.level = m.l; this.roster(); }
    else if (m?.t === 'start' && this.phase === 'wait' && !this.info.pub && i === this.host()) this.begin();
  }
  leave(i, p) {
    if (this.seats[i] !== p) return; this.seats[i] = null; try { p.ws.close(); } catch { }
    const n = this.list().length;
    if (!n) { const { code, size, pub } = this.info || {}; if (pub) this.ctx.waitUntil(this.env.LOBBY.get(this.env.LOBBY.idFromName('main')).update(code, size, 0, false).catch(() => { })); return void this.ctx.waitUntil(this.close()); }
    this.all({ t: 'left', i });
    if (this.phase === 'count' && n < 2) { clearTimeout(this.timers.go); clearTimeout(this.timers.end); this.phase = 'wait'; for (const { p } of this.list()) p.ready = true; }
    if (this.phase === 'race' && (n < 2 || this.list().every(({ p }) => p.f))) return this.finish();
    this.roster(); if (this.phase === 'wait') this.maybeStart();
  }
  maybeStart() {
    if (this.phase !== 'wait') return; const l = this.list().filter(({ p }) => p.ready); clearTimeout(this.timers.fill); this.timers.fill = 0;
    if (l.length === this.info.size) return this.begin();
    // غرفة عامة لم تكتمل: نبدأ باثنين أو ثلاثة بعد انتظار قصير
    if (this.info.pub && l.length >= 2) this.timers.fill = setTimeout(() => this.begin(), RULES.fillWait * 1000);
  }
  begin() {
    for (const { p, i } of this.list()) if (!p.ready && this.info.pub) { this.send(p, { t: 'no', why: 'idle' }); this.seats[i] = null; try { p.ws.close(); } catch { } }
    if (this.phase !== 'wait' || this.list().filter(({ p }) => p.ready).length < 2) return;
    clearTimeout(this.timers.fill); this.phase = 'count'; for (const { p } of this.list()) { p.h = p.f = 0; p.ready = true; } const time = this.cut || raceTime(this.level); this.roster();
    this.all({ t: 'go', l: this.level, wait: RULES.count, race: time, ps: this.list().map(({ p, i }) => ({ i, a: p.a })) });
    this.timers.go = setTimeout(() => { this.phase = 'race'; }, RULES.count * 1000 - 300);
    this.timers.end = setTimeout(() => this.finish(), (RULES.count + time) * 1000 + 700);
  }
  finish() {
    if (this.phase !== 'race') return; clearTimeout(this.timers.end); this.phase = 'wait';
    const better = (a, b) => a.f && b.f ? a.f < b.f : a.f ? true : b.f ? false : a.h > b.h, l = this.list().sort((a, b) => better(a.p, b.p) ? -1 : better(b.p, a.p) ? 1 : 0), rank = l.map(({ p, i }) => ({ i, a: p.a, h: p.h, f: p.f, r: 1 + l.filter(o => better(o.p, p)).length }));
    if (l.some(({ p }) => p.f) && okLevel(this.level + 1)) this.level++; // المرحلة التالية معًا
    for (const { p } of l) p.ready = false; this.all({ t: 'end', rank });
    const pals = [...new Set(l.map(({ p }) => p.pal).filter(Boolean))]; if (pals.length > 1) this.ctx.waitUntil(Promise.all(pals.map(c => this.env.PAL.get(this.env.PAL.idFromName(c)).played(pals.filter(x => x !== c)).catch(() => { })))); this.roster();
  }
  // من انقطع اتصاله دون إغلاق يُخرج بعد صمت طويل
  watch() {
    if (this.timers.watch) return;
    this.timers.watch = setInterval(() => { const now = Date.now(); for (const { p, i } of this.list()) if (now - p.seen > RULES.silent * 1000) this.leave(i, p); if (!this.list().length) { clearInterval(this.timers.watch); this.timers.watch = 0; } }, 5000);
  }
}

// لاعب واحد وقائمة أصدقائه. الاتصال من نوع hibernation فلا يستهلك شيئًا وهو ساكن
const ANIMAL = a => typeof a === 'string' && /^[a-z]{2,12}$/.test(a) ? a : 'panda', CODE = c => typeof c === 'string' && /^[1-9]\d{7}$/.test(c);
const hash = async s => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)))].map(b => b.toString(16).padStart(2, '0')).join('');
// اللقب يُفحص هنا أيضًا: فيه كلمة مسيئة أو رقم هاتف أو رابط، فلا يُحفظ ولا يراه أحد
export const NICK = s => { const n = s.replace(/[\p{C}<>]/gu, ' ').replace(/\s+/g, ' ').trim().slice(0, 14).trim(); return nameBad(n) ? '' : n; };
const VOX = 400000, SOUND = /^audio\/(mp4|webm|ogg|aac)$/, B64 = /^[A-Za-z0-9+/]+=*$/;
export class Pal extends DurableObject {
  voxAt = 0;
  d = null; rate = [0, 0]; // d: {c, k, a, list, asks: [{c, a}], s: {رمز الصديق: عدد السباقات معًا}, block: [رموز المحظورين], off: أوقف الرسائل كلها، chat: الصوت مسموح}
  constructor(ctx, env) { super(ctx, env); ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair('hi', 'ok')); ctx.blockConcurrencyWhile(async () => { this.d = await ctx.storage.get('d') || null; if (this.d?.n) this.d.n = NICK(this.d.n); }); }
  pal(c) { return this.env.PAL.get(this.env.PAL.idFromName(c)); }
  save() { return this.ctx.storage.put('d', this.d); }
  // من لم يرسل نبضة منذ ٧٠ ثانية يُعد غير متصل
  live(but) { return this.ctx.getWebSockets().filter(w => w !== but && w.readyState === 1 && Date.now() - Math.max(this.ctx.getWebSocketAutoResponseTimestamp(w)?.getTime() || 0, w.deserializeAttachment()?.at || 0) < 70000); }
  send(o, but) { const s = JSON.stringify(o); for (const w of this.live(but)) try { w.send(s); } catch { } }
  async fetch(req) {
    const u = new URL(req.url), key = req.headers.get('sec-websocket-protocol') || '', [client, ws] = Object.values(new WebSocketPair()), res = () => new Response(null, { status: 101, webSocket: client, headers: { 'sec-websocket-protocol': key } });
    if (!/^k[0-9a-f]{32}$/.test(key)) return new Response(null, { status: 400 }); const k = await hash(key);
    if (this.d && this.d.k !== k) { ws.accept(); ws.send('{"t":"taken"}'); ws.close(4000, 'taken'); return res(); }
    this.d ||= { c: u.pathname.slice(5), k, list: [], asks: [], s: {} }; this.d.a = ANIMAL(u.searchParams.get('a')); await this.save(); await this.ctx.storage.setAlarm(Date.now() + RULES.keepDays * 864e5);
    this.ctx.acceptWebSocket(ws); ws.serializeAttachment({ at: Date.now() }); const list = await this.tell(true); try { ws.send(JSON.stringify({ t: 'pals', list, asks: this.d.asks, block: this.d.block || [] })); } catch { } return res();
  }
  // يخبر الأصدقاء بحالي ويعيد حالهم
  tell(on) { const { c, a, list, n = '' } = this.d; return Promise.all(list.map(async x => ({ c: x, a: 'panda', on: false, ok: false, s: this.d.s[x] || 0, ...await this.pal(x).news(c, a, on, n).catch(() => null) }))); }
  pack(c, o) { return { t: 'pal', c, s: this.d.s[c] || 0, ...o }; }
  // انتهى سباق جمعني بهؤلاء: تزيد الشعلة مع الأصدقاء منهم فقط
  async played(cs) { for (const c of cs) if (this.d?.list.includes(c) && await this.pal(c).has(this.d.c) && this.d) { this.d.s[c] = (this.d.s[c] || 0) + 1; await this.save(); this.send({ t: 's', c, s: this.d.s[c] }); } }
  // للتحدث المباشر (talk.js): أصدقائي، وهل الصوت مفتوح عندي أو موقوف ببلاغات. المفتاح يُطلب عند الدخول
  async card(key) { if (!this.d || key !== undefined && this.d.k !== await hash(key)) return null; return { l: this.d.list, ch: this.d.chat && !this.d.off ? 1 : 0, mu: this.d.mute || 0, n: this.d.n || '' }; }
  has(c) { return !!this.d?.list.includes(c); }
  me(ok) { return { a: this.d.a, on: ok && this.live().length > 0, ...(ok ? { n: this.d.n || '' } : {}) }; } // اللقب والحضور للأصدقاء المقبولين وحدهم
  blocked(c) { return !!this.d.block?.includes(c); }
  // المحظور لا يعرف أنه محظور: يرى طلبه معلّقًا، ولا يصل إليّ شيء
  async block(c, on) { const d = this.d; d.block = [...(d.block || []).filter(x => x !== c), ...(on ? [c] : [])].slice(-RULES.blocks); if (on) { await this.dropped(c); await this.pal(c).dropped(d.c); } else await this.save(); this.send({ t: 'blocks', block: d.block }); }
  async news(c, a, on, n) { if (!this.d) return null; if (this.blocked(c)) return { a: 'panda', on: false, ok: false }; const ok = this.d.list.includes(c); if (ok) this.send(this.pack(c, { a, on, n, ok: true })); return { ...this.me(ok), ok }; }
  async asked(c, a, n) {
    if (!this.d) return null; if (this.blocked(c)) return { a: 'panda', on: false, ok: false }; const ok = this.d.list.includes(c);
    if (ok) this.send(this.pack(c, { a, n, on: true, ok: true })); else { this.d.asks = [...this.d.asks.filter(x => x.c !== c), { c, a }].slice(-20); await this.save(); this.send({ t: 'asks', asks: this.d.asks }); }
    return { ...this.me(ok), ok };
  }
  async muted() { if (this.d) { this.d.mute = Date.now() + RULES.muteDays * 864e5; await this.save(); } }
  async dropped(c) { if (!this.d) return; this.d.list = this.d.list.filter(x => x !== c); this.d.asks = this.d.asks.filter(x => x.c !== c); delete this.d.s[c]; await this.save(); this.send({ t: 'bye', c }); }
  async invited(c, a, r, k) { if (!this.d?.list.includes(c) || !this.live().length) return false; this.send({ t: 'inv', c, a, r, k }); return true; }
  // رسالة من صديق: تُمرَّر ولا تُحفظ. لا نص فيها أبدًا: رقم من قائمة، أو صوت إن سمح به الطرفان (d.chat). ومن أوقف الرسائل (d.off) لا يصله شيء
  async said(c, o) { if (!this.d?.list.includes(c)) return 'gone'; if (!this.live().length) return 'away'; if (this.d.off || o.t === 'vox' && !this.d.chat) return 'off'; this.send({ ...o, c }); return ''; }
  async webSocketMessage(ws, data) {
    const d = this.d, now = Date.now(); if (!d || typeof data !== 'string' || data.length > (data.startsWith('{"t":"vox"') ? VOX + 200 : data.startsWith('{"t":"rep"') ? 4000 : 300)) // بلاغ النسخة القديمة يحمل نصوصًا، فنتجاهلها ولا نضيّع البلاغ
      return;
    if (now - this.rate[0] > 10000) this.rate = [now, 0]; if (++this.rate[1] > 30) return; let m; try { m = JSON.parse(data); } catch { return; } const say = o => { try { ws.send(JSON.stringify(o)); } catch { } }, c = m?.c;
    if (m?.t === 'me' && typeof m.chat === 'boolean' && !!d.chat !== m.chat) { d.chat = m.chat; await this.save(); }
    if (m?.t === 'me' && typeof m.msg === 'boolean' && !!d.off === m.msg) { d.off = !m.msg; await this.save(); }
    const nick = typeof m?.n === 'string' ? NICK(m.n) : d.n || '';
    if (m?.t === 'me' && (ANIMAL(m.a) !== d.a || nick !== (d.n || ''))) { d.a = ANIMAL(m.a); d.n = nick; await this.save(); await this.tell(true); }
    if (m?.t === 'wipe') return this.wipe();
    if (!CODE(c)) return;
    if (m.t === 'add' && !d.list.includes(c)) {
      if (c === d.c) return say({ t: 'err', why: 'self' }); if (d.list.length >= RULES.pals) return say({ t: 'err', why: 'many' });
      const r = await this.pal(c).asked(d.c, d.a, d.n || ''); if (!r) return say({ t: 'err', why: 'none' });
      if (!d.list.includes(c)) d.list.push(c); if (this.blocked(c)) { d.block = d.block.filter(x => x !== c); this.send({ t: 'blocks', block: d.block }); } d.asks = d.asks.filter(x => x.c !== c); await this.save(); this.send(this.pack(c, r)); if (!r.ok) say({ t: 'sent' });
    }
    if ((m.t === 'say' || m.t === 'vox') && Number.isInteger(m.n)) {
      let o = null; if (m.t === 'vox') { if (now - this.voxAt > 1500 && SOUND.test(m.m) && typeof m.d === 'string' && m.d.length <= VOX && B64.test(m.d)) { this.voxAt = now; o = { t: 'vox', m: m.m, d: m.d }; } }
      else if (Number.isInteger(m.x) && m.x >= 0 && m.x < ({ e: RULES.emotes, a: RULES.acts, p: RULES.phrases }[m.k] || 0)) o = { t: 'say', k: m.k, x: m.x };
      const why = !o ? 'bad' : !d.list.includes(c) ? 'gone' : d.off || o.t === 'vox' && !d.chat ? 'mine' : (o.t === 'vox' || o.k === 'p') && d.mute > now ? 'mute' : await this.pal(c).said(d.c, o); say({ t: 'said', c, n: m.n, why });
    }
    if (m.t === 'rep' && d.list.includes(c) && [0, 1, 2, 3].includes(m.why)) {
      if (await this.env.LOBBY.get(this.env.LOBBY.idFromName('inbox')).report(d.c, c, m.why)) await this.pal(c).muted();
      say({ t: 'repd' }); await this.block(c, true);
    }
    if (m.t === 'block' && c !== d.c) await this.block(c, true); if (m.t === 'unblock') await this.block(c, false);
    if (m.t === 'del') { await this.dropped(c); await this.pal(c).dropped(d.c); }
    if (m.t === 'inv' && d.list.includes(c) && /^\d{5}$/.test(m.r) && !await this.pal(c).invited(d.c, d.a, m.r, ['home', 'ask', 'lobby'].includes(m.k) ? m.k : 'race')) say({ t: 'err', why: 'away' });
  }
  async webSocketClose(ws) { if (this.d && !this.live(ws).length) await this.tell(false); }
  webSocketError(ws) { return this.webSocketClose(ws); }
  async wipe() { const d = this.d; if (!d) return; this.d = null; await this.ctx.storage.deleteAlarm(); await this.ctx.storage.deleteAll(); for (const w of this.ctx.getWebSockets()) try { w.close(1000, 'bye'); } catch { } await Promise.all([...d.list, ...d.asks.map(x => x.c)].map(c => this.pal(c).dropped(d.c).catch(() => { }))); }
  alarm() { return this.wipe(); }
}

// بيت مفتوح: أول من يدخل هو صاحبه، وإذا خرج أُغلق البيت. لا يُحفظ شيء، كله في الذاكرة
export class House extends DurableObject {
  info = null; seats = []; ball = [72, 80]; timer = 0;
  open(code, look) { if (this.info && (this.list().length || Date.now() - this.info.at < 60000)) return false; this.info = { code, look, at: Date.now() }; this.seats = Array(4).fill(null); this.ball = [72, 80]; return true; }
  list() { return this.seats.flatMap((p, i) => p ? [{ p, i }] : []); }
  all(o, but = -1) { const s = JSON.stringify(o); for (const { p, i } of this.list()) if (i !== but) try { p.ws.send(s); } catch { } }
  roster() { const ps = this.list().map(({ p, i }) => ({ i, a: p.a, g: p.g, w: p.w, x: p.x, y: p.y })); for (const { p, i } of this.list()) try { p.ws.send(JSON.stringify({ t: 'house', code: this.info.code, me: i, host: 0, look: this.info.look, ball: this.ball, ps })); } catch { } }
  async fetch(req) {
    const [client, ws] = Object.values(new WebSocketPair()), u = new URL(req.url), i = this.info ? this.seats.indexOf(null) : -1, res = new Response(null, { status: 101, webSocket: client }); ws.accept();
    if (i < 0 || (i && !this.seats[0])) { ws.send(JSON.stringify({ t: 'no', why: this.info ? 'full' : 'none' })); ws.close(4000); return res; }
    const p = this.seats[i] = { ws, a: ANIMAL(u.searchParams.get('a')), g: Math.min(3, Math.max(0, +u.searchParams.get('g') | 0)), w: ids(u, 'w'), x: i ? 20 + Math.floor(Math.random() * 60) : 50, y: 60, seen: Date.now(), at: 0, n: 0 };
    ws.addEventListener('message', e => this.hear(i, p, e.data)); const gone = () => this.leave(i, p); ws.addEventListener('close', gone); ws.addEventListener('error', gone); this.roster();
    this.timer ||= setInterval(() => { for (const { p, i } of this.list()) if (Date.now() - p.seen > RULES.silent * 1000) this.leave(i, p); }, 5000); return res;
  }
  hear(i, p, data) {
    if (this.seats[i] !== p || typeof data !== 'string' || data.length > RULES.maxMsg) return; const now = Date.now(); if (now - p.at > 1000) { p.at = now; p.n = 0; } if (++p.n > 12) return; p.seen = now; let m; try { m = JSON.parse(data); } catch { return; }
    if (m?.t === 'at') { p.x = pct(m.x); p.y = pct(m.y); this.all({ t: 'at', i, x: p.x, y: p.y }, i); } else if (m?.t === 'e' && Number.isInteger(m.k) && m.k >= 0 && m.k < RULES.emotes) this.all({ t: 'e', i, k: m.k }, i); else if (m?.t === 'act' && Number.isInteger(m.k) && m.k >= 0 && m.k < RULES.acts && m.to !== i && this.seats[m.to]) this.all({ t: 'act', i, k: m.k, to: m.to }); else if (m?.t === 'b') { this.ball = [pct(m.x), pct(m.y)]; this.all({ t: 'b', x: this.ball[0], y: this.ball[1] }, i); }
  }
  leave(i, p) {
    if (this.seats[i] !== p) return; this.seats[i] = null; try { p.ws.close(); } catch { }
    if (!i) { this.all({ t: 'no', why: 'closed' }); for (const { p } of this.list()) try { p.ws.close(); } catch { } clearInterval(this.timer); this.timer = 0; this.info = null; this.seats = []; } else this.roster();
  }
}
