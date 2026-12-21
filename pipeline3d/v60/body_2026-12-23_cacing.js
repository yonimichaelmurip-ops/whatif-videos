// ===== 23 Des (EP #53): Bagaimana jika cacing pasir raksasa dari Dune benar-benar ada? — 60 fps, kamera dinamis =====
await loadReal(['michelle','water']);
ASSET.soldier=await loadG('assets/Soldier.glb');
const CTA=S[S.length-1];const WT=TJ.groups;
const fin=(t,a,b,f=0.3)=>sm((t-a)/f)*(1-sm((t-b+f)/f));
let labs=[];const CUP0=CTA-3.6;
const ACC=(t,w,a0,a1,y=700)=>{if(t>=a0&&t<a1)labs.push({kind:'acc',x:540,y,t:w,a:fin(t,a0,a1,0.35)});};
const wT=(s,after=0)=>{for(const g of WT)for(const x of g.w)if(x.t>=after&&x.w.startsWith(s))return x.t;return null;};
const tRak=wT('raksasa'),tAda=wT('ada?'),tRat=wT('ratusan'),tMen=wT('menelan'),tPab=wT('pabrik'),tHuk=wT('hukum'),tKub=wT('kubus'),tSep=wT('sepuluh'),tKek=wT('kekuatan'),tSer=wT('seratus'),tBer=wT('beratnya',tSer),tSrb=wT('seribu'),
 tRem=wT('remuk'),tSen=wT('sendiri'),tGip=wT('Gippsland'),tTig=wT('dua',tGip),tPau=wT('Paus'),tTer=wT('terbesar'),tAir=wT('air',tPau),tMun=wT('mungkin'),tMus=wT('mustahil');
const nfmt=n=>Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.');

// ---------- desert (shared with EP #52) ----------
const sandCol=ctex(1024,1024,(g,w,h)=>{g.fillStyle='#c98f55';g.fillRect(0,0,w,h);for(let i=0;i<60000;i++){const v=rnd();g.fillStyle=v>0.5?`rgba(255,226,180,${0.05+rnd()*0.1})`:`rgba(120,70,30,${0.05+rnd()*0.1})`;g.fillRect(rnd()*w,rnd()*h,1+rnd()*2,1+rnd()*2);}
 for(let i=0;i<300;i++){g.fillStyle=`rgba(${rnd()>0.5?'235,190,130':'150,95,50'},0.05)`;g.beginPath();g.ellipse(rnd()*w,rnd()*h,30+rnd()*120,10+rnd()*50,rnd()*3,0,7);g.fill();}},[90,90]);
const ripB=ctex(1024,1024,(g,w,h)=>{g.fillStyle='#808080';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=2){for(let x=0;x<w;x+=4){const ph=Math.sin((y+Math.sin(x*0.012)*26+Math.sin(x*0.031)*9)*0.21);const v=Math.floor(128+ph*70+(rnd()-0.5)*30);g.fillStyle=`rgb(${v},${v},${v})`;g.fillRect(x,y,4,2);}}},[90,90]);ripB.colorSpace=THREE.NoColorSpace;
const duneH=(x,z)=>{const wx=x+fbmJ(x*0.004,2,z*0.004,3)*90;const r=1-Math.abs(Math.sin(wx*0.012+z*0.003));const h=Math.pow(r,1.8)*34*(0.8+0.4*fbmJ(x*0.002,5,z*0.002,2))+fbmJ(x*0.015,1,z*0.015,3)*3-8;
 const d=Math.hypot(x,z);return lerp(-6+fbmJ(x*0.02,1,z*0.02,2)*1.2,h,smoothstepJ(60,180,d));};
function terrain(size,seg,hf,mat){const g=new THREE.PlaneGeometry(size,size,seg,seg);g.rotateX(-Math.PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,hf(p.getX(i),p.getZ(i)));g.computeVertexNormals();const m=new THREE.Mesh(g,mat);m.receiveShadow=true;return m;}
ASSET.soldier.animations.forEach(c=>{c.tracks=c.tracks.filter(k=>!k.name.endsWith('.position'));});

// ---------- worm builder (deformable segmented tube) ----------
function wormSkin(base,ring,dark){const map=ctex(1024,2048,(g,w,h)=>{g.fillStyle=base;g.fillRect(0,0,w,h);
  for(let i=0;i<90000;i++){const v=rnd();g.fillStyle=v>0.5?`rgba(255,240,220,${0.04+rnd()*0.08})`:`rgba(40,25,15,${0.05+rnd()*0.1})`;g.fillRect(rnd()*w,rnd()*h,1+rnd()*3,1+rnd()*3);}
  for(let y=0;y<h;y+=32){g.fillStyle=ring;g.fillRect(0,y,w,5+rnd()*3);g.fillStyle='rgba(255,240,220,0.08)';g.fillRect(0,y+8,w,3);}
  for(let i=0;i<1500;i++){g.strokeStyle=dark;g.lineWidth=1+rnd()*2;g.beginPath();const x=rnd()*w,y=rnd()*h;g.moveTo(x,y);g.lineTo(x+(rnd()-0.5)*30,y+(rnd()-0.5)*12);g.stroke();}});
 const bump=ctex(1024,2048,(g,w,h)=>{g.fillStyle='#808080';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=32){const q=g.createLinearGradient(0,y,0,y+32);q.addColorStop(0,'#202020');q.addColorStop(0.25,'#b0b0b0');q.addColorStop(0.75,'#909090');q.addColorStop(1,'#303030');g.fillStyle=q;g.fillRect(0,y,w,32);}
  for(let i=0;i<60000;i++){const v=rnd()>0.5?220:40;g.fillStyle=`rgba(${v},${v},${v},0.12)`;g.fillRect(rnd()*w,rnd()*h,2,2);}});bump.colorSpace=THREE.NoColorSpace;return {map,bump};}
