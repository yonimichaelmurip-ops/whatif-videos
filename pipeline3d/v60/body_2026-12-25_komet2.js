// ===== 25 Des (EP #55): Bagaimana jika komet pecah dan kepingannya jatuh ke kotamu? — 60 fps, kamera dinamis =====
await loadReal(['michelle','soldier','earth','water']);ASSET.eDay=await loadT('assets/earth_atmos_4096.jpg');ASSET.eCloud=await loadT('assets/earth_clouds_2048.png');
const CTA=S[S.length-1];const WT=TJ.groups;
const fin=(t,a,b,f=0.3)=>sm((t-a)/f)*(1-sm((t-b+f)/f));
let labs=[];const CUP0=CTA-3.6;
const ACC=(t,w,a0,a1,y=700)=>{if(t>=a0&&t<a1)labs.push({kind:'acc',x:540,y,t:w,a:fin(t,a0,a1,0.35)});};
const wT=(s,after=0)=>{for(const g of WT)for(const x of g.w)if(x.t>=after&&x.w.startsWith(s))return x.t;return null;};
const tPec=wT('pecah'),tJat=wT('jatuh'),tKot=wT('kotamu'),tYour=wT('Your'),tHan=wT('hancur'),tPeca=wT('pecahan'),tJup=wT('Jupiter.'),tTah=wT('Tahun'),tSL=wT('Shoemaker'),tTer=wT('terkoyak'),tDua=wT('dua',tTer),tKep=wT('keping.'),
 tEnam=wT('enam',tKep),tMeng=wT('menghantam'),tSatu=wT('satu',tMeng),tBek=wT('Bekas'),tSel=wT('seluas'),tBumi=wT('Bumi.',tSel),tJat2=wT('jatuh',tBumi),tLen=wT('lenyap'),tLari=wT('lari'),tAtap=wT('atap');
const nfmt=n=>Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.');

// ---------- comet sprite helpers ----------
const tailTex=ctex(128,1024,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(0.08,'rgba(190,230,255,0.8)');q.addColorStop(0.5,'rgba(120,180,255,0.25)');q.addColorStop(1,'rgba(80,140,255,0)');g.fillStyle=q;g.fillRect(0,0,w,h);
 const m=g.createLinearGradient(0,0,w,0);m.addColorStop(0,'rgba(0,0,0,1)');m.addColorStop(0.5,'rgba(0,0,0,0)');m.addColorStop(1,'rgba(0,0,0,1)');g.globalCompositeOperation='destination-out';g.fillStyle=m;g.fillRect(0,0,w,h);});
const COMA=glowTex(200,230,255);const FIRE=glowTex(255,180,90);
function comet(sc,size,tailLen){const g=new THREE.Group();const head=glowSpr(COMA,size);head.material.fog=false;g.add(head);const core=glowSpr(GW,size*0.25);core.material.fog=false;g.add(core);
 const tail=new THREE.Mesh(new THREE.PlaneGeometry(size*0.9,tailLen),new THREE.MeshBasicMaterial({map:tailTex,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,fog:false}));tail.geometry.translate(0,-tailLen/2,0);g.add(tail);
 const tail2=tail.clone();tail2.rotation.y=Math.PI/2;g.add(tail2);g.userData={head,core,tail,tail2};sc.add(g);return g;}
function aimTail(c,dir){const q=new THREE.Quaternion().setFromUnitVectors(V3(0,-1,0),dir.clone().normalize());c.userData.tail.quaternion.copy(q);c.userData.tail2.quaternion.copy(q).multiply(new THREE.Quaternion().setFromAxisAngle(V3(0,1,0),Math.PI/2));}
function cityWin(){const L=[];const c=ctex(256,512,(g,w,h)=>{g.fillStyle='#9a9a9e';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=18){g.fillStyle='rgba(255,255,255,0.06)';g.fillRect(0,y,w,3);}for(let y=8;y<h;y+=18)for(let x=6;x<w;x+=14){const on=rnd()<0.22;const col=`rgba(255,${200+rnd()*40|0},${120+rnd()*80|0},1)`;if(on)L.push([x,y,col]);g.fillStyle=on?col:'rgba(30,38,52,0.9)';g.fillRect(x,y,9,11);}});const e=ctex(256,512,(g,w,h)=>{g.fillStyle='#000';g.fillRect(0,0,w,h);for(const [x,y,col] of L){g.fillStyle=col;g.fillRect(x,y,9,11);}});c.userData={em:e};return c;}

