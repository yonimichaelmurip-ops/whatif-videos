// ===== 24 Des (EP #54) VERSI ULANG: metode sea-creature-reel (satu tokoh oranye, penghitung ketinggian, transisi fisik), 60 fps =====
await loadReal(['soldier','michelle']);
ASSET.soldier.animations.forEach(c=>{c.tracks=c.tracks.filter(k=>!k.name.endsWith('.position'));});
const CTA=S[S.length-1];const WT=TJ.groups;
const fin=(t,a,b,f=0.3)=>sm((t-a)/f)*(1-sm((t-b+f)/f));
let labs=[];const CUP0=CTA-3.6;
const ACC=(t,w,a0,a1,y=700)=>{if(t>=a0&&t<a1)labs.push({kind:'acc',x:540,y,t:w,a:fin(t,a0,a1,0.35)});};
const wT=(s,after=0)=>{for(const g of WT)for(const x of g.w)if(x.t>=after&&x.w.startsWith(s))return x.t;return null;};
const tTel=wT('teleport'),tPan=wT('pantai'),tPunc=wT('puncak'),tMah=wT('Mahameru'),tBer=wT('berapa'),tFilm=wT('film'),tSek=wT('sekejap'),tTiga=wT('tiga'),tMet=wT('meter'),tHut=wT('hutan'),tAwan=wT('awan'),
 tAtap=wT('atap'),tPus=wT('pusing'),tMual=wT('mual'),tLih=wT('Lihat'),tTar=wT('tarikan'),tTip=wT('tipis'),tRen=wT('renggang'),tDar=wT('Darahmu'),tKur=wT('kekurangan'),tItu=wT('Itu'),tPel=wT('pelan'),tTam=wT('menambah'),tSel=wT('sel',tItu),tMer=wT('merah'),
 tJaw=wT('Jawabannya'),tSep=wT('sepertiga');
const HERO='#E8661E';const ORANGE=await loadT('assets/michelle_orange.png');ORANGE.flipY=false;
const dressHero=p=>p.traverse(o=>{if((o.isMesh||o.isSkinnedMesh)&&o.material&&o.material.map){o.material.map=ORANGE;o.material.needsUpdate=true;}});
const nfmt=n=>Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.');
function cloudLayer(y,size,col,dens=0.6){const m=new THREE.Mesh(new THREE.PlaneGeometry(size,size,1,1),new THREE.ShaderMaterial({uniforms:{gt:{value:0},col:{value:new THREE.Color(col)},sun:{value:new THREE.Color(0xffc890)},d:{value:dens}},transparent:true,depthWrite:false,side:THREE.DoubleSide,fog:false,
 vertexShader:`varying vec2 vU;void main(){vU=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}`,
 fragmentShader:NOISE0+`uniform float gt,d;uniform vec3 col,sun;varying vec2 vU;void main(){vec2 p=vU*14.0;float n=fbm(vec3(p.x+gt*0.02,p.y,gt*0.03))*0.5+0.5;float n2=fbm(vec3(p*3.1,gt*0.05+3.0))*0.5+0.5;
  float a=smoothstep(0.38,0.7,n*0.85+n2*0.3)*d;vec3 c=mix(col*0.75,col,n2)+sun*pow(n2,3.0)*0.35;float edge=smoothstep(0.5,0.3,length(vU-0.5));gl_FragColor=vec4(c,a*edge);}`}));m.rotation.x=-Math.PI/2;m.position.y=y;return m;}
const smokeTex=ctex(256,256,(g,w,h)=>{for(let i=0;i<60;i++){const x=w/2+(rnd()-0.5)*90,y=h/2+(rnd()-0.5)*90,r=30+rnd()*60;const q=g.createRadialGradient(x,y,0,x,y,r);const v=150+rnd()*80;q.addColorStop(0,`rgba(${v},${v-8},${v-14},0.18)`);q.addColorStop(1,`rgba(${v},${v},${v},0)`);g.fillStyle=q;g.fillRect(0,0,w,h);}});
function plume(sc,N,base,col=0x9a9088){const ps=[];for(let i=0;i<N;i++){const m=new THREE.Sprite(new THREE.SpriteMaterial({map:smokeTex,color:col,transparent:true,depthWrite:false,opacity:0}));m.userData={ph:i/N,r:rnd(),a:rnd()*6.283};sc.add(m);ps.push(m);}
 return {ps,upd(t,str=1,wind=[1,0]){ps.forEach(m=>{const d=m.userData;const age=(t*0.09+d.ph)%1;const h=age*140*str;m.position.set(base.x+wind[0]*h*0.9+Math.cos(d.a)*age*20,base.y+h,base.z+wind[1]*h*0.9+Math.sin(d.a)*age*20);m.scale.setScalar(12+age*90*str);m.material.opacity=0.65*sm(age/0.08)*(1-age)*str;m.material.rotation=d.a+age;});}};}