function makeWorm(len,rad,{base='#8a7258',ring='rgba(50,35,25,0.55)',dark='rgba(30,20,12,0.35)',rough=0.85,clear=0,rep=40,taper=0.45,teeth=true,head=1}={}){
 const RS=48,LS=260;const geo=new THREE.CylinderGeometry(1,1,1,RS,LS,true);const p=geo.attributes.position;const N=p.count;const SA=new Float32Array(N*2);
 for(let i=0;i<N;i++){SA[i*2]=p.getY(i)+0.5;SA[i*2+1]=Math.atan2(p.getZ(i),p.getX(i));}
 const sk=wormSkin(base,ring,dark);sk.map.wrapS=sk.map.wrapT=sk.bump.wrapS=sk.bump.wrapT=THREE.RepeatWrapping;sk.map.repeat.set(2,rep);sk.bump.repeat.set(2,rep);
 const mat=new THREE.MeshPhysicalMaterial({map:sk.map,bumpMap:sk.bump,bumpScale:rad*0.6,roughness:rough,clearcoat:clear,clearcoatRoughness:0.25,side:THREE.DoubleSide,sheen:0.3});
 const mesh=new THREE.Mesh(geo,mat);mesh.castShadow=true;mesh.receiveShadow=true;mesh.frustumCulled=false;
 const HG=new THREE.Group();// mouth: throat + teeth rings
 if(teeth){const thr=new THREE.Mesh(new THREE.CircleGeometry(rad*0.95,48),new THREE.MeshStandardMaterial({color:0x1a0504,roughness:0.8,emissive:0x0c0202}));thr.position.z=-rad*0.6;HG.add(thr);
  const tm=new THREE.MeshPhysicalMaterial({color:0xe8dcc0,roughness:0.3,clearcoat:0.8});for(let r=0;r<4;r++){const n=34-r*5,rr=rad*(0.9-r*0.17);for(let k=0;k<n;k++){const a=k/n*6.283+r*0.3;const c=new THREE.Mesh(new THREE.ConeGeometry(rad*0.05,rad*0.32,8),tm);c.position.set(Math.cos(a)*rr,Math.sin(a)*rr,-r*rad*0.35);c.lookAt(0,0,-r*rad*0.35-rad*0.6);c.rotateX(Math.PI/2);HG.add(c);}}}
 const W={mesh,head:HG,len,rad,set(spine,t=0,squash=0){const P=[],T=[];const n=80;for(let k=0;k<=n;k++){P.push(spine(k/n));}
   for(let k=0;k<=n;k++){const a=P[Math.max(0,k-1)],b=P[Math.min(n,k+1)];T.push(b.clone().sub(a).normalize());}
   // parallel transport frames
   const Nn=[],Bn=[];let nv=new THREE.Vector3(0,1,0);if(Math.abs(T[0].y)>0.9)nv.set(1,0,0);nv.sub(T[0].clone().multiplyScalar(nv.dot(T[0]))).normalize();
   for(let k=0;k<=n;k++){if(k>0){nv.sub(T[k].clone().multiplyScalar(nv.dot(T[k]))).normalize();}Nn.push(nv.clone());Bn.push(new THREE.Vector3().crossVectors(T[k],nv));}
   for(let i=0;i<N;i++){const s=SA[i*2],a=SA[i*2+1];const f=s*n,k=Math.min(n-1,Math.floor(f)),u=f-k;
    const c=P[k].clone().lerp(P[k+1],u),nn=Nn[k].clone().lerp(Nn[k+1],u),bb=Bn[k].clone().lerp(Bn[k+1],u);
    let r=rad*(taper+(1-taper)*smoothstepJ(0,0.35,s))*(1+0.035*Math.sin(s*len*1.6));if(head)r*=1+0.08*smoothstepJ(0.9,1,s);r*=1+squash*0.25*Math.sin(s*40+a);
    p.setXYZ(i,c.x+(nn.x*Math.cos(a)+bb.x*Math.sin(a))*r,c.y+(nn.y*Math.cos(a)+bb.y*Math.sin(a))*r,c.z+(nn.z*Math.cos(a)+bb.z*Math.sin(a))*r);}
   p.needsUpdate=true;geo.computeVertexNormals();
   HG.position.copy(P[n]);const fw=T[n].clone();HG.quaternion.setFromRotationMatrix(new THREE.Matrix4().lookAt(V3(0,0,0),fw.clone(),Nn[n]));return {P,T};}};
 return W;}
function sandFall(sc,N,col=0xd9a873){const P=new Float32Array(N*3);const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(P,3));const Sd=[];for(let i=0;i<N;i++)Sd.push([rnd(),rnd(),rnd(),rnd()]);
 const m=new THREE.Points(g,new THREE.PointsMaterial({color:col,size:0.9,map:GW,transparent:true,opacity:0.8,depthWrite:false}));sc.add(m);return {m,P,Sd,g,N};}

