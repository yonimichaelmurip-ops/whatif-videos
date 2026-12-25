// ===== 26 Des (EP #56): Hollow Purple dan massa imajiner (takion) — 60 fps, satu teks utama per adegan, A/B besar di akhir =====
// Tokoh 3D: karakter Gi Putih milik Yoni (assets/gi_putih.glb). Bola energi desain sendiri (tanpa rupa tokoh anime).
await loadReal(['moon']);ASSET.eDay=await loadT('assets/earth_atmos_4096.jpg');ASSET.eCloud=await loadT('assets/earth_clouds_2048.png');
const CTA=S[S.length-1];const WT=TJ.groups;
const fin=(t,a,b,f=0.3)=>sm((t-a)/f)*(1-sm((t-b+f)/f));
let labs=[];const CUP0=CTA-3.6;
const wT=(s,after=0)=>{for(const g of WT)for(const x of g.w)if(x.t>=after&&x.w.startsWith(s))return x.t;return null;};
const tNam=wT('Namanya'),tMas=wT('massanya'),tGoj=wT('Gojo'),tBiru=wT('biru'),tMer=wT('merah'),tLalu=wT('lalu'),tHap=wT('menghapus'),tSel=wT('selalu'),tCah=wT('cahaya'),
 tMasa=wT('Masalahnya'),tTer=wT('terdeteksi'),tFis=wT('Fisika'),tRuang=wT('ruang'),tTid=wT('tidak',tRuang),tPil=wT('pilih'),tB2=wT('biru',tPil),tM2=wT('merah',tPil),tEp=wT('Episode')||T_END+1,tFol=wT('Follow')||T_END+1;

// ---------- big main text (one per scene, thick stroke) ----------
{const st=document.createElement('style');st.textContent=`#cnt{position:absolute;left:0;width:1080px;top:150px;text-align:center;font-family:'MON';font-weight:800;pointer-events:none}
#cnt .b{display:inline-block;font-size:38px;color:#111;background:#FFD54A;border-radius:14px;padding:8px 22px;margin-bottom:22px;letter-spacing:.03em}
#cnt .q{font-size:64px;line-height:1.1;color:#fff;-webkit-text-stroke:11px #120d18;paint-order:stroke fill}
#cnt .a{font-size:118px;line-height:1.0;color:#FFD54A;-webkit-text-stroke:15px #120d18;paint-order:stroke fill}
#cnt .ab{font-size:70px;line-height:1.05;color:#fff;-webkit-text-stroke:13px #120d18;paint-order:stroke fill;margin:16px 0;white-space:nowrap}
#cnt .ab i{font-style:normal;display:inline-block;width:90px;height:90px;line-height:90px;border-radius:20px;margin-right:18px;color:#fff;-webkit-text-stroke:0;font-size:62px;vertical-align:middle}`;document.head.appendChild(st);const d=document.createElement('div');d.id='cnt';document.body.appendChild(d);}
const CNT=document.getElementById('cnt');
{const st=document.createElement('style');st.textContent=`#ser{position:absolute;left:0;width:1080px;top:64px;text-align:center;pointer-events:none}#ser span{display:inline-block;font-family:'MON';font-weight:800;font-size:34px;letter-spacing:.04em;color:#111;background:#FFD54A;border-radius:14px;padding:8px 22px;border:4px solid #120d18}#cnt .s{font-size:44px;color:${'#c99bff'};-webkit-text-stroke:9px #120d18;paint-order:stroke fill;margin-top:8px}`;document.head.appendChild(st);const d=document.createElement('div');d.id='ser';d.innerHTML='<span>SAINS DI BALIK ANIME · EP 2</span>';document.body.appendChild(d);document.getElementById('tag').style.display='none';}
const BLUE='#6fc3ff',RED='#ff6a5a',PURP='#c99bff';
const SERIES='<div class="b">SAINS DI BALIK ANIME #2</div>';

// ---------- character (Yoni's Gi Putih, own rig: Idle + Wave) ----------
const GIA=await loadG('assets/gi_putih.glb');
function giPerson(){const root=SkU.clone(GIA.scene);root.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true;o.frustumCulled=false;if(o.material){o.material=o.material.clone();o.material.envMapIntensity=0.3;if(o.material.color)o.material.color.multiplyScalar(0.62);}}});
 const mixer=new THREE.AnimationMixer(root);const A={};for(const c of GIA.animations){A[c.name]=mixer.clipAction(c);A[c.name].play();A[c.name].setEffectiveWeight(0);}
 const g=new THREE.Group();g.add(root);
 g.userData.P={update(t,wave=0){if(A.Idle)A.Idle.setEffectiveWeight(1-wave);if(A.Wave)A.Wave.setEffectiveWeight(wave);mixer.setTime(t);}};return g;}

