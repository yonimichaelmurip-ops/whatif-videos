// ===== 22 Des (EP #52): Bagaimana jika Bumi jadi planet gurun seperti di Dune? — 60 fps, kamera dinamis =====
await loadReal(['soldier','michelle','earth','water','moon']);ASSET.eDay=await loadT('assets/earth_atmos_4096.jpg');ASSET.eCloud=await loadT('assets/earth_clouds_2048.png');
ASSET.soldier.animations.forEach(c=>{c.tracks=c.tracks.filter(k=>!k.name.endsWith('.position'));});
const CTA=S[S.length-1];const WT=TJ.groups;
const fin=(t,a,b,f=0.3)=>sm((t-a)/f)*(1-sm((t-b+f)/f));
let labs=[];const CUP0=CTA-3.6;
const ACC=(t,w,a0,a1,y=700)=>{if(t>=a0&&t<a1)labs.push({kind:'acc',x:540,y,t:w,a:fin(t,a0,a1,0.35)});};
const wT=(s,after=0)=>{for(const g of WT)for(const x of g.w)if(x.t>=after&&x.w.startsWith(s))return x.t;return null;};
const tGur=wT('gurun'),tDune=wT('Dune?'),tArr=wT('Arrakis'),tKer=wT('keringat'),tMin=wT('minum.'),tFik=wT('Kedengarannya'),tLuar=wT('luar'),tAst=wT('Astronaut'),tUrin=wT('urin'),tSem=wT('sembilan'),tPer=wT('persen'),tPul=wT('dipulihkan'),
 tDras=wT('drastis'),tSah=wT('Sahara'),tHij=wT('hijau'),tDan=wT('danau'),tKuda=wT('kuda'),tLima=wT('lima',tSah),tLalu=wT('lalu.'),tDaur=wT('daur',tLalu),tPin=wT('pindah');
const nfmt=n=>Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.');

// ---------- shared desert textures ----------
const sandCol=ctex(1024,1024,(g,w,h)=>{g.fillStyle='#c98f55';g.fillRect(0,0,w,h);for(let i=0;i<60000;i++){const v=rnd();g.fillStyle=v>0.5?`rgba(255,226,180,${0.05+rnd()*0.1})`:`rgba(120,70,30,${0.05+rnd()*0.1})`;g.fillRect(rnd()*w,rnd()*h,1+rnd()*2,1+rnd()*2);}
 for(let i=0;i<300;i++){g.fillStyle=`rgba(${rnd()>0.5?'235,190,130':'150,95,50'},0.05)`;g.beginPath();g.ellipse(rnd()*w,rnd()*h,30+rnd()*120,10+rnd()*50,rnd()*3,0,7);g.fill();}},[60,60]);
const ripB=ctex(1024,1024,(g,w,h)=>{g.fillStyle='#808080';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=2){for(let x=0;x<w;x+=4){const ph=Math.sin((y+Math.sin(x*0.012)*26+Math.sin(x*0.031)*9)*0.21);const v=Math.floor(128+ph*70+(rnd()-0.5)*30);g.fillStyle=`rgb(${v},${v},${v})`;g.fillRect(x,y,4,2);}}},[60,60]);ripB.colorSpace=THREE.NoColorSpace;
const duneH0=(x,z)=>{const wx=x+fbmJ(x*0.006,2,z*0.006,3)*60;const r=1-Math.abs(Math.sin(wx*0.018+z*0.004));return Math.pow(r,1.8)*22*(0.6+0.4*fbmJ(x*0.003,5,z*0.003,2)+0.4)+fbmJ(x*0.02,1,z*0.02,3)*2.2-6;};
const duneH=(x,z)=>{const h=duneH0(x,z);const k=smoothstepJ(5,30,Math.abs(z-1)+Math.max(0,-x-60)*0);return lerp(-3+fbmJ(x*0.02,1,z*0.02,2)*0.6,h,k);};
function terrain(size,seg,hf,mat){const g=new THREE.PlaneGeometry(size,size,seg,seg);g.rotateX(-Math.PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,hf(p.getX(i),p.getZ(i)));g.computeVertexNormals();const m=new THREE.Mesh(g,mat);m.receiveShadow=true;m.castShadow=false;return m;}
function sandParticles(sc,N,box,col=0xe8c08a,size=0.08){const P=new Float32Array(N*3);const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(P,3));const Sd=[];for(let i=0;i<N;i++)Sd.push([rnd(),rnd(),rnd(),rnd()]);
 const m=new THREE.Points(g,new THREE.PointsMaterial({color:col,size,map:GW,transparent:true,opacity:0.55,depthWrite:false}));sc.add(m);
 return {m,upd(t,cx=0,cz=0){for(let i=0;i<N;i++){const s=Sd[i];const x=cx+((s[0]*box[0]+t*(6+s[3]*8))%box[0])-box[0]/2,z=cz+s[2]*box[2]-box[2]/2;P.set([x,s[1]*box[1]+Math.sin(t*3+s[3]*20)*0.3,z],i*3);}g.attributes.position.needsUpdate=true;}};}
