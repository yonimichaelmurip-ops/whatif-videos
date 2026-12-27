// WHAT IF! Sains di Balik Anime: a flat Rasengan that becomes real, one word at a time. Method after the "Rally: twelve prompts" package.
import * as THREE from 'three'; import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { U, V, SUN, WATER, sm, textures, sky, ground, stones, forest, pond } from './world.js'; import { hero, WAIST } from './hero.js'; import { ball } from './ball.js'; import { chain } from './fx.js'; import { WORDS as LIST, FILM, END } from './plan.js';
const Q = new URLSearchParams(location.search), $ = (s) => document.querySelector(s), manual = Q.has('manual'), full = Q.has('full');

const R = new THREE.WebGLRenderer({ canvas: $('#c'), antialias: false, powerPreference: 'high-performance', preserveDrawingBuffer: manual }); R.info.autoReset = false; R.toneMapping = THREE.NoToneMapping; R.outputColorSpace = THREE.LinearSRGBColorSpace; R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFShadowMap;
const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(34, 1, 0.3, 2000);
document.body.classList.toggle('still', manual); document.body.classList.toggle('clean', Q.has('clean')); textures(); const env = await sky(R, scene);
const hemi = new THREE.HemisphereLight('#ffffff', '#b9d2c0', 1.7), day = new THREE.DirectionalLight('#ffffff', 1.9); day.position.set(-30, 60, 50); scene.add(hemi, day);
const sun = new THREE.DirectionalLight(new THREE.Color(1, 0.62, 0.36), 0); sun.position.copy(SUN).multiplyScalar(60); sun.castShadow = true; sun.shadow.mapSize.setScalar(manual || full ? 4096 : 2048); Object.assign(sun.shadow.camera, { left: -17, right: 17, top: 17, bottom: -12, near: 5, far: 110 }); sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.03; sun.shadow.radius = 2.2; scene.add(sun);
const glow = new THREE.PointLight(0xcfe3ff, 9, 16, 1.7); glow.position.set(-0.1, 1.2, 2.0); scene.add(glow); const bounce = new THREE.PointLight(0xffc29a, 0, 20, 1.7); bounce.position.set(-0.6, 2.6, 2.6); scene.add(bounce);      // evening light thrown back by the pond, keeps the skin warm
const land = ground(), rocks = stones(), trees = forest(!(manual || full)), water = pond(WAIST), who = await hero(), ras = ball(scene); scene.add(land, rocks, trees.G, water, who);

// ---------- word 7: the same world seen from under the water, cut off at the surface
const RT = new THREE.WebGLRenderTarget(4, 4, { type: THREE.HalfFloatType }), rc = new THREE.PerspectiveCamera(); U.tRefl.value = RT.texture; const BIAS = new THREE.Matrix4().set(.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1), pl = new THREE.Plane(), q4 = new THREE.Vector4(), c4 = new THREE.Vector4();
function mirror() { const e = camera.position, f = camera.getWorldDirection(V(0, 0, 0)); rc.position.set(e.x, 2 * WATER - e.y, e.z); rc.up.set(0, -1, 0); rc.lookAt(e.x + f.x, 2 * WATER - (e.y + f.y), e.z + f.z); rc.near = camera.near; rc.far = camera.far; rc.updateMatrixWorld(); rc.projectionMatrix.copy(camera.projectionMatrix); U.RM.value.copy(BIAS).multiply(rc.projectionMatrix).multiply(rc.matrixWorldInverse);
  pl.setFromNormalAndCoplanarPoint(V(0, 1, 0), V(0, WATER, 0)).applyMatrix4(rc.matrixWorldInverse); c4.set(pl.normal.x, pl.normal.y, pl.normal.z, pl.constant); const E = rc.projectionMatrix.elements; q4.set((Math.sign(c4.x) + E[8]) / E[0], (Math.sign(c4.y) + E[9]) / E[5], -1, (1 + E[10]) / E[14]); c4.multiplyScalar(2 / c4.dot(q4)); E[2] = c4.x; E[6] = c4.y; E[10] = c4.z + 1; E[14] = c4.w; rc.projectionMatrixInverse.copy(rc.projectionMatrix).invert();
  water.visible = false; R.setRenderTarget(RT); R.clear(); R.render(scene, rc); water.visible = true; }