// ---------- energy orb helpers (original design: layered glow + spinning rings + point light) ----------
const TB=glowTex(110,190,255),TR=glowTex(255,40,30),TP=glowTex(190,120,255),TPW=glowTex(240,220,255);
const ringTex=ctex(256,256,(g,w,h)=>{g.strokeStyle='rgba(255,255,255,0.9)';g.lineWidth=6;g.beginPath();g.arc(128,128,110,0,6.283);g.stroke();g.strokeStyle='rgba(255,255,255,0.35)';g.lineWidth=14;g.beginPath();g.arc(128,128,96,0,6.283);g.stroke();});
function orb(sc,tex,col,size){const g=new THREE.Group();const halo=glowSpr(tex,size*3.2);g.add(halo);const body=glowSpr(tex,size*1.4);g.add(body);const core=glowSpr(GW,size*0.55);g.add(core);
 const rings=[];for(let i=0;i<2;i++){const r=new THREE.Mesh(new THREE.PlaneGeometry(size*1.5,size*1.5),new THREE.MeshBasicMaterial({map:ringTex,color:col,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,fog:false}));g.add(r);rings.push(r);}
 const L=new THREE.PointLight(col,0,30,2);g.add(L);sc.add(g);g.userData={halo,body,core,rings,L,size};return g;}
function orbTick(o,t,amp=1,k=1){const u=o.userData;o.visible=amp>0.01;const s=Math.max(0.001,amp);u.halo.scale.setScalar(u.size*3.2*s*(1+0.06*Math.sin(t*9)));u.body.scale.setScalar(u.size*1.4*s);u.core.scale.setScalar(u.size*0.55*s);
 u.rings.forEach((r,i)=>{r.scale.setScalar(s);r.rotation.set(t*(1.7+i)*k,t*(1.1-i*0.4)*k,i*1.2);});u.L.intensity=amp*k*9;}

// ================= CANYON (hook, takion, Hollow Purple, CTA) =================
const ws=new THREE.Scene();const camW=new THREE.PerspectiveCamera(36,W/H,0.1,6000);ws.fog=new THREE.FogExp2(0x7a6c9c,0.0019);
const wSunD=V3(-0.4,0.72,0.56).normalize();const WSKY=new THREE.Mesh(new THREE.SphereGeometry(3000,64,32),skyMat(0x16205a,0xf0a078,V3(0.9,0.1,-1).normalize(),0xffc090,0.55));WSKY.material.fog=false;ws.add(WSKY);stars(ws,3000,2800,1.4).material.fog=false;
ws.add(new THREE.HemisphereLight(0x5a78e0,0x3a2a2a,0.8));
const wSun=new THREE.DirectionalLight(0xffa860,3.8);wSun.position.copy(wSunD.clone().multiplyScalar(220));wSun.target.position.set(0,0,-40);ws.add(wSun.target);wSun.castShadow=true;wSun.shadow.mapSize.set(4096,4096);
Object.assign(wSun.shadow.camera,{left:-110,right:110,top:110,bottom:-110,near:20,far:600});wSun.shadow.bias=-0.0004;ws.add(wSun);
const canH=(x,z)=>{const ax=Math.abs(x+Math.sin(z*0.012)*10);return smoothstepJ(16,46,ax)*(34+ridgeJ(x*0.02,z*0.02,4)*30)+fbmJ(x*0.08,1,z*0.08,3)*0.6;};
{const g=new THREE.PlaneGeometry(400,900,280,560);g.rotateX(-Math.PI/2);g.translate(0,0,-330);const p=g.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,canH(p.getX(i),p.getZ(i)));g.computeVertexNormals();
 const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({color:0x9a7c68,roughness:0.95,map:noiseTex([40,40],128,80,140000,true),bumpMap:noiseTex([90,90]),bumpScale:1.4,envMapIntensity:0.15}));m.receiveShadow=true;m.castShadow=true;ws.add(m);}
