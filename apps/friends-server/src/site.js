// يقدّم ملفات اللعبة المحزومة (build-site.mjs). المتصفح يحتفظ بها ويسأل بالبصمة عند التحديث
import { SITE } from './site.gen.js';
const raw = {};
// صفحة من نسخة وملف من أخرى لا يتفقان: تعيد الصفحة تحميل نفسها بعد ثانيتين، حتى ثماني مرات، ثم تعمل بالموجود
const AGAIN = `{ let n = 9; try { n = +sessionStorage.again || 0; if (n < 8) sessionStorage.again = n + 1; } catch { } if (n < 8) { setTimeout(() => location.reload(), 2000); throw 'نسخة جديدة تصل الآن'; } }\n`;
// سياسة الحماية: لا سكربت إلا سكربت اللعبة، ولا اتصال إلا بخادمها، ولا تُفتح داخل موقع آخر. ‏blob: لمعالج صوت المحادثة وتسجيلاتها
const policy = (f, u) => `default-src 'self'; script-src 'self' blob: ${f.in}; worker-src 'self' blob:; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; media-src 'self' data: blob:; font-src 'self' data:; connect-src 'self' data: blob: ${u.protocol === 'https:' ? 'wss' : 'ws'}://${u.host}; object-src 'none'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'`;
export function site(req, path) {
  // أثناء نشر تحديث قد تطلب الصفحة ملفًا من نسخة لم تصل بعد أو ذهبت: نعطي الموجود بلا تخزين
  let k = path === '/index.html' ? '/' : path; const m = k.match(/^\/(game|site)-[0-9a-f]{12}\.(js|css)$/), other = m && !Object.hasOwn(SITE, k); if (other) k = Object.keys(SITE).find(x => x.startsWith(`/${m[1]}-`) && x.endsWith('.' + m[2])) || k;
  if (!Object.hasOwn(SITE, k) || !['GET', 'HEAD'].includes(req.method)) return null; const f = SITE[k], tag = `"${f.e}"`, text = f.s !== undefined;
  const headers = { 'content-type': f.t + (text ? '; charset=utf-8' : ''), etag: tag, 'cache-control': other ? 'no-store' : f.keep ? 'public, max-age=31536000, immutable' : k === '/' ? 'no-cache' : 'public, max-age=3600', 'x-content-type-options': 'nosniff', 'referrer-policy': 'no-referrer' };
  if (f.in !== undefined) { headers['content-security-policy'] = policy(f, new URL(req.url)); headers['permissions-policy'] = 'microphone=(self), camera=(), geolocation=(), payment=()'; }
  if ((req.headers.get('if-none-match') || '').includes(tag)) return new Response(null, { status: 304, headers });
  return new Response(req.method === 'HEAD' ? null : text ? (other && m[2] === 'js' ? AGAIN : '') + f.s : (raw[k] ||= Uint8Array.from(atob(f.b), c => c.charCodeAt(0))), { headers });
}