// ================= NIGHT CITY (hook, city impact, CTA) =================
const cs=new THREE.Scene();cs.background=new THREE.Color(0x0b1630);const camC=new THREE.PerspectiveCamera(36,W/H,0.5,9000);cs.fog=new THREE.FogExp2(0x2c2a48,0.00062);const cSunD=V3(-1,0.1,-0.35).normalize();const CSKY=new THREE.Mesh(new THREE.SphereGeometry(6000,64,32),skyMat(0x0a1430,0xc0704e,cSunD,0xffa070,0.9));CSKY.renderOrder=-2;cs.add(CSKY);
stars(cs,6000,4000,1.6).material.fog=false;cs.add(new THREE.HemisphereLight(0x5a70b0,0x1a140f,0.28));const moonL=new THREE.DirectionalLight(0xff9a60,4.2);moonL.position.copy(cSunD.clone().multiplyScalar(1800).add(V3(0,0,-700)));moonL.target.position.set(0,0,-700);cs.add(moonL.target);moonL.castShadow=true;moonL.shadow.mapSize.set(4096,4096);Object.assign(moonL.shadow.camera,{left:-1100,right:1100,top:1100,bottom:-1100,near:100,far:4200});moonL.shadow.bias=-0.0006;moonL.shadow.radius=3;cs.add(moonL);const rimC=new THREE.DirectionalLight(0x8fb8ff,1.3);rimC.position.set(900,500,600);cs.add(rimC);const cKey=new THREE.DirectionalLight(0xc8dcff,1.6);cKey.position.set(-500,700,900);cs.add(cKey);{const hz=ctex(64,256,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'rgba(255,170,120,0)');gr.addColorStop(0.6,'rgba(255,160,120,0.35)');gr.addColorStop(1,'rgba(200,140,140,0.7)');g.fillStyle=gr;g.fillRect(0,0,w,h);});for(const [z,o,hh] of [[-500,0.35,120],[-950,0.5,180],[-1500,0.65,260],[-2100,0.8,340]]){const m=new THREE.Mesh(new THREE.PlaneGeometry(5000,hh),new THREE.MeshBasicMaterial({map:hz,transparent:true,opacity:o,depthWrite:false,fog:false}));m.position.set(0,hh/2-5,z);cs.add(m);}}
{const gm=new THREE.MeshStandardMaterial({color:0x34343c,roughness:0.85,bumpMap:noiseTex([60,60]),bumpScale:0.5});const gnd=new THREE.Mesh(new THREE.PlaneGeometry(8000,8000),gm);gnd.rotation.x=-Math.PI/2;gnd.receiveShadow=true;cs.add(gnd);}
const WIN=[cityWin(),cityWin(),cityWin()];const BLD=[];
{const geo=new THREE.BoxGeometry(1,1,1);geo.translate(0,0.5,0);for(let k=0;k<3;k++){const mat=new THREE.MeshStandardMaterial({color:0xb0a898,map:WIN[k],emissiveMap:WIN[k].userData.em,emissive:0xffffff,emissiveIntensity:0.95,roughness:0.75,metalness:0.1});
 const N=700;const im=new THREE.InstancedMesh(geo,mat,N);const m4=new THREE.Matrix4(),q=new THREE.Quaternion();let n=0;
 for(let i=0;i<N*2&&n<N;i++){const x=(rnd()-0.5)*1600,z=-rnd()*1800+200;if(Math.abs(x)<30&&z>-60)continue;const d=Math.hypot(x,z+500);const h=(8+rnd()*40)*(1+2.5*Math.exp(-d*d/(380*380)))*(rnd()<0.08?2:1);
  m4.compose(V3(x,0,z),q,V3(14+rnd()*16,h,14+rnd()*16));im.setMatrixAt(n++,m4);BLD.push([x,z,h]);}im.count=n;im.castShadow=true;im.receiveShadow=true;cs.add(im);}}