ws.environment=ENV;
// boulders: path ones (erasable) + side ones
const rockGeo=(()=>{const g=new THREE.IcosahedronGeometry(1,4);const p=g.attributes.position;for(let i=0;i<p.count;i++){const v=V3(p.getX(i),p.getY(i),p.getZ(i));const k=1+0.22*(fbmJ(v.x*1.7,v.y*1.7,v.z*1.7,3));p.setXYZ(i,v.x*k,v.y*k*0.8,v.z*k);}g.computeVertexNormals();return g;})();
const rockMat=new THREE.MeshStandardMaterial({color:0x8a7464,roughness:0.92,map:noiseTex([2,2],128,90,60000,true),bumpMap:noiseTex([3,3]),bumpScale:2,envMapIntensity:0.2});
const PATH=[];const PATHM=new THREE.InstancedMesh(rockGeo,rockMat,60);PATHM.castShadow=PATHM.receiveShadow=true;
const SIDEM=new THREE.InstancedMesh(rockGeo,rockMat,260);SIDEM.castShadow=SIDEM.receiveShadow=true;
{const m4=new THREE.Matrix4(),q=new THREE.Quaternion();let n=0,k=0;for(let i=0;i<4000&&(n<60||k<260);i++){const z=-6-rnd()*420,x=(rnd()-0.5)*40,s=Math.abs(x)<5?0.35+Math.pow(rnd(),2)*1.1:0.5+Math.pow(rnd(),2)*4;q.setFromEuler(new THREE.Euler(rnd()*3,rnd()*3,rnd()*3));
 if(Math.abs(x)<5&&z<-25){if(n<60){m4.compose(V3(x,canH(x,z)+s*0.45,z),q,V3(s,s,s));PATHM.setMatrixAt(n,m4);PATH.push({x,z,s,q:q.clone()});n++;}}
 else if(Math.abs(x)>6+s*1.2+Math.max(0,8+z*0.3)&&k<260){m4.compose(V3(x,canH(x,z)+s*0.45,z),q,V3(s,s,s));SIDEM.setMatrixAt(k++,m4);}}PATHM.count=n;SIDEM.count=k;ws.add(PATHM,SIDEM);}
// stone pillars for depth
{const pg=new THREE.CylinderGeometry(1,1.3,1,9);pg.translate(0,0.5,0);const pm=new THREE.InstancedMesh(pg,rockMat,14);pm.castShadow=pm.receiveShadow=true;const m4=new THREE.Matrix4(),q=new THREE.Quaternion();
 for(let i=0;i<14;i++){const side=i%2?1:-1;const z=-20-i*26-rnd()*10,x=side*(9+rnd()*6);m4.compose(V3(x,canH(x,z)-0.5,z),q.setFromEuler(new THREE.Euler(0,rnd()*3,(rnd()-0.5)*0.12)),V3(1.6+rnd(),10+rnd()*16,1.6+rnd()));pm.setMatrixAt(i,m4);}ws.add(pm);}
// trench left behind by the purple sphere (emissive groove that cools down)
const TRM=new THREE.MeshStandardMaterial({color:0x140c18,roughness:0.6,emissive:0x9a5cff,emissiveIntensity:0,transparent:true,opacity:0});
const TRENCH=new THREE.Mesh(new THREE.PlaneGeometry(5.2,420),TRM);TRENCH.rotation.x=-Math.PI/2;TRENCH.position.set(0,0.05,-216);ws.add(TRENCH);
// hero
const HERO=giPerson();HERO.position.set(0,0,0);HERO.rotation.y=Math.PI;ws.add(HERO);
// orbs
const OB=orb(ws,TB,0x6fc3ff,0.4),OR=orb(ws,TR,0xff6a5a,0.4),OP=orb(ws,TP,0xb07cff,1.1);
// debris (pulled by blue, pushed by red)
const DEB=[];const DEBM=new THREE.InstancedMesh(rockGeo,rockMat,120);DEBM.castShadow=true;ws.add(DEBM);for(let i=0;i<120;i++)DEB.push({a:rnd()*6.283,r:1.2+rnd()*3,h:rnd()*3,s:0.03+rnd()*0.08,sp:0.5+rnd(),q:new THREE.Quaternion().setFromEuler(new THREE.Euler(rnd()*3,rnd()*3,rnd()*3))});
const SHOCKW=new THREE.Mesh(new THREE.RingGeometry(0.8,1,96),new THREE.MeshBasicMaterial({color:0xff8a70,transparent:true,opacity:0,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,fog:false}));SHOCKW.rotation.x=-Math.PI/2;ws.add(SHOCKW);
// tachyon spark for hook: purple comet-like streak
const tTex=ctex(64,1024,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(0.1,'rgba(200,150,255,0.8)');q.addColorStop(1,'rgba(120,60,255,0)');g.fillStyle=q;g.fillRect(0,0,w,h);const m=g.createLinearGradient(0,0,w,0);m.addColorStop(0,'rgba(0,0,0,1)');m.addColorStop(0.5,'rgba(0,0,0,0)');m.addColorStop(1,'rgba(0,0,0,1)');g.globalCompositeOperation='destination-out';g.fillStyle=m;g.fillRect(0,0,w,h);});
const SPK=new THREE.Group();{const hd=glowSpr(TP,6);SPK.add(hd);const cr=glowSpr(GW,0.9);SPK.add(cr);const tl=new THREE.Mesh(new THREE.PlaneGeometry(0.9,30),new THREE.MeshBasicMaterial({map:tTex,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,fog:false}));tl.geometry.translate(0,-15,0);tl.rotation.x=Math.PI/2;SPK.add(tl);const t2=tl.clone();t2.rotation.z=Math.PI/2;SPK.add(t2);
 const sl=new THREE.PointLight(0xb07cff,0,50,1.5);SPK.add(sl);SPK.userData={hd,cr,tl,t2,sl};}ws.add(SPK);