const tintPerson=(P,cols)=>P.traverse(o=>{if(o.isMesh||o.isSkinnedMesh){o.material.color=new THREE.Color(cols[(o.name.length)%cols.length]);o.material.map=o.material.map;o.material.roughness=0.85;}});

// ================= SPACE: Earth turns to desert (hook) =================
const es=new THREE.Scene();es.background=new THREE.Color(0x010207);stars(es,8000,900,1.3);const camE=new THREE.PerspectiveCamera(30,W/H,0.01,3000);
const EA=realEarth();es.add(EA);const eSun=new THREE.DirectionalLight(0xffffff,2.8);eSun.position.set(6,2,4);es.add(eSun);es.add(new THREE.AmbientLight(0x334455,0.12));EA.userData.setSun(V3(6,2,4).normalize());
const DES={value:0};EA.userData.e.material.onBeforeCompile=sh=>{sh.uniforms.des=DES;sh.fragmentShader='uniform float des;\n'+sh.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
 float lum=dot(diffuseColor.rgb,vec3(0.3,0.59,0.11));float k=smoothstep(0.0,0.25,des*1.5-(1.0-vMapUv.x)*0.5);
 vec3 sand=mix(vec3(0.50,0.27,0.12),vec3(0.93,0.68,0.40),clamp(lum*2.2+0.15*sin(vMapUv.y*90.0+vMapUv.x*40.0),0.0,1.0));diffuseColor.rgb=mix(diffuseColor.rgb,sand,k);`).replace('#include <specularmap_fragment>','#include <specularmap_fragment>\n specularStrength*=1.0-des;');};
EA.userData.atm.material.fragmentShader=EA.userData.atm.material.fragmentShader;
const SANDRING=glowSpr(glowTex(255,170,90),3.2);es.add(SANDRING);SANDRING.material.opacity=0;
const chE=chain(es,camE,{bloom:0.7,grade:[1.0,1.0,1.02]});

// ================= ARRAKIS DESERT (walker + CTA) =================
const ds=new THREE.Scene();const camD=new THREE.PerspectiveCamera(32,W/H,0.1,4000);ds.fog=new THREE.FogExp2(0xd9a873,0.0042);
const dSunD=V3(-0.7,0.28,0.35).normalize();const DSKY=new THREE.Mesh(new THREE.SphereGeometry(2000,64,32),skyMat(0x6f8fb5,0xf0c08a,dSunD,0xffc070,0.9));ds.add(DSKY);
const dHemi=new THREE.HemisphereLight(0xbcd0f0,0x9a6a3a,0.75);ds.add(dHemi);const dSun=sunLight(ds,0xffd2a0,3.2,dSunD.clone().multiplyScalar(120),26);dSun.shadow.mapSize.set(2048,2048);
const dMat=new THREE.MeshStandardMaterial({color:0xffffff,map:sandCol,bumpMap:ripB,bumpScale:1.6,roughness:0.92});
const DUNES=terrain(1400,300,duneH,dMat);ds.add(DUNES);
const WALK=realPerson('soldier','walk');tintPerson(WALK,[0xd8b88c,0xb89870,0xe8d0a8]);ds.add(WALK);
const WALK2=realPerson('soldier','walk');tintPerson(WALK2,[0xd8b88c,0xb89870,0xe8d0a8]);ds.add(WALK2);
const DSP=sandParticles(ds,2600,[60,4,30],0xf0c890,0.09);
// second (pale) planet in sky for CTA "pindah planet"
const PL2=new THREE.Mesh(new THREE.SphereGeometry(60,96,64),new THREE.MeshStandardMaterial({map:ASSET.moon,bumpMap:ASSET.moon,bumpScale:2,color:0xe8d8c8,roughness:1}));PL2.position.set(-500,260,-900);ds.add(PL2);
const chD=chain(ds,camD,{bloom:0.45,aperture:0.00012,focus:8,grade:[1.03,1.0,0.95]});chD.fx.sat.value=0.95;chD.fx.vig.value=0.6;
const walkerY=(x,z)=>duneH(x,z);

// ================= ISS in orbit =================
const ss=new THREE.Scene();ss.background=new THREE.Color(0x000000);stars(ss,6000,1500,1.2);const camS=new THREE.PerspectiveCamera(34,W/H,0.1,6000);ss.environment=ENV;
const EB=realEarth();EB.scale.setScalar(637);EB.position.set(0,-680,0);ss.add(EB);const sSunD=V3(0.8,0.35,-0.5).normalize();const sSun=new THREE.DirectionalLight(0xffffff,1.5);sSun.position.copy(sSunD.clone().multiplyScalar(100));ss.add(sSun);ss.add(new THREE.AmbientLight(0x2a3444,0.35));EB.userData.setSun(sSunD);
const foil=ctex(1024,512,(g,w,h)=>{g.fillStyle='#e9e7e2';g.fillRect(0,0,w,h);for(let i=0;i<w;i+=64){g.fillStyle='rgba(120,120,120,0.35)';g.fillRect(i,0,3,h);}for(let j=0;j<h;j+=64){g.fillStyle='rgba(120,120,120,0.25)';g.fillRect(0,j,w,2);}
 for(let i=0;i<4000;i++){g.fillStyle=`rgba(${rnd()>0.5?255:90},${rnd()>0.5?255:90},${rnd()>0.5?250:90},0.08)`;g.fillRect(rnd()*w,rnd()*h,3+rnd()*10,2+rnd()*6);}});
const cells=ctex(512,2048,(g,w,h)=>{g.fillStyle='#0d1a3a';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=32)for(let x=0;x<w;x+=32){const v=20+rnd()*25;g.fillStyle=`rgb(${v},${v+18},${v+70})`;g.fillRect(x+2,y+2,28,28);}g.strokeStyle='#b08a3a';g.lineWidth=10;g.strokeRect(0,0,w,h);for(let y=0;y<h;y+=256){g.fillStyle='#a07a30';g.fillRect(0,y,w,6);}});
function station(){const g=new THREE.Group();const met=PM(0xb8bcc4,0.35,0.85);const wht=new THREE.MeshStandardMaterial({map:foil,color:0x9a9a98,roughness:0.55,metalness:0.25,envMapIntensity:0.5});
 const truss=new THREE.Mesh(new THREE.BoxGeometry(22,0.5,0.5,22,1,1),met);g.add(truss);
 for(let x=-10;x<=10;x+=1){const r=new THREE.Mesh(new THREE.BoxGeometry(0.06,0.7,0.7),PM(0x9aa0a8,0.4,0.9));r.position.x=x;g.add(r);}
 const mod=(len,r,pos,rot)=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(r,r,len,40,1),wht);m.position.copy(pos);m.rotation.set(...rot);g.add(m);const c1=new THREE.Mesh(new THREE.SphereGeometry(r,32,16,0,6.283,0,1.57),wht);return m;};
 mod(7,0.55,V3(0,0,1.8),[Math.PI/2,0,0]);mod(5,0.5,V3(0,0,-2.6),[Math.PI/2,0,0]);mod(3,0.5,V3(-1.8,0,1.2),[0,0,Math.PI/2]);mod(3,0.5,V3(1.8,0,2.4),[0,0,Math.PI/2]);mod(2.4,0.6,V3(0,0,5.6),[Math.PI/2,0,0]);
 const arrM=new THREE.MeshStandardMaterial({map:cells,roughness:0.3,metalness:0.6,side:THREE.DoubleSide,envMapIntensity:1.4});const arrays=[];
 for(const x of [-10,-7.6,7.6,10])for(const s of [-1,1]){const a=new THREE.Mesh(new THREE.PlaneGeometry(1.1,8.5),arrM);a.position.set(x,0,s*4.6);a.rotation.x=-Math.PI/2;g.add(a);arrays.push(a);const m=new THREE.Mesh(new THREE.CylinderGeometry(0.05,0.05,9,8),met);m.position.copy(a.position);m.rotation.x=Math.PI/2;g.add(m);}
 const gold=new THREE.MeshStandardMaterial({color:0xc9a040,roughness:0.35,metalness:0.9,envMapIntensity:1.2});for(let i=0;i<6;i++){const b=new THREE.Mesh(new THREE.BoxGeometry(0.6+rnd()*0.6,0.5,0.6),gold);b.position.set((rnd()-0.5)*5,0.55,(rnd()-0.5)*8);g.add(b);}
 mod(2.2,0.42,V3(0,1.2,-1),[0,0,0]);mod(1.6,0.35,V3(0,-1.1,3),[0,0,0]);
 for(const x of [-3.5,3.5]){const rd=new THREE.Mesh(new THREE.BoxGeometry(0.05,1.4,5),PM(0xf2f2f0,0.4,0.1));rd.position.set(x,-1.1,0);g.add(rd);}
 g.userData.arrays=arrays;shadowOn(g);return g;}
const ISS=station();ss.add(ISS);
const chS=chain(ss,camS,{bloom:0.3,grade:[1,1,1.02]});chS.fx.vig.value=0.55;

// ================= WATER BLOB (98%) =================
const ws=new THREE.Scene();const camW=new THREE.PerspectiveCamera(30,W/H,0.05,500);ws.environment=ENV;ws.background=new THREE.Color(0x070b14);
const wIn=ctex(1024,2048,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'#15203a');q.addColorStop(0.5,'#2a3c5e');q.addColorStop(1,'#0c1222');g.fillStyle=q;g.fillRect(0,0,w,h);
 for(let i=0;i<40;i++){g.fillStyle=`rgba(${rnd()>0.6?'255,190,90':'140,200,255'},${0.25+rnd()*0.4})`;g.beginPath();g.arc(rnd()*w,rnd()*h,4+rnd()*10,0,7);g.fill();}
 g.strokeStyle='rgba(200,210,230,0.25)';g.lineWidth=6;for(let i=0;i<10;i++){g.strokeRect(rnd()*w*0.8,rnd()*h*0.8,80+rnd()*240,60+rnd()*200);}});
const WBG=new THREE.Mesh(new THREE.PlaneGeometry(40,72),new THREE.MeshBasicMaterial({map:wIn}));WBG.position.z=-18;ws.add(WBG);
const wKey=new THREE.DirectionalLight(0xffffff,2.2);wKey.position.set(3,4,5);ws.add(wKey);const wRim=new THREE.DirectionalLight(0x7fc0ff,2.5);wRim.position.set(-4,2,-4);ws.add(wRim);ws.add(new THREE.AmbientLight(0x404a60,0.4));
const BLOBG=new THREE.IcosahedronGeometry(1,40);const BLOB0=BLOBG.attributes.position.array.slice();
const wMat=new THREE.MeshPhysicalMaterial({color:0xffffff,transmission:1,roughness:0.02,ior:1.33,thickness:1.6,envMapIntensity:1.3,attenuationColor:new THREE.Color(0x8fd0ff),attenuationDistance:2.5,specularIntensity:1,clearcoat:1,clearcoatRoughness:0.02});
const BLOB=new THREE.Mesh(BLOBG,wMat);ws.add(BLOB);
const DROPS=[];for(let i=0;i<3;i++){const d=new THREE.Mesh(new THREE.IcosahedronGeometry(0.28,12),wMat);ws.add(d);DROPS.push(d);}
const DRCOL=[0xffe08a,0xf0d040,0xcfe8ff];
const chW=chain(ws,camW,{bloom:0.5,aperture:0.0002,focus:7,grade:[1,1,1.03]});chW.fx.vig.value=0.6;
function blobUpd(t,amp){const p=BLOBG.attributes.position;for(let i=0;i<p.count;i++){const x=BLOB0[i*3],y=BLOB0[i*3+1],z=BLOB0[i*3+2];const k=1+amp*(0.07*Math.sin(x*3+t*2.1)+0.05*Math.sin(y*4-t*2.7)+0.04*Math.sin(z*5+t*3.3));p.setXYZ(i,x*k,y*k*0.97,z*k);}p.needsUpdate=true;BLOBG.computeVertexNormals();}

// ================= GREEN SAHARA → DESERT =================
const hs=new THREE.Scene();const camH=new THREE.PerspectiveCamera(32,W/H,0.1,3000);hs.fog=new THREE.FogExp2(0xbcc8c8,0.0016);
const hSunD=V3(0.6,0.5,-0.6).normalize();const HSKY=new THREE.Mesh(new THREE.SphereGeometry(1800,64,32),skyMat(0x5a86c0,0xd8e0e0,hSunD,0xfff0d0,0.6));hs.add(HSKY);
const hHemi=new THREE.HemisphereLight(0xcfe0ff,0x5a5030,0.8);hs.add(hHemi);const hSun=sunLight(hs,0xfff0d8,2.6,hSunD.clone().multiplyScalar(150),60);hSun.shadow.mapSize.set(2048,2048);
const grassCol=ctex(1024,1024,(g,w,h)=>{g.fillStyle='#5d7a36';g.fillRect(0,0,w,h);for(let i=0;i<70000;i++){const v=rnd();g.fillStyle=v>0.5?`rgba(150,170,70,${0.08+rnd()*0.1})`:`rgba(40,60,20,${0.08+rnd()*0.12})`;g.fillRect(rnd()*w,rnd()*h,1+rnd()*2,2+rnd()*4);}
 for(let i=0;i<200;i++){g.fillStyle=`rgba(${rnd()>0.5?'170,160,90':'60,80,30'},0.07)`;g.beginPath();g.ellipse(rnd()*w,rnd()*h,40+rnd()*120,20+rnd()*60,rnd()*3,0,7);g.fill();}},[60,60]);
const patch=ctex(512,512,(g,w,h)=>{const id=g.createImageData(w,h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const v=Math.floor((fbmJ(x*0.012,3,y*0.012,5)*0.5+0.5)*255);const o=(y*w+x)*4;id.data[o]=id.data[o+1]=id.data[o+2]=v;id.data[o+3]=255;}g.putImageData(id,0,0);},[6,6]);patch.colorSpace=THREE.NoColorSpace;
const GREEN={value:1};const LAKE_C=V3(0,0,-60);
const hillH=(x,z)=>{const d=Math.hypot(x-LAKE_C.x,(z-LAKE_C.z)*1.4);const bowl=-9*Math.exp(-d*d/(70*70));return fbmJ(x*0.006,7,z*0.006,4)*16+ridgeJ(x*0.004,z*0.004,4)*10+bowl+fbmJ(x*0.05,2,z*0.05,2)*0.8;};
const hMat=new THREE.MeshStandardMaterial({color:0xffffff,map:grassCol,bumpMap:ripB,bumpScale:0.8,roughness:0.95});
hMat.onBeforeCompile=sh=>{sh.uniforms.gr=GREEN;sh.uniforms.sandM={value:sandCol};sh.uniforms.pm={value:patch};sh.fragmentShader='uniform float gr;uniform sampler2D sandM,pm;\n'+sh.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
 float pn=texture2D(pm,vMapUv*0.1).r;float k=smoothstep(pn-0.12,pn+0.12,gr*1.2-0.1);vec3 sd=texture2D(sandM,vMapUv).rgb;diffuseColor.rgb=mix(sd,diffuseColor.rgb,k);`);};