const STREET=new THREE.Points((()=>{const g=new THREE.BufferGeometry();const P=[];for(let i=0;i<5000;i++){P.push((rnd()-0.5)*1600,0.8,-rnd()*1800+200);}g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));return g;})(),new THREE.PointsMaterial({color:0xffb860,size:1.6,map:GW,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));cs.add(STREET);
const CM=comet(cs,60,900);CM.position.set(-300,900,-2400);
const FR=[];for(let i=0;i<7;i++){const c=comet(cs,26,420);c.visible=false;FR.push(c);}
const IMPACT=V3(160,0,-1300);const FB=glowSpr(FIRE,10);FB.position.copy(IMPACT);cs.add(FB);
const SHOCK=new THREE.Mesh(new THREE.SphereGeometry(1,64,32,0,6.283,0,Math.PI/2),new THREE.MeshBasicMaterial({color:0xffc890,transparent:true,opacity:0,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide}));SHOCK.position.copy(IMPACT);cs.add(SHOCK);
const DUSTR=new THREE.Mesh(new THREE.TorusGeometry(1,0.25,16,96),new THREE.MeshStandardMaterial({color:0x8a7060,roughness:1,transparent:true,opacity:0}));DUSTR.rotation.x=Math.PI/2;DUSTR.position.copy(IMPACT);cs.add(DUSTR);
const impL=new THREE.PointLight(0xffc890,0,6000,1.2);impL.position.copy(IMPACT).add(V3(0,80,0));cs.add(impL);
const ROOF=new THREE.Mesh(new THREE.BoxGeometry(40,2,40),new THREE.MeshStandardMaterial({color:0x6a6460,roughness:0.85,map:noiseTex([4,4],128,90,60000,true)}));ROOF.position.set(0,60,45);ROOF.receiveShadow=true;cs.add(ROOF);
const GIA=await loadG('assets/gi_putih.glb');
function giPerson(){const root=SkU.clone(GIA.scene);root.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true;o.frustumCulled=false;if(o.material){o.material=o.material.clone();o.material.envMapIntensity=0.6;}}});
 const mixer=new THREE.AnimationMixer(root);const clip=GIA.animations.find(a=>a.name==='Idle')||GIA.animations[0];if(clip)mixer.clipAction(clip).play();mixer.setTime(0);root.updateMatrixWorld(true);
 const bb=new THREE.Box3().setFromObject(root,true);const h=bb.max.y-bb.min.y;console.log('GI height',h.toFixed(3),bb.min.y.toFixed(3));const k=(h<1.4||h>2.0)?1.65/h:1;root.scale.setScalar(k);root.position.y=-bb.min.y*k;
 const g=new THREE.Group();g.add(root);g.userData.P={update(t){mixer.setTime(t);}};return g;}
const GIRL=giPerson();GIRL.position.set(-3.5,61,50);GIRL.rotation.y=Math.PI;cs.add(GIRL);const LAMP=new THREE.PointLight(0xffb070,45,30,1.6);LAMP.position.set(-5.2,64.5,44);LAMP.castShadow=true;LAMP.shadow.mapSize.set(1024,1024);LAMP.shadow.radius=4;cs.add(LAMP);const LBULB=glowSpr(FIRE,1.2);LBULB.position.copy(LAMP.position);cs.add(LBULB);const LPOLE=new THREE.Mesh(new THREE.CylinderGeometry(0.06,0.08,3.5,12),new THREE.MeshStandardMaterial({color:0x222222,metalness:0.6,roughness:0.4}));LPOLE.position.set(-5.2,62.75,44);cs.add(LPOLE);
const chC=chain(cs,camC,{bloom:0.8,grade:[0.97,1.0,1.06]});chC.fx.vig.value=0.65;

// ================= LAKE TOWN (anime reference, generic) =================
const ls=new THREE.Scene();const camL=new THREE.PerspectiveCamera(34,W/H,0.5,9000);ls.background=new THREE.Color(0x0a1530);ls.fog=new THREE.FogExp2(0x9c7c88,0.00028);stars(ls,4000,4000,1.3);
const lSunD=V3(0.85,0.25,0.45).normalize();const LSKY=new THREE.Mesh(new THREE.SphereGeometry(5000,64,32),skyMat(0x1a3466,0xf0a070,lSunD,0xffc080,1.0));ls.add(LSKY);
ls.add(new THREE.HemisphereLight(0x7f90c8,0x2a2418,0.35));const lSun=new THREE.DirectionalLight(0xffa060,4.5);lSun.position.copy(lSunD.clone().multiplyScalar(1500).add(V3(-150,0,-800)));lSun.target.position.set(-150,0,-800);ls.add(lSun.target);lSun.castShadow=true;lSun.shadow.mapSize.set(4096,4096);Object.assign(lSun.shadow.camera,{left:-900,right:900,top:900,bottom:-900,near:100,far:3500});lSun.shadow.bias=-0.0006;ls.add(lSun);
const hillsH=(x,z)=>{const d=Math.hypot(x,(z+600)*1.2);return Math.max(-4,(d-380)*0.35)*smoothstepJ(300,600,d)+ridgeJ(x*0.003,z*0.003,4)*120*smoothstepJ(400,900,d)+fbmJ(x*0.01,1,z*0.01,3)*6-14*(1-smoothstepJ(330,450,d));};
{const g=new THREE.PlaneGeometry(5000,5000,260,260);g.rotateX(-Math.PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,hillsH(p.getX(i),p.getZ(i)));g.computeVertexNormals();
 const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({color:0x5a7a3e,roughness:0.95,map:noiseTex([30,30],128,70,140000,true),bumpMap:noiseTex([60,60]),bumpScale:2}));m.receiveShadow=true;m.castShadow=true;ls.add(m);}