const TRAIL=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({map:tTex,color:0xd8b8ff,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,fog:false}));TRAIL.rotation.order='ZYX';TRAIL.rotation.set(Math.PI/2,0,Math.PI/2);ws.add(TRAIL);
const chW=chain(ws,camW,{bloom:0.85,grade:[1.0,0.98,1.05]});chW.fx.vig.value=0.6;

// ================= SPACE (faster than light, unstable space) =================
const ss=new THREE.Scene();ss.background=new THREE.Color(0x010104);stars(ss,12000,2500,1.8);const camS=new THREE.PerspectiveCamera(34,W/H,0.05,8000);
const sSunD=V3(-0.85,0.25,0.45).normalize();const sSun=new THREE.DirectionalLight(0xfff2e0,2.8);sSun.position.copy(sSunD.clone().multiplyScalar(300));ss.add(sSun);ss.add(new THREE.AmbientLight(0x1a2030,0.35));
const EARTH=realEarth();EARTH.scale.setScalar(6.4);EARTH.userData.setSun(sSunD);ss.add(EARTH);
const MOON=realMoon();MOON.scale.setScalar(1.75);MOON.position.set(70,6,-140);ss.add(MOON);
const LBEAM=new THREE.Group();{const h=glowSpr(GW,4);LBEAM.add(h);const tl=new THREE.Mesh(new THREE.PlaneGeometry(0.5,22),new THREE.MeshBasicMaterial({map:tTex,color:0xfff2b0,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide}));tl.geometry.translate(0,-11,0);LBEAM.add(tl);const t2=tl.clone();t2.rotation.y=Math.PI/2;LBEAM.add(t2);LBEAM.userData={tl,t2};}ss.add(LBEAM);
const PBEAM=new THREE.Group();{const h=glowSpr(TP,5);PBEAM.add(h);const c=glowSpr(GW,1);PBEAM.add(c);const tl=new THREE.Mesh(new THREE.PlaneGeometry(0.8,40),new THREE.MeshBasicMaterial({map:tTex,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide}));tl.geometry.translate(0,-20,0);PBEAM.add(tl);const t2=tl.clone();t2.rotation.y=Math.PI/2;PBEAM.add(t2);PBEAM.userData={tl,t2};}ss.add(PBEAM);
const ROUTE0=V3(0,0,0),ROUTE1=MOON.position.clone();const RDIR=ROUTE1.clone().sub(ROUTE0).normalize();
function aimBeam(b,dir){const q=new THREE.Quaternion().setFromUnitVectors(V3(0,-1,0),dir.clone().negate().normalize());b.userData.tl.quaternion.copy(q);b.userData.t2.quaternion.copy(q).multiply(new THREE.Quaternion().setFromAxisAngle(V3(0,1,0),Math.PI/2));}
// unstable-space sheet: grid that sags and cracks under the purple sphere
const GRID=new THREE.Mesh(new THREE.PlaneGeometry(120,120,180,180),new THREE.MeshBasicMaterial({color:0x8a6cff,wireframe:true,transparent:true,opacity:0.55,blending:THREE.AdditiveBlending,depthWrite:false}));GRID.rotation.x=-Math.PI/2;GRID.position.set(-14,-4,16);ss.add(GRID);
const GP0=GRID.geometry.attributes.position.array.slice();
const SPH=orb(ss,TP,0xb07cff,2.2);SPH.position.set(-14,1.5,16);
const chS=chain(ss,camS,{bloom:0.8,grade:[0.98,1.0,1.06]});chS.fx.vig.value=0.65;

