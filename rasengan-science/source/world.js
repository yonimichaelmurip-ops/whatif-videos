// The place: pond, banks, stones, bamboo, sky. Words 1, 2, 3, 5, 7 (and the leaves of 8). One unit = 12 cm, the ball has radius 1 and sits at 0,0,0.
import * as THREE from 'three';
import { HDRLoader } from 'three/addons/loaders/HDRLoader.js';
import SKY from './sky.hdr';
export const V = (x, y, z) => new THREE.Vector3(x, y, z), clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, k) => a + (b - a) * k, sm = (x, a = 0, b = 1) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };
let seed = 57; export const rnd = () => (seed = (seed * 16807) % 2147483647, (seed - 1) / 2147483646);

export const WATER = -2.85, SUN = V(-0.20, 0.40, -0.90).normalize();
// shared by every shader. k[1]..k[12] = how far each word has blended in (0..1)
export const U = { dk: { value: 0 }, fa: { value: new THREE.Vector3(2.49, 2.40, -3.40) }, t: { value: 0 }, bl: { value: 1 }, hz: { value: 21 }, gl: { value: 22 }, k: { value: new Array(13).fill(0) }, sunD: { value: SUN }, sunC: { value: V(1.0, 0.60, 0.34) }, tSky: { value: null }, tStone: { value: null }, tWeave: { value: null }, tSkin: { value: null }, tRip: { value: null }, tRefl: { value: null }, sh: { value: null }, SM: { value: new THREE.Matrix4() }, has: { value: 0 }, RM: { value: new THREE.Matrix4() } };

// ---------- word 1: value noise and fbm, in JavaScript and the same idea in GLSL
const H = (x, y, z) => { const s = Math.sin(x * 127.1 + y * 311.7 + z * 74.7) * 43758.5453; return s - Math.floor(s); };
export function noise(x, y, z) { const X = Math.floor(x), Y = Math.floor(y), Z = Math.floor(z); let u = x - X, v = y - Y, w = z - Z; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); w = w * w * (3 - 2 * w);
  return lerp(lerp(lerp(H(X, Y, Z), H(X + 1, Y, Z), u), lerp(H(X, Y + 1, Z), H(X + 1, Y + 1, Z), u), v), lerp(lerp(H(X, Y, Z + 1), H(X + 1, Y, Z + 1), u), lerp(H(X, Y + 1, Z + 1), H(X + 1, Y + 1, Z + 1), u), v), w); }
export const fbm = (x, y, z, o = 4) => { let s = 0, a = 0.5; for (let i = 0; i < o; i++) { s += a * noise(x, y, z); x *= 2.03; y *= 2.03; z *= 2.03; a *= 0.5; } return s; };
export const NOISE = `float h1(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.x+p.y)*p.z);}
float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm(vec3 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*vn(p);p=p*2.03+1.7;a*=.5;}return s;}`;

// ---------- word 2: normal maps made in code. A height picture first, then its slopes; the edges wrap around.
function normalMap(n, height, strength) { const h = new Float32Array(n * n); for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) h[y * n + x] = height(x / n, y / n);
  const d = new Uint8Array(n * n * 4), at = (x, y) => h[((y + n) % n) * n + (x + n) % n]; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const i = (y * n + x) * 4; d[i] = clamp(0.5 + (at(x + 1, y) - at(x - 1, y)) * strength) * 255; d[i + 1] = clamp(0.5 + (at(x, y + 1) - at(x, y - 1)) * strength) * 255; d[i + 2] = h[y * n + x] * 255; d[i + 3] = 255; }
  const t = new THREE.DataTexture(d, n, n); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 16; t.needsUpdate = true; return t; }
