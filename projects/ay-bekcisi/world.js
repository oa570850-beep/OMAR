// «Ay Bekçisi» (حارس القمر بالتركية): عالم ثلاثي الأبعاد مرسوم بالبرمجة (Three.js)، وكل إطار دالة في الزمن فقط
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import gsap from 'gsap';

const W = 1080, H = 1920;
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const E = {}; const ez = (n) => (E[n] ||= gsap.parseEase(n));
const seg = (t, a, b, e = 'power2.inOut') => ez(e)(clamp((t - a) / (b - a)));
const mix = (a, b, k) => a + (b - a) * k;
function rng(s) { return () => ((s = Math.imul(s ^ (s >>> 15), 1 | s) + 0x6d2b79f5 | 0), ((s ^ (s >>> 14)) >>> 0) / 4294967296); }

// ---------- المحرّك ----------
const gl = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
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
    const bl = ((t + seed) % 2.9) < 0.13 ? 0.08 : 1;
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
// ---------- ليلى ----------
function makeLayla() {
  const G = new THREE.Group(), body = new THREE.Group(); G.add(body);
  const dress = clay(0xe2624a), skin = clay(0xc98a5e), hair = clay(0x2a1a1c, { roughness: 0.6 }), trim = clay(0xffe3b0);
  mesh(lathe([[0.001, 0.02], [0.36, 0.03], [0.34, 0.1], [0.22, 0.4], [0.13, 0.62], [0.001, 0.66]]), dress, body);
  mesh(new THREE.TorusGeometry(0.352, 0.024, 10, 48), trim, body, 0, 0.06, 0).rotation.x = Math.PI / 2;
  mesh(new THREE.TorusGeometry(0.14, 0.03, 10, 32), trim, body, 0, 0.62, 0).rotation.x = Math.PI / 2;
  const head = new THREE.Group(); head.position.y = 0.68; body.add(head);
  const fc = mesh(sph(0.29, 44), skin, head, 0, 0.24, 0.03); fc.scale.set(1.05, 0.96, 0.98);
  const cap = mesh(sph(0.325, 44), hair, head, 0, 0.29, -0.055); cap.scale.set(1.05, 1, 0.97);
  for (let i = 0; i < 7; i++) { const a = mix(-0.95, 0.95, i / 6); mesh(sph(0.085, 18), hair, head, Math.sin(a) * 0.23, 0.475 + Math.cos(a) * 0.03, 0.03 + Math.cos(a) * 0.17).scale.set(1.1, 0.8, 0.8); }
  [-1, 1].forEach((s) => { mesh(sph(0.135, 26), hair, head, s * 0.29, 0.53, -0.08); mesh(new THREE.TorusGeometry(0.085, 0.026, 10, 24), trim, head, s * 0.235, 0.465, -0.07).rotation.set(0.3, s * 1.0, 0); });
  const F = face(head, { z: 0.312, y: 0.23, eye: 0.066, gap: 0.12, brow: 0.115, cheek: 0xe8604c });
  mesh(sph(0.026, 12), clay(0xb87448), head, 0, 0.19, 0.325);
  const L = limb(body, -0.16, 0.54, 0.03, 0.22, dress, skin, 0.042), R = limb(body, 0.16, 0.54, 0.03, 0.22, dress, skin, 0.042);
  const lan = new THREE.Group(); G.add(lan); const iron = clay(0x3a2c2a, { metalness: 0.4, roughness: 0.5 });
  mesh(new THREE.CylinderGeometry(0.1, 0.12, 0.035, 8), iron, lan, 0, -0.13, 0); mesh(new THREE.ConeGeometry(0.12, 0.1, 8), iron, lan, 0, 0.13, 0);
  for (let i = 0; i < 6; i++) mesh(new THREE.CylinderGeometry(0.008, 0.008, 0.22, 6), iron, lan, Math.cos(i * Math.PI / 3) * 0.092, 0, Math.sin(i * Math.PI / 3) * 0.092);
  mesh(new THREE.TorusGeometry(0.04, 0.01, 8, 20), iron, lan, 0, 0.21, 0);
  const fl = mesh(sph(0.06, 16), new THREE.MeshBasicMaterial({ color: 0xffd080 }), lan); fl.castShadow = false; const hl = halo(LAMP, 1.1, 0.9); lan.add(hl);
  return { G, body, head, F, L, R, lan, fl, hl };
}
// ---------- النجمة المعلّقة بخيط ----------
function starShape(R, r) { const s = new THREE.Shape(), P = []; for (let i = 0; i < 10; i++) { const a = Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r : R; P.push([Math.cos(a) * q, Math.sin(a) * q]); }
  const m = (a, b, k) => [mix(a[0], b[0], k), mix(a[1], b[1], k)]; for (let i = 0; i < 10; i++) { const p = P[i], a = m(p, P[(i + 9) % 10], 0.32), b = m(p, P[(i + 1) % 10], 0.32); i ? s.lineTo(...a) : s.moveTo(...a); s.quadraticCurveTo(...p, ...b); } s.closePath(); return s; }
