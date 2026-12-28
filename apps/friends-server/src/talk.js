// اللوبي والتحدث المباشر. القناة: p اللوبي، وr غرفة سباق خاصة، وh بيت، وبعدها رمز من خمسة أرقام
// الصوت يُمرَّر في لحظته ولا يُسجَّل ولا يُحفظ، ولا يسمع أحدٌ إلا أصدقاءه المقبولين. حالة كل لاعب مع اتصاله، فلا يكلّف الاتصال الساكن شيئًا
import { DurableObject } from 'cloudflare:workers';
import { okLevel, RULES } from './index.js';
const ANIMAL = a => typeof a === 'string' && /^[a-z]{2,12}$/.test(a) ? a : 'panda', AT = a => typeof a === 'string' && /^[a-z]{2,8}$/.test(a) ? a : 'home';
const SEATS = 4, FRAME = 1500, RATE = 16, FRESH = 20000; // حجم قطعة الصوت، وعددها في الثانية، وكل كم نتأكد من الصداقة والبلاغات أثناء الكلام
const friends = (x, y) => x.l.includes(y.c) && y.l.includes(x.c);

export class Talk extends DurableObject {
  rate = new Map(); // لكل اتصال: [بداية الثانية، القطع، بداية العشر ثوانٍ، الرسائل، آخر تأكد]
  constructor(ctx, env) { super(ctx, env); ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair('hi', 'ok')); }
  pal(c) { return this.env.PAL.get(this.env.PAL.idFromName(c)); }
  live(but) { return this.ctx.getWebSockets().filter(w => w !== but && w.readyState === 1 && Date.now() - Math.max(this.ctx.getWebSocketAutoResponseTimestamp(w)?.getTime() || 0, w.deserializeAttachment()?.j || 0) < 70000).map(w => ({ w, p: w.deserializeAttachment() })).filter(o => o.p).sort((a, b) => a.p.j - b.p.j || a.p.i - b.p.i); }
  send(w, o) { try { w.send(typeof o === 'string' ? o : JSON.stringify(o)); } catch { } }

  async fetch(req) {
    const u = new URL(req.url), key = req.headers.get('sec-websocket-protocol') || '', kind = u.pathname[6], c = u.searchParams.get('p') || '', [client, ws] = Object.values(new WebSocketPair());
    if (!/^k[0-9a-f]{32}$/.test(key) || !/^[1-9]\d{7}$/.test(c)) return new Response(null, { status: 400 });
    const res = () => new Response(null, { status: 101, webSocket: client, headers: { 'sec-websocket-protocol': key } }), deny = why => { ws.accept(); this.send(ws, { t: 'no', why }); ws.close(4000, why); return res(); };
    const card = await this.pal(c).card(key); if (!card) return deny('who');
    for (const o of this.live()) if (o.p.c === c) { o.w.serializeAttachment(null); try { o.w.close(4000, 'again'); } catch { } } // عاد من انقطاع
    const l = this.live(), used = l.map(o => o.p.i), i = [0, 1, 2, 3].find(n => !used.includes(n)), me = { i, c, ...card, a: ANIMAL(u.searchParams.get('a')), at: AT(u.searchParams.get('at')), mic: 0, ear: 1, lv: 1, k: kind, j: Math.max(Date.now(), (l.at(-1)?.p.j || 0) + 1) };
    if (l.length >= SEATS) return deny('full'); if (kind === 'p' && l.length && !l.some(o => friends(o.p, me))) return deny('friend');
    this.ctx.acceptWebSocket(ws); ws.serializeAttachment(me); this.roster(); return res();
  }
  roster(but) {
    const l = this.live(but), h = l[0]?.p;
    for (const { w, p } of l) this.send(w, { t: 'in', me: p.i, host: h.i, l: h.lv, ps: l.map(({ p: o }) => { const f = o.i === p.i || friends(o, p); return { i: o.i, a: o.a, at: o.at, mic: o.mic, ear: o.ear, f, ...(f || p.k === 'p' ? { c: o.c } : {}), ...(f && o.n ? { n: o.n } : {}) }; }) });
  }
  async webSocketMessage(ws, data) {
    let p = ws.deserializeAttachment(); if (!p) return; const now = Date.now(), r = this.rate.get(ws) || [now, 0, now, 0, now]; this.rate.set(ws, r);
    if (typeof data !== 'string') {
      if (now - r[0] > 1000) { r[0] = now; r[1] = 0; } if (++r[1] > RATE || data.byteLength < 8 || data.byteLength > FRAME || !p.mic || !p.ch || p.mu > now) return;
      if (now - r[4] > FRESH) { r[4] = now; this.ctx.waitUntil(this.fresh(ws)); }
      const out = new Uint8Array(data.byteLength + 1); out[0] = p.i; out.set(new Uint8Array(data), 1); for (const { w, p: o } of this.live(ws)) if (o.ch && o.ear && friends(o, p)) try { w.send(out); } catch { } return;
    }
    if (now - r[2] > 10000) { r[2] = now; r[3] = 0; } if (++r[3] > 40 || data.length > 300) return; let m; try { m = JSON.parse(data); } catch { return; }
    const host = () => this.live()[0]?.p.i === p.i, rest = o => { for (const { w } of this.live(ws)) this.send(w, o); };
    if (m?.t === 'set') { const d = await this.pal(p.c).card(); p = ws.deserializeAttachment(); if (!p || !d) return; ws.serializeAttachment({ ...p, ...d, mic: m.mic && d.ch && !(d.mu > now) ? 1 : 0, ear: m.ear ? 1 : 0, at: AT(m.at), a: ANIMAL(m.a) }); if (m.mic && d.mu > now) this.send(ws, { t: 'mute' }); this.roster(); }
    if (m?.t === 'pick' && okLevel(m.l) && host()) { ws.serializeAttachment({ ...p, lv: m.l }); this.roster(); }
    if (m?.t === 'go' && p.k === 'p' && /^\d{5}$/.test(m.r) && (m.k === 'home' || m.k === 'race' && host())) rest({ t: 'go', i: p.i, k: m.k, r: m.r });
    if (m?.t === 'e' && Number.isInteger(m.k) && m.k >= 0 && m.k < RULES.emotes) rest({ t: 'e', i: p.i, k: m.k });
  }
  async fresh(ws) { const p = ws.deserializeAttachment(), d = p && await this.pal(p.c).card(); if (d && ws.deserializeAttachment()) ws.serializeAttachment({ ...ws.deserializeAttachment(), ...d }); }
  webSocketClose(ws) { this.rate.delete(ws); if (!ws.deserializeAttachment()) return; const l = this.live(ws); if (l.length) { this.heir(ws, l); this.roster(ws); } }
  webSocketError(ws) { return this.webSocketClose(ws); }
  heir(ws, l) { const p = ws.deserializeAttachment(); if (p.j < l[0].p.j) l[0].w.serializeAttachment({ ...l[0].p, lv: p.lv }); } // خرج صاحب اللوبي: تبقى اللعبة المختارة
}
