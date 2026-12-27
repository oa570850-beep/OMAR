// يقدّم ملفات اللعبة المحزومة (build-site.mjs). المتصفح يحتفظ بها ويسأل بالبصمة عند التحديث
import { SITE } from './site.gen.js';
const raw = {};
export function site(req, path) {
  const k = path === '/index.html' ? '/' : path; if (!Object.hasOwn(SITE, k) || !['GET', 'HEAD'].includes(req.method)) return null; const f = SITE[k], tag = `"${f.e}"`, text = f.s !== undefined;
  const headers = { 'content-type': f.t + (text ? '; charset=utf-8' : ''), etag: tag, 'cache-control': f.keep ? 'public, max-age=31536000, immutable' : k === '/' ? 'no-cache' : 'public, max-age=3600', 'x-content-type-options': 'nosniff', 'referrer-policy': 'no-referrer' };
  if ((req.headers.get('if-none-match') || '').includes(tag)) return new Response(null, { status: 304, headers });
  return new Response(req.method === 'HEAD' ? null : text ? f.s : (raw[k] ||= Uint8Array.from(atob(f.b), c => c.charCodeAt(0))), { headers });
}
