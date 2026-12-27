// WHAT IF! - Sains di balik Rasengan. Base scene: core sphere, chakra flow lines, hand emitter, camera.
// Every later step adds ONE line to WORDS: {name, on:true, set(on){...}}. See README.md.
import * as THREE from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import ARM from './arm.json';

const Q = new URLSearchParams(location.search);
let seed = 57; const rnd = () => (seed = (seed * 16807) % 2147483647, (seed - 1) / 2147483646);
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);

// ---------- renderer, scene, camera ----------
const renderer = new THREE.WebGLRenderer({canvas: document.getElementById('c'), antialias: true, preserveDrawingBuffer: Q.has('test')});
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.shadowMap.enabled = true;
const scene = new THREE.Scene();
scene.background = new THREE.Color(0x060b16);
scene.fog = new THREE.Fog(0x060b16, 6.5, 12.5);
const camera = new THREE.PerspectiveCamera(34, 1, 0.1, 200);
const CAM = {az: -0.32, el: 0.22, target: V3(0.12, -0.42, 0)};
const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true; controls.enablePan = false; controls.minDistance = 4; controls.maxDistance = 14; controls.target.copy(CAM.target);

// ---------- light: one warm key from the upper left, the ball itself is the cool light ----------
const key = new THREE.SpotLight(0xffd9b0, 260, 40, 0.5, 0.8, 1.8); key.position.set(-5, 5, 6); key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.shadow.normalBias = 0.04; key.shadow.bias = -0.0008; scene.add(key);
scene.add(new THREE.HemisphereLight(0x4a6896, 0x141018, 0.7));
const ballLight = new THREE.PointLight(0x59b4ff, 9, 14, 1.8); scene.add(ballLight);

// ---------- background: soft pool of light so the ball has something to stand against ----------
scene.add(new THREE.Mesh(new THREE.SphereGeometry(60, 32, 24), new THREE.ShaderMaterial({side: THREE.BackSide, depthWrite: false, fog: false,
  vertexShader: 'varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: 'varying vec3 p;void main(){float h=p.y*.5+.5;vec3 c=mix(vec3(.012,.016,.03),vec3(.02,.05,.10),smoothstep(.2,.62,h));c=mix(c,vec3(.008,.014,.035),smoothstep(.62,1.,h));gl_FragColor=vec4(c,1.);}'})));

const NOISE = `float h1(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453);}
float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z);}`;

// ---------- 1. core energy sphere (radius 1) ----------
const time = {value: 0};
const ball = new THREE.Group(); scene.add(ball);
const coreMat = new THREE.ShaderMaterial({transparent: true, depthWrite: false, uniforms: {t: time, gain: {value: 1}},
  vertexShader: 'varying vec3 p,n,v;void main(){p=position;vec4 m=modelViewMatrix*vec4(position,1.);n=normalMatrix*normal;v=-m.xyz;gl_Position=projectionMatrix*m;}',
  fragmentShader: NOISE + `uniform float t,gain;varying vec3 p,n,v;
  void main(){float d=clamp(dot(normalize(n),normalize(v)),0.,1.);float a=t*1.2+p.y*1.8;float c=cos(a),s=sin(a);vec3 q=vec3(p.x*c-p.z*s,p.y,p.x*s+p.z*c);
   float f=vn(q*3.+t*.3)*.6+vn(q*7.-t*.5)*.4;float rim=pow(1.-d,2.4);float mid=pow(d,5.);
   vec3 col=vec3(.015,.16,.62)*(.2+f*1.0)+vec3(.08,.45,1.)*rim*1.5+vec3(.45,.8,1.)*pow(d,14.)*1.5+vec3(.05,.3,.8)*mid*.7;
   gl_FragColor=vec4(col*gain,clamp(.72+rim*.3+mid*.2,0.,1.));
   #include <tonemapping_fragment>
   #include <colorspace_fragment>
  }`});
const core = new THREE.Mesh(new THREE.SphereGeometry(1, 96, 64), coreMat); core.renderOrder = 1; ball.add(core);

// ---------- 2. chakra flow lines: pole-to-pole spirals on six tilted axes, with light running along them ----------
const flow = new THREE.Group(); ball.add(flow); const flowMats = [];
for (let a = 0; a < 6; a++) {
  const g = new THREE.Group(); g.quaternion.setFromUnitVectors(V3(0, 1, 0), V3(rnd() - .5, rnd() - .5, rnd() - .5).normalize()); flow.add(g);
  const spin = new THREE.Group(); g.add(spin); g.userData = {spin, w: (a % 2 ? -1 : 1) * (1.1 + a * 0.22)};
  for (let l = 0; l < 7; l++) {
    const pts = [], turns = 0.9 + rnd() * 0.5, r = 1.02 + rnd() * 0.07, dir = a % 2 ? -1 : 1;
    for (let i = 0; i <= 40; i++) { const u = i / 40, th = 0.18 + u * (Math.PI - 0.36), ph = l / 7 * 6.283 + dir * u * turns * 6.283; pts.push(V3(Math.sin(th) * Math.cos(ph) * r, Math.cos(th) * r, Math.sin(th) * Math.sin(ph) * r)); }
    const m = new THREE.ShaderMaterial({transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: {t: time, o: {value: rnd() * 7}, sp: {value: 0.35 + rnd() * 0.3}, gain: {value: 1}},
      vertexShader: 'varying vec2 u;varying float f;void main(){u=uv;vec4 m=modelViewMatrix*vec4(position,1.);vec3 c=(modelViewMatrix*vec4(0.,0.,0.,1.)).xyz;f=smoothstep(-.5,.7,dot(normalize(m.xyz-c),normalize(-c)));gl_Position=projectionMatrix*m;}',
      fragmentShader: 'uniform float t,o,sp,gain;varying vec2 u;varying float f;void main(){float s=fract(u.x*1.5-t*sp+o);float p=pow(s,5.);float e=smoothstep(0.,.12,u.x)*smoothstep(1.,.88,u.x);gl_FragColor=vec4((vec3(.10,.42,.95)*.35+vec3(.75,.95,1.)*p*1.1)*e*(.2+.8*f)*gain,1.);}'});
    flowMats.push(m); const o = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 110, 0.0085, 6), m); o.renderOrder = 2; spin.add(o);
  }
}

// ---------- 3. hand emitter: arm from Yoni's Gi Putih character, chakra leaves the palm and spirals up into the ball ----------
const S = 8.4, hand = new THREE.Group(); scene.add(hand);
const b64 = (s) => Uint8Array.from(atob(s), c => c.charCodeAt(0)).buffer;
for (const [k, rough] of [['Arm_R', 0.55], ['Sleeve_R', 0.9]]) {
  const q = new Int16Array(b64(ARM[k].p)), p = new Float32Array(q.length); for (let i = 0; i < q.length; i++) p[i] = q[i] / 32767 * ARM[k].s;
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setIndex(new THREE.BufferAttribute(new Uint16Array(b64(ARM[k].i)), 1)); g.computeVertexNormals();
  const m = new THREE.Mesh(g, new THREE.MeshPhysicalMaterial({color: new THREE.Color('#' + ARM[k].c), roughness: rough, side: THREE.DoubleSide})); m.castShadow = m.receiveShadow = true; hand.add(m);
}
hand.scale.setScalar(S); hand.position.set(0.50, -1.40, -0.30); hand.rotation.set(0, -0.55, -0.16, 'ZYX');
const PALM = V3(0, -1.2, 0);
const N = 360, emit = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 8, 6), new THREE.MeshBasicMaterial({color: 0x4fb4ff, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false}), N);
emit.frustumCulled = false; emit.renderOrder = 3; scene.add(emit); const EP = Array.from({length: N}, () => ({k: rnd(), a: rnd() * 6.283, r: 0.3 + rnd() * 0.7, s: 0.6 + rnd() * 0.9}));
const M4 = new THREE.Matrix4();
function tickEmit(t) {
  EP.forEach((e, i) => { const u = (t * 0.42 * e.s + e.k) % 1, a = e.a + u * 5.5 + t * 0.8, r = e.r * (0.12 + 1.0 * Math.sin(u * 1.9)), s = 0.011 * Math.sin(u * 3.1416) * (0.6 + e.r * 0.6);
    M4.makeScale(s, s, s).setPosition(PALM.x + Math.cos(a) * r, PALM.y + 0.02 + u * u * 1.15, PALM.z + Math.sin(a) * r); emit.setMatrixAt(i, M4); }); emit.instanceMatrix.needsUpdate = true;
}