water.visible = false; R.setRenderTarget(RT); R.render(scene, camera); water.visible = true; U.sh.value = sun.shadow.map.depthTexture; U.has.value = 1;      // one early picture so the shadow map exists
const FX = chain(R, scene, camera, sun, mirror);

// ---------- the switches. goal = on or off; k follows it, so every word blends in while the animation runs
const k = U.k.value, goal = new Array(13).fill(0), set = (i, after) => (on) => { goal[i] = on ? 1 : 0; };
const WORDS = [
  { name: LIST[0][0], on: true, set: set(1) },      // world.js: ground, stones, bamboo   ball.js: the fluid
  { name: LIST[1][0], on: true, set: set(2) },      // world.js: normalMap() + real()
  { name: LIST[2][0], on: true, set: set(3) },      // world.js: real(), pond()
  { name: LIST[3][0], on: true, set: set(4) },      // fx.js: AO
  { name: LIST[4][0], on: true, set: set(5) },      // world.js: sky()
  { name: LIST[5][0], on: true, set: set(6) },      // main.js: sun.shadow
  { name: LIST[6][0], on: true, set: set(7) },      // main.js: mirror()   world.js: pond()
  { name: LIST[7][0], on: true, set: set(8) },      // world.js: real(), sss
  { name: LIST[8][0], on: true, set: set(9) },      // ball.js: suck, drops, spark
  { name: LIST[9][0], on: true, set: set(10) },     // fx.js: VO
  { name: LIST[10][0], on: true, set: set(11) },    // fx.js: MB
  { name: LIST[11][0], on: true, set: set(12) },    // fx.js: FN + bloom
];
function apply() { for (let i = 1; i <= 12; i++) k[i] = K[i] * K[i] * (3 - 2 * K[i]); const e = k[5]; hemi.intensity = 1.7 * (1 - e); day.intensity = 1.9 * (1 - e); sun.intensity = 15 * e; sun.shadow.intensity = k[6]; bounce.intensity = 15 * e; glow.intensity = (7 + 30 * e) * (1 + 0.05 * Math.sin(U.t.value * 11)); scene.environment = e > 0.5 ? env.eve : env.plain; scene.environmentIntensity = e > 0.5 ? 0.27 * (e * 2 - 1) + 0.08 : 0.55 * k[3] * (1 - e * 1.6);
  trees.toy.forEach((m) => { m.visible = k[1] < 0.999; }); trees.real.forEach((m) => { m.visible = k[1] > 0.001; }); }
const K = new Array(13).fill(0);

// ---------- words on the screen
const box = $('#words'), title = $('#title'), sub = $('#sub'); let shown = '';
const say = (a, b) => { if (shown === a + b) return; shown = a + b; title.textContent = a; sub.textContent = b; title.parentNode.classList.remove('in'); void title.offsetWidth; title.parentNode.classList.add('in'); };
WORDS.forEach((w, i) => { const b = document.createElement('button'); b.innerHTML = `<b>${i + 1}</b><span>${w.name}</span>`; b.title = LIST[i][1]; b.onclick = () => { film = -1; toggle(i); say(w.name, w.on ? LIST[i][1] : 'dimatikan'); }; box.append(b); w.el = b; });
function toggle(i, on = !WORDS[i].on) { const w = WORDS[i]; w.on = on; w.set(on); w.el.setAttribute('aria-pressed', on); }
const off = (Q.get('off') || '').split(','); WORDS.forEach((w, i) => toggle(i, w.on && !off.includes(w.name)));
addEventListener('keydown', (e) => { const i = '1234567890-='.indexOf(e.key); if (i >= 0 && WORDS[i]) WORDS[i].el.click(); if (e.code === 'Space') { e.preventDefault(); play(); } });
let film = -1; const play = () => { film = 0; }; $('#play').onclick = play;
function filmAt(t) { let n = 0; for (let i = 0; i < 12; i++) { const a = FILM.start + FILM.gap * i; if (t >= a) n = i + 1; K[i + 1] = Math.min(1, Math.max(0, (t - a) / FILM.blend)); goal[i + 1] = K[i + 1] > 0 ? 1 : 0; WORDS[i].on = !!goal[i + 1]; WORDS[i].el.setAttribute('aria-pressed', WORDS[i].on); } if (!n) say('Rasengan polos', 'belum ada satu pun efek'); else if (t < FILM.start + FILM.gap * 12) say(...LIST[n - 1]); else say('Rasengan nyata?', '12 langkah, satu file three.js'); }