// ================= VOLCANO (Semeru) =================
const vs=new THREE.Scene();const camV=new THREE.PerspectiveCamera(34,W/H,0.3,8000);vs.fog=new THREE.FogExp2(0xc8b8b0,0.0009);
const vSunD=V3(0.55,0.17,0.75).normalize();const VSKY=new THREE.Mesh(new THREE.SphereGeometry(5000,64,32),skyMat(0x34507c,0xffb27a,vSunD,0xffd090,1.2));vs.add(VSKY);
const vHemi=new THREE.HemisphereLight(0x8fa8ff,0x4a4058,0.9);vs.add(vHemi);const vSun=sunLight(vs,0xffc898,3.4,vSunD.clone().multiplyScalar(300),40);vSun.shadow.mapSize.set(2048,2048);
const SUMMIT=V3(0,368,0);// 1 unit = 10 m
const volH=(x,z)=>{const r=Math.hypot(x,z);const cone=368*Math.exp(-Math.pow(r/420,1.05))-4;const cr=-14*Math.exp(-Math.pow(r/26,2));const gul=Math.pow(Math.abs(Math.sin(Math.atan2(z,x)*9+fbmJ(x*0.004,1,z*0.004,2)*3)),6)*-8*smoothstepJ(60,260,r);
 return cone+cr+gul+fbmJ(x*0.01,2,z*0.01,4)*8*smoothstepJ(30,200,r)+fbmJ(x*0.06,3,z*0.06,3)*1.5;};
{const g=new THREE.PlaneGeometry(4400,4400,360,360);g.rotateX(-Math.PI/2);const p=g.attributes.position;const col=[];const c=new THREE.Color();
 for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);const y=volH(x,z);p.setY(i,y);const n=fbmJ(x*0.02,4,z*0.02,3);const k=smoothstepJ(170,215,y+n*25);
  c.setRGB(lerp(0.24,0.5,k)+n*0.04,lerp(0.34,0.47,k)+n*0.04,lerp(0.18,0.45,k)+n*0.04);col.push(c.r,c.g,c.b);}
 g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));g.computeVertexNormals();
 const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({vertexColors:true,map:noiseTex([120,120],170,70,140000),bumpMap:noiseTex([120,120]),bumpScale:2,roughness:0.95}));m.receiveShadow=true;vs.add(m);}
// forest on lower slopes (instanced cones)
{const N=6000;const tg=new THREE.ConeGeometry(2.2,9,7);tg.translate(0,4.5,0);const im=new THREE.InstancedMesh(tg,new THREE.MeshStandardMaterial({color:0x1f3a1c,roughness:0.9}),N);const m4=new THREE.Matrix4(),q=new THREE.Quaternion(),c=new THREE.Color();let k=0;
 for(let i=0;i<N*3&&k<N;i++){const a=rnd()*6.283,r=160+rnd()*700;const x=Math.cos(a)*r,z=Math.sin(a)*r;const y=volH(x,z);if(y>190)continue;m4.compose(V3(x,y-0.5,z),q,V3(1,0.7+rnd()*0.8,1));im.setMatrixAt(k,m4);c.setHSL(0.3+rnd()*0.05,0.35,0.1+rnd()*0.08);im.setColorAt(k,c);k++;}im.count=k;vs.add(im);}
const CLOUD=cloudLayer(150,7000,0xfff2ea,0.95);vs.add(CLOUD);const CLOUD2=cloudLayer(130,7000,0xf0e0e0,0.7);vs.add(CLOUD2);
const PLUME=plume(vs,46,V3(18,volH(18,-10)+2,-10));
const GIRL=realPerson('michelle','idle');GIRL.position.copy(V3(-6,volH(-6,22),22));GIRL.rotation.y=0.6;dressHero(GIRL);vs.add(GIRL);
// teleport column
const TCOL=new THREE.Mesh(new THREE.CylinderGeometry(1.2,1.2,60,32,1,true),new THREE.MeshBasicMaterial({map:ctex(64,512,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'rgba(140,200,255,0)');q.addColorStop(0.8,'rgba(170,220,255,0.9)');q.addColorStop(1,'rgba(255,255,255,1)');g.fillStyle=q;g.fillRect(0,0,w,h);}),transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide}));vs.add(TCOL);
const TRING=new THREE.Mesh(new THREE.RingGeometry(0.8,1.2,64),new THREE.MeshBasicMaterial({color:0xaad8ff,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide}));TRING.rotation.x=-Math.PI/2;vs.add(TRING);
const SPARK=(()=>{const N=500,P=new Float32Array(N*3);const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(P,3));const Sd=[];for(let i=0;i<N;i++)Sd.push([rnd()*6.283,rnd(),rnd()]);
 const m=new THREE.Points(g,new THREE.PointsMaterial({color:0xbfe4ff,size:0.18,map:GW,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));vs.add(m);return {m,P,Sd,g,N};})();