// ================= DESERT WORM (hook, collapse, CTA) =================
const ds=new THREE.Scene();const camD=new THREE.PerspectiveCamera(34,W/H,0.5,6000);ds.fog=new THREE.FogExp2(0xd6a676,0.0016);
const dSunD=V3(-0.55,0.42,0.5).normalize();const DSKY=new THREE.Mesh(new THREE.SphereGeometry(4000,64,32),skyMat(0x6f8fb5,0xf0c08a,dSunD,0xffc070,0.9));ds.add(DSKY);
const dHemi=new THREE.HemisphereLight(0xbcd0f0,0x9a6a3a,0.8);ds.add(dHemi);const dSun=sunLight(ds,0xffd8a8,3.0,dSunD.clone().multiplyScalar(400),180);dSun.shadow.camera.far=1200;dSun.shadow.mapSize.set(2048,2048);
const DUNES=terrain(3000,320,duneH,new THREE.MeshStandardMaterial({map:sandCol,bumpMap:ripB,bumpScale:1.4,roughness:0.92}));ds.add(DUNES);
const WORM=makeWorm(240,9,{rep:34,base:'#7a6248',ring:'rgba(40,26,16,0.7)',dark:'rgba(25,15,8,0.45)'});ds.add(WORM.mesh,WORM.head);
// harvester ("pabrik")
const HARV=new THREE.Group();{const rust=new THREE.MeshStandardMaterial({color:0x7a5a3a,roughness:0.6,metalness:0.7,map:noiseTex([2,2],128,90,90000,true),envMapIntensity:0.6});const dk=PM(0x2a2622,0.7,0.6);
 const b=new THREE.Mesh(new THREE.BoxGeometry(46,16,26),rust);b.position.y=14;HARV.add(b);const top=new THREE.Mesh(new THREE.BoxGeometry(30,8,18),rust);top.position.set(-4,26,0);HARV.add(top);
 for(const s of [-1,1]){const tr=new THREE.Mesh(new THREE.BoxGeometry(50,7,7),dk);tr.position.set(0,3.5,s*12);HARV.add(tr);}
 for(let i=0;i<4;i++){const st=new THREE.Mesh(new THREE.CylinderGeometry(1.4,1.8,14,16),dk);st.position.set(-14+i*8,34,6);HARV.add(st);}
 const arm=new THREE.Mesh(new THREE.BoxGeometry(30,3,3),rust);arm.position.set(30,20,0);arm.rotation.z=-0.4;HARV.add(arm);shadowOn(HARV);}
HARV.position.set(80,-6,-140);HARV.rotation.y=0.5;ds.add(HARV);ds.environment=ENV;
const SF=sandFall(ds,5000);const DUST=sandFall(ds,2500,0xe8c49a);DUST.m.material.size=4;DUST.m.material.opacity=0.35;
const chD=chain(ds,camD,{bloom:0.4,grade:[1.03,1.0,0.95]});chD.fx.sat.value=0.95;chD.fx.vig.value=0.6;
const MAN=realPerson('soldier','idle');MAN.position.set(30,duneH(30,40),40);MAN.scale.setScalar(1);ds.add(MAN);

// ================= SQUARE-CUBE STUDIO =================
const qs=new THREE.Scene();qs.background=new THREE.Color(0x0b0d12);const camQ=new THREE.PerspectiveCamera(34,W/H,0.1,2000);qs.environment=ENV;qs.fog=new THREE.Fog(0x0b0d12,60,200);
qs.add(new THREE.HemisphereLight(0xb0c0e0,0x141414,0.45));const qKey=sunLight(qs,0xfff2e0,2.2,V3(18,30,22),30);
{const fl=new THREE.Mesh(new THREE.PlaneGeometry(400,400),new THREE.MeshPhysicalMaterial({color:0x14171e,roughness:0.35,metalness:0.2,clearcoat:0.6,bumpMap:noiseTex([40,40]),bumpScale:0.2}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;qs.add(fl);
 const gr=new THREE.GridHelper(400,200,0x2a3240,0x1a2028);gr.position.y=0.01;qs.add(gr);}
const cubeMat=new THREE.MeshPhysicalMaterial({color:0xd8b27a,roughness:0.35,metalness:0.1,clearcoat:0.8,transparent:true,opacity:1});
const C1=new THREE.Mesh(new THREE.BoxGeometry(1,1,1),cubeMat);C1.castShadow=true;qs.add(C1);
const CBIG=new THREE.Mesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshPhysicalMaterial({color:0x9fc4ff,roughness:0.1,transmission:0.9,thickness:2,transparent:true,opacity:0.35,depthWrite:false}));qs.add(CBIG);
const CEDGE=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(1,1,1)),new THREE.LineBasicMaterial({color:0xF2D9A6,transparent:true}));qs.add(CEDGE);
const FACE=new THREE.Mesh(new THREE.PlaneGeometry(10,10),new THREE.MeshBasicMaterial({map:ctex(1024,1024,(g,w,h)=>{g.fillStyle='rgba(242,217,166,0.35)';g.fillRect(0,0,w,h);g.strokeStyle='#F2D9A6';g.lineWidth=5;for(let i=0;i<=10;i++){g.beginPath();g.moveTo(i*w/10,0);g.lineTo(i*w/10,h);g.stroke();g.beginPath();g.moveTo(0,i*h/10);g.lineTo(w,i*h/10);g.stroke();}}),transparent:true,opacity:0,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending}));qs.add(FACE);
const MINI=new THREE.InstancedMesh(new THREE.BoxGeometry(0.92,0.92,0.92),new THREE.MeshPhysicalMaterial({color:0xa8875a,roughness:0.5,clearcoat:0.3}),1000);MINI.castShadow=true;MINI.receiveShadow=true;qs.add(MINI);
const MIN0=[];for(let i=0;i<1000;i++){const x=i%10,y=Math.floor(i/100),z=Math.floor(i/10)%10;MIN0.push([x-4.5,y+0.5,z-4.5,rnd()*6.283,20+rnd()*30,(y*100+z*10+x)/1000]);}
const chQ=chain(qs,camQ,{bloom:0.25,aperture:0.00005,focus:30,grade:[1,1,1.03]});chQ.fx.vig.value=0.65;