const starGeo = (R, d) => new THREE.ExtrudeGeometry(starShape(R, R * 0.58), { depth: d, bevelEnabled: true, bevelSize: R * 0.09, bevelThickness: R * 0.1, bevelSegments: 6, curveSegments: 8 }).center();
function makeStar() {
  const G = new THREE.Group(); mesh(starGeo(0.42, 0.1), clay(0xffd45e, { emissive: 0xffa820, emissiveIntensity: 0.45 }), G);
  const F = face(G, { z: 0.115, y: 0.0, eye: 0.05, gap: 0.1 }); mesh(new THREE.CylinderGeometry(0.006, 0.006, 9, 6), clay(0xe8dcc0), G, 0, 4.9, 0);
  const h = halo(0xffc050, 2.1, 0.35); h.position.z = -0.2; G.add(h); return { G, F, h };
}

// ---------- القمر ----------
const MR = 5, RES = V(0.05, 0.32, 1).normalize(); // موضع البقعة المحجوزة
const rm = rng(11), dirs = (n, R) => Array.from({ length: n }, () => V(R() * 2 - 1, R() * 2 - 1, R() * 2 - 1).normalize());
const craters = dirs(70, rm).map((d) => ({ d, a: 0.05 + Math.pow(rm(), 2) * 0.2 })).filter((c) => c.d.angleTo(V(0, 1, 0.05)) > c.a + 0.26);
const maria = [{ d: V(-0.5, 0.42, 0.75).normalize(), a: 0.34 }, { d: V(-0.22, 0.62, 0.76).normalize(), a: 0.22 }, { d: V(0.55, 0.1, 0.8).normalize(), a: 0.27 }, { d: V(0.42, 0.48, 0.77).normalize(), a: 0.2 }, { d: V(-0.35, -0.35, 0.86).normalize(), a: 0.25 }, { d: V(0.75, -0.35, 0.55).normalize(), a: 0.3 }, ...dirs(6, rm).filter((d) => d.z < 0.2).map((d) => ({ d, a: 0.3 }))];
function moonGeo(sg1) { const geo = new THREE.SphereGeometry(MR, sg1, sg1 / 2), p = geo.attributes.position, col = [], v = V(0, 0, 0);
  for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).normalize(); let h = 0.02 * Math.sin(v.x * 19 + v.y * 7) * Math.sin(v.y * 17 + v.z * 9), dk = 0;
    for (const c of craters) { const q = v.angleTo(c.d) / c.a; if (q < 1.35) h += c.a * 1.5 * (q < 1 ? -0.55 * (1 - q * q) + 0.22 * Math.exp(-Math.pow((q - 1) * 6, 2)) : 0.22 * Math.exp(-Math.pow((q - 1) * 6, 2))); }
    for (const c of maria) { const w = 1 + 0.16 * Math.sin(v.x * 13 + v.y * 9) + 0.12 * Math.sin(v.y * 21 - v.z * 8); dk = Math.max(dk, 1 - THREE.MathUtils.smoothstep(v.angleTo(c.d) / (c.a * w), 0.72, 1.0)); }
    const k = 1 - 0.42 * dk; col.push(k, k * mix(1, 0.93, dk), k * mix(1, 0.86, dk)); v.multiplyScalar(MR + h); p.setXYZ(i, v.x, v.y, v.z); }
  geo.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); geo.computeVertexNormals(); return geo; }
const moonMat = new THREE.MeshStandardMaterial({ color: 0xcfc6b8, vertexColors: true, roughness: 0.95, bumpMap: grain, bumpScale: 1.2, fog: false });
moonMat.userData.on = { value: 0 };
moonMat.onBeforeCompile = (s) => { s.uniforms.uOn = moonMat.userData.on; // التوهّج يتبع لون السطح، فتبقى البقع داكنة
  s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uOn;')
    .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\nfloat nz=clamp(dot(normal,normalize(vViewPosition)),0.,1.);\ntotalEmissiveRadiance += pow(vColor.rgb,vec3(1.7))*vec3(1.0,.72,.34)*(.34+.44*nz)*uOn;'); };
const mGeo = moonGeo(320);

// ---------- المشهد أ: سطح القمر ----------
const skyTex = (stops) => { const c = document.createElement('canvas'); c.width = 8; c.height = 512; const x = c.getContext('2d'), q = x.createLinearGradient(0, 0, 0, 512); stops.forEach(([a, b]) => q.addColorStop(a, b)); x.fillStyle = q; x.fillRect(0, 0, 8, 512); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; };
const A = new THREE.Scene(); A.background = skyTex([[0, '#06141f'], [0.55, '#0e3140'], [1, '#1d5a62']]);
const moonA = mesh(mGeo, moonMat, A); const siraj = makeSiraj(); A.add(siraj.G);
const star = makeStar(); A.add(star.G);
const keyA = new THREE.DirectionalLight(0xbfe0ff, 1.7); keyA.position.set(-5, 11, 7); keyA.target.position.set(0, 5.4, 0); keyA.castShadow = true; keyA.shadow.mapSize.set(2048, 2048); Object.assign(keyA.shadow.camera, { left: -3.5, right: 3.5, top: 3.5, bottom: -3.5, near: 1, far: 25 }); keyA.shadow.bias = -0.0006; keyA.shadow.normalBias = 0.02; keyA.shadow.radius = 5; A.add(keyA, keyA.target);
const hemA = new THREE.HemisphereLight(0x6fb0c8, 0x1c2a3a, 0.9); A.add(hemA);
const rimA = new THREE.DirectionalLight(0xff9a5a, 1.5); rimA.position.set(6, 6, -5); A.add(rimA);
const warmA = new THREE.PointLight(0xffb860, 0, 12, 1.6); A.add(warmA);
const small3 = []; { const r = rng(21), geo = starGeo(0.12, 0.03), line = new THREE.CylinderGeometry(0.004, 0.004, 14, 4), lm = new THREE.MeshBasicMaterial({ color: 0x5f8e98 });
  for (let i = 0; i < 46; i++) { const G = new THREE.Group(), z = -3 - r() * 9, s = 0.7 + r() * 1.7; const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: new THREE.Color(0xffd98a).lerp(new THREE.Color(0x9fd6dc), r() * 0.9) })); G.add(m); const l = new THREE.Mesh(line, lm); l.position.y = 7.1; G.add(l); m.scale.setScalar(s); G.position.set((r() - 0.5) * 22, 2 + r() * 14, z); G.add(halo(0xffd090, 0.9 * s, 0.22)); A.add(G); small3.push({ G, m, s, p: r() * 9 }); } }