const wrapN = (u, v, f, z) => { const a = u * 6.28318, b = v * 6.28318, r = f / 6.28318; return noise(Math.cos(a) * r + 40, Math.sin(a) * r + Math.cos(b) * r + 40, Math.sin(b) * r + z); };   // noise on a closed path, so no seam shows
const wfbm = (u, v, f, z) => wrapN(u, v, f, z) * 0.5 + wrapN(u, v, f * 2.1, z + 9) * 0.27 + wrapN(u, v, f * 4.3, z + 17) * 0.15 + wrapN(u, v, f * 9, z + 31) * 0.08;
export function textures() {
  U.tStone.value = normalMap(512, (u, v) => { const a = wfbm(u, v, 14, 3), c = Math.abs(wfbm(u, v, 9, 60) - 0.5) * 2; return clamp(a * 0.8 + 0.25 * sm(c, 0, 0.12)); }, 5.5);
  U.tWeave.value = normalMap(256, (u, v) => { const n = 32, x = u * n, y = v * n, o = (Math.floor(x) + Math.floor(y)) % 2, fx = x % 1, fy = y % 1; return (o ? Math.sin(fx * 3.1416) * (0.7 + 0.3 * Math.sin(fy * 3.1416)) : Math.sin(fy * 3.1416) * (0.7 + 0.3 * Math.sin(fx * 3.1416))) * (0.75 + 0.5 * wrapN(u, v, 30, 5)); }, 0.9);
  U.tSkin.value = normalMap(256, (u, v) => { const a = wrapN(u, v, 60, 2), b = Math.abs(wrapN(u, v, 26, 7) - 0.5) * 2; return a * 0.35 + 0.65 * sm(b, 0, 0.3); }, 1.3);
  U.tRip.value = normalMap(256, (u, v) => wfbm(u, v, 8, 12), 3.0);
}