// ================= GIPPSLAND (soil bank, real earthworm, human for scale) =================
const gs=new THREE.Scene();const camG=new THREE.PerspectiveCamera(32,W/H,0.05,800);gs.background=new THREE.Color(0x8aa0a8);gs.fog=new THREE.FogExp2(0x9ab0b0,0.035);gs.environment=ENV;
gs.add(new THREE.HemisphereLight(0xdfeeff,0x3a2a1a,0.75));const gKey=sunLight(gs,0xfff0d8,2.2,V3(-8,14,10),10);
const soilCol=ctex(1024,1024,(g,w,h)=>{g.fillStyle='#4a3424';g.fillRect(0,0,w,h);for(let i=0;i<90000;i++){const v=rnd();g.fillStyle=v>0.6?`rgba(120,90,60,${0.1+rnd()*0.15})`:`rgba(20,12,8,${0.1+rnd()*0.2})`;g.fillRect(rnd()*w,rnd()*h,1+rnd()*3,1+rnd()*3);}
 for(let i=0;i<500;i++){g.fillStyle=`rgba(${rnd()>0.5?'150,110,60':'90,70,30'},${0.35+rnd()*0.3})`;g.save();g.translate(rnd()*w,rnd()*h);g.rotate(rnd()*6.28);g.beginPath();g.ellipse(0,0,6+rnd()*10,3+rnd()*4,0,0,7);g.fill();g.restore();}},[12,12]);
const soilB=noiseTex([12,12],128,110,160000);
const soilH=(x,z)=>fbmJ(x*0.3,2,z*0.3,4)*0.18+fbmJ(x*0.05,3,z*0.05,3)*1.2+Math.max(0,-z-6)*0.5;
const SOIL=terrain(120,280,soilH,new THREE.MeshStandardMaterial({map:soilCol,bumpMap:soilB,bumpScale:3,roughness:0.85,color:0xc0b0a0}));gs.add(SOIL);
// leaf litter + grass tufts
{const lm=new THREE.MeshStandardMaterial({color:0x6a5030,roughness:0.9,side:THREE.DoubleSide});const lg=new THREE.PlaneGeometry(0.12,0.05);const im=new THREE.InstancedMesh(lg,lm,2500);const m4=new THREE.Matrix4(),q=new THREE.Quaternion(),c=new THREE.Color();
 for(let i=0;i<2500;i++){const x=(rnd()-0.5)*16,z=(rnd()-0.5)*12;q.setFromEuler(new THREE.Euler(-Math.PI/2+(rnd()-0.5)*0.3,rnd()*6,0,'YXZ'));m4.compose(V3(x,soilH(x,z)+0.015,z),q,V3(1+rnd(),1+rnd(),1));im.setMatrixAt(i,m4);c.setHSL(0.07+rnd()*0.05,0.4,0.15+rnd()*0.15);im.setColorAt(i,c);}gs.add(im);
 const gb=new THREE.PlaneGeometry(0.02,0.4,1,3);gb.translate(0,0.2,0);const gm=new THREE.MeshStandardMaterial({color:0x4a6a2a,roughness:0.8,side:THREE.DoubleSide});const gi=new THREE.InstancedMesh(gb,gm,3000);
 for(let i=0;i<3000;i++){const x=(rnd()-0.5)*20,z=-3-rnd()*10;q.setFromEuler(new THREE.Euler((rnd()-0.5)*0.5,rnd()*6,(rnd()-0.5)*0.5));m4.compose(V3(x,soilH(x,z),z),q,V3(1,0.3+rnd()*0.5,1));gi.setMatrixAt(i,m4);c.setHSL(0.22+rnd()*0.05,0.4,0.15+rnd()*0.12);gi.setColorAt(i,c);}gs.add(gi);}
const EW=makeWorm(2,0.035,{base:'#9a7a80',ring:'rgba(90,60,70,0.4)',dark:'rgba(60,40,50,0.25)',rough:0.35,clear:1,rep:22,taper:0.55,teeth:false,head:0});gs.add(EW.mesh);EW.mesh.material.color=new THREE.Color(0xe8c8d0);
const CLIT=new THREE.Mesh(new THREE.TorusGeometry(0.05,0.022,12,32),new THREE.MeshPhysicalMaterial({color:0xd8a090,roughness:0.3,clearcoat:1}));gs.add(CLIT);
const GIRL=realPerson('michelle','idle');GIRL.position.set(-0.6,soilH(-0.6,-2.1)-0.03,-2.1);GIRL.rotation.y=0.4;gs.add(GIRL);
const TAPE=new THREE.Mesh(new THREE.BoxGeometry(2,0.004,0.05),new THREE.MeshStandardMaterial({map:ctex(2048,32,(g,w,h)=>{g.fillStyle='#f2c230';g.fillRect(0,0,w,h);g.fillStyle='#222';for(let i=0;i<=200;i++){const x=i/200*w;g.fillRect(x,0,1.5,i%10?8:18);}for(let m=0;m<=2;m++){g.font='bold 18px monospace';g.fillText(m+'m',m/2*w-(m==2?30:0),h-4);}}),roughness:0.7,color:0x9a9a9a}));gs.add(TAPE);
const chG=chain(gs,camG,{bloom:0.35,aperture:0.0004,focus:3,grade:[1.0,1.0,0.98]});chG.fx.vig.value=0.6;