// المصباح المحترق
const bulb = new THREE.Group(); { mesh(new THREE.CylinderGeometry(0.17, 0.2, 0.16, 28), clay(0x8c7a5a, { metalness: 0.6, roughness: 0.4 }), bulb, 0, 0.08, 0); [0.18, 0.23, 0.28].forEach((y) => mesh(new THREE.TorusGeometry(0.13, 0.022, 8, 28), clay(0xb99a5b, { metalness: 0.6, roughness: 0.35 }), bulb, 0, y, 0).rotation.x = Math.PI / 2);
  const gm = new THREE.MeshPhysicalMaterial({ color: 0x3a4146, roughness: 0.08, transparent: true, opacity: 0.62, clearcoat: 1 }); mesh(lathe([[0.12, 0.28], [0.15, 0.36], [0.31, 0.62], [0.28, 0.86], [0.001, 0.98]]), gm, bulb);
  const w = new THREE.CatmullRomCurve3([V(-0.1, 0.3, 0), V(-0.12, 0.55, 0), V(-0.06, 0.68, 0), V(0, 0.56, 0), V(0.05, 0.68, 0), V(0.12, 0.55, 0), V(0.1, 0.3, 0)]); mesh(new THREE.TubeGeometry(w, 40, 0.012, 8), INK, bulb); A.add(bulb); }
const smoke = Array.from({ length: 9 }, (_, i) => { const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: glow, color: 0x8fa3aa, transparent: true, depthWrite: false })); A.add(m); return m; });
const onMoon = (o, x, z, extra = 0) => { const y = Math.sqrt(MR * MR - x * x - z * z); o.position.set(x, y + extra, z); o.up.set(0, 1, 0); return y; };
// أضواء المدينة حين تلتصق بالقمر
const NL = 620; const lampM = new THREE.InstancedMesh(sph(0.05, 10), new THREE.MeshBasicMaterial({ color: 0xffd58a }), NL); lampM.frustumCulled = false; A.add(lampM);
const lampP = new THREE.Points(new THREE.BufferGeometry(), new THREE.PointsMaterial({ map: glow, color: 0xffa840, size: 0.75, transparent: true, opacity: 0.75, blending: THREE.AdditiveBlending, depthWrite: false })); lampP.frustumCulled = false; A.add(lampP);
const lamps = []; { const r = rng(77); while (lamps.length < NL) { const d = V(r() * 2 - 1, r() * 1.75 - 0.75, r() * 1.3 - 0.3).normalize(); if (maria.some((c) => d.angleTo(c.d) < c.a * 0.85)) continue; if (d.y > 0.965) continue; lamps.push({ d, k: r(), s: V((r() - 0.5) * 14, -13 - r() * 4, 4 + r() * 5), w: r() * 6 }); } }
lampP.geometry.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(NL * 3), 3));
const moonHalo = halo(0xffc870, 24, 0); moonHalo.position.z = -5.2; A.add(moonHalo);

