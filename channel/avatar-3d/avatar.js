// صورة ملف شخصي لقناة «حكايات العقل»: شخصية القناة بمجسّم ثلاثي الأبعاد وفوقها عقل ذهبي متوهّج
import * as THREE from 'three';
const N = 2048, V = (x, y, z) => new THREE.Vector3(x, y, z);
const gl = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); gl.setSize(N, N, false); gl.setClearColor(0, 0);
gl.shadowMap.enabled = true; gl.shadowMap.type = THREE.PCFShadowMap; gl.toneMapping = THREE.ACESFilmicToneMapping; gl.toneMappingExposure = 1.2;
const S = new THREE.Scene(), cam = new THREE.PerspectiveCamera(24, 1, 0.1, 100); cam.position.set(0, 0.35, 10.6); cam.lookAt(0, 0.42, 0);
const M = (c, o = {}) => new THREE.MeshPhysicalMaterial({ color: c, roughness: 0.55, clearcoat: 0.25, clearcoatRoughness: 0.5, ...o });
const add = (g, m, p, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; p.add(o); return o; };
const sph = (r, a = 64) => new THREE.SphereGeometry(r, a, a);
const skin = M(0xdde6f5), hair = M(0x2e130a, { roughness: 0.72, clearcoat: 0.08 }), blue = M(0x0a4fd0, { roughness: 0.8, clearcoat: 0 }), coat = M(0x9a5a2c, { roughness: 0.8 }), ink = M(0x120c0c, { roughness: 0.08, clearcoat: 1 }), white = M(0xffffff, { roughness: 0.15, clearcoat: 1 }), gold = M(0xffb52e, { metalness: 0.85, roughness: 0.22 });
const G = new THREE.Group(); G.position.y = -0.44; G.scale.setScalar(1.06); S.add(G); const head = new THREE.Group(); head.rotation.set(-0.03, 0.1, -0.05); G.add(head);
const f = add(sph(1), skin, head); f.scale.set(1.08, 0.98, 0.95);
// الشعر: خصل مدبّبة منحنية
function lock(x, y, z, dx, dy, dz, r) { const c = new THREE.QuadraticBezierCurve3(V(x, y, z), V(x + dx * 0.55, y + dy * 0.7, z + dz * 0.6), V(x + dx, y + dy, z + dz)); for (let i = 0; i < 110; i++) { const k = i / 109, p = c.getPoint(k); add(sph(r * Math.pow(1 - k, 0.72) + 0.012, 22), hair, head, p.x, p.y, p.z); } }
const cap = add(new THREE.SphereGeometry(1.05, 64, 40, 0, 7, 0, 1.2), hair, head, 0, 0.03, -0.12); cap.scale.set(1.09, 1, 0.98); cap.rotation.x = -0.25;
[[-0.92, 0.42, 0.1, -0.5, 0.1], [-0.72, 0.66, 0.2, -0.45, 0.36], [-0.38, 0.84, 0.25, -0.24, 0.42], [0, 0.9, 0.25, 0.04, 0.38], [0.38, 0.84, 0.25, 0.28, 0.4], [0.72, 0.66, 0.2, 0.47, 0.34], [0.92, 0.42, 0.1, 0.5, 0.08]].forEach(([x, y, z, dx, dy]) => lock(x, y, z, dx, dy, 0.02, 0.3));
[[-0.6, 0.76, 0.5, -0.18, -0.12], [-0.22, 0.88, 0.56, -0.12, -0.13], [0.17, 0.89, 0.56, 0.15, -0.12], [0.56, 0.78, 0.5, 0.2, -0.1]].forEach(([x, y, z, dx, dy]) => lock(x, y, z, dx, dy, 0.16, 0.21));
// العينان والنظارة
[-1, 1].forEach((s) => { const g = new THREE.Group(); g.position.set(s * 0.4, 0.1, 0.86); g.rotation.y = s * 0.22; head.add(g);
  const w = add(sph(0.27), white, g); w.scale.z = 0.42; const p = add(sph(0.175), ink, g, -s * 0.03, 0.03, 0.07); p.scale.z = 0.4;
  const glint = new THREE.MeshBasicMaterial({ color: 0xffffff }); add(sph(0.056, 24), glint, g, -s * 0.03 + 0.06, 0.11, 0.142).scale.z = 0.3; add(sph(0.026, 16), glint, g, -s * 0.03 - 0.07, -0.05, 0.142).scale.z = 0.3;
  add(new THREE.TorusGeometry(0.345, 0.043, 24, 96), gold, g, 0, 0.0, 0.13); const b = add(new THREE.CapsuleGeometry(0.045, 0.27, 8, 20), hair, g, s * 0.03, 0.46, 0.09); b.rotation.z = Math.PI / 2 - s * 0.2; });