// ---------- WORDS: one line per step ----------
const WORDS = [
];

const box = document.getElementById('words');
WORDS.forEach((w, i) => { const b = document.createElement('button'); b.textContent = w.name; b.onclick = () => toggle(i); box.appendChild(b); w.el = b; });
function toggle(i, on = !WORDS[i].on) { const w = WORDS[i]; w.on = on; w.set(on); w.el.setAttribute('aria-pressed', on); }
const off = (Q.get('off') || '').split(',');
WORDS.forEach((w, i) => toggle(i, w.on && !off.includes(w.name)));

// ---------- loop ----------
let dist = 8;
function resize() { const w = innerWidth, h = innerHeight; renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix();
  dist = camera.aspect < 1 ? 1.62 / Math.tan(THREE.MathUtils.degToRad(17)) / Math.min(1, camera.aspect * 1.12) : 7.4; dist = Math.min(dist, 11);
  if (!resize.done) { camera.position.set(Math.sin(CAM.az) * Math.cos(CAM.el), Math.sin(CAM.el), Math.cos(CAM.az) * Math.cos(CAM.el)).multiplyScalar(dist).add(CAM.target); resize.done = true; } }
addEventListener('resize', resize); resize();
const steps = []; // later steps push(t, dt) functions here
function frame(t, dt) {
  time.value = t; for (const g of flow.children) g.userData.spin.rotation.y = t * g.userData.w; tickEmit(t);
  ballLight.intensity = 9 * (1 + 0.05 * Math.sin(t * 11) + 0.03 * Math.sin(t * 23.7)); for (const f of steps) f(t, dt);
  controls.update(); renderer.render(scene, camera);
}
let last = 0, T = 0;
const manual = Q.has('manual'); // ?manual: an outside script drives time with RAS.seek(t), for video renders and tests
if (!manual) renderer.setAnimationLoop((ms) => { const dt = Math.min(0.05, (ms - last) / 1000); last = ms; T += dt; frame(T, dt); });
window.RAS = {WORDS, toggle, seek: (t) => { const dt = t - T; T = t; frame(t, dt); }, get t() { return T; }, scene, camera, ball, renderer};