sandCol.wrapS=sandCol.wrapT=THREE.RepeatWrapping;
const HILLS=terrain(1600,260,hillH,hMat);hs.add(HILLS);
const LAKE=new THREE.Mesh(new THREE.CircleGeometry(80,96),new THREE.MeshPhysicalMaterial({color:0x2a5a6a,roughness:0.08,metalness:0.1,normalMap:ASSET.water,normalScale:new THREE.Vector2(0.4,0.4),transparent:true,opacity:0.92,envMapIntensity:1}));
LAKE.rotation.x=-Math.PI/2;LAKE.scale.set(1,0.72,1);LAKE.position.set(LAKE_C.x,-3.5,LAKE_C.z);ASSET.water.wrapS=ASSET.water.wrapT=THREE.RepeatWrapping;ASSET.water.repeat.set(8,8);hs.add(LAKE);hs.environment=ENV;
// acacia trees (instanced trunk + canopy)
const TREES=[];{const bark=new THREE.MeshStandardMaterial({color:0x4a3a2a,roughness:0.95});const leaf=new THREE.MeshStandardMaterial({color:0x3b5522,roughness:0.9,map:grassCol});
 for(let i=0;i<70;i++){const a=rnd()*6.283,r=60+rnd()*260;const x=LAKE_C.x+Math.cos(a)*r,z=LAKE_C.z+Math.sin(a)*r*0.8;if(z>40||Math.hypot(x+22,z+30)<30||Math.hypot(x+40,z-20)<30)continue;const g=new THREE.Group();
  const tr=new THREE.Mesh(new THREE.CylinderGeometry(0.25,0.45,5,8),bark);tr.position.y=2.5;tr.rotation.z=(rnd()-0.5)*0.3;g.add(tr);
  for(let k=0;k<9;k++){const geo=new THREE.IcosahedronGeometry(1.2+rnd()*0.8,4);const pp=geo.attributes.position;for(let j=0;j<pp.count;j++){const f=0.92+rnd()*0.12;pp.setXYZ(j,pp.getX(j)*f,pp.getY(j)*f,pp.getZ(j)*f);}geo.computeVertexNormals();const c=new THREE.Mesh(geo,leaf);c.scale.set(1.5,0.45,1.5);c.position.set((rnd()-0.5)*4.5,5.0+rnd()*0.9,(rnd()-0.5)*4.5);g.add(c);}
  for(let k=0;k<3;k++){const b=new THREE.Mesh(new THREE.CylinderGeometry(0.08,0.16,3,6),bark);b.position.set((rnd()-0.5)*1.5,4.4,(rnd()-0.5)*1.5);b.rotation.set((rnd()-0.5)*1.2,0,(rnd()-0.5)*1.2);g.add(b);}
  g.position.set(x,hillH(x,z)-0.3,z);g.scale.setScalar(1.3+rnd()*0.8);g.userData.th=rnd();shadowOn(g);hs.add(g);TREES.push(g);}}
