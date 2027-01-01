// أدوات الصلصال المشتركة: المحرّك والخامات والوجه وشخصية سراج (مأخوذة من moon-keeper)
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import gsap from 'gsap';

const W = 1920, H = 1080;
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const E = {}; const ez = (n) => (E[n] ||= gsap.parseEase(n));
const seg = (t, a, b, e = 'power2.inOut') => ez(e)(clamp((t - a) / (b - a)));
const mix = (a, b, k) => a + (b - a) * k;
function rng(s) { return () => ((s = Math.imul(s ^ (s >>> 15), 1 | s) + 0x6d2b79f5 | 0), ((s ^ (s >>> 14)) >>> 0) / 4294967296); }

// ---------- المحرّك ----------
const gl = new THREE.WebGLRenderer({ antialias: true, alpha: !!window.POSTER, preserveDrawingBuffer: true });
gl.setSize(W, H, false);
gl.shadowMap.enabled = true; gl.shadowMap.type = THREE.PCFShadowMap;
gl.toneMapping = THREE.ACESFilmicToneMapping; gl.toneMappingExposure = 1.15;
const out = document.getElementById('c'); out.width = W; out.height = H;
const g = out.getContext('2d');
const small = document.createElement('canvas'); small.width = W / 4; small.height = H / 4;
const sg = small.getContext('2d');

// ---------- الخامات ----------
const grain = (() => { // حبيبات خفيفة تعطي ملمس الصلصال
  const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d');
  const d = x.createImageData(256, 256), r = rng(5);
  for (let i = 0; i < d.data.length; i += 4) { const v = 110 + r() * 60; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; }
  x.putImageData(d, 0, 0); const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(2, 2); return t;
})();
const clay = (c, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.82, bumpMap: grain, bumpScale: 0.6, ...o });
const glow = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d');
  const q = x.createRadialGradient(64, 64, 0, 64, 64, 64); q.addColorStop(0, 'rgba(255,255,255,1)'); q.addColorStop(0.25, 'rgba(255,255,255,.42)'); q.addColorStop(0.6, 'rgba(255,255,255,.09)'); q.addColorStop(1, 'rgba(255,255,255,0)');
  x.fillStyle = q; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })();
const halo = (c, s, o = 1) => { const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: glow, color: c, transparent: true, opacity: o, blending: THREE.AdditiveBlending, depthWrite: false, fog: false })); m.scale.setScalar(s); return m; };
const mesh = (geo, mat, p, x = 0, y = 0, z = 0) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; p && p.add(m); return m; };
const sph = (r, a = 32) => new THREE.SphereGeometry(r, a, a * 0.75 | 0);
const lathe = (pts) => new THREE.LatheGeometry(new THREE.SplineCurve(pts.map((p) => new THREE.Vector2(...p))).getPoints(40), 48);
const INK = new THREE.MeshStandardMaterial({ color: 0x14100f, roughness: 0.18 });
const WHITE = new THREE.MeshBasicMaterial({ color: 0xffffff });
const LAMP = 0xffb347;

// ---------- الوجه ----------
function face(p, { r, z, brow = 0.2, eye = 0.075, gap = 0.17, y = 0, cheek = 0xff8a70 }) {
  const f = new THREE.Group(); f.position.set(0, y, z); p.add(f);
  const eyes = [-1, 1].map((s) => { const e = new THREE.Group(); e.position.set(s * gap, 0.03, 0); f.add(e);
    const b = mesh(sph(eye, 24), INK, e); b.scale.set(0.85, 1.2, 0.45); b.castShadow = false;
    const h = mesh(sph(eye * 0.27, 12), WHITE, e, eye * 0.28, eye * 0.5, eye * 0.42); h.castShadow = false;
    const h2 = mesh(sph(eye * 0.13, 8), WHITE, e, -eye * 0.25, -eye * 0.4, eye * 0.45); h2.castShadow = false; return e; });
  const brows = [-1, 1].map((s) => { const b = mesh(new THREE.CapsuleGeometry(0.014, 0.075, 4, 10), INK, f, s * gap, 0.2, 0.0); b.rotation.z = Math.PI / 2; b.castShadow = false; return b; });
  [-1, 1].forEach((s) => { const c = mesh(sph(0.05, 16), new THREE.MeshStandardMaterial({ color: cheek, roughness: 1, transparent: true, opacity: 0.75 }), f, s * (gap + 0.072), -0.095, -0.05); c.scale.z = 0.3; c.rotation.y = s * 0.65; c.castShadow = false; });
  const mouth = mesh(sph(0.06, 20), new THREE.MeshStandardMaterial({ color: 0x5a1a1c, roughness: 0.6 }), f, 0, -0.14, -0.005); mouth.scale.set(0.8, 0.2, 0.25); mouth.castShadow = false;
  const smile = mesh(new THREE.TorusGeometry(0.06, 0.012, 8, 20, Math.PI), INK, f, 0, -0.12, 0.0); smile.castShadow = false;
  // mood: 1 سعيد، -1 حزين
  f.set = (t, talk, mood = 1, look = 0, seed = 0) => {
    const bl = f.closed || ((t + seed) % 2.9) < 0.13 ? 0.08 : 1;
    eyes.forEach((e) => { e.scale.y = bl; e.position.x = Math.sign(e.position.x) * gap + look * 0.03; });
    mouth.visible = talk > 0.12; smile.visible = !mouth.visible;
    mouth.scale.set(0.75 + talk * 0.35, 0.25 + talk * 0.95, 0.25);
    smile.rotation.z = mood >= 0 ? Math.PI : 0; smile.position.y = mood >= 0 ? -0.1 : -0.17;
    brows.forEach((b, i) => { const s = i ? 1 : -1; b.rotation.z = Math.PI / 2 + s * (mood >= 0 ? -0.12 : -0.42); b.position.y = brow + (mood > 0.5 ? 0.025 : 0) + talk * 0.02; });
  };
  return f;
}
function limb(p, x, y, z, len, mat, hand, r = 0.05) { const a = new THREE.Group(); a.position.set(x, y, z); p.add(a);
  mesh(new THREE.CapsuleGeometry(r, len, 6, 14), mat, a, 0, -len / 2, 0); const h = mesh(sph(r * 1.35, 18), hand, a, 0, -len - 0.02, 0); a.hand = h; a.len = len; return a; }