// ---------- real(): turns a plain material into one that listens to the words. Used by stones, ground, bamboo and the hero.
// o: tex + scale + bump (word 2), wet (word 3), sss colour + kind (word 8), morph / grow / wind for the geometry (word 1)
export function real(m, o = {}) {
  const own = { tN: o.tex ? U[o.tex] : { value: null }, sN: { value: o.scale || 1 }, bN: { value: o.bump || 0 }, ssC: { value: new THREE.Color(o.sss || 0) } };
  m.onBeforeCompile = (s) => { Object.assign(s.uniforms, own, { t: U.t, bl: U.bl, hz: U.hz, k: U.k, sunD: U.sunD, sunC: U.sunC });
    const inst = '#ifdef USE_INSTANCING\nmat4 IM=instanceMatrix;\n#else\nmat4 IM=mat4(1.);\n#endif\n';
    s.vertexShader = `uniform float t,k[13];varying vec3 vWP,vWN;${o.morph ? 'attribute vec3 posN,norN;' : ''}\n` + s.vertexShader
      .replace('#include <beginnormal_vertex>', `#include <beginnormal_vertex>\n${o.morph ? 'objectNormal=normalize(mix(normal,norN,k[1]));' : ''}`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>\n${inst}${o.morph ? 'transformed=mix(position,posN,k[1]);' : ''}${o.grow ? `transformed*=${o.grow > 0 ? 'smoothstep(0.,1.,k[1])' : '1.-smoothstep(0.,1.,k[1])'};` : ''}
        ${o.wind ? 'vec3 ip=IM[3].xyz;transformed.x+=sin(t*1.3+ip.x*.4+ip.y*.2)*.16*position.y;transformed.z+=sin(t*1.7+ip.z*.5)*.12*position.y;' : ''}
        vWP=(modelMatrix*IM*vec4(transformed,1.)).xyz;vWN=normalize(mat3(modelMatrix)*mat3(IM)*objectNormal);`);
    s.fragmentShader = `uniform float t,bl,hz,k[13],sN,bN;uniform sampler2D tN;uniform vec3 ssC,sunD,sunC;varying vec3 vWP,vWN;\n${NOISE}\n` + s.fragmentShader
      .replace('#include <color_fragment>', `#include <color_fragment>\n${o.mottle ? 'diffuseColor.rgb*=mix(1.,.45+1.1*fbm(vWP*.55),k[1]);' : ''}${o.moss ? 'diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.045,.085,.02),k[1]*smoothstep(.35,.8,vWN.y*.7+fbm(vWP*1.3)*.75)*smoothstep(.1,.9,vWP.y+2.85)*.9);' : ''}
        float wet=${o.wet ? `smoothstep(1.,.15,vWP.y+2.85+vn(vWP*1.6)*.5)` : '0.'};diffuseColor.rgb*=1.-.55*wet*k[3];`)
      .replace('#include <roughnessmap_fragment>', `float roughnessFactor=mix(1.,mix(roughness,.1,wet)${o.tex === 'tSkin' ? '*(.85+.3*vn(vWP*9.))' : ''},k[3]);`)
      .replace('#include <metalnessmap_fragment>', 'float metalnessFactor=metalness*k[3];')
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>\n${o.tex ? `{vec3 a=pow(abs(vWN),vec3(4.));a/=a.x+a.y+a.z;vec3 q=vWP*sN;vec2 x=texture2D(tN,q.zy).xy-.5,y=texture2D(tN,q.xz).xy-.5,z=texture2D(tN,q.xy).xy-.5;
        vec3 d=vec3(0.,x.y,x.x)*a.x+vec3(y.x,0.,y.y)*a.y+vec3(z.x,z.y,0.)*a.z;normal=normalize(normal-(viewMatrix*vec4(d,0.)).xyz*2.*bN*k[2]);${o.crack ? 'diffuseColor.rgb*=mix(1.,.55+.75*(texture2D(tN,q.zy).z*a.x+texture2D(tN,q.xz).z*a.y+texture2D(tN,q.xy).z*a.z),k[2]);' : ''}}` : ''}`)
      .replace('#include <opaque_fragment>', `#include <opaque_fragment>
{gl_FragColor.rgb=min(gl_FragColor.rgb,vec3(3.2));vec3 v=vWP-cameraPosition;float d=length(v);float m=pow(max(dot(v/d,sunD),0.),5.);vec3 hzc=vec3(.050,.066,.095)+sunC*.20*m;gl_FragColor.rgb=mix(gl_FragColor.rgb,hzc,k[5]*(1.-exp(-max(d-hz,0.)*.034)));}      // word 5: evening haze, far things fade`)
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>\n${o.sss ? `{vec3 V=normalize(cameraPosition-vWP),N=normalize(vWN);
        ${o.leaf ? 'float b=pow(max(dot(-V,sunD),0.),2.5);totalEmissiveRadiance+=ssC*sunC*diffuseColor.rgb*b*4.5*k[8]*k[5];' : `vec3 L=-vWP;float d=length(L);L/=d;            // light of the ball that goes through thin flesh or cloth and comes out on our side
        float thru=pow(clamp(dot(-V,normalize(L+N*.25))*.5+.5,0.,1.),3.)*clamp(.75-dot(N,L)*.75,0.,1.);float edge=pow(1.-abs(dot(N,V)),1.5);
        totalEmissiveRadiance+=bl*ssC*thru*(.55+1.2*edge)*${(o.sssK || 1).toFixed(2)}*smoothstep(3.4,1.,d)*k[8];float r=pow(1.-abs(dot(N,V)),3.)*pow(max(dot(-V,sunD),0.),2.);totalEmissiveRadiance+=ssC*sunC*r*.3*k[8]*k[5];`}}` : ''}`); };
  m.customProgramCacheKey = () => JSON.stringify(o); return m; }

// ---------- word 5: the sky. The dome mixes a flat colour with the HDRI; both environments are made from the dome.
const FLAT = new THREE.Color('#a4d3ea');
const SKYF = `uniform sampler2D tSky;uniform vec3 flat_;vec3 sky(vec3 d,float k){float a=atan(d.z,d.x)-(${Math.atan2(SUN.z, SUN.x).toFixed(5)})+.626;vec2 uv=vec2(fract(a/6.2831853+.5),asin(clamp(d.y,-1.,1.))/3.14159265+.5);uv.y=max(uv.y,.508);
  vec3 h=min(textureLod(tSky,uv,0.).rgb,vec3(24.));h*=vec3(.24,.205,.23);h=mix(h,vec3(.05,.055,.06),smoothstep(.0,-.25,d.y)*.8);vec3 f=mix(flat_,flat_*1.15,smoothstep(0.,.6,d.y));return mix(f,h,k);}`;
export async function sky(R, scene) {
  const bytes = Uint8Array.from(atob(SKY), (c) => c.charCodeAt(0)), d = new HDRLoader().parse(bytes.buffer), t = new THREE.DataTexture(d.data, d.width, d.height, THREE.RGBAFormat, d.type); t.minFilter = t.magFilter = THREE.LinearFilter; t.wrapS = THREE.RepeatWrapping; t.flipY = true; t.colorSpace = THREE.LinearSRGBColorSpace; t.needsUpdate = true; U.tSky.value = t;
  const dome = (own) => new THREE.Mesh(new THREE.SphereGeometry(900, 48, 32), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: { tSky: U.tSky, flat_: { value: FLAT }, kk: own || { value: 0 }, k: U.k, env: { value: own ? 1 : 0 } },
    vertexShader: 'varying vec3 p;void main(){p=(modelMatrix*vec4(position,0.)).xyz;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec3 p;uniform float k[13],kk,env;${SKYF}void main(){gl_FragColor=vec4(sky(normalize(p),env>.5?kk:k[5]),1.);}` }));
  const s = new THREE.Scene(), kk = { value: 0 }, dm = dome(kk); s.add(dm); const pm = new THREE.PMREMGenerator(R), make = (v) => { kk.value = v; return pm.fromScene(s, 0.01, 0.1, 2000).texture; };
  const main = dome(); main.renderOrder = -10; scene.add(main); return { plain: make(0), eve: make(1) }; }