// hippos: only head tops above water (eyes, ears, nostrils)
const HIPPO=[];{const hm=new THREE.MeshPhysicalMaterial({color:0x4a4044,roughness:0.35,clearcoat:0.6,clearcoatRoughness:0.3});const pk=new THREE.MeshPhysicalMaterial({color:0x6a4a48,roughness:0.4});
 for(let i=0;i<4;i++){const g=new THREE.Group();const head=new THREE.Mesh(new THREE.SphereGeometry(1,32,24),hm);head.scale.set(1.1,0.55,1.6);g.add(head);const sn=new THREE.Mesh(new THREE.SphereGeometry(0.8,32,24),hm);sn.scale.set(1.25,0.55,0.8);sn.position.set(0,0.05,1.5);g.add(sn);
  for(const s of [-1,1]){const e=new THREE.Mesh(new THREE.SphereGeometry(0.28,16,12),hm);e.position.set(s*0.55,0.45,0.2);g.add(e);const ey=new THREE.Mesh(new THREE.SphereGeometry(0.1,12,8),PM(0x111111,0.1));ey.position.set(s*0.62,0.55,0.38);g.add(ey);
   const ear=new THREE.Mesh(new THREE.SphereGeometry(0.16,12,8),pk);ear.scale.set(0.8,1.4,0.5);ear.position.set(s*0.6,0.62,-0.35);g.add(ear);const n=new THREE.Mesh(new THREE.SphereGeometry(0.1,10,8),PM(0x2a2020,0.5));n.position.set(s*0.3,0.42,1.95);g.add(n);}
  g.position.set(LAKE_C.x-20+i*12,-3.75,LAKE_C.z+10-(i%2)*14);g.rotation.y=0.6+i*0.7;g.scale.setScalar(1.3);g.userData.ph=rnd()*6;hs.add(g);HIPPO.push(g);}}