// ================= DETECTOR HALL (never detected) =================
const ds=new THREE.Scene();ds.background=new THREE.Color(0x020306);const camD=new THREE.PerspectiveCamera(38,W/H,0.1,800);ds.fog=new THREE.FogExp2(0x0a0c14,0.012);ds.environment=ENV;
{const N=40*26;const pg=new THREE.SphereGeometry(0.62,24,16);const pm=new THREE.MeshStandardMaterial({color:0xc89848,metalness:1,roughness:0.3,envMapIntensity:0.55});const im=new THREE.InstancedMesh(pg,pm,N);const m4=new THREE.Matrix4(),q=new THREE.Quaternion();let n=0;
 for(let j=0;j<26;j++)for(let i=0;i<40;i++){const a=i/40*6.283+(j%2)*0.078,y=-12+j*1.45;m4.compose(V3(Math.cos(a)*30,y,Math.sin(a)*30),q,V3(1,1,1));im.setMatrixAt(n++,m4);}ds.add(im);
 const wall=new THREE.Mesh(new THREE.CylinderGeometry(30.9,30.9,40,96,1,true),new THREE.MeshStandardMaterial({color:0x16181c,roughness:0.6,metalness:0.6,side:THREE.BackSide}));wall.position.y=7;ds.add(wall);
 const water=new THREE.Mesh(new THREE.CircleGeometry(31,96),new THREE.MeshStandardMaterial({color:0x061018,roughness:0.08,metalness:0.6,envMapIntensity:1}));water.rotation.x=-Math.PI/2;water.position.y=-11;ds.add(water);
 const walk=new THREE.Mesh(new THREE.BoxGeometry(2.4,0.3,34),new THREE.MeshStandardMaterial({color:0x26282c,metalness:0.6,roughness:0.55}));walk.position.set(0,-8,-14);walk.receiveShadow=true;ds.add(walk);}
const dKey=new THREE.SpotLight(0xffe2b0,260,120,0.5,0.6,1.6);dKey.position.set(-6,24,8);dKey.target.position.set(0,-8,-8);ds.add(dKey,dKey.target);dKey.castShadow=true;dKey.shadow.mapSize.set(2048,2048);
const dRim=new THREE.PointLight(0x6fa8ff,300,80,1.6);dRim.position.set(8,4,-28);ds.add(dRim);ds.add(new THREE.HemisphereLight(0x405070,0x101010,0.25));
const HERO2=giPerson();HERO2.position.set(0,-7.85,-5.5);HERO2.rotation.y=Math.PI;ds.add(HERO2);
const chD=chain(ds,camD,{bloom:0.7,grade:[1.0,0.99,1.03]});chD.fx.vig.value=0.65;