// ---------- المشهد ب: المدينة ----------
const B = new THREE.Scene(); B.background = skyTex([[0, '#06141f'], [0.5, '#0f3646'], [0.8, '#2a6a70'], [1, '#7d8f7c']]); B.fog = new THREE.Fog(0x1b4a56, 14, 46);
const winds = []; const town = new THREE.Group(); B.add(town);
{ const r = rng(8), cols = [0xc9785a, 0xd9a07a, 0x8fa39a, 0xe0c3a0, 0xa85f52, 0x6f8f94, 0xcf8f62].map((c) => clay(c)), dome = [0x2f8f8d, 0xe2a33a, 0xd86a4a, 0x3a6f86].map((c) => clay(c)), frame = clay(0x5a3a34);
  const arch = new THREE.Shape(); arch.moveTo(-0.13, -0.2); arch.lineTo(0.13, -0.2); arch.lineTo(0.13, 0.08); arch.absarc(0, 0.08, 0.13, 0, Math.PI); arch.lineTo(-0.13, -0.2); const wg = new THREE.ShapeGeometry(arch, 10), fg = new THREE.ExtrudeGeometry(arch, { depth: 0.03, bevelEnabled: true, bevelSize: 0.035, bevelThickness: 0.015, bevelSegments: 2 });
  const hill = (x, z) => -1.2 + 0.17 * Math.max(0, -z) + 0.5 * Math.sin(x * 0.35 + z * 0.2);
  for (let row = 0; row < 9; row++) for (let i = -7; i <= 7; i++) { const x = i * 1.75 + (row % 2) * 0.85 + (r() - 0.5) * 0.5, z = -3 - row * 2.3 + (r() - 0.5) * 0.5; if (Math.abs(x) > 5 + row * 1.2) continue;
    const w = 1.15 + r() * 0.55, h = 1.3 + r() * 1.7, d = 1.3, y = hill(x, z), G = new THREE.Group(); G.position.set(x, y, z); G.rotation.y = (r() - 0.5) * 0.22; town.add(G);
    mesh(new RoundedBoxGeometry(w, h + 3, d, 4, 0.09), cols[r() * cols.length | 0], G, 0, h / 2 - 1.5, 0); const k = r();
    if (k < 0.36) { const q = mesh(new THREE.SphereGeometry(w * 0.4, 32, 16, 0, 7, 0, Math.PI / 2), dome[r() * 4 | 0], G, 0, h, 0); q.scale.y = 1.2; mesh(new THREE.CylinderGeometry(0.015, 0.02, 0.25, 6), frame, G, 0, h + w * 0.55, 0); mesh(sph(0.045, 10), clay(0xf0c050), G, 0, h + w * 0.62, 0); }
    else if (k < 0.5) { mesh(new RoundedBoxGeometry(0.5, 1.5, 0.5, 3, 0.06), cols[r() * 7 | 0], G, 0.2, h + 0.7, 0); mesh(new THREE.ConeGeometry(0.4, 0.6, 20), dome[r() * 4 | 0], G, 0.2, h + 1.72, 0); }
    else if (k < 0.8) { mesh(new RoundedBoxGeometry(w + 0.12, 0.13, d + 0.12, 2, 0.05), frame, G, 0, h, 0); }
    else mesh(new THREE.ConeGeometry(w * 0.82, 0.75, 4), dome[r() * 4 | 0], G, 0, h + 0.36, 0).rotation.y = Math.PI / 4;
    const n = w > 1.4 ? 2 : 1, fl = h > 2 ? 2 : 1; for (let a = 0; a < n; a++) for (let b = 0; b < fl; b++) { const wx = n == 2 ? (a - 0.5) * 0.65 : 0, wy = h - 0.5 - b * 0.85; mesh(fg, frame, G, wx, wy, d / 2 - 0.02).castShadow = false;
      const m = new THREE.MeshBasicMaterial({ color: 0x10202a }); const p = mesh(wg, m, G, wx, wy, d / 2 + 0.032); p.castShadow = p.receiveShadow = false; const hl = halo(LAMP, 1.5, 0); hl.position.set(wx, wy, d / 2 + 0.12); G.add(hl); G.updateMatrixWorld(true); winds.push({ m, hl, pos: hl.getWorldPosition(V(0, 0, 0)), on: 0.04 + 0.9 * Math.pow((row * 0.55 + r() * 5) / 9.5, 0.75), r: r(), r2: r() }); } } 
  for (let i = 0; i < 26; i++) { const x = (r() - 0.5) * 17, z = -2.2 - r() * 17, T = new THREE.Group(); T.position.set(x, hill(x, z) + 0.9, z + 1.0); const s = 0.8 + r() * 0.6; const q = mesh(sph(0.3, 20), clay(0x1f5a50), T, 0, 0.6, 0); q.scale.set(0.75, 2.6, 0.75); T.scale.setScalar(s); town.add(T); } }

const moonB = new THREE.Group(); moonB.position.set(1.2, 14.2, -30); moonB.scale.setScalar(0.92); B.add(moonB); { const m = mesh(mGeo, moonMat, moonB); m.castShadow = m.receiveShadow = false; m.rotation.x = 0.12; }
const mbHalo = halo(0xffc870, 27, 0); mbHalo.position.set(1.2, 14.2, -35.2); B.add(mbHalo);
const tiny = makeSiraj(); tiny.G.scale.setScalar(1.15); tiny.G.position.set(0, 4.98, 0.1); moonB.add(tiny.G); tiny.G.traverse((o) => { if (o.material) o.material.fog = false; });
const keyB = new THREE.DirectionalLight(0xa8d4ee, 1.1); keyB.position.set(5, 12, 6); keyB.castShadow = true; keyB.shadow.mapSize.set(2048, 2048); Object.assign(keyB.shadow.camera, { left: -11, right: 11, top: 11, bottom: -11, near: 1, far: 50 }); keyB.target.position.set(0, 0, -7); keyB.shadow.bias = -0.0008; keyB.shadow.normalBias = 0.03; keyB.shadow.radius = 4; B.add(keyB, keyB.target);
const hemB = new THREE.HemisphereLight(0x6fb0c8, 0x2a2430, 0.8); B.add(hemB);
const backB = new THREE.DirectionalLight(0xffc070, 0); backB.position.set(1.2, 12, -24); B.add(backB);
// سطح بيت ليلى
const roof = new THREE.Group(); roof.position.set(0, 1.15, 3.2); B.add(roof); { mesh(new RoundedBoxGeometry(3.6, 2, 5, 4, 0.08), clay(0xb8694f), roof, 0, -1, 1.3); const br = clay(0xe0c3a0);
  for (let i = 0; i < 9; i++) mesh(new RoundedBoxGeometry(0.3, 0.26, 0.2, 3, 0.05), br, roof, -1.6 + i * 0.4, 0.1, -1.05); 
  const pot = mesh(lathe([[0.001, 0], [0.13, 0.01], [0.2, 0.16], [0.17, 0.27], [0.001, 0.27]]), clay(0x2f8f8d), roof, 1.05, 0, -0.35); for (let i = 0; i < 9; i++) { const l = mesh(sph(0.1, 14), clay(0x3a8a5c), roof, 1.05 + Math.cos(i * 2.4) * 0.12, 0.38 + (i % 3) * 0.09, -0.35 + Math.sin(i * 2.4) * 0.12); l.scale.set(0.6, 1.3, 0.6); } }