// ---------- camera: tall screens show ball, face and mirror; wide ones the whole pond
const ctl = new OrbitControls(camera, R.domElement); ctl.enableDamping = true; ctl.enablePan = false; ctl.minDistance = 4; ctl.maxDistance = 19; ctl.maxPolarAngle = 1.55; ctl.minPolarAngle = 0.9;
let W = 0, HH = 0, scale = 1; function size(first) { const w = innerWidth, h = innerHeight, tall = w / h < 1; const dpr = manual ? (+Q.get('ss') || 1) : Math.min(devicePixelRatio, 2), s = manual ? dpr : Math.min(dpr, Math.sqrt(1.15e6 / (w * h))) * scale; W = Math.round(w * s); HH = Math.round(h * s); R.setPixelRatio(1); R.setSize(W, HH, false); FX.size(W, HH); RT.setSize(Math.ceil(W * 0.6), Math.ceil(HH * 0.6)); camera.aspect = w / h; camera.updateProjectionMatrix();
  if (first) { ctl.target.set(tall ? 0.55 : 0.9, tall ? -0.55 : 0.1, -0.3); const d = tall ? 14.6   : 12, a = -0.30, e = 0.13; camera.position.set(Math.sin(a) * Math.cos(e), Math.sin(e), Math.cos(a) * Math.cos(e)).multiplyScalar(d).add(ctl.target); ctl.update(); } }
addEventListener('resize', () => size()); size(true); const home = camera.position.clone().sub(ctl.target);

// ---------- loop
let T = 0; const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
function frame(t, dt) { U.t.value = t; if (film >= 0) { film += dt; filmAt(film); if (film > END) film = -1; } else for (let i = 1; i <= 12; i++) K[i] += Math.sign(goal[i] - K[i]) * Math.min(Math.abs(goal[i] - K[i]), dt / FILM.blend); apply(); ras.tick(t); U.SM.value.copy(sun.shadow.matrix);
  if (manual) { const a = Math.sin(t * 0.35) * 0.10, c = Math.cos(a), s = Math.sin(a); camera.position.set(home.x * c + home.z * s, home.y + Math.sin(t * 0.5) * 0.12, home.z * c - home.x * s).add(ctl.target); camera.lookAt(ctl.target); } else ctl.update(); FX.draw(); }
if (manual) { for (let i = 1; i <= 12; i++) K[i] = goal[i]; } else { let last = performance.now(), n = 0, sum = 0; say('Rasengan nyata?', 'ketuk satu kata untuk mematikannya'); if (!still) ctl.autoRotate = false;
  R.setAnimationLoop((ms) => { const dt = Math.min(0.05, Math.max(0, ms - last) / 1000); sum += ms - last; last = ms; T += dt; frame(T, dt); if (++n === 45) { const f = sum / n; if (f > 34 && scale > 0.5) { scale *= 0.82; size(); } n = 0; sum = 0; } }); }
$('#load').remove();
window.RAS = { WORDS, toggle, play, END, seek: (t) => { const dt = Math.max(0, t - T); T = t; frame(t, dt); }, film: (t) => { T = t; film = -1; filmAt(t); U.t.value = t; apply(); ras.tick(t); film = t; frame(t, 0); film = -1; }, snap: () => { for (let i = 1; i <= 12; i++) K[i] = goal[i]; }, get t() { return T; }, k, R, scene, camera, parts: { U, FX, ras, who, sun, glow, bounce, hemi, water, trees, land, rocks, apply, K } };