const CUTS=[S[1],S[3],S[4],S[5],CTA];
window.renderFrame=function(t){labs=[];let capY=1440;const yonsOn=t<S[1]-0.2||t>=CUP0;if(yonsOn)capY=930;let flash=0,zb=0,ch,fcol=[1,1,1],cnt='';R.toneMappingExposure=1.0;
 const mode=t<S[1]?'hook':t<S[2]?'tak':t<S[3]?'jjk':t<S[4]?'ftl':t<S[5]?'det':t<CTA?'uns':'cta';
 const mbv=whip(t,CUTS,[1,0.3],0.2,0.07);let shk=0;
 if(mode==='hook'||mode==='tak'||mode==='jjk'||mode==='cta'){ch=chW;
  // defaults
  SPK.visible=false;TRAIL.visible=false;[OB,OR,OP].forEach(o=>o.visible=false);DEBM.visible=false;SHOCKW.visible=false;let wave=0;
  if(mode==='hook'){// spark speeds up as it fades (loses energy) flying down the canyon toward camera
   const u=clamp(t/S[1]);const z=-60+Math.pow(u,1.8)*64;SPK.visible=true;SPK.position.set(Math.sin(u*5)*1.5,lerp(3.2,2.4,u)+Math.sin(u*3)*0.4,z);const br=1.25-0.75*u;TRAIL.visible=true;{const z0=-210,len=z-z0;TRAIL.scale.set(1.6*br,len,1);TRAIL.position.set(SPK.position.x*0.5,SPK.position.y-0.3,z0+len/2);TRAIL.material.opacity=0.9;}SPK.userData.hd.scale.setScalar(7*br);SPK.userData.cr.scale.setScalar(1.6*br);SPK.userData.tl.visible=SPK.userData.t2.visible=false;SPK.userData.sl.intensity=20*br;
   rig(camW,[[0,[4,9,22],[0,2.5,-60],36,0.02],[S[1]*0.6,[3,6,14],[0,2.5,-30],38,-0.02],[S[1]+0.3,[2.5,2.4,7],[0,1.6,-6],40,0.03]],t,0.2+u*0.3,31);
   HERO.visible=t>S[1]*0.55;
   cnt=`<div class="q">PARTIKEL INI</div><div class="a">MAKIN CEPAT</div><div class="q">SAAT ENERGINYA HABIS</div><div class="s">RAHASIA HOLLOW PURPLE</div>`;
  } else if(mode==='tak'){HERO.visible=true;SPK.visible=true;const u=(t-S[1])/(S[2]-S[1]);SPK.position.set(Math.cos(t*2.2)*0.7,2.1+Math.sin(t*3.1)*0.25,-2.4+Math.sin(t*2.2)*0.8);SPK.userData.hd.scale.setScalar(1.6);SPK.userData.cr.scale.setScalar(0.5);SPK.userData.tl.visible=SPK.userData.t2.visible=false;SPK.userData.sl.intensity=6;
   rig(camW,[[S[1],[2.4,1.2,6.2],[0,1.7,-2.4],40,0.02],[S[2]+0.3,[-2.4,1.1,5.6],[0,1.8,-2.4],38,-0.02]],t,0.12,32);
   cnt=t<tMas-0.15?`<div class="a">TAKION</div><div class="q">partikel teoretis</div>`:`<div class="q">MASSANYA</div><div class="a" style="color:${PURP}">IMAJINER</div>`;
  } else if(mode==='jjk'){HERO.visible=true;const T0=S[2],T1=S[3];
   const bA=sm((t-tBiru+0.3)/0.6),rA=sm((t-tMer+0.3)/0.6),mg=sm((t-tLalu)/0.9),fire=tHap-0.2;const fd=t-fire;
   wave=fin(t,tBiru-0.2,tLalu+0.4,0.4);
   const bp=V3(-0.62,1.75,-1.4),rp=V3(0.62,1.75,-1.4),mp=V3(0,1.9,-1.8);
   if(fd<0){OB.position.lerpVectors(bp,mp,mg);OR.position.lerpVectors(rp,mp,mg);orbTick(OB,t,bA*(1-mg*0.9));orbTick(OR,t,rA*(1-mg*0.9));OP.position.copy(mp);orbTick(OP,t,mg,1.4);}
   else{OB.visible=OR.visible=false;const pz=-1.4-Math.pow(fd,1.4)*45;OP.position.set(0,1.85+fd*0.3,pz);orbTick(OP,t,1.1,1.6);}
   // debris: blue pulls in (spiral), red pushes out
   DEBM.visible=bA>0.01;{const m4=new THREE.Matrix4();DEB.forEach((d,i)=>{let r=d.r,a=d.a+t*d.sp,y=d.h;let c=V3(0,0,-0.5);
    if(i%2===0){const k=bA*(1-mg);r=d.r*(1-0.85*clamp((t-tBiru)/1.6))*(1-mg)+0.3;c=bp;y=c.y+(d.h-1.5)*0.6*(1-k*0.6);}else{const pu=clamp((t-tMer)/1.2);r=d.r*0.25+pu*d.r*1.6;c=rp;y=0.2+d.h*0.4+pu*1.5;}
    if(fd>0){r+=fd*20;}
    m4.compose(V3(c.x+Math.cos(a)*r,Math.max(0.1,y),c.z+Math.sin(a)*r*0.6),d.q,V3(d.s,d.s,d.s));DEBM.setMatrixAt(i,m4);});DEBM.instanceMatrix.needsUpdate=true;}
   SHOCKW.visible=t>tMer;if(SHOCKW.visible){const d=t-tMer;SHOCKW.position.set(rp.x,0.06,rp.z);SHOCKW.scale.setScalar(0.5+d*9);SHOCKW.material.opacity=Math.max(0,0.7-d*0.6);}
   // erase rocks in path + glowing trench
   {const m4=new THREE.Matrix4();const front=fd>0?-1.4-Math.pow(fd,1.4)*45-6:0;PATH.forEach((p,i)=>{const gone=fd>0&&p.z>front;m4.compose(V3(p.x,gone?-400:canH(p.x,p.z)+p.s*0.45,p.z),p.q,V3(p.s,p.s,p.s));PATHM.setMatrixAt(i,m4);});PATHM.instanceMatrix.needsUpdate=true;
    TRENCH.visible=false;}
   flash=fd>0?Math.exp(-fd*5)*0.6:0;fcol=[0.85,0.7,1];shk=fd>0?impulse(t,fire,2.2)*0.6+0.12:0.06;
   if(fd>0.5){const o=OP.position;const k=sm((fd-0.5)/0.6);const a=V3(1.6,2.2,4.5).lerp(V3(o.x+0.6,o.y+1.2,o.z+11),k),b=V3(0,1.8,-14).lerp(V3(o.x,o.y+0.8,o.z-14),k);camW.position.copy(a);camW.lookAt(b);camW.fov=36;camW.updateProjectionMatrix();}else rig(camW,[[T0,[2.0,1.2,5.6],[0,1.7,-1.6],42,0.03],[tMer,[-2.0,1.15,5.4],[0,1.7,-1.6],42,-0.02],[tLalu,[0.5,1.1,5.4],[0,1.85,-1.8],40,0],[fire+0.2,[1.6,2.2,4.5],[0,1.8,-14],36,0.02],[T1+0.3,[1.8,3.2,3.5],[0,2.2,-60],36,-0.03]],t,shk,33);
   cnt=t<tMer-0.1?`<div class="a" style="color:${BLUE}">BIRU</div><div class="q">MENARIK</div>`:t<tLalu-0.1?`<div class="a" style="color:${RED}">MERAH</div><div class="q">MENDORONG</div>`:`<div class="a" style="color:${PURP}">UNGU</div><div class="q">MENGHAPUS</div>`;
   if(t<tBiru-0.1)cnt='';
  } else {// CTA: hero front-lit by both orbs, big A/B
   HERO.visible=true;wave=fin(t,tEp-0.1,T_END+1,0.5);HERO.rotation.y=0;const T0=CTA;
   OB.position.set(-0.7,1.2,0.9);OR.position.set(0.7,1.2,0.9);orbTick(OB,t,1.15*sm((t-T0)/0.5),0.3);orbTick(OR,t,1.15*sm((t-T0-0.3)/0.5),0.3);OB.userData.core.scale.multiplyScalar(0.3);OR.userData.core.scale.multiplyScalar(0.25);
   PATH.forEach((p,i)=>{const m4=new THREE.Matrix4();m4.compose(V3(p.x,-400,p.z),p.q,V3(p.s,p.s,p.s));PATHM.setMatrixAt(i,m4);});PATHM.instanceMatrix.needsUpdate=true;TRENCH.visible=false;
   rig(camW,[[T0,[0.4,0.7,9.4],[0.35,0.15,0],34,0.02],[T_END,[0.38,0.7,8.7],[0.33,0.15,0],33,-0.02]],t,0.05,34);
   if(t>=tEp-0.15){const e=sm((t-tEp+0.15)/0.35);cnt=`<div class="q" style="font-size:58px;opacity:${e}">EPISODE 3 <span style="color:#FFD54A">KAMU YANG PILIH</span></div><div class="ab" style="font-size:54px;margin:12px 0;opacity:${sm((t-tEp-0.3)/0.35)}"><i style="background:#2f7fd8;width:66px;height:66px;line-height:66px;font-size:46px;margin-right:10px">1</i>RASENGAN&nbsp;&nbsp;<i style="background:#e07a1f;width:66px;height:66px;line-height:66px;font-size:46px;margin-right:10px">2</i>KAMEHAMEHA</div><div class="q" style="font-size:44px;color:#FFD54A;opacity:${sm((t-tFol+0.1)/0.35)}">FOLLOW BIAR NGGAK KETINGGALAN</div>`;}else cnt=`<div class="ab" style="opacity:${sm((t-T0-0.2)/0.35)}"><i style="background:#2f7fd8">A</i><span style="color:${BLUE}">BIRU</span> MENARIK</div><div class="ab" style="opacity:${sm((t-T0-0.6)/0.35)}"><i style="background:#d8402f">B</i><span style="color:${RED}">MERAH</span> MENDORONG</div><div class="q" style="font-size:44px;opacity:${sm((t-T0-1.2)/0.4)}">JAWAB DI KOMENTAR</div>`;
  }
  if(mode!=='cta')HERO.rotation.y=Math.PI;
  HERO.userData.P.update(t,wave);
 } else if(mode==='ftl'){ch=chS;sSun.position.copy(sSunD).multiplyScalar(300);EARTH.userData.setSun(sSunD);const T0=S[3],T1=S[4];const u=clamp((t-T0)/(T1-T0));EARTH.rotation.y=t*0.05;GRID.visible=false;SPH.visible=false;
  const L=ROUTE1.distanceTo(ROUTE0);const lp=clamp(0.06+u*0.42),pp=clamp(0.02+Math.pow(u,1.5)*1.05);
  LBEAM.position.copy(ROUTE0).addScaledVector(RDIR,lp*L);PBEAM.position.copy(ROUTE0).addScaledVector(RDIR,Math.min(pp,0.99)*L);aimBeam(LBEAM,RDIR);aimBeam(PBEAM,RDIR);
  const mid=LBEAM.position.clone().lerp(PBEAM.position,0.5);
  rig(camS,[[T0,[-4,10,30],[18,0,-40],50,0.03],[T1+0.3,[-2,9,24],[26,1,-60],46,-0.03]],t,0.1,35);
  cnt=`<div class="q">LEBIH CEPAT</div><div class="a">DARI CAHAYA</div>`;
 } else if(mode==='det'){ch=chD;const T0=S[4],T1=S[5];HERO2.userData.P.update(t,0);
  rig(camD,[[T0,[3,-6.2,3.5],[0,-6.6,-10],40,0.02],[T1+0.3,[-3,-5.8,2.4],[0,-6.2,-14],38,-0.02]],t,0.05,36);
  cnt=`<div class="a" style="font-size:150px">0</div><div class="q">TERDETEKSI</div>`;
 } else {ch=chS;const T0=S[5],T1=CTA;{const d=V3(-0.2,0.35,-1).normalize();sSun.position.copy(d).multiplyScalar(300);EARTH.userData.setSun(d);}LBEAM.visible=PBEAM.visible=false;GRID.visible=true;SPH.visible=true;
  const u=clamp((t-T0)/(T1-T0));orbTick(SPH,t,1+0.15*Math.sin(t*6),1.3);
  const p=GRID.geometry.attributes.position;const a=p.array;const amp=6+u*14;
  for(let i=0;i<p.count;i++){const x=GP0[i*3],y=GP0[i*3+1];const r=Math.hypot(x,y);const sag=-amp*Math.exp(-r*r/260);const rip=Math.sin(r*0.35-t*6)*Math.exp(-r/40)*(0.6+u*1.6);const crack=u>0.5?(Math.sin(x*0.9)*Math.cos(y*1.1)>0.92?-(u-0.5)*12:0):0;a[i*3+2]=GP0[i*3+2]+sag+rip+crack;}
  p.needsUpdate=true;
  rig(camS,[[T0,[-26,7,46],[-9,-4.5,8],34,0.02],[T1+0.3,[-22,5,40],[-10,-4.5,6],32,-0.03]],t,0.1+u*0.3,37);
  cnt=`<div class="q">RUANG</div><div class="a" style="color:${PURP}">TIDAK STABIL</div>`;
 }
 if(mode!=='ftl'){LBEAM.visible=PBEAM.visible=false;}else{LBEAM.visible=PBEAM.visible=true;}
 CNT.innerHTML=cnt;
 for(const c of [camW,camS,camD])c.updateMatrixWorld();
 ch.fx.gt.value=t;ch.fx.flash.value=(Math.min(flash,0.9))*0.45;ch.fx.fcol.value.set(...fcol);ch.fx.zb.value=zb;ch.fx.mb.value.set(mbv[0],mbv[1]);ch.fx.fade.value=t>T_END-0.5?sm((t-(T_END-0.5))/0.45):0;
 caption(t,capY);labels(labs);ch.render();return true;};
window._TH={camW,chW,camS,chS,camD,chD,SPK,V3,OB,OR};if(location.hash=='#clean'){for(const id of ['cap','labels','ov','hov','tag','cnt','ser'])document.getElementById(id).style.visibility='hidden';}window.ready=true;