const layla = makeLayla(); layla.G.position.set(-0.1, 0, 0.1); roof.add(layla.G);
const lanL = new THREE.PointLight(0xffa850, 4, 6, 1.7); lanL.position.set(0.35, 0.9, 0.7); roof.add(lanL);
const orbs = new THREE.Points(new THREE.BufferGeometry(), new THREE.PointsMaterial({ map: glow, color: 0xffb850, size: 0.95, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false })); orbs.frustumCulled = false; B.add(orbs);
orbs.geometry.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(winds.length * 3 * 3), 3));
const orb1 = new THREE.Group(); const orbH = halo(0xffb850, 1.0, 1), orbC = mesh(sph(0.06, 14), WHITE); orbH.material.depthTest = false; orb1.add(orbH, orbC); B.add(orb1); const moonL = new THREE.PointLight(0xffd090, 0, 16, 1.2); moonL.position.set(2.5, 21, -24.5); B.add(moonL);
const starsB = new THREE.Points(new THREE.BufferGeometry(), new THREE.PointsMaterial({ map: glow, color: 0xcfe8e4, size: 0.55, transparent: true, opacity: 0.8, blending: THREE.AdditiveBlending, depthWrite: false, fog: false })); { const r = rng(3), p = []; for (let i = 0; i < 170; i++) p.push((r() - 0.5) * 42, 4 + r() * 32, -40); starsB.geometry.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); B.add(starsB); }

const cam = new THREE.PerspectiveCamera(34, W / H, 0.1, 200);
const shot = (p, l, f) => { cam.position.copy(p); cam.fov = f; cam.updateProjectionMatrix(); cam.lookAt(l); };
const lp = (a, b, k) => V(mix(a[0], b[0], k), mix(a[1], b[1], k), mix(a[2], b[2], k));

// ---------- الزمن ----------
let TL;
export async function init() { TL = await (await fetch('timeline.json')).json(); await document.fonts.load('800 90px BB', 'Aağış'); orderWindows(); return TL.total; }
function orderWindows() { // تبدأ الموجة من نوافذ ظاهرة للكاميرا وسط الصورة
  shot(V(0, 2.6, 6.5), V(0.2, 2.6, -10), 45); cam.updateMatrixWorld(true); B.updateMatrixWorld(true); const rc = new THREE.Raycaster(), P = V(0, 0, 0);
  winds.forEach((w) => { P.copy(w.pos).project(cam); const dir = w.pos.clone().sub(cam.position), L = dir.length(); rc.camera = cam; rc.set(cam.position, dir.normalize()); rc.far = L - 0.25; const hid = rc.intersectObject(town, true).some((h) => !h.object.isSprite); w.on = Math.hypot(P.x * 1.2, (P.y + 0.1) * 2) * 3 + w.r + (hid || Math.abs(P.x) > 0.95 || P.y < -0.4 ? 3 : 0); });
  winds.sort((a, b) => a.on - b.on); winds.forEach((w, i) => (w.k = Math.pow(i / winds.length, 0.4))); }
