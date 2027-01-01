// شخصيات الصلصال المشتركة: ليلى (من moon-keeper) وأهل السوق (من syrup-heist) والشيخ
import { THREE, RoundedBoxGeometry, V, mix, clay, halo, mesh, sph, lathe, INK, face, limb } from './clay.js';
const LAMP = 0xffb347, PI = Math.PI, sin = Math.sin, cos = Math.cos, box = (a, b, c, r = 0.06) => new RoundedBoxGeometry(a, b, c, 3, r), cyl = (a, b, h, n = 32) => new THREE.CylinderGeometry(a, b, h, n), still = (m) => { m.castShadow = false; return m; };
const GOLD = clay(0xffc83a, { metalness: 0.35, roughness: 0.35, emissive: 0x7a4a00, emissiveIntensity: 0.35 }), SNOW = clay(0xe9f1f6, { roughness: 0.95 });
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
function makeMan({ w = 1, tall = 0, coat, skin = 0xf0bd94, pants = 0x2c3242, glove, hat, hatC = 0x2b2f3a, mask, stache, hair, glasses, vest, brow = 0.115, sleeve }) {
  const G = new THREE.Group(), body = new THREE.Group(); G.add(body); const sk = clay(skin), ct = coat.isMaterial ? coat : clay(coat), gv = glove ? clay(glove) : sk, pt = clay(pants), hy = 0.68 + tall;
  const tor = mesh(lathe([[0.001, 0.2], [0.24, 0.21], [0.29, 0.32], [0.26, 0.5], [0.16, 0.66], [0.001, 0.69]]), ct, body); tor.scale.set(w, (hy - 0.2) / 0.48, w); tor.position.y = 0.2 - 0.2 * tor.scale.y;
  const belt = mesh(new THREE.TorusGeometry(0.275 * w, 0.03, 10, 40), INK, body, 0, 0.3, 0); belt.rotation.x = PI / 2; mesh(box(0.09, 0.075, 0.03, 0.012), GOLD, body, 0, 0.3, 0.3 * w);
  if (vest) { [-1, 1].forEach((s) => { const v = mesh(new THREE.CapsuleGeometry(0.03, 0.26, 4, 10), clay(0xf6f0c0, { emissive: 0xa0a060, emissiveIntensity: 0.4 }), body, s * 0.13, 0.5, 0.235); v.rotation.set(-0.38, 0, s * 0.05); }); }
  const head = new THREE.Group(); head.position.y = hy; body.add(head); mesh(sph(0.29, 44), sk, head, 0, 0.24, 0.03).scale.set(1.05, 0.96, 0.98); [-1, 1].forEach((s) => mesh(sph(0.06, 16), sk, head, s * 0.3, 0.22, 0.02));
  if (mask) { const m = still(mesh(new THREE.SphereGeometry(0.299, 48, 12, 0, 2 * PI, 1.2, 0.62), clay(mask), head, 0, 0.24, 0.03)); m.scale.set(1.05, 0.96, 0.98); [-1, 1].forEach((s) => still(mesh(sph(0.088, 20), clay(0xffffff, { bumpScale: 0 }), head, s * 0.12, 0.26, 0.296)).scale.set(0.92, 1.12, 0.3)); }
  const F = face(head, { z: 0.312, y: 0.23, eye: mask ? 0.056 : 0.064, gap: 0.12, brow: mask ? 0.145 : brow, cheek: 0xf07a60 }); mesh(sph(0.042, 16), sk, head, 0, 0.175, 0.335).scale.set(1.15, 0.9, 0.9);
  if (stache) [-1, 1].forEach((s) => { const m = still(mesh(new THREE.CapsuleGeometry(stache.r, stache.l, 5, 12), clay(stache.c), head, s * (stache.l * 0.55 + 0.012), 0.128, 0.312)); m.rotation.z = s * (PI / 2 - stache.a); m.scale.z = 0.7; });
  if (glasses) { [-1, 1].forEach((s) => still(mesh(new THREE.TorusGeometry(0.083, 0.011, 8, 32), INK, head, s * 0.12, 0.26, 0.345))); still(mesh(new THREE.CapsuleGeometry(0.009, 0.05, 4, 8), INK, head, 0, 0.27, 0.35)).rotation.z = PI / 2; }
  if (hair) { mesh(sph(0.315, 40), clay(hair), head, 0, 0.27, -0.05).scale.set(1.05, 1, 0.97); mesh(sph(0.13, 24), clay(hair), head, 0, 0.3, -0.38); }
  const hm = clay(hatC), dome = (r, th) => new THREE.SphereGeometry(r, 44, 20, 0, 2 * PI, 0, th);
  if (hat === 'beanie') { mesh(dome(0.325, 1.3), hm, head, 0, 0.285, 0.0).scale.set(1.04, 1.12, 1.04); const r = mesh(new THREE.TorusGeometry(0.318, 0.045, 12, 48), hm, head, 0, 0.4, 0.0); r.rotation.x = PI / 2; r.scale.z = 1.5; }
  if (hat === 'pom') { mesh(dome(0.325, 1.3), hm, head, 0, 0.285, 0.0).scale.set(1.04, 1.12, 1.04); const r = mesh(new THREE.TorusGeometry(0.318, 0.05, 12, 48), SNOW, head, 0, 0.4, 0.0); r.rotation.x = PI / 2; r.scale.z = 1.4; mesh(sph(0.09, 20), SNOW, head, 0, 0.69, 0); }
  if (hat === 'hard') { mesh(dome(0.33, 1.5), hm, head, 0, 0.37, 0.0).scale.set(1.04, 0.86, 1.06); const r = mesh(cyl(0.365, 0.375, 0.03, 48), hm, head, 0, 0.39, 0.05); r.scale.z = 1.12; const q = mesh(new THREE.TorusGeometry(0.3, 0.03, 10, 30, PI), hm, head, 0, 0.36, 0.0); q.rotation.y = PI / 2; }
  if (hat === 'cap') { mesh(cyl(0.38, 0.3, 0.13, 44), hm, head, 0, 0.52, 0.0); mesh(cyl(0.315, 0.32, 0.08, 44), INK, head, 0, 0.42, 0.0); const v = mesh(cyl(0.24, 0.26, 0.025, 36), INK, head, 0, 0.4, 0.2); v.rotation.x = 0.28; mesh(sph(0.055, 18), GOLD, head, 0, 0.51, 0.335).scale.z = 0.4; }
  const sl = sleeve ? clay(sleeve) : ct, sh = 0.58 + tall * 0.9, L = limb(body, -0.21 * w, sh, 0.02, 0.24, sl, gv, 0.052), R = limb(body, 0.21 * w, sh, 0.02, 0.24, sl, gv, 0.052);
  const legs = [-1, 1].map((s) => { const l = new THREE.Group(); l.position.set(s * 0.12 * w, 0.26, 0); G.add(l); mesh(new THREE.CapsuleGeometry(0.075, 0.1, 6, 14), pt, l, 0, -0.08, 0); mesh(sph(0.095, 20), INK, l, 0, -0.205, 0.04).scale.set(0.9, 0.58, 1.3); return l; });
  return { G, body, head, F, L, R, legs, w };
}
function pose(m, t, { mood = 1, look = 0, armL = 0.25, armR = 0.25, fwdL = 0, fwdR = 0, nod = 0, turn = 0, tk = 0, hop = 0, walk = 0, sp = 9, lean = 0, tilt = 0, seed = 0 } = {}) {
  const ph = t * sp + seed; m.body.position.y = sin(t * 2.6 + seed) * 0.006 + hop + walk * Math.abs(sin(ph)) * 0.05; m.G.rotation.y = turn; m.body.scale.y = 1 + sin(t * 2.6 + seed) * 0.01; m.body.rotation.set(lean, 0, walk * sin(ph) * 0.05 + tilt);
  m.head.rotation.set(nod, look * 0.45, sin(t * 1.3 + seed) * 0.03 + tk * 0.05); m.L.rotation.set(fwdL + walk * sin(ph) * 0.5, 0, -armL); m.R.rotation.set(fwdR - walk * sin(ph) * 0.5, 0, armR);
  m.legs.forEach((l, i) => { l.rotation.x = walk * sin(ph + i * PI) * 0.75; l.position.y = 0.26 + hop + walk * Math.max(0, cos(ph + i * PI)) * 0.06; }); m.F.set(t, tk, mood, look, seed);
}
function makeElder() { // رداء أزرق طويل، ولحية بيضاء، وغطاء رأس يخفي الوجه حتى ينزاح
  const G = new THREE.Group(), body = new THREE.Group(); G.add(body); const robe = clay(0x2c3f78), in2 = clay(0x1c2a55), skin = clay(0xd9a074), white = clay(0xf4efe4, { roughness: 0.95 });
  mesh(lathe([[0.001, 0.02], [0.42, 0.03], [0.39, 0.14], [0.27, 0.6], [0.19, 0.96], [0.001, 1.02]]), robe, body); mesh(new THREE.TorusGeometry(0.41, 0.026, 10, 48), GOLD, body, 0, 0.07, 0).rotation.x = PI / 2; mesh(new THREE.TorusGeometry(0.262, 0.026, 10, 40), GOLD, body, 0, 0.62, 0).rotation.x = PI / 2;
  const head = new THREE.Group(); head.position.y = 1.02; body.add(head); mesh(sph(0.27, 44), skin, head, 0, 0.23, 0.02).scale.set(1.04, 0.98, 0.98);
  const F = face(head, { z: 0.29, y: 0.24, eye: 0.058, gap: 0.112, brow: 0.12, cheek: 0xe8785c }); mesh(sph(0.046, 16), skin, head, 0, 0.185, 0.31).scale.set(1.1, 0.95, 0.9);
  const beard = new THREE.Group(); head.add(beard); for (let i = 0; i < 30; i++) { const a = mix(-1.35, 1.35, (i % 10) / 9), r = i / 10 | 0; mesh(sph(0.082 - r * 0.012, 14), white, beard, sin(a) * (0.25 - r * 0.075), 0.075 - r * 0.085 - cos(a) * 0.05 + Math.abs(a) * 0.055, 0.02 + cos(a) * 0.235); } [-1, 1].forEach((s) => { const m = still(mesh(new THREE.CapsuleGeometry(0.027, 0.07, 5, 12), white, head, s * 0.055, 0.143, 0.315)); m.rotation.z = s * 1.15; }); 
  [-1, 1].forEach((s) => { const b = still(mesh(new THREE.CapsuleGeometry(0.02, 0.07, 5, 12), white, F, s * 0.112, 0.14, 0.012)); b.rotation.z = PI / 2 - s * 0.15; }); mesh(sph(0.285, 36), white, head, 0, 0.28, -0.05).scale.set(1.05, 0.98, 0.94);
  const bare = [...head.children], up = new THREE.Group(); head.add(up); const hs = mesh(sph(0.36, 44), robe, up, 0, 0.25, -0.07); hs.scale.set(1.08, 1.08, 1); mesh(new THREE.ConeGeometry(0.2, 0.34, 28), robe, up, 0, 0.62, -0.17).rotation.x = -0.5; const rim = mesh(new THREE.TorusGeometry(0.29, 0.05, 12, 48), in2, up, 0, 0.23, 0.17); rim.scale.y = 1.05; const dark = still(mesh(sph(0.285, 36), new THREE.MeshBasicMaterial({ color: 0x05060c }), up, 0, 0.23, 0.11)); 
  const eyes = [-1, 1].map((s) => { const e = still(mesh(sph(0.05, 14), new THREE.MeshBasicMaterial({ color: 0xd8f2ff }), up, s * 0.105, 0.26, 0.375)); e.scale.z = 0.4; const h = halo(0x70c8ff, 0.34, 0.8); e.add(h); h.scale.setScalar(0.5); return e; });
  const down = mesh(new THREE.TorusGeometry(0.22, 0.085, 14, 40), in2, body, 0, 1.0, -0.04); down.rotation.x = PI / 2 - 0.25;
  const L = limb(body, -0.23, 0.88, 0.02, 0.3, robe, skin, 0.06), R = limb(body, 0.23, 0.88, 0.02, 0.3, robe, skin, 0.06); const staff = new THREE.Group(); G.add(staff); mesh(cyl(0.025, 0.032, 1.5, 14), clay(0x7a4a2c), staff, 0, 0.75, 0); mesh(new THREE.TorusGeometry(0.09, 0.027, 10, 30, 5), clay(0x7a4a2c), staff, 0, 1.58, 0);
  return { G, body, head, F, up, down, L, R, staff, eyes, bare };
}
export { PI, sin, cos, box, cyl, still, GOLD, SNOW, makeLayla, makeMan, pose, makeElder };