// ================= UNDERWATER BLUE WHALE =================
const us=new THREE.Scene();us.background=new THREE.Color(0x05304a);us.fog=new THREE.FogExp2(0x06405e,0.008);const camU=new THREE.PerspectiveCamera(36,W/H,0.1,1000);
us.add(new THREE.HemisphereLight(0x8fd8ff,0x021220,0.9));const uSun=new THREE.DirectionalLight(0xbfeaff,3.4);uSun.position.set(10,60,10);us.add(uSun);
const whaleSkin=ctex(2048,1024,(g,w,h)=>{g.fillStyle='#5f7c90';g.fillRect(0,0,w,h);for(let i=0;i<5000;i++){g.fillStyle=`rgba(${rnd()>0.5?'170,195,210':'40,60,75'},${0.15+rnd()*0.25})`;g.beginPath();g.ellipse(rnd()*w,rnd()*h,2+rnd()*14,1+rnd()*8,rnd()*3,0,7);g.fill();}
 const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'rgba(20,35,50,0.0)');q.addColorStop(0.5,'rgba(20,35,50,0.0)');q.addColorStop(0.72,'rgba(200,215,225,0.45)');q.addColorStop(1,'rgba(20,35,50,0)');g.fillStyle=q;g.fillRect(0,0,w,h);
 g.strokeStyle='rgba(30,45,60,0.5)';g.lineWidth=2;for(let i=0;i<70;i++){const y=h*0.68+i*1.4;g.beginPath();g.moveTo(w*0.62,y);g.bezierCurveTo(w*0.75,y+4,w*0.85,y-2,w*0.98,y+2);g.stroke();}});
const prof=[];for(let i=0;i<=60;i++){const s=i/60;const r=s<0.08?Math.sqrt(s/0.08)*0.9:s<0.35?0.9+0.12*Math.sin((s-0.08)/0.27*1.57):lerp(1.02,0.06,Math.pow((s-0.35)/0.65,1.3));prof.push(new THREE.Vector2(Math.max(0.01,r*1.7),s*25));}
const WGEO=new THREE.LatheGeometry(prof,64);WGEO.rotateX(Math.PI/2);{const p=WGEO.attributes.position;for(let i=0;i<p.count;i++){const z=p.getZ(i);p.setY(i,p.getY(i)*(z<6?0.78:0.9));p.setX(i,p.getX(i)*1.12);}WGEO.computeVertexNormals();}
const W0=WGEO.attributes.position.array.slice();
const WHALE=new THREE.Group();const WB=new THREE.Mesh(WGEO,new THREE.MeshPhysicalMaterial({map:whaleSkin,roughness:0.45,clearcoat:0.4,clearcoatRoughness:0.4,bumpMap:noiseTex([3,2]),bumpScale:0.5}));WHALE.add(WB);
const FLUKE=new THREE.Mesh(new THREE.ExtrudeGeometry(new THREE.Shape([new THREE.Vector2(0,0),new THREE.Vector2(3.2,1.2),new THREE.Vector2(3.4,2.0),new THREE.Vector2(1.2,1.0),new THREE.Vector2(0,1.6),new THREE.Vector2(-1.2,1.0),new THREE.Vector2(-3.4,2.0),new THREE.Vector2(-3.2,1.2)]),{depth:0.12,bevelEnabled:true,bevelSize:0.05,bevelThickness:0.05,bevelSegments:2}),WB.material);
FLUKE.rotation.x=Math.PI/2;WHALE.add(FLUKE);
const FLIP=[];for(const s of [-1,1]){const f=new THREE.Mesh(new THREE.SphereGeometry(1,24,16),WB.material);f.scale.set(2.6,0.12,0.7);f.position.set(s*2.4,-0.8,6.5);f.rotation.set(0,s*0.5,s*-0.35);WHALE.add(f);FLIP.push(f);}
const EYE=new THREE.Mesh(new THREE.SphereGeometry(0.06,12,8),PM(0x050505,0.1));EYE.position.set(1.42,-0.3,2.6);WHALE.add(EYE);
us.add(WHALE);
const RAYS=[];{const rt=ctex(64,512,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'rgba(220,245,255,0.6)');q.addColorStop(1,'rgba(220,245,255,0)');g.fillStyle=q;g.fillRect(0,0,w,h);});
 for(let i=0;i<14;i++){const r=new THREE.Mesh(new THREE.PlaneGeometry(2+rnd()*3,70),new THREE.MeshBasicMaterial({map:rt,transparent:true,opacity:0.12,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide}));r.position.set((rnd()-0.5)*60,8,(rnd()-0.5)*40);r.rotation.set(0.15,rnd()*3,0.1);us.add(r);RAYS.push(r);}}
const SURF=new THREE.Mesh(new THREE.PlaneGeometry(400,400),new THREE.MeshPhysicalMaterial({color:0x7fd0ff,normalMap:ASSET.water,normalScale:new THREE.Vector2(1.5,1.5),roughness:0.05,transparent:true,opacity:0.8,side:THREE.BackSide,emissive:0x2a7aa0,emissiveIntensity:0.6}));SURF.rotation.x=-Math.PI/2;SURF.position.y=40;us.add(SURF);
ASSET.water.wrapS=ASSET.water.wrapT=THREE.RepeatWrapping;ASSET.water.repeat.set(10,10);
const SNOW=sandFall(us,2500,0xbfe6ff);SNOW.m.material.size=0.15;SNOW.m.material.opacity=0.5;
const chU=chain(us,camU,{bloom:0.5,aperture:0.0001,focus:20,grade:[0.95,1.0,1.05]});chU.fx.vig.value=0.7;
function whaleUpd(t){const p=WGEO.attributes.position;const ph=t*1.6;for(let i=0;i<p.count;i++){const z=W0[i*3+2];const k=Math.pow(clamp(z/25),2);p.setY(i,W0[i*3+1]+Math.sin(ph-z*0.18)*k*1.3);}p.needsUpdate=true;WGEO.computeVertexNormals();
 FLUKE.position.set(0,Math.sin(ph-25*0.18)*1.3,24.6);FLUKE.rotation.x=Math.PI/2+Math.cos(ph-25*0.18)*0.35;FLIP.forEach((f,i)=>f.rotation.z=(i?-1:1)*(0.35+Math.sin(ph*0.5)*0.1));}