// ---------- سراج: حارس القمر ----------
function makeSiraj() {
  const G = new THREE.Group(), body = new THREE.Group(); G.add(body);
  const coat = clay(0xf0a51e), coat2 = clay(0xd98a12), boot = clay(0x1f6f78), skin = clay(0xffd9b8), mit = clay(0xe4573d);
  mesh(lathe([[0.001, 0.14], [0.3, 0.15], [0.33, 0.24], [0.27, 0.45], [0.2, 0.62], [0.001, 0.66]]), coat, body);
  mesh(new THREE.TorusGeometry(0.315, 0.028, 12, 48), coat2, body, 0, 0.2, 0).rotation.x = Math.PI / 2;
  [0.33, 0.45].forEach((y, i) => mesh(sph(0.026, 14), clay(0xfff1d6), body, 0, y, 0.305 - i * 0.045));
  const scarf = mesh(new THREE.TorusGeometry(0.19, 0.062, 14, 40), mit, body, 0, 0.64, 0); scarf.rotation.x = Math.PI / 2;
  const tail = mesh(new THREE.CapsuleGeometry(0.05, 0.2, 6, 14), mit, body, 0.16, 0.55, 0.17); tail.rotation.set(-0.2, 0, 0.25); tail.scale.z = 0.55;
  const head = new THREE.Group(); head.position.y = 0.7; body.add(head);
  const hood = mesh(sph(0.36, 48), coat, head, 0, 0.27, -0.03); hood.scale.set(1.06, 1, 0.98);
  const fc = mesh(sph(0.3, 40), skin, head, 0, 0.25, 0.085); fc.scale.set(1.04, 0.94, 0.98);
  const rim = mesh(new THREE.TorusGeometry(0.285, 0.035, 12, 48), coat2, head, 0, 0.25, 0.16); rim.scale.y = 0.93;
  const tip = new THREE.Group(); tip.position.set(0, 0.52, -0.1); head.add(tip);
  const curve = new THREE.CatmullRomCurve3([V(0, 0, 0), V(0, 0.18, -0.05), V(0.06, 0.32, -0.13), V(0.19, 0.36, -0.18)]);
  for (let i = 0; i < 26; i++) { const k = i / 25, q = curve.getPoint(k); mesh(sph(mix(0.24, 0.035, Math.pow(k, 0.75)), 24), coat, tip, q.x, q.y, q.z); }
  const pom = mesh(sph(0.075, 20), new THREE.MeshStandardMaterial({ color: 0xfff0c0, emissive: 0xffc860, emissiveIntensity: 0.9 }), tip, 0.23, 0.33, -0.19);
  const F = face(head, { z: 0.372, y: 0.27, eye: 0.068, gap: 0.125 });
  mesh(sph(0.03, 14), clay(0xff9d7a), head, 0, 0.225, 0.4);
  const L = limb(body, -0.23, 0.56, 0.02, 0.2, coat, mit), R = limb(body, 0.23, 0.56, 0.02, 0.2, coat, mit);
  const legs = [-1, 1].map((s) => { const l = new THREE.Group(); l.position.set(s * 0.12, 0.2, 0); G.add(l);
    mesh(new THREE.CapsuleGeometry(0.06, 0.09, 6, 12), boot, l, 0, -0.08, 0); const b = mesh(sph(0.09, 20), boot, l, 0, -0.15, 0.035); b.scale.set(0.9, 0.62, 1.25); return l; });
  return { G, body, head, tip, F, L, R, legs, pom };
}
const skyTex = (stops) => { const c = document.createElement('canvas'); c.width = 8; c.height = 512; const x = c.getContext('2d'), q = x.createLinearGradient(0, 0, 0, 512); stops.forEach(([a, b]) => q.addColorStop(a, b)); x.fillStyle = q; x.fillRect(0, 0, 8, 512); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; };
export { THREE, RoundedBoxGeometry, W, H, V, clamp, ez, seg, mix, rng, gl, out, g, small, sg, grain, clay, glow, halo, mesh, sph, lathe, INK, WHITE, face, limb, makeSiraj, skyTex };