const HDUST=sandParticles(hs,2000,[120,6,80],0xe8c890,0.12);
const chH=chain(hs,camH,{bloom:0.4,aperture:0.00006,focus:60,grade:[1.0,1.0,0.98]});chH.fx.vig.value=0.55;

// ================= RENDER =================
const CUTS=[S[1],S[2],S[3],S[4],CTA];
window.renderFrame=function(t){let svg='';labs=[];let capY=1440;const yonsOn=t<S[1]-0.2||t>=CUP0;if(yonsOn)capY=930;
 const L=(x,y,txt,a,o={})=>labs.push(Object.assign({x,y,t:txt,a},o));let flash=0,zb=0,ch,fcol=[1,1,1];
 const mode=t<S[1]?'earth':t<S[2]?'desert':t<S[3]?'iss':t<S[4]?'water':t<CTA?'sahara':'cta';R.toneMappingExposure=1.0;
 const mbv=whip(t,CUTS,[1,0.25],0.2,0.075);
 if(mode==='earth'){ch=chE;const T1=S[1];
  DES.value=sm((t-tGur+0.3)/(tDune-tGur+0.6));EA.rotation.y=-1.2+t*0.18;EA.userData.cl.rotation.y=-1.2+t*0.2;EA.userData.cl.material.opacity=0.9*(1-DES.value*0.85);EA.userData.night.material.uniforms.k.value=1-DES.value;
  rig(camE,[[0,[0.6,0.9,9.5],[0,0,0],30,0.1],[1.4,[1.4,0.5,5.2],[0,0.05,0],30,0.04],[tDune,[1.6,0.25,3.4],[0,0.1,0],28,-0.02],[T1+0.3,[0.9,0.6,2.3],[0,0.3,0],26,-0.08]],t,0.01);
  SANDRING.material.opacity=DES.value*0.25;
  L(540,230,'BUMI',fin(t,0.2,tGur-0.1),{c:1});if(t>=tGur-0.2){L(540,230,'PLANET GURUN?',fin(t,tGur-0.15,T1+0.1),{c:1});}
  flash=t<0.3?0.5*(1-t/0.3):0;
 } else if(mode==='desert'||mode==='cta'){ch=chD;const cta=mode==='cta';
  const T0=cta?CTA:S[1],T1=cta?T_END:S[2];const u=(t-T0)/(T1-T0);
  const wx=cta?-2:-14+(t-T0)*1.35,wz=0;WALK.position.set(wx,walkerY(wx,wz),wz);WALK.rotation.y=cta?0.4:Math.PI/2;WALK.userData.P.set(cta?'idle':'walk');WALK.userData.P.update(t);
  const w2x=wx-2.2;WALK2.visible=!cta;WALK2.position.set(w2x,walkerY(w2x,1.6),1.6);WALK2.rotation.y=Math.PI/2;WALK2.userData.P.update(t+0.4);
  DSP.upd(t,wx,0);PL2.visible=cta;
  if(!cta){const by=WALK.position.y;const k=[[T0,[wx-5,by+0.8,8],[wx,by+1.1,0],34,0.02],[T0+1.6,[wx-7,by+1.8,6],[wx+0.5,by+1.2,0],34,0],[tKer-0.2,[wx+3,by+1.6,3.5],[wx,by+1.3,0],30,-0.02],[T1,[wx+8,by+12,20],[wx,by+0.5,-3],40,0.03]];
   rig(camD,k,t,0.03,1);dSun.position.copy(dSunD.clone().multiplyScalar(120)).add(V3(wx,0,0));dSun.target.position.set(wx,0,0);dSun.target.updateMatrixWorld();
   L(540,230,'ARRAKIS',fin(t,T0+0.05,tKer-0.2),{c:1});L(540,320,'planet gurun di film Dune',fin(t,T0+0.4,tKer-0.2));
   if(t>=tKer-0.3){const hp=proj(WALK.position.clone().add(V3(0,1.3,0)),camD);L(clamp(hp.x+120,80,640),clamp(hp.y-360,380,900),'baju daur ulang',fin(t,tKer-0.2,T1+0.1),{b:'KERINGAT → AIR',lx:hp.x,ly:hp.y,c:'#9fd8ff'});}
   ACC(t,'stillsuit',tKer+0.4,T1-0.05,1250);
  } else {const by=WALK.position.y;const k=[[T0,[4,by+1.6,9],[-2,by+1.6,0],34,0],[T1,[-5,by+2.2,8],[-2,by+2.2,0],36,0.02]];rig(camD,k,t,0.02,2);dSun.target.position.set(0,0,0);dSun.target.updateMatrixWorld();
   L(540,230,'MENURUTMU…',sm((t-CTA-0.1)/0.4),{c:1});if(t>=CTA+0.3){L(540,470,'<span>A</span>air daur ulang',sm((t-CTA-0.3)/0.4));L(540,600,'<span>B</span>pindah planet',sm((t-CTA-0.9)/0.4));}}
  {const gy=duneH(camD.position.x,camD.position.z)+1.2;if(camD.position.y<gy){camD.position.y=gy;camD.updateMatrixWorld();}}chD.bok.uniforms.focus.value=camD.position.distanceTo(WALK.position);
 } else if(mode==='iss'){ch=chS;const T0=S[2],T1=S[3];
  ISS.rotation.set(0.15,t*0.05,0.05);ISS.userData.arrays.forEach(a=>a.rotation.y=Math.sin(t*0.1)*0.2);EB.rotation.y=t*0.01;
  rig(camS,[[T0,[44,14,40],[0,-2,0],34,0.1],[T0+1.8,[24,5,26],[0,-1,0],34,0.02],[tAst,[-10,6,22],[0,0,1],32,-0.06],[T1+0.2,[-18,3,12],[0,0,2],30,-0.12]],t,0.02,3);
  L(540,230,'BUKAN FIKSI',fin(t,T0+0.05,tLuar-0.1),{c:1});if(t>=tLuar-0.2)L(540,230,'STASIUN LUAR ANGKASA',fin(t,tLuar-0.1,T1+0.1),{c:1});
  if(t>=tAst-0.1){const ip=proj(V3(0,0.6,2),camS);L(clamp(ip.x-380,60,600),clamp(ip.y+240,500,1150),'± 400 km di atas Bumi',fin(t,tAst,T1+0.1),{b:'ISS',lx:ip.x,ly:ip.y,c:'#bcd4ff'});}
  if(t>=tUrin-0.6)L(540,320,'minum keringat & urin daur ulang',fin(t,tUrin-0.5,T1+0.1));
  flash=t<T0+0.25?0.35*(1-(t-T0)/0.25):0;
 } else if(mode==='water'){ch=chW;const T0=S[3],T1=S[4];const u=sm((t-T0)/(T1-T0));
  const merge=sm((t-T0-0.2)/1.4);blobUpd(t,0.5+0.5*(1-merge));BLOB.scale.setScalar(lerp(0.5,0.85,eo((t-T0)/1.8)));BLOB.rotation.set(t*0.2,t*0.3,0);
  DROPS.forEach((d,i)=>{const a=i*2.094+t*0.9;const r=lerp(3.2,0.2,merge);d.position.set(Math.cos(a)*r,Math.sin(a)*r*0.6+0.2,Math.sin(a)*0.6);d.scale.setScalar(Math.max(0.001,1-merge));d.visible=merge<0.99;});
  rig(camW,[[T0,[0.0,0.4,9.5],[0,0,0],30,0.06],[T1+0.2,[1.6,0.2,6.6],[0,0,0],28,-0.05]],t,0.015,4);chW.bok.uniforms.focus.value=camW.position.length();
  const pct=t<tSem?0:lerp(0,98,eo((t-tSem)/(tPer+0.3-tSem)));const cp=proj(V3(0,0,0),camW);const rr=330,ang=pct/100*Math.PI*2;
  const a=fin(t,tSem-0.3,T1+0.1);svg+=`<g opacity="${a.toFixed(2)}"><circle cx="${cp.x}" cy="${cp.y}" r="${rr}" fill="none" stroke="#E8DCC0" stroke-opacity="0.18" stroke-width="10"/><path d="M ${cp.x} ${cp.y-rr} A ${rr} ${rr} 0 ${ang>Math.PI?1:0} 1 ${(cp.x+Math.sin(ang)*rr).toFixed(1)} ${(cp.y-Math.cos(ang)*rr).toFixed(1)}" fill="none" stroke="#9fd8ff" stroke-width="12" stroke-linecap="round"/></g>`;
  L(540,230,'AIR DIPULIHKAN',fin(t,T0+0.05,T1+0.1),{c:1});if(t>=tSem-0.3)L(cp.x,cp.y-rr-70,'± '+Math.round(pct)+'%',a,{c:1});
  if(merge<0.9){['keringat','urin','uap napas'].forEach((w,i)=>{const p=proj(DROPS[i].position,camW);L(p.x,p.y-80,w,(1-merge)*sm((t-T0)/0.3));});}
 } else {ch=chH;const T0=S[4],T1=CTA;const u=(t-T0)/(T1-T0);
  const g=t<tHij?1:1-sm((t-tLima)/(CTA-0.4-tLima));GREEN.value=g;LAKE.position.y=lerp(-12,-3.5,g);LAKE.scale.set(lerp(0.2,1,g),lerp(0.15,0.72,g),1);LAKE.visible=g>0.03;
  ASSET.water.offset.set(t*0.01,t*0.006);TREES.forEach(tr=>{const k=sm((g-tr.userData.th*0.6)/0.3);tr.scale.setScalar(Math.max(0.001,k*1.6));});
  HIPPO.forEach(h=>{h.visible=g>0.4&&t>=tDan;h.position.y=-3.8+Math.sin(t*1.5+h.userData.ph)*0.08+(1-sm((g-0.4)/0.3))*-2;});
  hs.fog.color.setRGB(lerp(0.85,0.74,g),lerp(0.66,0.78,g),lerp(0.45,0.78,g));hs.fog.density=lerp(0.004,0.0016,g);hHemi.color.setRGB(lerp(1,0.81,g),lerp(0.85,0.88,g),lerp(0.7,1,g));
  HDUST.m.material.opacity=0.6*(1-g);HDUST.upd(t,camH.position.x,camH.position.z-30);
  rig(camH,[[T0,[-90,55,80],[0,-4,-60],34,0.05],[tDan,[-40,22,20],[0,-3,-60],32,0.02],[tKuda+0.3,[-22,5,-30],[-6,-3.6,-52],28,-0.03],[tLima,[10,8,-10],[0,-3,-60],32,-0.04],[T1+0.3,[60,30,30],[0,0,-80],36,0.06]],t,0.03,5);
  {const gy=hillH(camH.position.x,camH.position.z)+3;if(camH.position.y<gy)camH.position.y=gy;}chH.bok.uniforms.focus.value=camH.position.distanceTo(LAKE_C);
  L(540,230,'SAHARA',fin(t,T0+0.05,T1+0.1),{c:1});
  const yr=t<tLima?'± 10.000 TAHUN LALU':(t<tLalu+0.5?'± 5.000 TAHUN LALU':'SEKARANG');L(540,320,yr,fin(t,tSah,T1+0.1),{c:'#F2D9A6'});
  if(t>=tKuda-0.2&&g>0.5){const hp=proj(HIPPO[1].position,camH);L(clamp(hp.x+60,60,640),clamp(hp.y-300,420,1000),'di tengah Sahara',fin(t,tKuda-0.1,tLima),{b:'KUDA NIL',lx:hp.x,ly:hp.y,c:'#9fd8ff'});}
  ACC(t,'hijau…',tHij+0.1,tKuda-0.2,1250);
 }
 for(const c of [camE,camD,camS,camW,camH])c.updateMatrixWorld();
 document.getElementById('ov').innerHTML=svg;
 ch.fx.gt.value=t;ch.fx.flash.value=(Math.min(flash,0.9))*0.45;ch.fx.fcol.value.set(...fcol);ch.fx.zb.value=zb;ch.fx.mb.value.set(mbv[0],mbv[1]);ch.fx.fade.value=t>T_END-0.5?sm((t-(T_END-0.5))/0.45):0;
 caption(t,capY);labels(labs);ch.render();return true;};
window._TH={camE,chE,camD,chD,camS,chS,camW,chW,camH,chH};if(location.hash=='#clean'){for(const id of ['cap','labels','ov','hov','tag'])document.getElementById(id).style.visibility='hidden';}window.ready=true;