const br = add(new THREE.TorusGeometry(0.1, 0.035, 16, 40, Math.PI), gold, head, 0, 0.09, 1.03);
// الفم: ابتسامة مفتوحة
const ms = new THREE.Shape(); ms.moveTo(-0.33, 0.07); ms.quadraticCurveTo(0, 0.0, 0.33, 0.07); ms.bezierCurveTo(0.3, -0.36, -0.3, -0.36, -0.33, 0.07);
const mo = add(new THREE.ExtrudeGeometry(ms, { depth: 0.03, bevelEnabled: true, bevelSize: 0.025, bevelThickness: 0.02, bevelSegments: 5, curveSegments: 40 }), M(0x4a0d14), head, 0, -0.42, 0.835); mo.rotation.x = 0.4;
const tg = add(sph(0.15), M(0xf0525c), head, 0, -0.62, 0.795); tg.scale.set(1.15, 0.55, 0.4); tg.rotation.x = 0.4; const te = add(new THREE.CapsuleGeometry(0.035, 0.38, 8, 20), white, head, 0, -0.4, 0.9); te.rotation.z = Math.PI / 2; te.scale.z = 0.5;
[-1, 1].forEach((s) => { const c = add(sph(0.13), M(0xff8a8a, { transparent: true, opacity: 0.55 }), head, s * 0.72, -0.27, 0.635); c.scale.z = 0.25; c.rotation.set(0.25, s * 0.8, 0); c.castShadow = false; });
// الوشاح والمعطف
const sc = add(new THREE.TorusGeometry(0.62, 0.23, 32, 96), blue, G, 0, -1.08, 0.05); sc.rotation.x = Math.PI / 2 - 0.12; sc.scale.set(1.08, 1, 0.9);
const tl = add(new THREE.CapsuleGeometry(0.2, 0.75, 12, 28), blue, G, 0.5, -1.55, 0.72); tl.rotation.set(-0.15, 0, 0.16); tl.scale.z = 0.5;
add(new THREE.CylinderGeometry(0.62, 1.45, 1.9, 64), coat, G, 0, -2.15, 0).scale.z = 0.7;
// العقل الذهبي: تلافيف من ضجيج ملتفّ
const h3 = (x, y, z) => { const s = Math.sin(x * 127.1 + y * 311.7 + z * 74.7) * 43758.5453; return s - Math.floor(s); };
const noise = (x, y, z) => { const i = Math.floor(x), j = Math.floor(y), k = Math.floor(z), q = (t) => t * t * (3 - 2 * t), u = q(x - i), v = q(y - j), w = q(z - k), L = (a, b, t) => a + (b - a) * t; const c = (a, b, d) => h3(i + a, j + b, k + d); return L(L(L(c(0, 0, 0), c(1, 0, 0), u), L(c(0, 1, 0), c(1, 1, 0), u), v), L(L(c(0, 0, 1), c(1, 0, 1), u), L(c(0, 1, 1), c(1, 1, 1), u), v), w); };
const brain = new THREE.Group(); brain.position.set(0.03, 1.72, 0.35); brain.rotation.set(0.42, 0, 0.03); brain.scale.setScalar(1.36); S.add(brain);
const bm = new THREE.MeshPhysicalMaterial({ vertexColors: true, roughness: 0.34, metalness: 0.45, clearcoat: 0.5, clearcoatRoughness: 0.3, emissive: 0xff7a00, emissiveIntensity: 0.16 });
[-1, 1].forEach((s) => { const g = new THREE.SphereGeometry(1, 360, 260), p = g.attributes.position, col = [], v = V(0, 0, 0), a = new THREE.Color(0xffa812), b = new THREE.Color(0x6a1a02), c = new THREE.Color();
  for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); const o = s * 7.3, wx = noise(v.x * 2 + o, v.y * 2, v.z * 2), wy = noise(v.x * 2 + 9, v.y * 2 + o, v.z * 2 + 4); const n = noise(v.x * 2.1 + wx * 1.5 + o, v.y * 2.1 + wy * 1.5, v.z * 2.1 + wx * 1.0); const r = Math.pow(Math.abs(Math.sin(n * Math.PI * 3.6)), 0.5); const R = 0.9 + 0.13 * r; col.push(...c.copy(b).lerp(a, Math.min(1, r * 1.15)).toArray());
    let x = v.x * R * 0.36, y = v.y * R * 0.47, z = v.z * R * 0.6; if (x * s < 0) x *= 0.12; if (y < -0.2) y = -0.2 + (y + 0.2) * 0.45; p.setXYZ(i, x + s * (0.31 - 0.13 * Math.pow(Math.abs(v.y), 3) * 0), y, z); }
  g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.computeVertexNormals(); add(g, bm, brain); });
