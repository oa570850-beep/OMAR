// صورة ملف شخصي لقناة «حكايات العقل» بنمط الصلصال: الحارس الصغير يحمل مصباح الأفكار المضيء
import '/projects/moon-keeper/world.js';
const k = window.kit, { THREE, V, A, siraj } = k, N = 2048;
k.star.G.visible = k.bulb.visible = k.moonA.visible = k.lampM.visible = k.lampP.visible = false; k.smoke.forEach((m) => (m.visible = false)); k.moonHalo.material.opacity = 0;
k.small3.forEach((q) => (q.G.visible = false)); A.background = null;
siraj.G.position.set(0, 0, 0); k.poseSiraj(siraj, 0.35, { mood: 1, look: 0, tk: 0, armL: 0.75, armR: 0.75, fwdL: -1.35, fwdR: -1.35, nod: -0.05 }); siraj.head.rotation.z = 0.07; siraj.head.scale.setScalar(1.12); siraj.head.traverse((o) => { if (o.geometry?.type === 'TorusGeometry' && Math.abs(o.geometry.parameters.radius - 0.06) < 1e-6) { o.scale.set(1.75, 1.6, 1.4); o.position.z += 0.012; } }); siraj.L.rotation.set(-1.25, 0, 0.42); siraj.R.rotation.set(-1.25, 0, -0.42);
// المصباح المضيء
const B = new THREE.Group(); B.position.set(0.0, 0.14, 0.52); B.scale.setScalar(0.62); B.rotation.set(0.1, 0, -0.1); A.add(B);
const br = k.clay(0xd9a441, { metalness: 0.7, roughness: 0.3 }); k.mesh(new THREE.CylinderGeometry(0.1, 0.07, 0.08, 28), k.clay(0x3a2c2a), B, 0, 0.1, 0); [0.17, 0.225, 0.28].forEach((y) => { k.mesh(new THREE.TorusGeometry(0.125, 0.03, 12, 32), br, B, 0, y, 0).rotation.x = Math.PI / 2; });
const gm = new THREE.MeshPhysicalMaterial({ color: 0xffc648, emissive: 0xff9a10, emissiveIntensity: 1.1, roughness: 0.12, clearcoat: 1 }), gb = k.mesh(k.lathe([[0.11, 0.29], [0.15, 0.37], [0.33, 0.63], [0.29, 0.88], [0.001, 0.99]]), gm, B); gb.castShadow = false;
// وجه عقل بسيط داخل المصباح: خطوط دماغ متوهّجة
const lm = new THREE.MeshBasicMaterial({ color: 0xfff6d0 }), tube = (p) => { const m = k.mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(p.map(([x, y]) => { const r = 0.325 * Math.sqrt(Math.max(0.05, 1 - (x / 0.36) ** 2 - ((y - 0.66) / 0.4) ** 2)); return V(x, y, r + 0.02); })), 60, 0.0135, 10), lm, B); m.castShadow = false; };
tube([[0, 0.52], [0, 0.66], [0, 0.84]]); [-1, 1].forEach((s) => { tube([[0, 0.84], [s * 0.08, 0.87], [s * 0.15, 0.8], [s * 0.21, 0.74], [s * 0.2, 0.65], [s * 0.21, 0.57], [s * 0.13, 0.52], [s * 0.07, 0.49], [0, 0.52]]); tube([[s * 0.05, 0.76], [s * 0.11, 0.74], [s * 0.13, 0.68]]); tube([[s * 0.2, 0.65], [s * 0.13, 0.62], [s * 0.07, 0.65]]); tube([[s * 0.05, 0.56], [s * 0.1, 0.565], [s * 0.13, 0.52]]); });
k.keyA.position.set(-3, 5, 6); k.keyA.target.position.set(0, 0.7, 0); k.keyA.intensity = 1.7; k.hemA.intensity = 0.9; k.rimA.intensity = 3.2; const r2 = new THREE.DirectionalLight(0x35c8ff, 4); r2.position.set(-6, 3, -5); A.add(r2);
k.warmA.position.set(0, 0.75, 1.15); k.warmA.intensity = 1.5; k.warmA.distance = 5;
const cam = new THREE.PerspectiveCamera(26, 1, 0.1, 100); cam.position.set(0, 1.08, 3.62); cam.lookAt(0, 0.91, 0);
k.gl.setSize(N, N, false); k.gl.setClearColor(0, 0); k.gl.render(A, cam);
// الخلفية: ليل فيروزي وقمر ذهبي كبير خلف الرأس
const c = document.getElementById('av'); c.width = c.height = N; const g = c.getContext('2d'), rad = (x, y, r, st) => { const q = g.createRadialGradient(x, y, 0, x, y, r); st.forEach(([a, b]) => q.addColorStop(a, b)); g.fillStyle = q; g.fillRect(0, 0, N, N); };
rad(N / 2, N * 0.42, N * 0.75, [[0, '#2c8f97'], [0.5, '#125266'], [1, '#062032']]); const mx = N * 0.5, my = N * 0.42, mr = N * 0.385;
rad(mx, my, N * 0.62, [[0, 'rgba(255,190,80,.95)'], [0.6, 'rgba(255,170,60,.55)'], [1, 'rgba(255,150,40,0)']]);
{ const q = g.createRadialGradient(mx - mr * 0.3, my - mr * 0.35, mr * 0.1, mx, my, mr); q.addColorStop(0, '#fff6d8'); q.addColorStop(0.7, '#ffe3a0'); q.addColorStop(1, '#ffc45c'); g.fillStyle = q; g.beginPath(); g.arc(mx, my, mr, 0, 7); g.fill(); g.save(); g.clip(); [[-0.72, -0.35, 0.2], [0.7, -0.5, 0.15], [-0.45, -0.78, 0.12], [0.82, 0.05, 0.13], [-0.85, 0.2, 0.12], [0.4, -0.85, 0.09]].forEach(([x, y, r]) => { g.fillStyle = 'rgba(214,150,62,.38)'; g.beginPath(); g.arc(mx + x * mr, my + y * mr, r * mr, 0, 7); g.fill(); g.fillStyle = 'rgba(255,246,214,.5)'; g.beginPath(); g.arc(mx + x * mr + 12, my + y * mr + 14, r * mr * 0.9, 0, 7); g.fill(); g.fillStyle = 'rgba(236,186,98,.55)'; g.beginPath(); g.arc(mx + x * mr + 6, my + y * mr + 8, r * mr * 0.88, 0, 7); g.fill(); }); g.restore(); }
g.shadowColor = 'rgba(60,24,6,.55)'; g.shadowBlur = 70; g.drawImage(k.gl.domElement, 0, 0); g.shadowColor = 'transparent';
g.globalCompositeOperation = 'screen'; const P = V(0, 0.55, 0.7).project(cam), bx = (P.x + 1) * N / 2, by = (1 - P.y) * N / 2; rad(bx, by, N * 0.3, [[0, 'rgba(255,190,70,.5)'], [0.5, 'rgba(255,150,40,.16)'], [1, 'rgba(255,130,20,0)']]); g.globalCompositeOperation = 'source-over';
rad(N / 2, N / 2, N * 0.72, [[0, 'rgba(4,20,32,0)'], [0.62, 'rgba(4,20,32,0)'], [1, 'rgba(4,20,32,.65)']]); window.avatarReady = true;
