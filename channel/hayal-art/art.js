// Channel banner (2560x1440) and avatar (1024x1024): 3D clay characters over a painted magic night.
import { THREE, gl, rng, clay, mesh, sph, halo, makeSiraj } from './clay.js';
import { makeLayla, makeElder } from './people.js';
import { starG, P } from './chars.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
const PI = Math.PI;
const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
function orb(g, x, y, R, c, a = 1, op = 'lighter', sx = 1, sy = 1) { g.save(); g.globalCompositeOperation = op; g.globalAlpha = a; g.translate(x, y); g.scale(sx, sy); const q = g.createRadialGradient(0, 0, 0, 0, 0, R); q.addColorStop(0, `rgba(${c},1)`); q.addColorStop(0.4, `rgba(${c},.36)`); q.addColorStop(1, `rgba(${c},0)`); g.fillStyle = q; g.fillRect(-R, -R, 2 * R, 2 * R); g.restore(); }
function sky(g, W, H, cx, cy, moonR) {
  const q = g.createLinearGradient(0, 0, 0, H); [[0, '#07031f'], [0.42, '#2a1270'], [0.66, '#8a2f92'], [1, '#1a0838']].forEach((s) => q.addColorStop(...s)); g.fillStyle = q; g.fillRect(0, 0, W, H);
  const r = rng(4);
  for (let i = 0; i < 70; i++) orb(g, r() * W, H * (0.2 + r() * 0.6), 90 + r() * 260, ['150,60,255', '255,70,170', '40,140,255'][i % 3], 0.08 + r() * 0.12, 'screen', 1.6, 0.7);
  g.save(); g.translate(cx, cy); g.globalCompositeOperation = 'screen'; for (let i = 0; i < 26; i++) { const a = i / 26 * PI * 2 + r() * 0.1, w = 0.02 + r() * 0.05, L = moonR * (3 + r() * 2.4); const f = g.createRadialGradient(0, 0, moonR * 0.6, 0, 0, L); f.addColorStop(0, 'rgba(255,200,110,.34)'); f.addColorStop(1, 'rgba(255,200,110,0)'); g.fillStyle = f; g.beginPath(); g.moveTo(0, 0); g.arc(0, 0, L, a - w, a + w); g.fill(); } g.restore();
  for (let i = 0; i < 900; i++) { const x = r() * W, y = r() * H * 0.8, s = 0.6 + r() ** 5 * 3.4; g.fillStyle = `rgba(255,${225 + r() * 30 | 0},${200 + r() * 55 | 0},${0.35 + r() * 0.65})`; g.beginPath(); g.arc(x, y, s, 0, 7); g.fill(); }
  orb(g, cx, cy, moonR * 2.7, '255,150,80', 0.85);
  const m = g.createRadialGradient(cx - moonR * 0.25, cy - moonR * 0.3, moonR * 0.1, cx, cy, moonR); [[0, '#fffdf0'], [0.55, '#ffe6a6'], [1, '#f6a552']].forEach((s) => m.addColorStop(...s)); g.fillStyle = m; g.beginPath(); g.arc(cx, cy, moonR, 0, 7); g.fill();
  g.save(); g.globalAlpha = 0.16; g.fillStyle = '#c9762e'; for (let i = 0; i < 16; i++) { const a = r() * 7, d = Math.sqrt(r()) * moonR * 0.82; g.beginPath(); g.arc(cx + Math.cos(a) * d, cy + Math.sin(a) * d, moonR * (0.03 + r() * 0.1), 0, 7); g.fill(); } g.restore();
}
function hills(g, W, H, y, amp, col, seed) { const r = rng(seed); g.fillStyle = col; g.beginPath(); g.moveTo(0, H); g.lineTo(0, y); for (let x = 0; x <= W; x += W / 8) g.quadraticCurveTo(x + W / 16, y - amp * (0.3 + r()), x + W / 8, y + amp * (r() - 0.5) * 0.4); g.lineTo(W, H); g.fill(); }
function castle(g, x, y, s) { g.fillStyle = '#1b0a45'; const tw = (dx, w, h) => { g.fillRect(x + dx * s - w * s / 2, y - h * s, w * s, h * s); g.beginPath(); g.moveTo(x + dx * s - w * s * 0.72, y - h * s); g.lineTo(x + dx * s, y - (h + w * 1.5) * s); g.lineTo(x + dx * s + w * s * 0.72, y - h * s); g.fill(); }; tw(-70, 34, 90); tw(0, 60, 130); tw(72, 38, 105); tw(-28, 24, 150); g.fillRect(x - 90 * s, y - 55 * s, 180 * s, 60 * s);
  for (const [dx, dy] of [[-70, 60], [0, 95], [72, 70], [-28, 120], [20, 50]]) { orb(g, x + dx * s, y - dy * s, 22 * s, '255,190,80', 0.9); g.fillStyle = '#ffe09a'; g.fillRect(x + dx * s - 4 * s, y - dy * s - 7 * s, 8 * s, 14 * s); } }