// ================= RENDER =================
const CUTS=[S[1],S[2],S[3],S[4],S[5],CTA];
// worm spine for desert shots
function spineHook(t){const T0=0.6;const e=eo((t-T0)/2.6);const H=lerp(-60,95,e);// rise
 const dive=sm((t-tMen+0.3)/1.4);const hx=lerp(0,70,dive),hz=lerp(-60,-140,dive),hy=lerp(H,-30,dive*dive);
 return s=>{const b=V3(-10,-40,-40);const top=V3(hx*0.6,Math.max(hy,H*0.7)+20,lerp(-50,hz+20,dive));const h=V3(hx,hy,hz);
  const u=s;const a=b.clone().lerp(top,u),c=top.clone().lerp(h,u);const p=a.lerp(c,u);p.x+=Math.sin(u*6+t*1.4)*4*(1-u);return p;};}
function spineCollapse(t,T0){const c=eo((t-tRem+0.2)/1.6);return s=>{const base=V3(0,-40,-80);const up=V3(0,110,-80);const p=base.clone().lerp(up,s);
 const sag=c*s*s;p.y=lerp(p.y,-6+Math.sin(s*9)*3*c+ (1-s)*-30*(1-c),sag);p.x+=sag*s*90+Math.sin(s*7+t)*3;p.z+=sag*s*30;return p;};}
