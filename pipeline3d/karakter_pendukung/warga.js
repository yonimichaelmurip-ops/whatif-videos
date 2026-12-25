// Karakter pendukung WHAT IF!: pemuat satu orang dan kerumunan (three.js r160)
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import * as SkU from 'three/addons/utils/SkeletonUtils.js';

export const WARGA = ['prof','raya','kiko','sari','joko','andi','maya','bagas','dewi','nenek','karto','dina','ujang','rafi','nina'];
// Kecepatan maju (m/detik) supaya telapak tidak meluncur saat klip Walk
export const LANGKAH = {prof:1.25,raya:1.25,kiko:.9,sari:.55,joko:1.1,andi:1.12,maya:1.1,bagas:1.15,dewi:1.08,nenek:.5,karto:.9,dina:1.1,ujang:1.12,rafi:.78,nina:.74};
// Warna baju/celana pengganti untuk salinan (seragam SD, jas dokter, rompi proyek tidak diganti)
const GANTI = {sari:['top','hijab','bot'],andi:['top','bot'],maya:['top','bot'],bagas:['top','bot'],dewi:['bot'],nenek:['top'],karto:['bot'],nina:['top'],joko:['bot'],raya:['jacket','pack'],kiko:['rain']};
const PALET = ['#c96f4a','#4f7f8c','#7a8b52','#b8892f','#8a5570','#5a6690','#a9a294','#6b4f3f','#3f6b5c','#b9606a'];

const CELANA = ['#3a4252','#4a4038','#5b6470','#6b5d48','#2f3338','#54607a'];
const cache = {};
const muat = url => cache[url] ??= new GLTFLoader().loadAsync(url);
export function acak(seed){let a=seed>>>0;return()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}

// opts: {lite, clip:'Idle'|'Wave'|'Walk', offset, warna:fn acak|null, env}
export async function orang(nama, opts={}){
  const g = await muat(`${opts.dir??'assets/warga/'}${nama}${opts.lite?'_lite':''}.glb`);
  const root = SkU.clone(g.scene), pilih = {};
  root.traverse(o=>{ if(!o.isMesh) return;
    o.castShadow = o.receiveShadow = true; o.frustumCulled = false;
    const ubah = m => { const c = m.clone(); c.envMapIntensity = opts.env??.6;
      if(opts.warna && GANTI[nama]?.includes(m.name)) {const L = m.name==='bot'&&nama!=='sari' ? CELANA : PALET; c.color.set(pilih[m.name] ??= L[Math.floor(opts.warna()*L.length)]);};
      return c; };
    o.material = Array.isArray(o.material) ? o.material.map(ubah) : ubah(o.material); });
  const mixer = new THREE.AnimationMixer(root);
  const clip = THREE.AnimationClip.findByName(g.animations, opts.clip??'Idle');
  mixer.clipAction(clip).play();
  const off = opts.offset??0;
  return {nama, root, clip, update:t=>mixer.setTime((t+off)%clip.duration), laju:LANGKAH[nama]*(opts.skala??1)};
}

// Kerumunan deterministik (seed sama = hasil sama). tempat: [{x,z,ry,clip,lite,nama}]; pakai lite:false untuk orang di dekat kamera
export async function kerumunan(tempat, {seed=1, lite=true, dir, env, nama=WARGA}={}){
  const r = acak(seed), out = []; let kantong = [];
  for(const p of tempat){
    if(!kantong.length) kantong = nama.map(n=>[r(),n]).sort((a,b)=>a[0]-b[0]).map(a=>a[1]);
    const n = p.nama ?? kantong.pop(), s = .96+r()*.08;
    const o = await orang(n,{lite:p.lite??lite, dir, env, clip:p.clip, offset:r()*4, warna:r, skala:s});
    o.root.scale.setScalar(s); o.root.position.set(p.x,0,p.z); o.root.rotation.y = p.ry??0; o.awal = p; out.push(o);
  }
  return {orang:out, group:out.reduce((g,o)=>(g.add(o.root),g),new THREE.Group()),
    update(t){for(const o of out){o.update(t); if(o.awal.clip==='Walk'){const ry=o.awal.ry??0; o.root.position.set(o.awal.x+Math.sin(ry)*o.laju*t,0,o.awal.z+Math.cos(ry)*o.laju*t);}}}};
}