function title(g, text, x, y, size) {
  g.save(); g.translate(x, y); g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.font = `800 ${size}px BB`;
  g.shadowColor = 'rgba(255,140,40,.95)'; g.shadowBlur = 60; g.strokeStyle = '#3a0d46'; g.lineWidth = size * 0.16; g.strokeText(text, 0, 8); g.shadowColor = 'transparent';
  for (let i = Math.round(size * 0.07); i > 0; i--) { g.fillStyle = `rgb(${150 - i * 5},${62 - i * 2},12)`; g.fillText(text, 0, i); }
  const G = g.createLinearGradient(0, -size * 0.42, 0, size * 0.4); [[0, '#ffffff'], [0.34, '#fff0a8'], [0.55, '#ffb726'], [0.64, '#e27d0c'], [0.82, '#ffc83c'], [1, '#fff0b0']].forEach((a) => G.addColorStop(...a)); g.fillStyle = G; g.fillText(text, 0, 0);
  g.strokeStyle = 'rgba(255,255,255,.55)'; g.lineWidth = 2.5; g.strokeText(text, 0, -2); g.restore();
}
function spark(g, x, y, R) { orb(g, x, y, R * 1.8, '255,220,150', 0.8); g.fillStyle = '#fffaf0'; g.beginPath(); const k = R * 0.12; [[0, -R], [k, -k], [R, 0], [k, k], [0, R], [-k, k], [-R, 0], [-k, -k]].forEach(([a, b], i) => g[i ? 'lineTo' : 'moveTo'](x + a, y + b)); g.fill(); }
const GOLDM = () => clay(0xffc83a, { metalness: 0.5, roughness: 0.3, emissive: 0x7a4200, emissiveIntensity: 0.4 });
function stage(W, H, env) {
  const S = new THREE.Scene(); S.environment = env; S.environmentIntensity = 0.28;
  const d = (H / 200) / Math.tan(7.5 * PI / 180), cam = new THREE.PerspectiveCamera(15, W / H, 1, 300); cam.position.set(0, 0, d); // 100 px = 1 unit at z=0
  const sun = (c, i, x, y, z) => { const l = new THREE.DirectionalLight(c, i); l.position.set(x, y, z); S.add(l); };
  sun(0xffe4c4, 1.9, -2, 4, 9); sun(0x38d0ff, 3.6, -8, 3, -4); sun(0xff58c0, 3.2, 8, 2, -4); sun(0xffb060, 1.2, 0, 1, -6); S.add(new THREE.HemisphereLight(0x9080ff, 0x5a1a50, 0.75));
  return { S, cam };
}
function put(S, m, x, y, s, pose) { if (m.lan) m.lan.visible = false; if (m.up) m.up.visible = false; S.add(m.G); m.G.scale.setScalar(s); P(m, 5, pose); m.G.position.set(x, y, 0); return m; }
function star(S, x, y, s, rz = 0) { const m = mesh(starG(0.34, 0.08), GOLDM(), S, x, y, 0); m.scale.setScalar(s); m.rotation.set(0.15, -0.25, rz); const h = halo(0xffb040, 1.7 * s, 0.55); h.position.set(x, y, -0.5); S.add(h); }
function watch(S, x, y, s) { const G = new THREE.Group(), gold = GOLDM(); S.add(G); G.position.set(x, y, 0); G.scale.setScalar(s); G.rotation.set(0.05, 0.35, 0.18);
  mesh(new THREE.CylinderGeometry(0.6, 0.6, 0.18, 48), gold, G).rotation.x = PI / 2; mesh(new THREE.TorusGeometry(0.6, 0.09, 16, 60), gold, G, 0, 0, 0.08);
  mesh(new THREE.CircleGeometry(0.53, 48), clay(0xfff4dc), G, 0, 0, 0.1); const ink = clay(0x2a1440);
  for (let i = 0; i < 12; i++) { const a = i / 12 * PI * 2; mesh(new THREE.BoxGeometry(0.035, 0.09, 0.02), ink, G, Math.sin(a) * 0.43, Math.cos(a) * 0.43, 0.11).rotation.z = -a; }
  [[1.0, 0.27, 0.06], [-0.35, 0.4, 0.035]].forEach(([a, L, w]) => { mesh(new THREE.BoxGeometry(w, L, 0.03), ink, G, Math.sin(a) * L / 2, Math.cos(a) * L / 2, 0.13).rotation.z = -a; });
  mesh(new THREE.TorusGeometry(0.17, 0.05, 12, 32), gold, G, 0, 0.78, 0); }