const LAKE=new THREE.Mesh(new THREE.CircleGeometry(420,96),new THREE.MeshStandardMaterial({color:0x14284a,roughness:0.3,metalness:0.2,normalMap:ASSET.water,normalScale:new THREE.Vector2(1.0,1.0),envMapIntensity:0.35}));LAKE.receiveShadow=true;LAKE.rotation.x=-Math.PI/2;LAKE.position.set(0,-1,-600);ls.add(LAKE);ls.environment=ENV;
ASSET.water.wrapS=ASSET.water.wrapT=THREE.RepeatWrapping;ASSET.water.repeat.set(20,20);
{const geo=new THREE.BoxGeometry(1,1,1);geo.translate(0,0.5,0);const mat=new THREE.MeshStandardMaterial({color:0xffffff,roughness:0.8});const im=new THREE.InstancedMesh(geo,mat,500);im.castShadow=true;im.receiveShadow=true;const rg=new THREE.ConeGeometry(0.75,0.6,4);rg.rotateY(Math.PI/4);rg.translate(0,1.3,0);const rm=new THREE.InstancedMesh(rg,new THREE.MeshStandardMaterial({color:0xffffff,roughness:0.7}),500);rm.castShadow=true;const HC=[0xb8ae9c,0xa89c88,0x9c8c74,0xb0b0a8],RC=[0x8a3a2a,0x3a4a6a,0x5a3a2a,0x2f5a5a];const m4=new THREE.Matrix4(),q=new THREE.Quaternion();let n=0;
 for(let i=0;i<1500&&n<500;i++){const a=rnd()*6.283,r=440+rnd()*160;const x=Math.cos(a)*r,z=-600+Math.sin(a)*r/1.2;if(z>-200)continue;q.setFromEuler(new THREE.Euler(0,rnd()*3,0));m4.compose(V3(x,hillsH(x,z)-0.5,z),q,V3(7+rnd()*6,5+rnd()*3,7+rnd()*6));im.setMatrixAt(n,m4);rm.setMatrixAt(n,m4);im.setColorAt(n,new THREE.Color(HC[n%4]));rm.setColorAt(n,new THREE.Color(RC[(n*7)%4]));n++;}im.count=rm.count=n;ls.add(im,rm);}
{const tg=new THREE.ConeGeometry(3,12,6);tg.translate(0,6,0);const tm=new THREE.InstancedMesh(tg,new THREE.MeshStandardMaterial({color:0x22381e,roughness:0.9}),2500);tm.castShadow=true;const m4=new THREE.Matrix4(),q=new THREE.Quaternion();let n=0;for(let i=0;i<9000&&n<2500;i++){const x=(rnd()-0.5)*1800,z=-600+(rnd()-0.5)*1600;const d=Math.hypot(x,(z+600)*1.2);if(d<450||d>1100||z>-80)continue;const sc=0.7+rnd()*0.9;m4.compose(V3(x,hillsH(x,z)-0.5,z),q,V3(sc,sc*(0.8+rnd()*0.6),sc));tm.setMatrixAt(n++,m4);}tm.count=n;ls.add(tm);}
const LCM=comet(ls,30,700);const LCL=new THREE.PointLight(0xbfd8ff,3,1400,0);ls.add(LCL);const LFL=new THREE.PointLight(0xffa860,0,2000,0);ls.add(LFL);const TOWN=V3(-260,hillsH(-260,-1000),-1000);
const LFB=glowSpr(FIRE,10);LFB.position.copy(TOWN);ls.add(LFB);const LSH=new THREE.Mesh(new THREE.SphereGeometry(1,64,32,0,6.283,0,Math.PI/2),SHOCK.material.clone());LSH.position.copy(TOWN);ls.add(LSH);
const chLk=chain(ls,camL,{bloom:0.75,grade:[0.98,1.0,1.05]});chLk.fx.vig.value=0.6;