// ---------- ground: a ring of bank around the pond. Two sets of points, flat and noisy; word 1 moves between them.
const flatH = (r) => lerp(-5.5, -2.3, sm(r, 11.5, 17)) + 0.05 * Math.max(0, r - 17);
export const groundH = (x, z) => { const r = Math.hypot(x, z), e = 3.4 * (fbm(x * 0.09, 3, z * 0.09) - 0.5); return flatH(r + e) + sm(r, 13, 19) * (3.2 * (fbm(x * 0.13, 8, z * 0.13) - 0.42) + 0.5 * fbm(x * 0.8, 1, z * 0.8)); };
function two(g, flat, bumpy) { const p = g.attributes.position, b = g.clone(), v = V(0, 0, 0), w = V(0, 0, 0), q = b.attributes.position; for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); flat(w.copy(v)); p.setXYZ(i, w.x, w.y, w.z); bumpy(w.copy(v)); q.setXYZ(i, w.x, w.y, w.z); } g.computeVertexNormals(); b.computeVertexNormals(); g.setAttribute('posN', q); g.setAttribute('norN', b.attributes.normal); return g; }
export function ground() { const g = new THREE.RingGeometry(9, 110, 200, 70); g.rotateX(-Math.PI / 2); { const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i), r = Math.hypot(x, z), u = Math.max(0, r - 9) / 101, n = 9 + 101 * Math.pow(u, 1.9); p.setX(i, x / r * n); p.setZ(i, z / r * n); } }
  two(g, (v) => { v.y = flatH(Math.hypot(v.x, v.z)); }, (v) => { v.y = groundH(v.x, v.z); });
  const m = new THREE.Mesh(g, real(new THREE.MeshStandardMaterial({ color: '#6d7a45', roughness: 0.95 }), { morph: 1, mottle: 1, tex: 'tStone', scale: 0.16, bump: 2.8, wet: 1, crack: 1 })); m.receiveShadow = true; return m; }
export function stones() { const g = two(new THREE.IcosahedronGeometry(1, 20), (v) => { v.y *= 0.72; }, (v) => { const f = fbm(v.x * 1.3 + 7, v.y * 1.3, v.z * 1.3) - 0.47, r = Math.abs(fbm(v.x * 2.2, v.y * 2.2 + 5, v.z * 2.2) - 0.5); v.multiplyScalar(1 + 0.85 * f + 0.35 * r); v.y *= 0.66; });
  const near = [[-3.7, 1.0, 1.25, 0], [-2.2, 3.6, 0.62, 1], [3.9, 2.7, 0.95, 2], [-6.4, -3.4, 2.1, 3], [6.8, -2.8, 1.7, 1.2], [-4.9, 3.6, 0.45, 4], [1.6, 5.2, 0.42, 5], [-9, -7.5, 2.8, 2]], L = near.map(([x, z, s, a]) => [x, WATER + 0.02 * s, z, s, a]);
  for (let i = 0; i < 46; i++) { const a = rnd() * 6.283, r = 14 + rnd() * 9; const x = Math.sin(a) * r, z = Math.cos(a) * r; if (z > 6) continue; const s = 0.6 + Math.pow(rnd(), 2) * 2.6; L.push([x, groundH(x, z) + s * 0.15, z, s, rnd() * 6]); }
  const m = new THREE.InstancedMesh(g, real(new THREE.MeshStandardMaterial({ color: '#8d9298', roughness: 0.82 }), { morph: 1, mottle: 1, moss: 1, tex: 'tStone', scale: 0.3, bump: 3.8, wet: 1, crack: 1 }), L.length), o = new THREE.Object3D(); L.forEach(([x, y, z, s, a], i) => { o.position.set(x, y, z); o.rotation.set(a * 0.3, a * 2.1, a * 0.2); o.scale.setScalar(s); o.updateMatrix(); m.setMatrixAt(i, o.matrix); }); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; return m; }