const talk = (t, who) => { for (const l of TL.lines) if (l.who === who && t >= l.t0 && t < l.t1) return clamp((l.env[Math.floor((t - l.t0) * 24)] || 0) * 1.15); return 0; };
function poseSiraj(s, t, { mood = 1, look = 0, sit = 0, armL = 0.25, armR = 0.25, fwdL = 0, fwdR = 0, nod = 0, turn = 0, tk = 0, hop = 0 }) {
  s.body.position.y = Math.sin(t * 2.6) * 0.008 - sit * 0.1 + hop; s.G.rotation.y = turn; s.body.scale.set(1, 1 + Math.sin(t * 2.6) * 0.012, 1);
  s.head.rotation.set(nod, look * 0.45, Math.sin(t * 1.3) * 0.03 + tk * 0.05); s.tip.rotation.z = Math.sin(t * 2.1) * 0.07 - hop * 0.4;
  s.L.rotation.set(fwdL, 0, -armL); s.R.rotation.set(fwdR, 0, armR); s.legs.forEach((l, i) => { l.position.y = 0.2 - sit * 0.1 + hop; l.rotation.x = -sit * (1.25 + 0.16 * Math.sin(t * 2.2 + i * 2)); l.position.z = sit * 0.2; });
  s.F.set(t, tk, mood, look, 0.7);
}
export function frame(t) {
  const S = TL.shots; let n = S.length - 1; while (n > 0 && t < S[n].t0) n--; const s0 = S[n].t0, d = S[n].t1 - s0, u = t - s0, k = clamp(u / d); let sc = A, on = 0;
  const T = (i) => TL.lines[i];
  // إعدادات افتراضية
  star.G.visible = false; bulb.visible = false; smoke.forEach((m) => (m.visible = false)); lampM.visible = lampP.visible = false; warmA.position.set(1.2, 6.3, 4.2); warmA.intensity = 5; orbs.visible = false; orbC.visible = true; orb1.visible = false; orb1.scale.setScalar(1); roof.visible = false; backB.intensity = 0; moonHalo.material.opacity = 0; keyA.intensity = 1.7; hemA.intensity = 0.9; siraj.G.rotation.set(0, 0, 0);
  small3.forEach((q) => { q.m.rotation.y = Math.sin(t * 0.7 + q.p) * 0.6; q.G.rotation.z = Math.sin(t * 0.5 + q.p) * 0.012; });
  let winOn = 0; tiny.G.visible = true; poseSiraj(tiny, t, {});
  if (n === 0) { sc = B; const off = TL.off; on = t < off ? 1 : (t < off + 0.5 ? (Math.floor((t - off) * 13) % 2 ? 0.75 : 0.12) : 0);
    const q = seg(t, 0, S[0].t1, 'sine.inOut'); shot(lp([0, 4.2, 13.5], [0.2, 4.6, 11.5], q), lp([0.3, 6.1, -12], [0.5, 6.5, -12], q), 45); }
  if (n === 1) { const a = T(2).t0; const q = seg(u, 0, a - s0, 'power2.inOut'), c = seg(t, a - 0.25, a + 0.25, 'power3.out'); on = 0; bulb.visible = true; onMoon(bulb, 0.62, 0.25, -0.03);
    onMoon(siraj.G, -0.22, 0.25, -0.03); const shake = c * Math.sin(t * 34) * 0.012; siraj.G.position.x += shake;
    poseSiraj(siraj, t, { mood: c > 0.5 ? -1 : 1, look: mix(0.1, 0.55, q) - c * 0.35, armL: mix(0.25, 2.55, c), armR: mix(0.3 + 0.5 * Math.max(0, Math.sin(u * 4)) * (1 - c), 2.55, c), turn: mix(0, 0.35, q) - c * 0.3, tk: talk(t, 'Siraç'), hop: 0.08 * Math.max(0, Math.sin(seg(t, a - 0.2, a + 0.3, 'none') * Math.PI)) });
    smoke.forEach((m, i) => { const p = ((t * 0.45 + i / 9) % 1); m.visible = true; m.position.set(0.62 + Math.sin(p * 5 + i) * 0.1 * (1 + p), 5.85 + p * 1.5, 0.25); m.scale.setScalar(0.35 + p * 1.1); m.material.opacity = 0.5 * Math.sin(p * Math.PI); });
    if (c < 0.02) shot(lp([1.7, 7.4, 8.4], [0.7, 6.1, 5.2], q), lp([0.1, 5.35, 0], [0.13, 5.6, 0.2], q), 34); else shot(lp([0.45, 5.95, 4.0], [0.4, 5.92, 3.75], seg(t, a, S[1].t1, 'none')), V(0.1, 5.72, 0.2), 34); }
  if (n === 2) { star.G.visible = true; const dn = seg(u, 0, 1.0, 'back.out(1.5)'), tk = talk(t, 'Yıldız'), ts = t > T(4).t0 - 0.15; star.G.position.set(0.62, mix(8.2, 6.42, dn) + Math.sin(t * 1.8) * 0.03, 0.45); star.G.rotation.set(0, -0.3 + Math.sin(t * 1.2) * 0.12, Math.sin(t * 1.5) * 0.06 + (ts ? Math.sin(t * 5) * 0.05 : 0)); star.h.material.opacity = 0.3 + 0.12 * Math.sin(t * 3) + tk * 0.15; star.F.set(t, tk, ts ? -1 : 1, -0.6, 1.9);
    onMoon(siraj.G, -0.5, 0.35, -0.03); const sad = seg(t, T(4).t1 - 0.9, T(4).t1 - 0.2); poseSiraj(siraj, t, { mood: sad > 0.4 ? -1 : 1, look: 0.55, nod: mix(-0.22, 0.12, sad), turn: 0.42, armL: mix(0.9, 0.15, sad), armR: mix(1.9, 0.15, sad) + Math.sin(t * 4) * 0.08 * (1 - sad), fwdL: -0.5 * (1 - sad), fwdR: -0.6 * (1 - sad), tk: talk(t, 'Siraç') });
    warmA.position.set(0.45, 6.4, 1.2); warmA.intensity = 3 * dn; shot(lp([0.1, 6.2, 6.2], [0.08, 6.15, 5.7], k), V(0.06, 5.85, 0.3), 36); }
  if (n === 3) { const hear = seg(t, T(5).t1 - 1.0, T(5).t1 - 0.5, 'back.out(2)'); onMoon(siraj.G, 0, 0.9, -0.02); siraj.G.rotation.x = 0.1; poseSiraj(siraj, t, { sit: 1, mood: hear > 0.4 ? 1 : -1, look: hear * 0.5, nod: mix(0.2, 0.0, hear), armL: 0.16, armR: 0.16, fwdL: -0.55, fwdR: -0.55 }); siraj.G.rotation.x = 0.1;
    keyA.intensity = 1.25; shot(lp([-1.5, 6.9, 10.5], [-0.75, 6.0, 5.6], seg(k, 0, 1, 'sine.inOut')), lp([0, 5.5, 0], [0, 5.42, 0.8], k), 34); }
  if (n === 4) { sc = B; roof.visible = true; const a = T(6), up = seg(t, a.t0 + 0.5, a.t0 + 1.1, 'back.out(1.6)'), go = seg(t, a.t1 - 0.15, S[4].t1 + 0.4, 'power2.in'), tk = talk(t, 'Leyla'); on = 0; tiny.G.visible = false;
    layla.G.rotation.y = 0.15; layla.body.position.y = 0.03 * Math.abs(Math.sin(u * 6)) * (tk > 0.1 ? 1 : 0); layla.body.scale.y = 1 + Math.sin(t * 3) * 0.01; layla.head.rotation.set(-0.2 - up * 0.08, 0.12, Math.sin(t * 2) * 0.04); layla.F.set(t, tk, 1, 0.1, 0.4);
    layla.L.rotation.set(-0.4, 0, -mix(0.4, 2.3, up) + Math.sin(t * 9) * 0.12 * up); layla.R.rotation.set(-0.75, 0, mix(0.5, 2.35, up)); layla.G.updateMatrixWorld(true); const h = layla.R.hand.getWorldPosition(V(0, 0, 0)); layla.G.worldToLocal(h); layla.lan.position.set(h.x, h.y - 0.22, h.z + 0.02); layla.lan.rotation.z = Math.sin(t * 3) * 0.08;
    const lw = layla.lan.getWorldPosition(V(0, 0, 0)); orb1.visible = go > 0; orb1.position.set(lw.x + Math.sin(go * 5) * 0.12, lw.y + go * 3.2, lw.z); layla.fl.visible = go < 0.05; layla.hl.material.opacity = 0.75 * (1 - go * 0.8) + Math.sin(t * 17) * 0.03; lanL.intensity = 4.5 * (1 - go * 0.6); lanL.position.set(0.45, 0.9, 0.75);
    shot(lp([0.1, 1.8, 8.3], [0.1, 1.95, 7.8], k), lp([0.04, 1.85, 3.2], [0.04, 2.0 + go * 0.6, 3.2], seg(k, 0.2, 1)), 34); }
  if (n === 5) { sc = B; on = 0; orbs.visible = true; const q = seg(k, 0, 1, 'sine.inOut'); shot(lp([0, 2.6, 6.5], [0.1, 5.2, 13.5], q), lp([0.2, 2.6, -10], [0.4, 6.6, -12], q), 45); }
  if (n === 6) { const a = T(8).t0, fl = TL.on; const fill = seg(t, s0 - 0.6, fl, 'none'); on = seg(t, fl, fl + 0.45, 'power2.out') * 1; lampM.visible = lampP.visible = on < 0.6; const M = new THREE.Matrix4(), pp = lampP.geometry.attributes.position; 
    lamps.forEach((l, i) => { const q = clamp((fill * 1.35 - l.k * 0.75) / 0.6), e = ez('power2.inOut')(q), e1 = l.d.clone().multiplyScalar(MR + 0.05), p = l.s.clone().lerp(e1, e); p.x += Math.sin(q * 6 + l.w) * (1 - e) * 0.8; p.z += Math.sin(e * Math.PI) * 2.5; const sz = q <= 0 ? 0 : 1 - on * 0.75; M.makeScale(sz, sz, sz).setPosition(p); lampM.setMatrixAt(i, M); pp.setXYZ(i, p.x, q <= 0 ? -99 : p.y, p.z); }); lampM.instanceMatrix.needsUpdate = pp.needsUpdate = true; lampP.material.opacity = 0.75 * (1 - on * 0.85);
    const j = t > fl ? Math.abs(Math.sin((t - fl) * 5.2)) * 0.28 : 0; onMoon(siraj.G, 0, 0.6, -0.02); poseSiraj(siraj, t, { mood: 1, look: Math.sin(t * 1.5) * 0.3 * (1 - on), armL: mix(0.7, 2.5, on) + Math.sin(t * 11) * 0.15 * on, armR: mix(0.7, 2.5, on) - Math.sin(t * 11) * 0.15 * on, hop: j, tk: talk(t, 'Siraç') });
    moonHalo.material.opacity = Math.max(on * 0.5, fill * 0.12); warmA.position.set(0, 6.2, 3); warmA.intensity = 3 * fill + 5 * on; keyA.intensity = 1.7 - on * 0.9; const q = seg(t, fl - 0.15, a + 0.35, 'power3.inOut'); shot(lp([0, 3.4, 21], [0.25, 6.35, 6.0], q), lp([0, 1.2, 0], [0, 5.55, 0.3], q), 36); }
  if (n === 7) { sc = B; on = 1; winOn = 1; orbs.visible = false; const q = seg(k, 0, 0.72, 'power2.inOut'); poseSiraj(tiny, t, { sit: 0, armL: 0.3, armR: 2.4 + Math.sin(t * 8) * 0.3 }); shot(lp([0, 4.8, 13.5], [0.9, 10.5, 0], q), lp([0.4, 6.7, -12], [1.2, 14.6, -30], q), mix(45, 33, q)); const c = TL.caps[TL.caps.length - 1].t0, z = seg(t, c - 0.3, c + 1.5, 'power2.inOut'); orb1.visible = z > 0; const e = V(0.55, 0.05, 0.84).normalize().multiplyScalar(4.4).add(moonB.position); orb1.position.set(mix(0.7, e.x, z) + Math.sin(z * 6) * 0.5 * (1 - z), mix(4, e.y, z), mix(-12, e.z, z)); orbC.visible = false; orb1.scale.setScalar(mix(1.6, 3.6, z) + 0.4 * Math.sin((t - c) * 4) * z); }
  moonMat.userData.on.value = on; mbHalo.material.opacity = on * 0.5;
  if (sc === B) { keyB.intensity = 0.95 + on * 0.5; hemB.intensity = 0.75 + on * 0.35; backB.intensity = on * 1.6; moonL.intensity = on * 26; const op = orbs.geometry.attributes.position; let c = 0;
    winds.forEach((w, i) => { const tOn = 0.3 + (d * 0.84 - 0.3) * w.k, q = n === 5 ? clamp((u - tOn) / 0.18) : winOn; const f = 0.9 + 0.1 * Math.sin(t * 6 + w.r * 30); w.m.color.setRGB(mix(0.012, 1.5 * f, q), mix(0.03, 0.78 * f, q), mix(0.045, 0.22 * f, q)); w.hl.material.opacity = q * 0.42;
      for (let j = 0; j < 3; j++) { const age = u - tOn - 0.15 - j * 0.55 - w.r2 * 0.4; if (age > 0 && n === 5) op.setXYZ(c++, w.pos.x + Math.sin(age * 1.6 + w.r * 9 + j) * 0.35 * Math.min(1, age), w.pos.y + age * 1.5 + age * age * 0.8, w.pos.z + 0.3); else op.setXYZ(c++, 0, -99, 0); } }); op.needsUpdate = true; }
  gl.render(sc, cam);
  // ---------- المعالجة النهائية: توهّج وتظليل وحبيبات ----------
  g.globalCompositeOperation = 'source-over'; g.filter = 'none'; g.drawImage(gl.domElement, 0, 0, W, H);
  sg.filter = 'brightness(.95) contrast(1.9) blur(9px)'; sg.drawImage(gl.domElement, 0, 0, small.width, small.height); g.globalCompositeOperation = 'screen'; g.globalAlpha = 0.34; g.drawImage(small, 0, 0, W, H); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
  const vg = g.createRadialGradient(W / 2, H * 0.47, H * 0.32, W / 2, H * 0.5, H * 0.68); vg.addColorStop(0, 'rgba(3,12,18,0)'); vg.addColorStop(1, 'rgba(3,12,18,.62)'); g.fillStyle = vg; g.fillRect(0, 0, W, H);
  if (n === 6) { const f = 1 - seg(t, TL.on, TL.on + 0.5, 'power2.out'); if (t >= TL.on) { g.fillStyle = `rgba(255,232,180,${0.7 * f})`; g.fillRect(0, 0, W, H); } }
  const cut = Math.min(...S.slice(1).map((s) => Math.abs(t - s.t0))); if (cut < 0.12) { g.fillStyle = `rgba(4,16,24,${0.75 * (1 - cut / 0.12)})`; g.fillRect(0, 0, W, H); }
  caption(t); title(t);
  const fo = seg(t, TL.total - 0.6, TL.total - 0.05, 'none'); if (fo) { g.fillStyle = `rgba(4,14,22,${fo})`; g.fillRect(0, 0, W, H); }
}
const COL = { 'Anlatıcı': '#fff8ea', 'Siraç': '#ffc84a', 'Yıldız': '#ffe89a', 'Leyla': '#ff9d85' };
function caption(t) { const c = TL.caps.find((c) => t >= c.t0 && t < c.t1); if (!c) return; const p = ez('back.out(2.2)')(clamp((t - c.t0) / 0.2)); g.save(); g.translate(W / 2, 1450); g.scale(0.82 + 0.18 * p, 0.82 + 0.18 * p); g.globalAlpha = clamp((t - c.t0) / 0.08); g.direction = 'ltr'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '800 108px BB'; const z = Math.min(108, 108 * 960 / g.measureText(c.x).width); g.font = `800 ${z}px BB`; g.lineJoin = 'round'; g.shadowColor = 'rgba(0,0,0,.45)'; g.shadowBlur = 18; g.shadowOffsetY = 8; g.lineWidth = 22; g.strokeStyle = '#0b1c26'; g.strokeText(c.x, 0, 0); g.shadowColor = 'transparent'; g.fillStyle = COL[c.who]; g.fillText(c.x, 0, 0); g.restore(); }
function title(t) { const a = TL.title, k = seg(t, a, a + 0.8, 'power3.out'); if (t < a) return; g.save(); g.globalAlpha = k; g.direction = 'ltr'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '800 170px BB'; g.shadowColor = 'rgba(255,170,60,.55)'; g.shadowBlur = 50; g.fillStyle = '#ffe9bd'; g.fillText('Ay Bekçisi', W / 2, 1585 + (1 - k) * 40); g.restore(); const p = seg(t, a + 0.35, a + 0.75, 'back.out(1.7)'); if (p > 0) { g.save(); g.translate(W / 2, 1750); g.scale(p, p); g.shadowColor = 'rgba(0,0,0,.4)'; g.shadowBlur = 26; g.fillStyle = '#e4442f'; g.beginPath(); g.roundRect(-210, -66, 420, 132, 66); g.fill(); g.shadowColor = 'transparent'; g.direction = 'ltr'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '800 74px BB'; g.fillStyle = '#fff'; g.fillText('Abone ol', 0, 5); g.restore(); } }
window.api = { init, frame, out };
window.ready = true;
// أجزاء العالم متاحة لصور ثابتة (صورة القناة)
window.kit = { THREE, gl, A, siraj, star, small3, poseSiraj, warmA, keyA, hemA, rimA, bulb, smoke, moonA, moonHalo, lampM, lampP, halo, mesh, sph, lathe, clay, V, layla, onMoon, lanL };
