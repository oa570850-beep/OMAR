// الحسابات: دخول بغوغل أو آبل أو فيسبوك أو برمز استرجاع، ونسخة واحدة محفوظة من تقدّم اللاعب
// لا يُطلب الاسم ولا البريد. لا يُحفظ من الحساب إلا بصمة رقمه، ومعها ملف التقدّم. تُحذف بطلب اللاعب أو بعد سنتين بلا استعمال
import { DurableObject } from 'cloudflare:workers';
const APP = 'com.hayawanatlatifa.game://login', MAX = 100000, KEEP = 730 * 864e5, HEX = /^[0-9a-f]{64}$/;
const H = { 'content-type': 'application/json', 'cache-control': 'no-store', 'access-control-allow-origin': '*', 'access-control-allow-headers': 'authorization, content-type', 'access-control-allow-methods': 'GET, POST, PUT, DELETE', 'access-control-max-age': '86400' };
const out = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: H });
const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join(''), rand = n => hex(crypto.getRandomValues(new Uint8Array(n)));
const sha = async s => hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)));
const unb64 = s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));

// كل طريقة تعمل عندما تُضبط مفاتيحها في الخادم، وتختفي من اللعبة إن لم تُضبط
const WAYS = {
  google: { id: 'GOOGLE_ID', auth: 'https://accounts.google.com/o/oauth2/v2/auth', type: 'id_token', iss: ['https://accounts.google.com', 'accounts.google.com'], keys: 'https://www.googleapis.com/oauth2/v3/certs' },
  apple: { id: 'APPLE_ID', auth: 'https://appleid.apple.com/auth/authorize', type: 'code id_token', iss: ['https://appleid.apple.com'], keys: 'https://appleid.apple.com/auth/keys' },
  facebook: { id: 'FACEBOOK_ID', secret: 'FACEBOOK_SECRET', auth: 'https://www.facebook.com/dialog/oauth', graph: 'https://graph.facebook.com' },
};
const ready = (env, p) => Object.hasOwn(WAYS, p) && !!env[WAYS[p].id] && (!WAYS[p].secret || !!env[WAYS[p].secret]);