// ---------- trees: toy cones that shrink and bamboo that grows when word 1 comes
export function forest(lite) { const G = new THREE.Group(), o = new THREE.Object3D(), spots = [], sunA = Math.atan2(SUN.x, -SUN.z);
  for (let i = 0; i < 3000 && spots.length < 260; i++) { const a = (rnd() - 0.5) * 4.0, r = 17 + Math.pow(rnd(), 0.8) * 42; if (Math.abs(a - sunA) < 0.05 && r > 10) continue; const x = Math.sin(a) * r, z = -Math.cos(a) * r; if (spots.some((s) => Math.hypot(s[0] - x, s[1] - z) < 0.9) || Math.abs((x - 1.9) * SUN.z - (z + 3.8) * SUN.x) < 2.6) continue;      // keep a lane open so the sun reaches the hero
    spots.push([x, z, 70 + rnd() * 45, 0.26 + rnd() * 0.24]); }
  for (const [d, s] of [[15.5, -4.4], [17, -2.0], [18.5, 5.2], [17, 6.6]]) spots.push([SUN.x * d - SUN.z * s, SUN.z * d + SUN.x * s, 95, 0.27]);     // these stand between the sun and the hero: their shadows lie on the body
  const toy = [new THREE.InstancedMesh(new THREE.ConeGeometry(3.4, 11, 7).translate(0, 9.5, 0), real(new THREE.MeshStandardMaterial({ color: '#3f9b63', flatShading: true }), { grow: -1 }), 60), new THREE.InstancedMesh(new THREE.CylinderGeometry(0.6, 0.7, 5, 7).translate(0, 2, 0), real(new THREE.MeshStandardMaterial({ color: '#8a5a3a', flatShading: true }), { grow: -1 }), 60)];
  let n = 0; for (const [x, z] of spots) { if (n >= 60 || Math.hypot(x, z) < 22) continue; const s = 0.8 + rnd() * 0.8; o.position.set(x, flatH(Math.hypot(x, z)) - 0.3, z); o.rotation.set(0, rnd() * 6, 0); o.scale.setScalar(s); o.updateMatrix(); toy.forEach((m) => m.setMatrixAt(n, o.matrix)); n++; } toy.forEach((m) => { m.count = n; m.castShadow = true; m.frustumCulled = false; G.add(m); });
  const prof = [], SEG = 26; for (let i = 0; i <= SEG; i++) { const y = i / SEG; prof.push(new THREE.Vector2(0.92, y + 0.0015), new THREE.Vector2(1.17, y + 0.0032), new THREE.Vector2(0.95, y + 0.005)); }
  const culm = new THREE.InstancedMesh(new THREE.LatheGeometry(prof, 12), real(new THREE.MeshStandardMaterial({ color: '#5f7238', roughness: 0.38 }), { grow: 1, mottle: 1 }), spots.length);
  spots.forEach(([x, z, h, r], i) => { o.position.set(x, groundH(x, z) - 0.5, z); o.rotation.set((rnd() - 0.5) * 0.1, rnd() * 6, (rnd() - 0.5) * 0.1); o.scale.set(r, h, r); o.updateMatrix(); culm.setMatrixAt(i, o.matrix); }); culm.castShadow = culm.receiveShadow = true; culm.frustumCulled = false; G.add(culm);
  const lg = new THREE.BufferGeometry(); lg.setAttribute('position', new THREE.Float32BufferAttribute([0, 0, 0, 0.5, 0.32, 0.05, -0.5, 0.32, 0.05, 0.3, 0.65, 0, -0.3, 0.65, 0, 0, 1, -0.12], 3)); lg.setIndex([0, 1, 2, 2, 1, 3, 2, 3, 4, 4, 3, 5]); lg.computeVertexNormals();
  const LN = lite ? 9000 : 15000, leaf = new THREE.InstancedMesh(lg, real(new THREE.MeshStandardMaterial({ color: '#ffffff', roughness: 0.55, side: THREE.DoubleSide }), { grow: 1, wind: 1, leaf: 1, sss: '#ffffff' }), LN), c = new THREE.Color();
  for (let i = 0; i < LN; i++) { const [x, z] = spots[Math.floor(rnd() * (spots.length - 4))], y = 3 + Math.pow(rnd(), 0.75) * 34, a = rnd() * 6.283, r = 0.3 + rnd() * 3.4, s = 1.1 + rnd() * 1.5; o.position.set(x + Math.cos(a) * r, y - r * 0.4, z + Math.sin(a) * r); o.rotation.set(Math.PI * 0.62 + (rnd() - 0.5), rnd() * 6.28, (rnd() - 0.5)); o.scale.set(s * 0.12, s * 0.9, s); o.updateMatrix(); leaf.setMatrixAt(i, o.matrix); leaf.setColorAt(i, c.setHSL(0.21 + rnd() * 0.06, 0.20 + rnd() * 0.12, 0.12 + rnd() * 0.12)); }
  leaf.castShadow = true; leaf.frustumCulled = false; G.add(leaf); return { G, toy, real: [culm, leaf] }; }