const chV=chain(vs,camV,{bloom:0.5,aperture:0.00008,focus:10,grade:[1.03,1.0,0.97]});chV.fx.vig.value=0.6;

// ================= BEACH (0 mdpl, teal world) =================
const es=new THREE.Scene();const camE=new THREE.PerspectiveCamera(34,W/H,0.1,5000);es.fog=new THREE.FogExp2(0xa6d2cf,0.0035);es.environment=ENV;
const eSunD=V3(0.75,0.5,0.25).normalize();es.add(new THREE.Mesh(new THREE.SphereGeometry(3000,48,24),skyMat(0x2f86aa,0xd8efe9,eSunD,0xfff4d8,0.7)));
es.add(new THREE.HemisphereLight(0xd2f0ff,0x8a7a5a,1.0));const eSun=sunLight(es,0xfff0d8,2.8,eSunD.clone().multiplyScalar(60),10);
const beachH=(x,z)=>(z+5)*0.07+fbmJ(x*0.08,5,z*0.08,3)*0.12-0.02;
{const g=new THREE.PlaneGeometry(240,240,220,220);g.rotateX(-Math.PI/2);g.translate(0,0,60);const p=g.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,beachH(p.getX(i),p.getZ(i)));g.computeVertexNormals();
 const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({color:0xc9b892,map:noiseTex([50,50],150,60,140000),bumpMap:noiseTex([90,90]),bumpScale:0.6,roughness:0.95}));m.receiveShadow=true;es.add(m);}
const SEA=new THREE.Mesh(new THREE.PlaneGeometry(6000,6000),new THREE.MeshPhysicalMaterial({color:0x2a7f80,roughness:0.12,bumpMap:noiseTex([700,700],128,110,160000),bumpScale:0.35,envMapIntensity:1.3,clearcoat:0.6}));SEA.rotation.x=-Math.PI/2;SEA.position.y=0.0;es.add(SEA);
const FOAM=new THREE.Mesh(new THREE.PlaneGeometry(240,1.4),new THREE.MeshBasicMaterial({map:ctex(1024,64,(g,w,h)=>{for(let i=0;i<4000;i++){g.fillStyle=`rgba(255,255,255,${0.1+rnd()*0.4})`;g.fillRect(rnd()*w,h*0.3+rnd()*h*0.4,2+rnd()*8,1+rnd()*3);}},[8,1]),transparent:true,depthWrite:false,opacity:0.8}));FOAM.rotation.x=-Math.PI/2;FOAM.position.set(0,0.03,-5.2);es.add(FOAM);
for(let i=0;i<22;i++){const x=-7+rnd()*5.5,z=-4+rnd()*4;rock(es,x,beachH(x,z),z,0.05+rnd()*0.18,0x8c8470);}
const GIRLB=realPerson('michelle','idle');GIRLB.position.set(0,beachH(0,0),0);GIRLB.rotation.y=0.55;dressHero(GIRLB);es.add(GIRLB);
const ECOL=new THREE.Mesh(new THREE.CylinderGeometry(0.7,0.7,80,32,1,true),new THREE.MeshBasicMaterial({map:ctex(64,512,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'rgba(255,170,90,0)');q.addColorStop(0.8,'rgba(255,190,120,0.9)');q.addColorStop(1,'rgba(255,255,255,1)');g.fillStyle=q;g.fillRect(0,0,w,h);}),transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,opacity:0}));ECOL.position.set(0,40,0);es.add(ECOL);
const ESP=(()=>{const N=400,P=new Float32Array(N*3);const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(P,3));const Sd=[];for(let i=0;i<N;i++)Sd.push([rnd()*6.283,rnd(),rnd()]);
 const m=new THREE.Points(g,new THREE.PointsMaterial({color:0xffc090,size:0.06,map:GW,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,opacity:0}));es.add(m);return {m,P,Sd,g,N};})();
const chE=chain(es,camE,{bloom:0.45,aperture:0.00025,focus:5,grade:[0.97,1.02,1.03]});chE.fx.vig.value=0.55;

// hero light streak for the rise (the teleporting girl as an orange light)
const HSTREAK=[0,1,2,3,4,5,6,7].map(i=>{const s=new THREE.Sprite(new THREE.SpriteMaterial({map:GW,color:new THREE.Color(HERO),transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,fog:false}));vs.add(s);return s;});
const riseP=u=>{const a0=Math.atan2(390,300),a1=Math.atan2(22,-6);const r=lerp(492,23,u);const a=lerp(a0,a0+0.25,u);let x=Math.cos(a)*r,z=Math.sin(a)*r;if(u>0.92){const k=(u-0.92)/0.08;x=lerp(x,-6,k);z=lerp(z,22,k);}return V3(x,volH(x,z)+2.2,z);};