function render3d({ S, cam }, W, H) { gl.setSize(W, H, false); gl.setClearColor(0, 0); gl.render(S, cam); const [k, x] = canvas(W, H); x.drawImage(gl.domElement, 0, 0, W, H); return k; }
function layFigures(g, k, glow) { g.save(); g.shadowColor = glow; g.shadowBlur = 55; g.drawImage(k, 0, 0); g.restore(); g.drawImage(k, 0, 0); }
function finish(g, W, H) { const v = g.createRadialGradient(W / 2, H / 2, H * 0.4, W / 2, H / 2, W * 0.66); v.addColorStop(0, 'rgba(6,0,24,0)'); v.addColorStop(1, 'rgba(6,0,24,.62)'); g.fillStyle = v; g.fillRect(0, 0, W, H); }
async function draw() {
  await document.fonts.load('800 90px BB', 'Hayal Dünyası masallar');
  const env = new THREE.PMREMGenerator(gl).fromScene(new RoomEnvironment(), 0.04).texture;
  // ---------- banner: desktop shows only y 508..931 ----------
  const W = 2560, H = 1440, [B, g] = canvas(W, H); sky(g, W, H, 1280, 690, 300);
  castle(g, 690, 905, 1.25); hills(g, W, H, 900, 70, '#2c1160', 3); hills(g, W, H, 975, 60, '#150735', 8);
  const a = stage(W, H, env);
  put(a.S, makeSiraj(), -8.3, -2.45, 2.75, { turn: 0.28, armR: 2.35, armL: 0.35, tk: 0, mood: 1 });
  put(a.S, makeLayla(), 7.75, -2.45, 2.75, { turn: -0.28, armL: 2.3, armR: 0.35, tk: 0, mood: 1 });
  put(a.S, makeElder(), 10.7, -2.5, 2.35, { turn: -0.35, armL: 0.25, armR: 0.3, mood: 1 });
  watch(a.S, -11.15, -0.35, 1.5);
  star(a.S, -6.05, 1.35, 1.25, 0.2); star(a.S, 5.9, 1.45, 1.05, -0.25); star(a.S, -12.1, 1.75, 0.8); star(a.S, 11.9, 1.6, 0.75, 0.3); star(a.S, -7.2, 4.0, 0.9, 0.4); star(a.S, 8.4, 4.5, 1.1, -0.1);
  layFigures(g, render3d(a, W, H), 'rgba(255,150,220,.75)');
  orb(g, 1280, 690, 620, '60,10,80', 0.45, 'source-over', 1.35, 0.5);
  title(g, 'Hayal Dünyası', 1280, 665, 215);
  g.save(); g.fillStyle = 'rgba(34,8,66,.88)'; g.strokeStyle = '#ffd25a'; g.lineWidth = 6; g.beginPath(); g.roundRect(840, 815, 880, 104, 52); g.fill(); g.stroke(); g.font = '800 60px BB'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#fff6dc'; g.fillText('Heyecan dolu masallar', 1280, 870); g.restore();
  [[700, 560, 40], [1890, 575, 34], [1010, 530, 20], [1790, 850, 26], [780, 850, 22], [1480, 520, 28]].forEach((s) => spark(g, ...s)); finish(g, W, H);
  // ---------- avatar (shown as a circle) ----------
  const N = 1024, [A, x] = canvas(N, N); sky(x, N, N, 512, 430, 340);
  const b = stage(N, N, env);
  put(b.S, makeSiraj(), -1.6, -4.55, 4.9, { turn: 0.3, armR: 0.5, armL: 0.3, tk: 0, tilt: -0.04 });
  put(b.S, makeLayla(), 1.75, -4.55, 4.9, { turn: -0.3, armL: 0.5, armR: 0.3, tk: 0, tilt: 0.04 });
  star(b.S, -3.5, 2.5, 1.3, 0.25); star(b.S, 3.45, 2.7, 1.0, -0.2); star(b.S, 0.15, 3.75, 0.85);
  layFigures(x, render3d(b, N, N), 'rgba(255,170,230,.8)');
  [[170, 560, 34], [860, 560, 28], [330, 150, 22], [760, 140, 30]].forEach((s) => spark(x, ...s));
  x.strokeStyle = '#ffce4a'; x.lineWidth = 30; x.beginPath(); x.arc(512, 512, 495, 0, 7); x.stroke(); x.strokeStyle = '#fff3c0'; x.lineWidth = 7; x.beginPath(); x.arc(512, 512, 474, 0, 7); x.stroke();
  return { banner: B.toDataURL('image/png'), avatar: A.toDataURL('image/png') };
}
window.api = { draw }; window.ready = true;