// ---------- words 3 and 7: the pond. Flat blue, then shiny, then a real mirror (a second picture from under the water).
export function pond(waist) { const m = new THREE.ShaderMaterial({ uniforms: { ...U, flat_: { value: FLAT }, waist: { value: waist } }, vertexShader: 'varying vec3 w;void main(){w=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}',
  fragmentShader: `varying vec3 w;uniform float t,bl,gl,k[13];uniform sampler2D tRip,tRefl;uniform highp sampler2DShadow sh;uniform mat4 SM;uniform float has;uniform mat4 RM;uniform vec3 sunD,sunC,waist;${SKYF}${NOISE}
  void main(){vec3 V=normalize(cameraPosition-w);float rb=length(w.xz),dw=length((w.xz-waist.xz)*vec2(1.,1.35));
   vec2 n=(texture2D(tRip,w.xz*.11+vec2(t*.012,t*.02)).xy-.5)+(texture2D(tRip,w.xz*.23-vec2(t*.02,t*.011)).xy-.5)*.6;
   vec2 dir=w.xz/max(rb,.05);float ring=cos(rb*5.5-t*7.)*exp(-rb*.42)*smoothstep(0.,.6,rb);n+=dir*ring*.42;vec2 dr=normalize(w.xz-waist.xz+1e-4);n+=dr*cos((dw-1.5)*4.-t*2.6)*exp(-abs(dw-1.5)*1.1)*.16;
   float amp=.08+.52*k[2];vec3 N=normalize(vec3(-n.x*amp,1.,-n.y*amp));vec3 r=reflect(-V,N);r.y=abs(r.y);float c=max(dot(N,V),0.),F=.06+.94*pow(1.-c,4.);
   vec3 flatc=vec3(.16,.47,.66)*(1.+.25*ring);vec3 deep=mix(vec3(.05,.24,.33),vec3(.006,.022,.026),k[5]);vec3 col=mix(flatc,deep,k[3]);
   float pool=1./(1.+rb*rb*.55);col+=bl*vec3(.07,.30,.72)*pool*(.28+.55*k[5])*(1.+ring*.8);
   vec3 rs=sky(r,k[5]);vec4 q=RM*vec4(w,1.);vec2 uv=q.xy/q.w+N.xz*vec2(.35,.55);vec3 blur=texture2D(tRefl,uv).rgb*.4+(texture2D(tRefl,uv+vec2(.004,.002)).rgb+texture2D(tRefl,uv-vec2(.004,.002)).rgb+texture2D(tRefl,uv+vec2(-.002,.005)).rgb+texture2D(tRefl,uv-vec2(-.002,.005)).rgb)*.15;
   vec3 refl=mix(rs*.8,blur,k[7]);col=mix(col,refl,clamp(mix(F,F*.7+.34,k[7]),0.,1.)*max(k[3],k[7]));
   col+=sunC*pow(max(dot(r,sunD),0.),420.)*gl*k[5]*k[3];
   if(has>.5&&k[5]>0.){vec3 u=(SM*vec4(w+vec3(N.x,0.,N.z)*.9,1.)).xyz;float s=0.;for(int i=0;i<9;i++)s+=texture(sh,vec3(u.xy+(vec2(float(i%3),float(i/3))-1.)*.0011,u.z-.001))/9.;if(u.x<.01||u.x>.99||u.y<.01||u.y>.99||u.z>1.)s=1.;     // word 6: the bamboo throws stripes on the pond
    s=mix(1.,s,k[6]);col=mix(col,col*mix(.42,1.,s)+sunC*vec3(.050,.044,.036)*s*mix(1.,.55,k[7]),k[5]);}
   float foam=smoothstep(.35,.0,abs(dw-1.42-.12*vn(vec3(w.xz*3.,t*.6))))*vn(vec3(w.xz*7.,t*.8));col+=vec3(.5,.6,.65)*foam*.18*k[1]*(1.-.7*k[5]);col*=1.-.55*k[4]*smoothstep(2.3,1.2,dw);
   gl_FragColor=vec4(col,1.);}` }); const p = new THREE.Mesh(new THREE.CircleGeometry(24, 64), m); p.rotation.x = -Math.PI / 2; p.position.y = WATER; return p; }