// ================= AIR (one breath, gray-blue world) =================
const as_=new THREE.Scene();as_.background=new THREE.Color(0x1b2836);as_.fog=new THREE.FogExp2(0x1b2836,0.05);const camA=new THREE.PerspectiveCamera(40,W/H,0.05,300);as_.environment=ENV;
as_.add(new THREE.HemisphereLight(0xbfd8ff,0x15161c,0.8));{const k=new THREE.DirectionalLight(0xfff0e0,2.4);k.position.set(5,8,6);as_.add(k);const rmL=new THREE.DirectionalLight(0x7fb8ff,1.5);rmL.position.set(-6,-2,-4);as_.add(rmL);}
const MG=new THREE.SphereGeometry(0.15,24,16);
const O2I=new THREE.InstancedMesh(MG,new THREE.MeshPhysicalMaterial({color:0xe6f6ff,roughness:0.25,clearcoat:1,emissive:0x0c1c28}),900);const N2I=new THREE.InstancedMesh(MG,new THREE.MeshPhysicalMaterial({color:0x667586,roughness:0.45,clearcoat:0.4}),2400);as_.add(O2I,N2I);
const AMOL=[];for(let i=0;i<1650;i++){AMOL.push({o:i<450,p:[(rnd()-0.5)*9,(rnd()-0.5)*16,8-rnd()*40],r:[rnd()*6,rnd()*6,rnd()*6],v:rnd(),k:rnd()});}
const HMOL=new THREE.Group();{const hm=new THREE.MeshPhysicalMaterial({color:0xE8661E,roughness:0.28,clearcoat:1,emissive:0x6a2200});const a=new THREE.Mesh(MG,hm);a.position.x=-0.12;const b=a.clone();b.position.x=0.12;HMOL.add(a,b);const gl=glowSpr(glowTex(255,140,60),1.2);gl.material.opacity=0.55;HMOL.add(gl);}as_.add(HMOL);
const ALV=new THREE.Mesh(new THREE.SphereGeometry(30,64,48),new THREE.MeshPhysicalMaterial({color:0xc4505a,roughness:0.5,clearcoat:0.5,map:vein0(),bumpMap:vein0(),bumpScale:1.2,side:THREE.BackSide}));ALV.position.set(0,0,-58);as_.add(ALV);
function vein0(){return ctex(1024,1024,(g,w,h)=>{g.fillStyle='#b8454f';g.fillRect(0,0,w,h);g.strokeStyle='rgba(110,20,35,0.55)';for(let i=0;i<260;i++){g.lineWidth=1+rnd()*3;g.beginPath();let x=rnd()*w,y=rnd()*h;g.moveTo(x,y);for(let k=0;k<6;k++){x+=(rnd()-0.5)*80;y+=(rnd()-0.5)*80;g.lineTo(x,y);}g.stroke();}},[4,4]);}
const chA=chain(as_,camA,{bloom:0.45,aperture:0.0005,focus:2.4,grade:[1.0,1.0,1.03]});chA.fx.vig.value=0.65;

// ================= ON-SCREEN TEXT (question, counter, answer) =================
{const st=document.createElement('style');st.textContent=`#cnt{position:absolute;left:0;width:1080px;top:150px;text-align:center;font-family:'MON';font-weight:800;pointer-events:none}
#cnt .q{font-size:58px;line-height:1.14;color:#fff;-webkit-text-stroke:10px #15110d;paint-order:stroke fill;margin-bottom:18px}
#cnt .n{font-size:132px;line-height:1.0;color:#FFD54A;-webkit-text-stroke:14px #15110d;paint-order:stroke fill;white-space:nowrap}
#cnt .n small{font-size:56px;color:#fff;margin-left:16px}
#cnt .a{font-size:112px;line-height:1.02;color:#FFD54A;-webkit-text-stroke:14px #15110d;paint-order:stroke fill;white-space:nowrap}
#cnt .s{font-size:40px;color:#fff;-webkit-text-stroke:8px #15110d;paint-order:stroke fill;margin-top:10px;text-transform:uppercase;letter-spacing:.04em}
#cnt .s.r{color:#ffb0a0}`;document.head.appendChild(st);const d=document.createElement('div');d.id='cnt';document.body.appendChild(d);}
const CNT=document.getElementById('cnt');
function hud({q=0,qa=0,n=null,na=0,sub='',sa=0,red=false,ans=0,ans2=0}){let h='';
 if(qa>0.01)h+=`<div class="q" style="opacity:${qa.toFixed(2)}">${q}</div>`;
 if(ans>0.01){h+=`<div><div class="s" style="margin:0 0 8px;opacity:${ans.toFixed(2)}">di puncak Mahameru, tiap napas</div><div style="opacity:${ans2.toFixed(2)};transform:scale(${(0.9+0.1*eo(ans2)).toFixed(3)})"><div class="a">± 1/3 OKSIGEN</div><div class="s">hilang</div></div></div>`;}
 else if(na>0.01&&n!==null)h+=`<div style="opacity:${na.toFixed(2)}"><div class="n">${nfmt(n)}<small>MDPL</small></div>${sub?`<div class="s${red?' r':''}" style="opacity:${sa.toFixed(2)}">${sub}</div>`:''}</div>`;
 CNT.innerHTML=h;}