// التحقق من بطاقة الدخول الموقّعة: التوقيع والجهة والتطبيق والوقت والرقم العشوائي
export async function subject(env, p, jwt, nonce) {
  const w = WAYS[p], [h, b, s] = String(jwt).split('.'); if (!s) throw Error('jwt'); const head = JSON.parse(new TextDecoder().decode(unb64(h))), c = JSON.parse(new TextDecoder().decode(unb64(b)));
  if (head.alg !== 'RS256') throw Error('alg'); const { keys } = await (await fetch(env[p.toUpperCase() + '_KEYS'] || w.keys)).json(), k = keys.find(k => k.kid === head.kid && k.kty === 'RSA'); if (!k) throw Error('kid');
  const key = await crypto.subtle.importKey('jwk', { kty: k.kty, n: k.n, e: k.e }, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['verify']);
  if (!await crypto.subtle.verify('RSASSA-PKCS1-v1_5', key, unb64(s), new TextEncoder().encode(h + '.' + b))) throw Error('sign');
  const aud = [c.aud].flat(); if (!w.iss.includes(c.iss) || aud.length !== 1 || aud[0] !== env[w.id] || !(c.exp > Date.now() / 1000) || c.nonce !== nonce || !c.sub) throw Error('claims');
  return String(c.sub);
}
async function facebook(env, code, back) {
  const g = env.FACEBOOK_GRAPH || WAYS.facebook.graph, t = await (await fetch(`${g}/oauth/access_token?${new URLSearchParams({ client_id: env.FACEBOOK_ID, client_secret: env.FACEBOOK_SECRET, redirect_uri: back, code })}`)).json(); if (!t.access_token) throw Error('fb');
  const me = await (await fetch(`${g}/me?fields=id&access_token=${encodeURIComponent(t.access_token)}`)).json(); if (!/^\d+$/.test(me.id)) throw Error('fb'); return me.id;
}
const page = (title, link, auto = true) => new Response(`<!DOCTYPE html><html lang="ar" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>${title}</title><body style="font:20px/1.7 sans-serif;text-align:center;padding:12vh 20px;background:#aee6ff"><h1 style="font-size:26px">${title}</h1>${link ? `<p><a href="${link}" style="display:inline-block;padding:12px 28px;border:3px solid #120c10;border-radius:18px;background:#ffc928;color:#120c10;font-weight:700;text-decoration:none">العودة إلى اللعبة<br><small dir="ltr">Back to the game</small></a></p>${auto ? `<script>location.replace(${JSON.stringify(link)})</script>` : ''}` : ''}</body></html>`, { headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store', 'referrer-policy': 'no-referrer' } });

export async function account(req, env, u) {
  const path = u.pathname.slice(5), login = s => env.LOGIN.get(env.LOGIN.idFromName(s)), acct = a => env.ACCOUNT.get(env.ACCOUNT.idFromName(a)), m = req.method;
  if (m === 'OPTIONS') return new Response(null, { status: 204, headers: H });
  if (/^(start|finish|code|back\/)/.test(path) && env.ACC_LIMIT && !(await env.ACC_LIMIT.limit({ key: req.headers.get('cf-connecting-ip') || '-' })).success) return path === 'finish' || path === 'code' ? out({ error: 'slow' }, 429) : page('محاولات كثيرة. انتظر دقيقة ثم حاول مرة أخرى.', '', false);
  if (path === 'ways' && m === 'GET') return out({ ways: Object.keys(WAYS).filter(p => ready(env, p)) });
  if (path === 'start' && m === 'GET') {
    const p = u.searchParams.get('p'), ch = u.searchParams.get('ch') || ''; if (!ready(env, p) || !HEX.test(ch)) return page('تعذر بدء الدخول'); const w = WAYS[p], s = rand(24), nonce = rand(16); await login(s).open({ p, ch, nonce, web: u.searchParams.has('web') }); // web: يلعب من المتصفح، فيعود إلى الموقع لا إلى التطبيق
    const q = { client_id: env[w.id], redirect_uri: `${u.origin}/acc/back/${p}`, state: s, response_type: w.type || 'code', ...(w.type ? { response_mode: 'form_post', nonce } : {}), ...(p === 'google' ? { scope: 'openid', prompt: 'select_account' } : {}) };
    return new Response(null, { status: 302, headers: { location: `${w.auth}?${new URLSearchParams(q).toString().replace(/\+/g, '%20')}`, 'cache-control': 'no-store', 'referrer-policy': 'no-referrer' } });
  }
  const back = path.match(/^back\/(google|apple|facebook)$/);
  if (back && (m === 'POST' || m === 'GET')) {
    const p = back[1], q = m === 'POST' ? await req.formData() : u.searchParams, s = q.get('state') || ''; if (!/^[0-9a-f]{48}$/.test(s) || !ready(env, p)) return page('لم يكتمل الدخول');
    const l = await login(s).peek(), home = l?.web ? `${u.origin}/` : '';
    try { if (!l || l.p !== p) throw Error('state'); const sub = WAYS[p].type ? await subject(env, p, q.get('id_token'), l.nonce) : await facebook(env, q.get('code') || '', `${u.origin}/acc/back/${p}`); const c = await login(s).done(await sha(`${p}:${sub}`)); if (!c) throw Error('state'); return page('تم الدخول', `${home ? home + '#login' : APP}?s=${s}&c=${c}`); }
    catch { return page('لم يكتمل الدخول. ارجع إلى اللعبة وحاول مرة أخرى.', home, false); }
  }
  const body = async () => { if (+req.headers.get('content-length') > MAX * 4) throw Error('big'); const t = await req.text(); if (t.length > MAX) throw Error('big'); return JSON.parse(t); };
  try {
    if (path === 'finish' && m === 'POST') { const b = await body(); if (!/^[0-9a-f]{48}$/.test(b.s) || typeof b.ver !== 'string') return out({ error: 'bad' }, 400); const a = await login(b.s).take(String(b.c), await sha(b.ver)); return a ? out({ tok: await acct(a).enter(a) }) : out({ error: 'bad' }, 403); }
    if (path === 'code' && m === 'POST') { const b = await body(); if (typeof b.code !== 'string' || !/^[A-HJ-NP-Z2-9]{16}$/.test(b.code)) return out({ error: 'none' }, 404); const a = await sha('code:' + b.code); if (!b.make && !await acct(a).exists()) return out({ error: 'none' }, 404); return out({ tok: await acct(a).enter(a) }); }
    const t = (req.headers.get('authorization') || '').match(/^Bearer ([0-9a-f]{64})\.([0-9a-f]{64})$/); if (!t) return out({ error: 'auth' }, 401); const A = acct(t[1]), k = await sha(t[2]);
    let r = null; if (path === 'save' && m === 'GET') r = await A.read(k); else if (path === 'save' && m === 'PUT') { const b = await body(); if (!b.data || typeof b.data !== 'object' || Array.isArray(b.data) || !Number.isInteger(b.rev)) return out({ error: 'bad' }, 400); r = await A.write(k, b.rev, JSON.stringify(b.data)); }
    else if (path === 'out' && m === 'POST') r = await A.leave(k); else if (path === 'others' && m === 'POST') r = await A.alone(k); else if (path === 'me' && m === 'DELETE') r = await A.erase(k); else return out({ error: 'not found' }, 404);
    return new Response(r.json, { status: r.status, headers: H });
  } catch (e) { return out({ error: 'bad' }, e.message === 'big' ? 413 : 400); }
}

// محاولة دخول واحدة: تعيش عشر دقائق وتُستعمل مرة واحدة
export class Login extends DurableObject {
  async open(l) { await this.ctx.storage.put('l', l); await this.ctx.storage.setAlarm(Date.now() + 600000); }
  peek() { return this.ctx.storage.get('l'); }
  async done(a) { const l = await this.peek(); if (!l || l.a) return ''; l.a = a; l.c = rand(16); await this.ctx.storage.put('l', l); return l.c; }
  async take(c, ch) { const l = await this.peek(); if (!l?.a || l.c !== c || l.ch !== ch) return ''; await this.alarm(); return l.a; }
  async alarm() { await this.ctx.storage.deleteAlarm(); await this.ctx.storage.deleteAll(); }
}
export class Account extends DurableObject {
  async me(k) { const m = await this.ctx.storage.get('m'); return m?.t.includes(k) ? m : null; }
  no() { return { status: 401, json: '{"error":"auth"}' }; }
  async exists() { return !!await this.ctx.storage.get('m'); }
  async enter(a) { const m = await this.ctx.storage.get('m') || { t: [], rev: 0, at: 0 }, tok = rand(32); m.t = [...m.t, await sha(tok)].slice(-6); await this.ctx.storage.put('m', m); await this.ctx.storage.setAlarm(Date.now() + KEEP); return `${a}.${tok}`; } // ستة أجهزة على الأكثر
  async pack(m) { return `{"rev":${m.rev},"at":${m.at},"data":${await this.ctx.storage.get('d') || 'null'}}`; }
  async read(k) { const m = await this.me(k); if (!m) return this.no(); await this.ctx.storage.setAlarm(Date.now() + KEEP); return { status: 200, json: await this.pack(m) }; }
  async write(k, rev, d) { const m = await this.me(k); if (!m) return this.no(); if (rev !== m.rev) return { status: 409, json: await this.pack(m) }; m.rev++; m.at = Date.now(); await this.ctx.storage.put({ m, d }); return { status: 200, json: `{"rev":${m.rev},"at":${m.at}}` }; }
  async leave(k) { const m = await this.me(k); if (!m) return this.no(); m.t = m.t.filter(x => x !== k); await this.ctx.storage.put('m', m); return { status: 200, json: '{}' }; }
  async alone(k) { const m = await this.me(k); if (!m) return this.no(); m.t = [k]; await this.ctx.storage.put('m', m); return { status: 200, json: '{}' }; } // يُخرج كل جهاز آخر
  async erase(k) { if (!await this.me(k)) return this.no(); await this.alarm(); return { status: 200, json: '{}' }; }
  async alarm() { await this.ctx.storage.deleteAlarm(); await this.ctx.storage.deleteAll(); }
}
