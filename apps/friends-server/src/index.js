// خادم اللعب الجماعي لـ«الحيوانات اللطيفة» على Cloudflare Workers
// لا أسماء ولا دردشة ولا حسابات، ولا يُحفظ شيء عن اللاعبين: الغرفة تعيش في الذاكرة وتختفي بخروجهم
import { DurableObject } from 'cloudflare:workers';
import privacy from '../../friends-home/store/privacy.html'; // صفحة الخصوصية المطلوبة في المتجرين: <العنوان>/privacy
export const RULES = { version: 1, levels: 30, count: 3.5, fillWait: 15, silent: 20, maxMsg: 256, maxRate: 40 }; // ثوانٍ
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json', 'access-control-allow-origin': '*' } });

export default {
  async fetch(req, env) {
    const u = new URL(req.url), size = +u.searchParams.get('size'), okSize = [2, 3, 4].includes(size);
    if (u.pathname === '/privacy') return new Response(privacy, { headers: { 'content-type': 'text/html; charset=utf-8' } });
    if (u.pathname === '/health') return json({ ok: true, version: RULES.version });
    if (+u.searchParams.get('v') !== RULES.version) return json({ error: 'version' }, 409);
    const lobby = env.LOBBY.get(env.LOBBY.idFromName('main'));
    if (u.pathname === '/quick' && okSize) return json(await lobby.quick(size));
    if (u.pathname === '/create' && okSize) return json(await lobby.create(size, false));
    const m = u.pathname.match(/^\/room\/(\d{5})$/);
    if (m && req.headers.get('upgrade') === 'websocket') return env.ROOM.get(env.ROOM.idFromName(m[1])).fetch(req);
    return json({ error: 'not found' }, 404);
  },
};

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
  async update(code, size, n, waiting) { if (waiting && n > 0 && n < size) this.open.set(code, { size, n, at: Date.now() }); else this.open.delete(code); }
}

export class Room extends DurableObject {
  info = null; level = 1; seats = []; phase = 'wait'; timers = {};
  constructor(ctx, env) { super(ctx, env); this.cut = +env.RACE_SECONDS || 0; // يقصّر السباق في التجارب فقط
    ctx.blockConcurrencyWhile(async () => { this.info = await ctx.storage.get('info') || null; }); }
  async init(code, size, pub) {
    if (this.info && (this.seats.some(Boolean) || Date.now() - this.info.at < 60000)) return false;
    this.info = { code, size, pub, at: Date.now() }; this.seats = Array(size).fill(null); this.phase = 'wait'; this.level = pub ? 1 + Math.floor(Math.random() * 5) : 1;
    await this.ctx.storage.put('info', this.info); await this.ctx.storage.setAlarm(Date.now() + 10 * 60000); return true;
  }
  async alarm() { if (this.seats.some(Boolean)) return this.ctx.storage.setAlarm(Date.now() + 10 * 60000); await this.close(); }
  async close() { for (const k in this.timers) clearTimeout(this.timers[k]); this.info = null; this.seats = []; this.phase = 'wait'; await this.ctx.storage.deleteAlarm(); await this.ctx.storage.deleteAll(); }

  async fetch(req) {
    const [client, ws] = Object.values(new WebSocketPair()), animal = new URL(req.url).searchParams.get('a') || ''; ws.accept();
    const deny = why => { ws.send(JSON.stringify({ t: 'no', why })); ws.close(4000, why); return new Response(null, { status: 101, webSocket: client }); };
    if (!this.info) return deny('none');
    if (!this.seats.length) this.seats = Array(this.info.size).fill(null);
    if (this.phase !== 'wait') return deny('started');
    const i = this.seats.indexOf(null); if (i < 0) return deny('full');
    const p = this.seats[i] = { ws, a: /^[a-z]{2,12}$/.test(animal) ? animal : 'panda', ready: true, h: 0, f: 0, seen: Date.now(), n: 0, at: 0 };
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
    else if (m?.t === 'level' && this.phase === 'wait' && !this.info.pub && i === this.host() && Number.isInteger(m.l) && m.l >= 1 && m.l <= RULES.levels) { this.level = m.l; this.roster(); }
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
    clearTimeout(this.timers.fill); this.phase = 'count'; for (const { p } of this.list()) { p.h = p.f = 0; p.ready = true; } const time = this.cut || 45 + (this.level - 1) * 3; this.roster(); // المدة نفسها في levels.js
    this.all({ t: 'go', l: this.level, wait: RULES.count, race: time, ps: this.list().map(({ p, i }) => ({ i, a: p.a })) });
    this.timers.go = setTimeout(() => { this.phase = 'race'; }, RULES.count * 1000 - 300);
    this.timers.end = setTimeout(() => this.finish(), (RULES.count + time) * 1000 + 700);
  }
  finish() {
    if (this.phase !== 'race') return; clearTimeout(this.timers.end); this.phase = 'wait';
    const better = (a, b) => a.f && b.f ? a.f < b.f : a.f ? true : b.f ? false : a.h > b.h, l = this.list().sort((a, b) => better(a.p, b.p) ? -1 : better(b.p, a.p) ? 1 : 0), rank = l.map(({ p, i }) => ({ i, a: p.a, h: p.h, f: p.f, r: 1 + l.filter(o => better(o.p, p)).length }));
    if (l.some(({ p }) => p.f)) this.level = Math.min(RULES.levels, this.level + 1); // المرحلة التالية معًا
    for (const { p } of l) p.ready = false; this.all({ t: 'end', rank }); this.roster();
  }
  // من انقطع اتصاله دون إغلاق يُخرج بعد صمت طويل
  watch() {
    if (this.timers.watch) return;
    this.timers.watch = setInterval(() => { const now = Date.now(); for (const { p, i } of this.list()) if (now - p.seen > RULES.silent * 1000) this.leave(i, p); if (!this.list().length) { clearInterval(this.timers.watch); this.timers.watch = 0; } }, 5000);
  }
}