// ================= BLOOD VESSEL (RBC) =================
const bs=new THREE.Scene();bs.background=new THREE.Color(0x200406);bs.fog=new THREE.FogExp2(0x2a0507,0.06);const camB=new THREE.PerspectiveCamera(40,W/H,0.05,200);bs.environment=ENV;
bs.add(new THREE.HemisphereLight(0xffb0a0,0x300404,0.6));const bL=new THREE.PointLight(0xffd0c0,38,30,1.5);bs.add(bL);
const vein=ctex(1024,1024,(g,w,h)=>{g.fillStyle='#8a1a1c';g.fillRect(0,0,w,h);g.strokeStyle='rgba(60,5,10,0.5)';for(let i=0;i<220;i++){g.lineWidth=1+rnd()*4;g.beginPath();let x=rnd()*w,y=rnd()*h;g.moveTo(x,y);for(let k=0;k<6;k++){x+=(rnd()-0.5)*90;y+=(rnd()-0.5)*90;g.lineTo(x,y);}g.stroke();}
 for(let i=0;i<20000;i++){g.fillStyle=`rgba(${rnd()>0.5?'200,90,80':'50,5,8'},0.08)`;g.fillRect(rnd()*w,rnd()*h,2,2);}},[3,10]);
const TUBE=new THREE.Mesh(new THREE.CylinderGeometry(3,3,200,64,40,true),new THREE.MeshPhysicalMaterial({map:vein,bumpMap:vein,bumpScale:2,roughness:0.4,clearcoat:0.6,side:THREE.BackSide}));TUBE.rotation.x=Math.PI/2;bs.add(TUBE);
const rbcP=[];for(let i=0;i<=24;i++){const a=i/24*Math.PI;const x=Math.sin(a)*1.0;const y=Math.cos(a);const th=0.18+0.32*Math.pow(Math.sin(a),0.6)*(1-0.55*Math.exp(-Math.pow(Math.sin(a)*1.0/0.45,2)));rbcP.push(new THREE.Vector2(x,y*th));}
const RBCG=new THREE.LatheGeometry(rbcP,48);RBCG.rotateX(Math.PI/2);
const RBC=new THREE.InstancedMesh(RBCG,new THREE.MeshPhysicalMaterial({color:0xc8222a,roughness:0.35,clearcoat:0.7,clearcoatRoughness:0.3,sheen:0.6,sheenColor:new THREE.Color(0xff8080)}),700);bs.add(RBC);
const RB=[];for(let i=0;i<700;i++)RB.push([rnd()*6.283,0.95+Math.sqrt(rnd())*1.6,rnd()*200-100,rnd()*6,rnd()*6,0.4+rnd()*0.4,i/700]);
const chB=chain(bs,camB,{bloom:0.4,aperture:0.0006,focus:4,grade:[1.02,1.0,0.98]});chB.fx.vig.value=0.75;

const HCELL=new THREE.Group();{const c=new THREE.Mesh(RBCG,new THREE.MeshPhysicalMaterial({color:0xb81c26,roughness:0.35,clearcoat:0.7,sheen:0.6,sheenColor:new THREE.Color(0xff8080)}));c.scale.setScalar(0.3);HCELL.add(c);
 const hm=new THREE.MeshPhysicalMaterial({color:0xE8661E,roughness:0.28,clearcoat:1,emissive:0x7a2800});const a=new THREE.Mesh(new THREE.SphereGeometry(0.075,20,14),hm);a.position.set(-0.06,0.03,0.14);const b=a.clone();b.position.x=0.06;HCELL.add(a,b);const gl=glowSpr(glowTex(255,140,60),0.5);gl.position.set(0,0.02,0.13);gl.material.opacity=0.6;gl.scale.setScalar(0.55);HCELL.add(gl);}bs.add(HCELL);