// الإضاءة
const key = new THREE.DirectionalLight(0xfff0dc, 1.75); key.position.set(-3.5, 4, 7); key.castShadow = true; key.shadow.mapSize.set(4096, 4096); Object.assign(key.shadow.camera, { left: -3, right: 3, top: 3.4, bottom: -3.4 }); key.shadow.normalBias = 0.02; key.shadow.radius = 6; S.add(key);
const bl = new THREE.PointLight(0xffa020, 9, 7, 1.6); bl.position.set(0, 1.25, 1.9); S.add(bl);
[[-5, 1.5, -3.5, 0x2f7dff, 5.5], [5, 1, -3.5, 0xff8a20, 5], [0, 6, -4, 0xffd070, 3]].forEach(([x, y, z, c, i]) => { const l = new THREE.DirectionalLight(c, i); l.position.set(x, y, z); S.add(l); }); S.add(new THREE.HemisphereLight(0x8fb0ff, 0x3a2030, 0.9));
{ const e = new THREE.Scene(); e.background = new THREE.Color(0x18203a); [[0, 5, 3, 6, 0xffffff], [-6, 1, 3, 3, 0x6090ff], [6, 1, 3, 3, 0xffb050]].forEach(([x, y, z, s, c]) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(s, s), new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(3), side: 2 })); m.position.set(x, y, z); m.lookAt(0, 0, 0); e.add(m); }); S.environment = new THREE.PMREMGenerator(gl).fromScene(e, 0.03).texture; S.environmentIntensity = 0.55; }
gl.render(S, cam);
// ---------- الخلفية والتوهّج ----------
const c = document.getElementById('c'); c.width = c.height = N; const g = c.getContext('2d'), P = V(0.03, 1.72, 0.35).project(cam), bx = (P.x + 1) * N / 2, by = (1 - P.y) * N / 2;
const rad = (r, st, x = bx, y = by) => { const q = g.createRadialGradient(x, y, 0, x, y, r); st.forEach(([a, b]) => q.addColorStop(a, b)); g.fillStyle = q; g.fillRect(0, 0, N, N); };
rad(N * 0.92, [[0, '#24419c'], [0.35, '#152a78'], [0.7, '#0c1648'], [1, '#060a26']]);
g.save(); g.translate(bx, by); for (let i = 0; i < 22; i++) { const a = i * Math.PI / 11 + 0.07, w = (i % 2 ? 0.035 : 0.07), q = g.createRadialGradient(0, 0, 0, 0, 0, N * 1.05); q.addColorStop(0, 'rgba(255,200,70,1)'); q.addColorStop(0.4, 'rgba(255,150,20,.72)'); q.addColorStop(1, 'rgba(226,90,10,.2)'); g.fillStyle = q; g.beginPath(); g.moveTo(0, 0); g.lineTo(Math.cos(a - w) * N * 1.3, Math.sin(a - w) * N * 1.3); g.lineTo(Math.cos(a + w) * N * 1.3, Math.sin(a + w) * N * 1.3); g.fill(); } g.restore();
g.globalCompositeOperation = 'screen'; g.globalCompositeOperation = 'source-over'; rad(N * 0.36, [[0, 'rgba(255,224,120,1)'], [0.45, 'rgba(255,176,40,.9)'], [0.75, 'rgba(255,140,20,.3)'], [1, 'rgba(255,120,20,0)']]); g.globalCompositeOperation = 'source-over';
g.shadowColor = 'rgba(4,8,36,.6)'; g.shadowBlur = 60; g.drawImage(gl.domElement, 0, 0); g.shadowColor = 'transparent';
g.globalCompositeOperation = 'screen'; g.filter = 'blur(26px) contrast(1.6) brightness(.6)'; g.globalAlpha = 0.25; g.drawImage(gl.domElement, 0, 0); g.filter = 'none'; g.globalAlpha = 1; 
let sd = 9; const r = () => ((sd = (sd * 16807) % 2147483647) / 2147483647); for (let i = 0; i < 46; i++) { const a = r() * 6.28, d = N * (0.17 + r() * 0.34), x = bx + Math.cos(a) * d, y = by + Math.sin(a) * d * 0.9, s = 5 + r() * 13; if (y > N * 0.46 && Math.abs(x - N / 2) < N * 0.34) continue; const q = g.createRadialGradient(x, y, 0, x, y, s * 3); q.addColorStop(0, 'rgba(255,245,200,1)'); q.addColorStop(0.25, 'rgba(255,200,90,.7)'); q.addColorStop(1, 'rgba(255,150,40,0)'); g.fillStyle = q; g.fillRect(x - s * 3, y - s * 3, s * 6, s * 6); }
g.globalCompositeOperation = 'source-over'; rad(N * 0.72, [[0, 'rgba(4,8,36,0)'], [0.62, 'rgba(4,8,36,0)'], [1, 'rgba(4,8,36,.7)']], N / 2, N / 2);
window.ready = true;