// ================= JUPITER =================
const js=new THREE.Scene();js.background=new THREE.Color(0x010103);stars(js,12000,3000,2.0);const camJ=new THREE.PerspectiveCamera(32,W/H,0.1,9000);
const jSunD=V3(-0.9,0.3,0.32).normalize();const jSun=new THREE.DirectionalLight(0xfff4e0,2.6);jSun.position.copy(jSunD.clone().multiplyScalar(500));js.add(jSun);js.add(new THREE.AmbientLight(0x202430,0.12));
const SPOTS=[];for(let i=0;i<8;i++)SPOTS.push(new THREE.Vector4(0,0,0,0));
const JMAT=new THREE.ShaderMaterial({uniforms:{gt:{value:0},sd:{value:jSunD},spots:{value:SPOTS}},
 vertexShader:`varying vec3 vP;varying vec3 vN;void main(){vP=position;vN=normalize(mat3(modelMatrix)*normal);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}`,
 fragmentShader:NOISE0+`uniform float gt;uniform vec3 sd;uniform vec4 spots[8];varying vec3 vP;varying vec3 vN;void main(){vec3 p=normalize(vP);float lat=p.y;
  float w=fbm(vec3(p.x*3.0,p.y*14.0,p.z*3.0)+vec3(gt*0.01,0,0))*0.18;float b=sin((lat+w)*28.0)*0.5+0.5;float b2=sin((lat+w*1.4)*61.0)*0.5+0.5;
  vec3 cA=vec3(0.86,0.78,0.66),cB=vec3(0.62,0.42,0.28),cC=vec3(0.93,0.9,0.84);vec3 c=mix(cB,cA,b);c=mix(c,cC,smoothstep(0.6,1.0,b2)*0.5);c*=0.85+0.3*fbm(p*20.0+gt*0.02);
  vec3 rs=normalize(vec3(0.55,-0.36,0.75));float dr=length(vec2((p.x*rs.z-p.z*rs.x)*1.0,(p.y-rs.y)*1.6));c=mix(c,vec3(0.72,0.3,0.18),smoothstep(0.12,0.07,dr)*0.85);
  for(int i=0;i<8;i++){vec4 s=spots[i];if(s.w>0.0){float d=distance(p,normalize(s.xyz));c=mix(c,vec3(0.12,0.08,0.06),smoothstep(s.w,s.w*0.4,d)*0.85);c=mix(c,vec3(0.25,0.16,0.1),smoothstep(s.w*1.8,s.w,d)*0.22*step(s.w,d)*(0.6+0.8*fbm(p*40.0)));}}
  float l=max(dot(normalize(vN),sd),0.0);float lim=pow(1.0-abs(dot(normalize(vN),normalize(cameraPosition))),1.0);gl_FragColor=vec4(c*(0.04+1.1*pow(l,0.8)),1.0);}`});
const JUP=new THREE.Mesh(new THREE.SphereGeometry(100,160,120),JMAT);js.add(JUP);
const JATM=new THREE.Mesh(new THREE.SphereGeometry(103,96,64),new THREE.ShaderMaterial({uniforms:{sd:{value:jSunD}},side:THREE.BackSide,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,
 vertexShader:`varying vec3 vN;varying vec3 vW;void main(){vN=normalize(mat3(modelMatrix)*normal);vec4 w=modelMatrix*vec4(position,1.0);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`,
 fragmentShader:`uniform vec3 sd;varying vec3 vN;varying vec3 vW;void main(){vec3 V=normalize(cameraPosition-vW);float f=pow(1.0-abs(dot(normalize(vN),V)),3.0);float l=smoothstep(-0.3,0.6,dot(-normalize(vN),sd));gl_FragColor=vec4(vec3(1.0,0.85,0.6)*f*l*0.9,1.0);}`}));js.add(JATM);
const NUC=[];for(let i=0;i<21;i++){const c=comet(js,4.5,30);c.visible=true;const rk=new THREE.Mesh(new THREE.IcosahedronGeometry(0.7,2),new THREE.MeshStandardMaterial({color:0x6a6460,roughness:1,flatShading:true}));c.add(rk);NUC.push(c);}
const JFB=[];for(let i=0;i<8;i++){const s=glowSpr(FIRE,1);s.visible=false;js.add(s);JFB.push(s);}
const IO=new THREE.Mesh(new THREE.SphereGeometry(4,64,48),new THREE.MeshStandardMaterial({map:noiseTex([2,2],256,200,30000,true),color:0xe8d27a,roughness:0.9}));IO.position.set(-150,52,190);js.add(IO);
const EARTH=realEarth();EARTH.scale.setScalar(9.2);js.add(EARTH);EARTH.visible=false;
const chJ=chain(js,camJ,{bloom:0.6,grade:[1.0,1.0,1.02]});chJ.fx.vig.value=0.6;
// fragment train geometry: string of pearls along an orbit arc toward Jupiter
const TRAIN0=V3(-260,60,180),TRAINDIR=V3(1,-0.12,-0.45).normalize();
function pearl(i,spread){return TRAIN0.clone().add(TRAINDIR.clone().multiplyScalar((i-10)*spread)).add(V3(0,Math.sin(i*0.7)*spread*0.08,0));}
const HITS=[];for(let i=0;i<8;i++){const lon=-0.6+i*0.17,lat=-0.77;HITS.push(V3(Math.cos(lat)*Math.sin(lon),Math.sin(lat),Math.cos(lat)*Math.cos(lon)));}