// ================= RENDER =================
const CUTS=[S[3],S[4]];
const Q='Teleport dari pantai ke puncak Mahameru,<br>berapa oksigen yang hilang?';
window.renderFrame=function(t){let svg='';labs=[];let capY=1440;const yonsOn=t<S[1]-0.2||t>=CUP0;if(yonsOn)capY=930;
 const L=(x,y,txt,a,o={})=>labs.push(Object.assign({x,y,t:txt,a},o));let flash=0,zb=0,ch,fcol=[1,1,1];let H={};
 const mode=t<S[1]?'hook':t<S[2]?'rise':t<S[3]?'summit':t<S[4]?'air':t<S[5]?'blood':'answer';R.toneMappingExposure=1.0;
 const mbv=whip(t,CUTS,[0,1],0.18,0.06);
 if(mode==='hook'){ch=chE;const G=GIRLB.position;GIRLB.userData.P.update(t);SEA.material.bumpMap.offset.set(t*0.004,t*0.009);FOAM.material.opacity=0.55+0.3*Math.sin(t*1.3);FOAM.position.z=-5.2+Math.sin(t*1.3)*0.35;
  const T1=S[1];const tel=sm((t-(T1-1.3))/1.0);ECOL.material.opacity=tel*0.9;ECOL.scale.set(1+tel*0.6,1,1+tel*0.6);ESP.m.material.opacity=tel;
  for(let i=0;i<ESP.N;i++){const s=ESP.Sd[i];const a=s[0]+t*3;const y=((s[1]*2.4+t*2.2)%2.4);ESP.P.set([G.x+Math.cos(a)*(0.35+s[2]*0.4),G.y+y,G.z+Math.sin(a)*(0.35+s[2]*0.4)],i*3);}ESP.g.attributes.position.needsUpdate=true;
  GIRLB.visible=t<T1-0.15;
  rig(camE,[[0,[3.6,1.0,9.4],[0.9,2.2,0],32,0.02],[tBer||1.5,[3.9,1.1,8.8],[0.85,2.15,0],32,0],[T1-1.0,[3.4,1.2,7.6],[0.7,2.05,0],33,-0.01],[T1+0.2,[1.8,2.4,3.8],[0.3,3.5,0],42,-0.03]],t,0.012,21);
  chE.bok.uniforms.focus.value=camE.position.distanceTo(G.clone().add(V3(0,1,0)));
  flash=Math.max(t<0.25?0.5*(1-t/0.25):0,sm((t-(T1-0.45))/0.45)*0.95);fcol=[1,0.97,0.92];
  H={q:Q,qa:fin(t,0.05,T1-0.2,0.3),n:0,na:sm((t-0.6)/0.4)*(1-sm((t-T1+0.2)/0.2)),sub:'pantai',sa:sm((t-(tPan||1)+0.1)/0.3)};
 } else if(mode==='rise'||mode==='summit'||mode==='answer'){ch=chV;CLOUD.material.uniforms.gt.value=t;CLOUD2.material.uniforms.gt.value=t+20;PLUME.upd(t,1,[0.9,0.3]);
  const G=GIRL.position;GIRL.userData.P.update(t);TCOL.visible=TRING.visible=SPARK.m.visible=false;HSTREAK.forEach(s=>s.visible=false);
  if(mode==='rise'){const T0=S[1],T1=S[2];GIRL.visible=false;const u=clamp((t-T0)/(T1-T0-0.25));const ue=1-Math.pow(1-u,1.6);
   HSTREAK.forEach((s,i)=>{const uu=Math.max(0,ue-i*0.018);const p=riseP(uu);s.visible=true;s.position.copy(p);s.scale.setScalar((i?22:40)*(1-i*0.08)*lerp(0.12,1,1-Math.pow(ue,3)));s.material.opacity=(i?0.7:1)*(1-i*0.08);});
   const hp=riseP(ue);const back=riseP(Math.max(0,ue-0.06));const dir=hp.clone().sub(back).normalize();
   const rad=V3(hp.x,0,hp.z).normalize(),side=V3(-rad.z,0,rad.x);const cp=hp.clone().add(rad.clone().multiplyScalar(lerp(9,300,1-Math.pow(ue,3)))).add(side.multiplyScalar(lerp(4,170,1-Math.pow(ue,3)))).add(V3(0,lerp(2.5,70,1-Math.pow(ue,3)),0));const gy=volH(cp.x,cp.z)+2.5;if(cp.y<gy)cp.y=gy;
   camV.position.copy(cp);camV.up.set(Math.sin(lerp(-0.06,0,ue)),1,0);camV.fov=lerp(48,36,ue);camV.updateProjectionMatrix();camV.lookAt(hp.clone().lerp(V3(0,340,0),lerp(0,0.45,1-Math.pow(ue,3))).add(V3(0,lerp(1.2,30,1-Math.pow(ue,3)),0)));
   const mist=Math.exp(-Math.pow((cp.y-140)/12,2));flash=Math.max(sm(1-(t-T0)/0.5)*0.95,mist*0.85);fcol=[1,0.98,0.96];
   const ua=clamp((t-T0)/(tMet+0.15-T0));const alt=3676*(1-Math.pow(1-sm(ua)*0.5-ua*0.5,1.7));const sub=t<tSek-0.1?'tanpa mendaki':t<tHut-0.1?'dalam sekejap':t<tAwan-0.1?'menembus hutan':'menembus awan';
   H={n:alt,na:1,sub,sa:1};chV.bok.uniforms.focus.value=camV.position.distanceTo(hp);
  } else if(mode==='summit'){const T0=S[2],T1=S[3];GIRL.visible=true;R.toneMappingExposure=1.2;const w=sm((t-tPus+0.2)/0.8);const k=w*(0.6+0.4*Math.sin(t*3.1));
   const arr=sm(1-(t-T0)/0.5);HSTREAK[0].visible=arr>0.01;HSTREAK[0].position.copy(G).add(V3(0,1,0));HSTREAK[0].scale.setScalar(4*arr);HSTREAK[0].material.opacity=arr;
   const push=sm((t-(T1-0.55))/0.55);
   rig(camV,[[T0,[G.x+7,G.y+1.0,G.z+7.5],[G.x,G.y+1.2,G.z],34,0.02],[tPus,[G.x+3.2,G.y+1.4,G.z+3.8],[G.x,G.y+1.4,G.z],32,0.05*k],[T1-0.55,[G.x+2.6,G.y+1.55,G.z+3.4],[G.x,G.y+1.4,G.z],32,-0.08*k],[T1,[G.x+0.35,G.y+1.62,G.z+0.6],[G.x,G.y+1.6,G.z],34,0]],t,0.1*w,15);
   if(w>0.01&&push<0.99){camV.up.set(Math.sin(Math.sin(t*1.7)*0.12*w*(1-push)),1,0).normalize();camV.lookAt(G.x,G.y+1.5,G.z);}
   zb=(0.22+0.22*Math.sin(t*2.3))*w*(1-push)+push*0.5;chV.fx.sat.value=lerp(0.92,0.6,w);chV.fx.vig.value=0.6+0.3*w*(0.5+0.5*Math.sin(t*2.3));
   flash=Math.max(arr*0.9,push*push*0.95);fcol=arr>0.01?[1,0.85,0.7]:[0.92,0.96,1];
   const sub=t<tPus-0.1?'atap Pulau Jawa':t<tMual-0.1?'pusing':'pusing & mual';H={n:3676,na:1,sub,sa:1,red:t>=tPus-0.1};chV.bok.uniforms.focus.value=camV.position.distanceTo(G);
  } else {const T0=S[5];GIRL.visible=true;const pb=eo((t-T0)/1.7);
   rig(camV,[[T0,[G.x+0.8,G.y+1.6,G.z+1.4],[G.x,G.y+1.4,G.z],36,0],[T0+0.9,[G.x+30,G.y+14,G.z+40],[G.x,G.y,G.z],40,-0.04],[T0+1.7,[430,330,610],[0,300,0],40,0],[T_END,[470,345,650],[0,305,0],39,0.01]],t,0.02,16);
   zb=(1-pb)*0.7*sm((t-T0)/0.15);flash=sm(1-(t-T0)/0.4)*0.9;fcol=[1,0.95,0.92];chV.fx.sat.value=0.95;chV.fx.vig.value=0.55;
   const gp=proj(G.clone().add(V3(0,1,0)),camV);if(pb>0.7&&t<CTA)L(clamp(gp.x+70,60,700),clamp(gp.y-150,500,1100),'kamu',sm((pb-0.7)/0.3)*(1-sm((t-CTA+0.3)/0.3)),{lx:gp.x,ly:gp.y});
   H={ans:sm((t-tJaw-0.9)/0.4),ans2:sm((t-tSep+0.15)/0.35)};
   if(t>=CTA+0.3){L(540,560,'<span>A</span>mendaki pelan',sm((t-CTA-0.3)/0.4));L(540,690,'<span>B</span>teleport ke puncak',sm((t-CTA-0.9)/0.4));}
   chV.bok.uniforms.focus.value=camV.position.distanceTo(V3(0,300,0));}
  if(mode!=='summit'){chV.fx.sat.value=0.92;}
  if(mode!=='rise'){const gy=volH(camV.position.x,camV.position.z)+0.8;if(camV.position.y<gy)camV.position.y=gy;}
 } else if(mode==='air'){ch=chA;const T0=S[3],T1=S[4];const thin=sm((t-tTip+0.1)/1.4);const dive=sm((t-(T1-0.7))/0.7);
  const cz=lerp(4,-12,(t-T0)/(T1-T0))-dive*dive*30;
  camA.position.set(Math.sin(t*0.5)*0.3,Math.cos(t*0.4)*0.2,cz);camA.up.set(Math.sin(t*0.3)*0.05,1,0);camA.fov=40+dive*18;camA.updateProjectionMatrix();
  const hp=V3(0.25+Math.sin(t*1.3)*0.08,-0.12+Math.cos(t*1.1)*0.06,cz-2.3);HMOL.position.copy(hp);HMOL.rotation.set(t*0.7,t*0.9,0.3);camA.lookAt(hp.x*0.5,hp.y*0.5,cz-6);
  const m4=new THREE.Matrix4(),q=new THREE.Quaternion(),e=new THREE.Euler();let io=0,in2=0;const spread=lerp(1,1.22,thin);
  for(const m of AMOL){const x=(m.p[0]+Math.sin(t*(0.5+m.v)+m.r[0])*0.4)*spread,y=(m.p[1]+Math.cos(t*(0.4+m.v)+m.r[1])*0.4)*spread,z=m.p[2]+Math.sin(t*0.3+m.r[2])*0.4;
   let s=1;if(m.o)s=m.k<lerp(1.01,0.64,thin)?1:Math.max(0,1-thin*3+(m.k-0.64)*0)*0;e.set(m.r[0]+t*m.v,m.r[1]+t*0.7*m.v,0);q.setFromEuler(e);
   const off=V3(0.13,0,0).applyQuaternion(q);for(const sg of [1,-1]){m4.compose(V3(x+off.x*sg,y+off.y*sg,z+off.z*sg),q,V3(s,s,s));if(m.o)O2I.setMatrixAt(io++,m4);else N2I.setMatrixAt(in2++,m4);}}
  O2I.count=io;N2I.count=in2;O2I.instanceMatrix.needsUpdate=true;N2I.instanceMatrix.needsUpdate=true;
  chA.bok.uniforms.focus.value=2.3;flash=Math.max(sm(1-(t-T0)/0.45)*0.9,dive*dive*0.95);fcol=dive>0.01?[0.75,0.12,0.12]:[0.92,0.96,1];
  const sub=t<tTip-0.15?'satu tarikan napas':'oksigen tiap napas ± 64%';H={n:3676,na:1,sub,sa:1};
  if(t>tTar-0.2){const hq=proj(hp,camA);L(clamp(hq.x+80,60,720),clamp(hq.y-230,420,1200),'oksigen',fin(t,tTar,T1-0.6),{lx:hq.x,ly:hq.y,c:HERO});}
 } else {ch=chB;const T0=S[4],T1=S[5];const m4=new THREE.Matrix4(),q=new THREE.Quaternion();const more=sm((t-tTam)/2.0);const vis=Math.floor(lerp(220,700,more));
  for(let i=0;i<700;i++){const r=RB[i];const z=((r[2]+t*9*r[5])%200+200)%200-100;q.setFromEuler(new THREE.Euler(r[3]+t*r[5],r[4]+t*0.6*r[5],0));const s=i<vis?(i<220?1:sm((more*700-i+30)/60)):0;
   m4.compose(V3(Math.cos(r[0])*r[1],Math.sin(r[0])*r[1],-z),q,V3(s*0.5,s*0.5,s*0.5));RBC.setMatrixAt(i,m4);}RBC.instanceMatrix.needsUpdate=true;
  rig(camB,[[T0,[0.5,0.4,7],[0,0,-6],40,0.08],[tItu,[-0.6,-0.2,5],[0,0,-6],38,-0.06],[T1,[0.3,0.5,3.2],[0,0,-8],40,0.1]],t,0.04,19);bL.position.copy(camB.position).add(V3(0,1,-2));
  const hp=camB.position.clone().add(V3(-0.3+Math.sin(t*1.7)*0.05,-0.18+Math.cos(t*1.3)*0.04,-2.4));HCELL.position.copy(hp);HCELL.rotation.set(0.5+t*0.3,0.3,t*0.2);HCELL.visible=true;
  const out=sm((t-(T1-0.45))/0.45);flash=Math.max(sm(1-(t-T0)/0.4)*0.9,out*out*0.95);fcol=out>0.01?[1,0.97,0.94]:[0.75,0.12,0.12];zb=out*0.6;
  const sub=t<tItu-0.1?'darah kurang oksigen':t<tTam-0.1?'naik pelan-pelan':'sel darah merah bertambah';H={n:3676,na:1,sub,sa:1,red:t<tItu-0.1};
  if(t>tDar){const hq=proj(hp,camB);L(clamp(hq.x+80,60,720),clamp(hq.y-260,420,1200),'oksigen',fin(t,tDar+0.1,tTam-0.1),{lx:hq.x,ly:hq.y,c:HERO});}
 }
 for(const c of [camV,camE,camA,camB])c.updateMatrixWorld();
 hud(H);document.getElementById('ov').innerHTML=svg;
 ch.fx.gt.value=t;ch.fx.flash.value=Math.min(flash,0.97);ch.fx.fcol.value.set(...fcol);ch.fx.zb.value=zb;ch.fx.mb.value.set(mbv[0],mbv[1]);ch.fx.fade.value=t>T_END-0.5?sm((t-(T_END-0.5))/0.45):0;
 caption(t,capY);labels(labs);ch.render();return true;};
window._TH={camV,chV,camE,chE,camA,chA,camB,chB};if(location.hash=='#clean'){for(const id of ['cap','labels','ov','hov','tag','cnt'])document.getElementById(id).style.visibility='hidden';}window.ready=true;