function spineCTA(t){return s=>{const x=lerp(-140,140,s);return V3(x,-12+Math.sin(s*Math.PI)*70+Math.sin(s*12-t*2)*3,-160+Math.cos(s*2.2)*30);};}
window.renderFrame=function(t){let svg='';labs=[];let capY=1440;const yonsOn=t<S[1]-0.2||t>=CUP0;if(yonsOn)capY=930;
 const L=(x,y,txt,a,o={})=>labs.push(Object.assign({x,y,t:txt,a},o));let flash=0,zb=0,ch,fcol=[1,1,1];
 const mode=t<S[1]?'hook':t<S[2]?'law':t<S[3]?'cube':t<S[4]?'collapse':t<S[5]?'gipps':t<CTA?'whale':'cta';R.toneMappingExposure=mode==='whale'?1.5:1.0;
 const mbv=whip(t,CUTS,[1,0.3],0.2,0.075);let shk=0;
 if(mode==='hook'||mode==='collapse'||mode==='cta'){ch=chD;let sp;
  if(mode==='hook'){sp=spineHook(t);HARV.visible=t<tPab+0.6;const sw=sm((t-tPab+0.4)/0.9);HARV.position.set(lerp(80,72,sw),lerp(-6,-50,sw*sw),lerp(-140,-142,sw));HARV.rotation.z=sw*0.6;
   shk=0.15+impulse(t,0.6,2)*1.5+impulse(t,tPab,2.5)*2.5;
   rig(camD,[[0,[60,4,120],[20,10,-60],34,0.04],[1.6,[50,8,110],[0,40,-60],34,0.02],[tRat,[120,30,150],[10,50,-80],40,-0.03],[tMen,[150,40,120],[50,20,-120],40,0.02],[S[1]+0.3,[170,30,100],[70,-10,-140],38,0.05]],t,shk,7);
   L(540,230,'CACING PASIR',fin(t,0.2,tRat-0.1),{c:1});if(t>=tRat-0.2)L(540,230,'RATUSAN METER',fin(t,tRat-0.1,S[1]+0.1),{c:1});
   if(t>=tRat){const mp=proj(MAN.position.clone().add(V3(0,1,0)),camD);L(clamp(mp.x+60,60,640),clamp(mp.y-260,420,1000),'manusia',fin(t,tRat,tMen),{b:'1,8 M',lx:mp.x,ly:mp.y});}
   if(t>=tPab-0.3){const hp=proj(HARV.position.clone().add(V3(0,30,0)),camD);L(clamp(hp.x-300,60,640),clamp(hp.y-200,420,1000),'pabrik rempah',fin(t,tPab-0.2,S[1]+0.1),{b:'DITELAN',lx:hp.x,ly:hp.y,c:'#ff9a8b'});}
   flash=t<0.3?0.5*(1-t/0.3):0;
  } else if(mode==='collapse'){sp=spineCollapse(t,S[3]);HARV.visible=false;shk=impulse(t,tRem+1.0,2.5)*2.2;
   rig(camD,[[S[3],[90,10,110],[0,40,-80],36,0.03],[tRem,[110,6,90],[10,20,-80],38,0],[S[4]+0.3,[130,25,70],[30,-5,-80],40,-0.04]],t,shk+0.08,8);
   L(540,230,'TERLALU BERAT',fin(t,S[3]+0.05,tRem-0.1),{c:1});if(t>=tRem-0.2)L(540,230,'REMUK',fin(t,tRem-0.1,S[4]+0.1),{c:'#ff9a8b'});L(540,320,'oleh beratnya sendiri',fin(t,tRem+0.3,S[4]+0.1));
  } else {sp=spineCTA(t);HARV.visible=false;rig(camD,[[CTA,[-60,10,120],[0,30,-150],36,0.02],[T_END,[60,14,110],[0,34,-150],38,-0.02]],t,0.1,9);
   L(540,230,'MENURUTMU…',sm((t-CTA-0.1)/0.4),{c:1});if(t>=CTA+0.3){L(540,470,'<span>A</span>mungkin ada',sm((t-CTA-0.3)/0.4));L(540,600,'<span>B</span>mustahil',sm((t-CTA-0.9)/0.4));}}
  const {P}=WORM.set(sp,t,mode==='collapse'?eo((t-tRem)/1.2)*0.6:0);WORM.head.visible=mode!=='collapse';
  // falling sand from body + dust ring at ground contact
  for(let i=0;i<SF.N;i++){const s=SF.Sd[i];const k=Math.floor(s[0]*80);const p=P[k];const age=((t*0.7+s[1])%1);const r=WORM.rad*(0.9+s[2]*0.4);const a=s[3]*6.283;
   SF.P.set([p.x+Math.cos(a)*r+ (s[2]-0.5)*age*6,p.y-age*age*60,p.z+Math.sin(a)*r],i*3);}SF.g.attributes.position.needsUpdate=true;SF.m.material.opacity=mode==='cta'?0.4:0.85;
  for(let i=0;i<DUST.N;i++){const s=DUST.Sd[i];const a=s[0]*6.283;const age=(t*0.25+s[1])%1;const r=8+age*70*s[2];DUST.P.set([-10+Math.cos(a)*r,-6+age*25*s[3],-40+Math.sin(a)*r],i*3);}DUST.g.attributes.position.needsUpdate=true;
  MAN.userData.P.update(t);
 } else if(mode==='law'||mode==='cube'){ch=chQ;const T0=S[1];
  const grow=eo((t-tSep+0.2)/1.4);const E=lerp(1,10,grow);C1.scale.setScalar(1);C1.position.set(-14,0.5,6);
  CBIG.scale.setScalar(E);CBIG.position.set(0,E/2,0);CEDGE.scale.copy(CBIG.scale);CEDGE.position.copy(CBIG.position);CBIG.visible=CEDGE.visible=mode==='cube'||t>tHuk;
  const fa=fin(t,tKek-0.2,tBer,0.4);FACE.material.opacity=fa*0.9;FACE.position.set(0,5,5.02);FACE.visible=fa>0.01;
  const fill=t<tSrb-0.6?0:(t-tSrb+0.6)/1.6;const m4=new THREE.Matrix4(),q=new THREE.Quaternion();
  for(let i=0;i<1000;i++){const m=MIN0[i];const u=eo(clamp(fill*1.6-m[5]*0.9));const fx=m[0]+Math.cos(m[3])*m[4]*(1-u),fy=m[1]+m[4]*0.8*(1-u),fz=m[2]+Math.sin(m[3])*m[4]*(1-u);q.setFromEuler(new THREE.Euler((1-u)*m[3]*2,(1-u)*m[3],0));m4.compose(V3(fx,fy,fz),q,V3(u>0.001?1:0.0001,u>0.001?1:0.0001,u>0.001?1:0.0001));MINI.setMatrixAt(i,m4);}
  MINI.instanceMatrix.needsUpdate=true;MINI.visible=fill>0;CBIG.material.opacity=0.35*(1-sm(fill*2));
  const orb=t*0.12;rig(camQ,[[T0,[-18,3,14],[-14,0.6,6],30,0.03],[tHuk,[-16,5,22],[-8,2,3],32,0],[tSep,[14,10,30],[0,4,0],34,-0.02],[tKek+0.3,[6,7,26],[0,5,5],32,0],[tSrb,[26,20,26],[0,5,0],36,0.04],[S[3]+0.3,[30,16,10],[0,5,0],38,0.06]],t,0.04,10);
  chQ.bok.uniforms.focus.value=camQ.position.distanceTo(CBIG.position);
  L(540,230,mode==='law'?'ATURAN ALAM':'×10 UKURAN',mode==='law'?fin(t,T0+0.05,tHuk-0.1):fin(t,tSep-0.1,tKek-0.1),{c:1});
  if(t>=tHuk-0.2&&mode==='law')L(540,230,'HUKUM KUBUS-PERSEGI',fin(t,tHuk-0.1,S[2]+0.1),{c:1});
  if(mode==='cube'){if(t>=tKek-0.2){L(540,230,'KEKUATAN ×100',fin(t,tKek-0.1,tBer-0.1),{c:'#F2D9A6'});L(540,320,'luas penampang 10 × 10',fin(t,tKek+0.2,tBer-0.1));}
   if(t>=tBer-0.2){L(540,230,'BERAT ×1.000',fin(t,tBer-0.1,S[3]+0.1),{c:'#ff9a8b'});L(540,320,'volume 10 × 10 × 10',fin(t,tBer+0.2,S[3]+0.1));}
   const cp=proj(C1.position.clone().add(V3(0,0.8,0)),camQ);L(clamp(cp.x+40,60,640),cp.y-200,'ukuran awal',fin(t,S[2],tKek),{b:'1×',lx:cp.x,ly:cp.y});}
  ACC(t,'kubus-persegi',tKub+0.3,S[2]-0.05,1250);
 } else if(mode==='gipps'){ch=chG;const T0=S[4],T1=S[5];
  const sp=s=>{const z=lerp(-1.6,0.4,s),x=Math.sin(s*7+t*1.6)*0.14*(0.4+s);return V3(x,soilH(x,z)+0.035,z);};const {P}=EW.set(sp,t);
  CLIT.position.copy(P[Math.floor(80*0.72)]);CLIT.lookAt(P[Math.floor(80*0.75)]);
  TAPE.position.set(0.32,soilH(0.32,-0.6)+0.02,-0.6);TAPE.rotation.y=Math.PI/2;GIRL.userData.P.update(t);
  rig(camG,[[T0,[0.7,1.3,1.2],[0,0,-0.4],36,0.04],[tGip,[0.5,1.6,1.0],[0,0,-0.7],36,0],[tTig-0.2,[0.8,1.9,1.6],[-0.1,0.1,-0.8],38,-0.03],[T1+0.3,[0.8,2.3,2.1],[-0.1,0.15,-0.9],40,0.02]],t,0.006,11);
  chG.bok.uniforms.focus.value=camG.position.distanceTo(V3(0,0,-0.6));
  L(540,230,'DUNIA NYATA',fin(t,T0+0.05,tGip-0.1),{c:1});if(t>=tGip-0.2){L(540,230,'CACING GIPPSLAND',fin(t,tGip-0.1,T1+0.1),{c:1});L(540,320,'Australia',fin(t,tGip+0.4,T1+0.1));}
  if(t>=tTig-0.2){const a=proj(P[0],camG),b=proj(P[80],camG);const al=fin(t,tTig-0.1,T1+0.1);svg+=`<g opacity="${al.toFixed(2)}"><line x1="${a.x}" y1="${a.y-90}" x2="${b.x}" y2="${b.y-90}" stroke="#F2D9A6" stroke-width="4"/><line x1="${a.x}" y1="${a.y-110}" x2="${a.x}" y2="${a.y-70}" stroke="#F2D9A6" stroke-width="4"/><line x1="${b.x}" y1="${b.y-110}" x2="${b.x}" y2="${b.y-70}" stroke="#F2D9A6" stroke-width="4"/></g>`;
   L((a.x+b.x)/2,(a.y+b.y)/2-150,'± 2 METER',al,{c:1});}
 } else {ch=chU;const T0=S[5],T1=CTA;whaleUpd(t);const u=(t-T0)/(T1-T0);WHALE.position.set(0,0,lerp(-6,-16,u));WHALE.rotation.set(0.05,Math.PI+0.25,0.04*Math.sin(t));
  RAYS.forEach((r,i)=>r.material.opacity=0.08+0.06*Math.sin(t*0.8+i));ASSET.water.offset.set(t*0.02,t*0.01);
  for(let i=0;i<SNOW.N;i++){const s=SNOW.Sd[i];SNOW.P.set([(s[0]-0.5)*60,((s[1]*40-t*0.4)%40+40)%40-20,(s[2]-0.5)*60-10],i*3);}SNOW.g.attributes.position.needsUpdate=true;
  rig(camU,[[T0,[-34,-6,6],[0,0,-14],38,0.05],[tTer,[-40,-8,-12],[0,0,-18],40,0.02],[tAir,[-22,-22,-20],[0,0,-20],42,-0.04],[T1+0.3,[-14,-26,-24],[0,2,-22],44,-0.06]],t,0.08,12);
  chU.bok.uniforms.focus.value=camU.position.distanceTo(WHALE.position.clone().add(V3(0,0,-10)));
  L(540,230,'PAUS BIRU',fin(t,T0+0.05,T1+0.1),{c:1});L(540,320,'hewan terbesar sepanjang masa',fin(t,tTer-0.2,tAir-0.1));
  if(t>=tAir-0.3){L(540,320,'air ikut menopang tubuhnya',fin(t,tAir-0.2,T1+0.1),{c:'#9fd8ff'});const wp=proj(WHALE.position.clone().add(V3(0,-3,-12)),camU);const a=fin(t,tAir-0.1,T1+0.1);
   for(let k=0;k<5;k++){const x=wp.x-260+k*130,y0=wp.y+260-((t*120+k*37)%80);svg+=`<g opacity="${(a*0.85).toFixed(2)}"><line x1="${x}" y1="${y0+120}" x2="${x}" y2="${y0}" stroke="#9fd8ff" stroke-width="6"/><path d="M ${x-18} ${y0+22} L ${x} ${y0-6} L ${x+18} ${y0+22}" fill="none" stroke="#9fd8ff" stroke-width="6"/></g>`;}}
  const bp=proj(WHALE.position.clone().add(V3(0.8,0.8,-2)),camU);L(clamp(bp.x+60,60,640),clamp(bp.y-300,420,1000),'panjang',fin(t,tTer,tAir-0.1),{b:'± 30 M',lx:bp.x,ly:bp.y,c:'#9fd8ff'});
 }
 for(const c of [camD,camQ,camG,camU])c.updateMatrixWorld();
 document.getElementById('ov').innerHTML=svg;
 ch.fx.gt.value=t;ch.fx.flash.value=(Math.min(flash,0.9))*0.45;ch.fx.fcol.value.set(...fcol);ch.fx.zb.value=zb;ch.fx.mb.value.set(mbv[0],mbv[1]);ch.fx.fade.value=t>T_END-0.5?sm((t-(T_END-0.5))/0.45):0;
 caption(t,capY);labels(labs);ch.render();return true;};
window._TH={camD,chD,camQ,chQ,camG,chG,camU,chU};if(location.hash=='#clean'){for(const id of ['cap','labels','ov','hov','tag'])document.getElementById(id).style.visibility='hidden';}window.ready=true;
