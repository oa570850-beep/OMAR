// غلاف قناة «Hayal Dünyası» (عالم الخيال): 2560×1440، والاسم داخل المنطقة الآمنة 1546×423
import './world.js';
const k = window.kit, { THREE, A, V, siraj, layla, star, poseSiraj, onMoon } = k, W = 2560, H = 1440; await document.fonts.load('800 90px BB', 'Aağış');
k.bulb.visible = k.lampM.visible = k.lampP.visible = false; k.smoke.forEach((m) => (m.visible = false)); k.keyA.intensity = 1.9; k.keyA.shadow.camera.left = -7; k.keyA.shadow.camera.right = 7; k.keyA.shadow.camera.updateProjectionMatrix(); k.hemA.intensity = 1.15; k.warmA.position.set(-1.6, 6.6, 3); k.warmA.intensity = 7;
onMoon(siraj.G, -1.5, 0.6, -0.03); poseSiraj(siraj, 1, { mood: 1, look: 0.2, turn: 0.15, armL: 0.5, armR: 2.4 }); siraj.G.rotation.z = 0.12;
const LG = layla.G; A.add(LG); onMoon(LG, 1.95, 0.5, -0.05); LG.rotation.set(0, -0.2, -0.2); layla.F.set(1, 0, 1, -0.1, 0.4); layla.head.rotation.set(-0.05, -0.1, 0.03); layla.L.rotation.set(-0.4, 0, -0.5); layla.R.rotation.set(-0.75, 0, 1.6); LG.updateMatrixWorld(true); const h = layla.R.hand.getWorldPosition(V(0, 0, 0)); LG.worldToLocal(h); layla.lan.position.set(h.x, h.y - 0.22, h.z + 0.02); k.lanL.position.set(0.5, 0.8, 0.8); LG.add(k.lanL);
star.G.position.set(2.95, 6.55, 0.2); star.G.rotation.set(0, -0.2, 0.08); star.F.set(1.6, 0, 1, -0.4, 1.9);
const cam = new THREE.PerspectiveCamera(24, W / H, 0.1, 200); cam.position.set(0, 6.3, 9.8); cam.lookAt(0, 5.55, 0); k.gl.setSize(W, H, false); k.gl.render(A, cam);
const c = document.getElementById('b'); c.width = W; c.height = H; const g = c.getContext('2d'); g.drawImage(k.gl.domElement, 0, 0); g.direction = 'ltr'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round';
const T = (t, x, y, z, f, lw) => { g.font = `800 ${z}px BB`; g.shadowColor = 'rgba(2,10,18,.7)'; g.shadowBlur = 34; g.shadowOffsetY = 10; g.lineWidth = lw; g.strokeStyle = '#0b2230'; g.strokeText(t, x, y); g.shadowColor = 'transparent'; g.fillStyle = f; g.fillText(t, x, y); };
T('Hayal Dünyası', 1330, 650, 165, '#ffd25a', 42); T('Heyecan dolu masallar', 1330, 810, 78, '#fff6e4', 26); window.done = true;