// ================= RENDER =================
const CUTS=[S[1],S[2],S[3],S[4],S[5],CTA];
window.renderFrame=function(t){let svg='';labs=[];let capY=1440;const yonsOn=t<S[1]-0.2||t>=CUP0;if(yonsOn)capY=930;
 const L=(x,y,txt,a,o={})=>labs.push(Object.assign({x,y,t:txt,a},o));let flash=0,zb=0,ch,fcol=[1,1,1];
 const mode=t<S[1]?'hook':t<S[2]?'lake':t<S[3]?'jup':t<S[4]?'hits':t<S[5]?'scar':t<CTA?'impact':'cta';R.toneMappingExposure=1.0;
 const mbv=whip(t,CUTS,[1,0.3],0.2,0.075);let shk=0;
 if(mode==='hook'||mode==='impact'||mode==='cta'){ch=chC;GIRL.userData.P.update(t);
  const cdir=V3(0.35,-0.5,0.8).normalize();
  if(mode==='hook'){const u=t/S[1];CM.position.set(-300,900,-2400).add(cdir.clone().multiplyScalar(t*60));aimTail(CM,cdir.clone().negate());
   const sp=sm((t-tPec+0.1)/1.2);FR.forEach((f,i)=>{f.visible=sp>0.01;const off=V3(Math.cos(i*0.9)*1,Math.sin(i*1.3)*0.6,Math.sin(i*0.9)*0.6).multiplyScalar(sp*(40+i*14)+ (t-tPec)*i*6);f.position.copy(CM.position).add(off).add(cdir.clone().multiplyScalar(sm((t-tJat)/2)*(300+i*80)));aimTail(f,cdir.clone().negate().add(off.clone().normalize().multiplyScalar(0.2)));f.scale.setScalar(sp);});
   ROOF.visible=LAMP.visible=LBULB.visible=LPOLE.visible=false;CM.scale.setScalar(1-sp*0.5);FB.visible=SHOCK.visible=DUSTR.visible=false;impL.intensity=0;GIRL.visible=false;
   rig(camC,[[0,[0,90,330],[-120,330,-1400],38,0.02],[tPec,[20,100,300],[-140,420,-1500],40,0.04],[tKot,[40,40,320],[-120,330,-1400],42,-0.02],[S[1]+0.3,[60,80,380],[-100,300,-1400],44,-0.05]],t,0.3,20);
   L(540,230,'KOMET',fin(t,0.2,tPec-0.1),{c:1});if(t>=tPec-0.2)L(540,230,'PECAH!',fin(t,tPec-0.1,S[1]+0.1),{c:'#ff9a8b'});
   flash=t<0.25?0.5*(1-t/0.25):0;
  } else if(mode==='impact'){const T0=S[5];ROOF.visible=LAMP.visible=LBULB.visible=LPOLE.visible=false;CM.visible=false;FR.forEach(f=>f.visible=false);GIRL.visible=false;const f0=FR[0];f0.visible=t<tJat2+0.9;
   const ft=clamp((t-T0)/(tJat2+0.9-T0));f0.position.copy(IMPACT).add(V3(-600,1400,600).multiplyScalar(1-ft));aimTail(f0,V3(-600,1400,600));f0.scale.setScalar(1.2);
   const ti=tJat2+0.9;const d=t-ti;FB.visible=SHOCK.visible=DUSTR.visible=d>0;if(d>0){FB.scale.setScalar(80+d*900);FB.material.opacity=Math.max(0,1-d*0.5);SHOCK.scale.setScalar(30+d*420);SHOCK.material.opacity=Math.max(0,0.6-d*0.18);DUSTR.scale.setScalar(20+d*380);DUSTR.material.opacity=Math.min(0.85,d*2)*Math.max(0,1-d*0.15);impL.intensity=Math.max(0,4000*Math.exp(-d*1.5));}
   flash=d>0?Math.exp(-d*3)*1.1:0;fcol=[1,0.92,0.8];shk=d>0?impulse(t,ti,1.6)*6+0.6*Math.exp(-d):0.2;
   rig(camC,[[T0,[-40,170,240],[60,300,-900],40,0.02],[ti,[-20,180,200],[120,60,-1100],38,-0.02],[CTA+0.3,[-60,220,240],[120,80,-1100],42,0.05]],t,shk,21);
   L(540,230,'SATU KEPING SAJA',fin(t,T0+0.05,tLen-0.1),{c:1});if(t>=tLen-0.2){L(540,230,'SATU KOTA LENYAP',fin(t,tLen-0.1,CTA+0.1),{c:'#ff9a8b'});}
  } else {ROOF.visible=LAMP.visible=LBULB.visible=LPOLE.visible=true;FB.visible=SHOCK.visible=DUSTR.visible=false;impL.intensity=0;GIRL.visible=true;CM.visible=true;FR.forEach(f=>f.visible=false);
   CM.position.set(-260,640,-1800).add(cdir.clone().multiplyScalar((t-CTA)*20));aimTail(CM,V3(-0.6,0.3,-0.2));CM.scale.setScalar(1.3);
   rig(camC,[[CTA,[2,64.2,69],[-30,80,-200],38,0.02],[T_END,[-1,64.4,69.5],[-40,88,-220],40,-0.03]],t,0.05,22);
   L(540,230,'MENURUTMU…',sm((t-CTA-0.1)/0.4),{c:1});if(t>=CTA+0.3){L(540,470,'<span>A</span>lari mengungsi',sm((t-CTA-0.3)/0.4));L(540,600,'<span>B</span>naik atap menonton',sm((t-CTA-0.9)/0.4));}}
 } else if(mode==='lake'){ch=chLk;const T0=S[1],T1=S[2];ASSET.water.offset.set(t*0.003,0);
  const ti=tHan+0.15;const ft=clamp((t-T0)/(ti-T0));LCM.position.copy(TOWN).add(V3(500,900,300).multiplyScalar(1-eo(ft)*0.999));aimTail(LCM,V3(500,900,300));LCM.visible=t<ti;LCL.position.copy(LCM.position);LCL.intensity=t<ti?1.2+2.5*ft:0;
  const d=t-ti;LFB.visible=LSH.visible=d>0;LFL.position.copy(TOWN).add(V3(0,40,0));LFL.intensity=d>0?6*Math.exp(-d*0.8):0;if(d>0){LFB.scale.setScalar(60+d*700);LFB.material.opacity=Math.max(0,1-d*0.6);LSH.scale.setScalar(20+d*300);LSH.material.opacity=Math.max(0,0.6-d*0.25);}
  flash=d>0?Math.exp(-d*3.5):0;fcol=[1,0.92,0.82];shk=d>0?impulse(t,ti,2)*4:0;
  rig(camL,[[T0,[330,150,-60],[-120,230,-760],34,0.03],[ti-0.5,[300,130,-120],[-220,200,-900],32,0],[T1+0.3,[360,170,-90],[-230,210,-920],36,-0.04]],t,shk+0.2,23);
  L(540,230,'ANIME YOUR NAME',fin(t,T0+0.05,tHan-0.1),{c:1});L(540,320,'tayang ulang bulan ini',fin(t,tYour+0.3,tHan-0.1));
  if(t>=tHan-0.2){L(540,230,'KOTA HANCUR',fin(t,tHan-0.1,T1+0.1),{c:'#ff9a8b'});L(540,320,'oleh pecahan komet',fin(t,tPeca-0.1,T1+0.1));}
 } else {ch=chJ;JMAT.uniforms.gt.value=t;JUP.rotation.y=t*0.03;EARTH.visible=false;
  // spots accumulate from hits
  const nh=mode==='jup'?0:mode==='hits'?Math.floor(clamp((t-S[3]-0.4)/(S[4]-S[3]-0.4))*8+1):8;
  for(let i=0;i<8;i++){const h=HITS[i].clone().applyAxisAngle(V3(0,1,0),-JUP.rotation.y);SPOTS[i].set(h.x,h.y,h.z,i<nh?(i===3?0.11:0.065+0.012*(i%3)):0);}
  if(mode==='jup'){const T0=S[2],T1=S[3];jSunD.set(-0.9,0.3,0.32).normalize();jSun.position.copy(jSunD).multiplyScalar(500);const br=sm((t-tTer+0.2)/(tKep-tTer+0.5));
   NUC.forEach((c,i)=>{const p=pearl(i,br*7+0.02).add(TRAINDIR.clone().multiplyScalar((t-T0)*1.2));c.position.copy(p);aimTail(c,jSunD.clone().negate().add(V3(0,1.1,0.6)));c.scale.setScalar(i===10?1.6-br*0.6:Math.max(0.001,br));c.visible=i===10||br>0.01;});
   rig(camJ,[[T0,[-120,90,520],[0,0,0],32,0.04],[tTah,[-340,95,300],[-250,58,175],32,0.01],[tTer,[-360,110,340],[-240,55,165],30,-0.02],[tDua,[-300,110,300],[-230,55,160],34,-0.03],[T1+0.3,[-330,150,360],[-200,40,150],38,-0.05]],t,0.4,24);
   L(540,230,'JUPITER',fin(t,T0+0.05,tTah-0.1),{c:1});if(t>=tTah-0.2){L(540,230,'TAHUN 1994',fin(t,tTah-0.1,tTer-0.1),{c:1});L(540,320,'komet Shoemaker-Levy 9',fin(t,tSL-0.1,tTer-0.1));}
   if(t>=tTer-0.2){L(540,230,'TERKOYAK GRAVITASI',fin(t,tTer-0.1,tDua-0.1),{c:'#ff9a8b'});}
   if(t>=tDua-0.2){const n=Math.round(lerp(1,21,eo((t-tDua+0.2)/(tKep-tDua+0.4))));L(540,230,n+' KEPING',fin(t,tDua-0.1,T1+0.1),{c:1});}
   ACC(t,'string of pearls',tKep+0.3,T1-0.05,1250);
  } else if(mode==='hits'){const T0=S[3],T1=S[4];jSunD.set(-0.8,-0.2,0.55).normalize();jSun.position.copy(jSunD).multiplyScalar(500);NUC.forEach(c=>c.visible=false);
   JFB.forEach((s,i)=>{const th=T0+0.4+i*(T1-T0-0.4)/8-0.8;const d=t-th;s.visible=d>0&&d<1.6;if(s.visible){const h=HITS[i].clone().multiplyScalar(101+d*6);s.position.copy(h);s.scale.setScalar(6+d*28);s.material.opacity=Math.max(0,1-d/1.6);}});
   rig(camJ,[[T0,[90,-170,260],[-15,-66,66],32,0.06],[T1+0.3,[40,-190,220],[-18,-70,70],30,-0.05]],t,0.25,25);
   const day=Math.min(6,1+Math.floor(clamp((t-T0)/(T1-T0))*6));L(540,230,'HARI KE-'+day,fin(t,T0+0.05,T1+0.1),{c:1});L(540,320,'menghantam satu per satu',fin(t,tMeng-0.1,T1+0.1));
  } else {const T0=S[4],T1=S[5];jSunD.set(-0.8,-0.2,0.55).normalize();jSun.position.copy(jSunD).multiplyScalar(500);NUC.forEach(c=>c.visible=false);JFB.forEach(s=>s.visible=false);EARTH.visible=t>=tSel-0.6;
   const h=HITS[3].clone().applyAxisAngle(V3(0,1,0),-JUP.rotation.y);const hw=h.clone().applyAxisAngle(V3(0,1,0),JUP.rotation.y);
   const es=eo((t-tSel+0.6)/0.8);EARTH.position.copy(hw.clone().multiplyScalar(100+14)).add(V3(14,0,0));EARTH.scale.setScalar(Math.max(0.001,9.2*es));EARTH.userData.setSun(jSunD);EARTH.rotation.y=t*0.1;
   const tgt=hw.clone().multiplyScalar(100);rig(camJ,[[T0,tgt.clone().add(V3(60,-30,120)).toArray(),tgt.toArray(),30,0.04],[T1+0.3,tgt.clone().add(V3(40,-60,90)).toArray(),tgt.clone().add(V3(6,0,0)).toArray(),30,-0.04]],t,0.15,26);
   L(540,230,'BEKAS TUMBUKAN',fin(t,T0+0.05,tSel-0.1),{c:1});if(t>=tSel-0.2){L(540,230,'HAMPIR SELUAS BUMI',fin(t,tSel-0.1,T1+0.1),{c:'#9fd8ff'});}
   const sp=proj(tgt,camJ);if(t<tSel)L(clamp(sp.x+80,60,640),clamp(sp.y-260,420,1000),'fragmen G',fin(t,T0+0.3,tSel),{b:'± 12.000 KM',lx:sp.x,ly:sp.y,c:'#F2D9A6'});
   if(t>=tSel){const ep=proj(EARTH.position,camJ);L(clamp(ep.x+60,60,640),clamp(ep.y-260,420,1000),'Bumi',fin(t,tSel+0.2,T1+0.1),{b:'12.742 KM',lx:ep.x,ly:ep.y,c:'#9fd8ff'});}
  }
 }
 for(const c of [camC,camL,camJ])c.updateMatrixWorld();
 document.getElementById('ov').innerHTML=svg;
 ch.fx.gt.value=t;ch.fx.flash.value=(Math.min(flash,0.9))*0.45;ch.fx.fcol.value.set(...fcol);ch.fx.zb.value=zb;ch.fx.mb.value.set(mbv[0],mbv[1]);ch.fx.fade.value=t>T_END-0.5?sm((t-(T_END-0.5))/0.45):0;
 caption(t,capY);labels(labs);ch.render();return true;};
window._TH={camC,chC,camL,chLk,camJ,chJ};if(location.hash=='#clean'){for(const id of ['cap','labels','ov','hov','tag'])document.getElementById(id).style.visibility='hidden';}window.ready=true;
