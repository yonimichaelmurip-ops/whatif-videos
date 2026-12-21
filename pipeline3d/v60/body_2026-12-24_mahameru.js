// ===== 24 Des (EP #54): Bagaimana jika kamu tiba-tiba dipindahkan ke puncak Mahameru? — 60 fps, kamera dinamis =====
await loadReal(['soldier','michelle']);
ASSET.soldier.animations.forEach(c=>{c.tracks=c.tracks.filter(k=>!k.name.endsWith('.position'));});
const CTA=S[S.length-1];const WT=TJ.groups;
const fin=(t,a,b,f=0.3)=>sm((t-a)/f)*(1-sm((t-b+f)/f));
let labs=[];const CUP0=CTA-3.6;
const ACC=(t,w,a0,a1,y=700)=>{if(t>=a0&&t<a1)labs.push({kind:'acc',x:540,y,t:w,a:fin(t,a0,a1,0.35)});};
const wT=(s,after=0)=>{for(const g of WT)for(const x of g.w)if(x.t>=after&&x.w.startsWith(s))return x.t;return null;};
const tDip=wT('dipindahkan'),tPun=wT('puncak'),tMah=wT('Mahameru'),tMend=wT('mendaki'),tAtap=wT('atap'),tTiga=wT('tiga'),tMet=wT('meter'),tTar=wT('tarikan'),tDua=wT('dua',tTar),tPan=wT('pantai'),tPus=wT('pusing'),tMual=wT('mual'),tTanda=wT('tanda'),
 tEve=wT('Everest'),tSep=wT('sepertiga'),tTab=wT('tabung'),tPing=wT('pingsan'),tMenit=wT('menit'),tMak=wT('Makanya'),tAgar=wT('agar'),tSel=wT('sel'),tMer=wT('merah'),tTel=wT('teleport');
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
const vSunD=V3(0.55,0.3,0.75).normalize();const VSKY=new THREE.Mesh(new THREE.SphereGeometry(5000,64,32),skyMat(0x34507c,0xffb27a,vSunD,0xffd090,1.2));vs.add(VSKY);
const vHemi=new THREE.HemisphereLight(0xc0d0ff,0x605048,1.1);vs.add(vHemi);const vSun=sunLight(vs,0xffc898,3.4,vSunD.clone().multiplyScalar(300),40);vSun.shadow.mapSize.set(2048,2048);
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
const GIRL=realPerson('michelle','idle');GIRL.position.copy(V3(-6,volH(-6,22),22));GIRL.rotation.y=0.6;vs.add(GIRL);
const HIK=[0,1,2].map(i=>{const p=realPerson('soldier','walk');vs.add(p);return p;});
// teleport column
const TCOL=new THREE.Mesh(new THREE.CylinderGeometry(1.2,1.2,60,32,1,true),new THREE.MeshBasicMaterial({map:ctex(64,512,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'rgba(140,200,255,0)');q.addColorStop(0.8,'rgba(170,220,255,0.9)');q.addColorStop(1,'rgba(255,255,255,1)');g.fillStyle=q;g.fillRect(0,0,w,h);}),transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide}));vs.add(TCOL);
const TRING=new THREE.Mesh(new THREE.RingGeometry(0.8,1.2,64),new THREE.MeshBasicMaterial({color:0xaad8ff,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide}));TRING.rotation.x=-Math.PI/2;vs.add(TRING);
const SPARK=(()=>{const N=500,P=new Float32Array(N*3);const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(P,3));const Sd=[];for(let i=0;i<N;i++)Sd.push([rnd()*6.283,rnd(),rnd()]);
 const m=new THREE.Points(g,new THREE.PointsMaterial({color:0xbfe4ff,size:0.18,map:GW,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));vs.add(m);return {m,P,Sd,g,N};})();
const chV=chain(vs,camV,{bloom:0.5,aperture:0.00008,focus:10,grade:[1.03,1.0,0.97]});chV.fx.vig.value=0.6;

// ================= O2 JARS =================
const os=new THREE.Scene();os.background=new THREE.Color(0x0d1016);const camO=new THREE.PerspectiveCamera(30,W/H,0.1,300);os.environment=ENV;
os.add(new THREE.HemisphereLight(0xc0d4ff,0x101010,0.5));const oKey=sunLight(os,0xffffff,1.8,V3(6,12,10),10);const oRim=new THREE.DirectionalLight(0x7fb8ff,2);oRim.position.set(-6,4,-6);os.add(oRim);
{const fl=new THREE.Mesh(new THREE.PlaneGeometry(80,80),new THREE.MeshPhysicalMaterial({color:0x161a22,roughness:0.2,metalness:0.3,clearcoat:1}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;os.add(fl);}
const glass=new THREE.MeshPhysicalMaterial({color:0xffffff,transmission:1,roughness:0.03,ior:1.5,thickness:0.08,transparent:true,envMapIntensity:1.4,clearcoat:1});
const JARS=[-1.45,1.45].map((x,i)=>{const g=new THREE.Group();const j=new THREE.Mesh(new THREE.CylinderGeometry(1.25,1.25,4,64,1,true),glass);j.position.y=2;g.add(j);const b=new THREE.Mesh(new THREE.CylinderGeometry(1.3,1.35,0.15,64),PM(0x2a2e36,0.3,0.8));b.position.y=0.07;g.add(b);
 const lid=new THREE.Mesh(new THREE.CylinderGeometry(1.32,1.32,0.12,64),PM(0x2a2e36,0.3,0.8));lid.position.y=4.05;g.add(lid);g.position.x=x;shadowOn(g);os.add(g);return g;});
const oxM=new THREE.MeshPhysicalMaterial({color:0xe2463a,roughness:0.25,clearcoat:1,emissive:0x300404});const nM=new THREE.MeshPhysicalMaterial({color:0x6a8fd0,roughness:0.3,clearcoat:1});
const MOL=[];for(let j=0;j<2;j++)for(let i=0;i<60;i++){if(i%2)continue;const ox=i<30;const g=new THREE.Group();const a=new THREE.Mesh(new THREE.SphereGeometry(0.11,20,14),ox?oxM:nM);a.position.x=-0.09;const b=a.clone();b.position.x=0.09;g.add(a,b);os.add(g);
 MOL.push({g,j,ox,i,p:[rnd()*2-1,rnd()*3.6+0.2,rnd()*2-1],v:[rnd()-0.5,rnd()-0.5,rnd()-0.5],r:rnd()*6});}
const chO=chain(os,camO,{bloom:0.35,aperture:0.0002,focus:9,grade:[1,1,1.02]});chO.fx.vig.value=0.65;

// ================= EVEREST =================
const xs=new THREE.Scene();const camX=new THREE.PerspectiveCamera(32,W/H,0.5,9000);xs.fog=new THREE.FogExp2(0xa8c0e0,0.00035);
const xSunD=V3(-0.6,0.5,0.6).normalize();const XSKY=new THREE.Mesh(new THREE.SphereGeometry(6000,64,32),skyMat(0x0c2a66,0x8fb0e0,xSunD,0xffffff,0.4));xs.add(XSKY);
xs.add(new THREE.HemisphereLight(0xc8dcff,0x405060,0.8));const xSun=sunLight(xs,0xffffff,3.2,xSunD.clone().multiplyScalar(500),300);
const EVE=V3(0,884,0);
const eveH=(x,z)=>{const r=Math.hypot(x,z);const a=Math.atan2(z,x);const ridge=Math.pow(Math.abs(Math.cos(a*1.5)),3);const pk=884*Math.exp(-Math.pow(r/(300+ridge*160),1.25));return pk+ridgeJ(x*0.006,z*0.006,5)*90*smoothstepJ(40,700,r)+fbmJ(x*0.02,1,z*0.02,3)*14-60;};
{const g=new THREE.PlaneGeometry(5000,5000,340,340);g.rotateX(-Math.PI/2);const p=g.attributes.position;const col=[];
 for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);const y=eveH(x,z);p.setY(i,y);col.push(0,0,0);}
 g.computeVertexNormals();const nr=g.attributes.normal;for(let i=0;i<p.count;i++){const sl=nr.getY(i);const snow=smoothstepJ(0.55,0.75,sl+fbmJ(p.getX(i)*0.03,2,p.getZ(i)*0.03,2)*0.2);const v=lerp(0.22,0.95,snow);col[i*3]=v*0.95;col[i*3+1]=v*0.97;col[i*3+2]=v;}
 g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({vertexColors:true,bumpMap:noiseTex([90,90]),bumpScale:2,roughness:0.8}));m.receiveShadow=true;m.castShadow=true;xs.add(m);}
const SNOWP=plume(xs,40,V3(0,eveH(0,0)-30,0),0xffffff);
const chX=chain(xs,camX,{bloom:0.45,grade:[0.98,1.0,1.04]});chX.fx.vig.value=0.55;

// ================= BLOOD VESSEL (RBC) =================
const bs=new THREE.Scene();bs.background=new THREE.Color(0x200406);bs.fog=new THREE.FogExp2(0x2a0507,0.06);const camB=new THREE.PerspectiveCamera(40,W/H,0.05,200);bs.environment=ENV;
bs.add(new THREE.HemisphereLight(0xffb0a0,0x300404,0.6));const bL=new THREE.PointLight(0xffd0c0,60,30,1.5);bs.add(bL);
const vein=ctex(1024,1024,(g,w,h)=>{g.fillStyle='#8a1a1c';g.fillRect(0,0,w,h);g.strokeStyle='rgba(60,5,10,0.5)';for(let i=0;i<220;i++){g.lineWidth=1+rnd()*4;g.beginPath();let x=rnd()*w,y=rnd()*h;g.moveTo(x,y);for(let k=0;k<6;k++){x+=(rnd()-0.5)*90;y+=(rnd()-0.5)*90;g.lineTo(x,y);}g.stroke();}
 for(let i=0;i<20000;i++){g.fillStyle=`rgba(${rnd()>0.5?'200,90,80':'50,5,8'},0.08)`;g.fillRect(rnd()*w,rnd()*h,2,2);}},[3,10]);
const TUBE=new THREE.Mesh(new THREE.CylinderGeometry(3,3,200,64,40,true),new THREE.MeshPhysicalMaterial({map:vein,bumpMap:vein,bumpScale:2,roughness:0.4,clearcoat:0.6,side:THREE.BackSide}));TUBE.rotation.x=Math.PI/2;bs.add(TUBE);
const rbcP=[];for(let i=0;i<=24;i++){const a=i/24*Math.PI;const x=Math.sin(a)*1.0;const y=Math.cos(a);const th=0.18+0.32*Math.pow(Math.sin(a),0.6)*(1-0.55*Math.exp(-Math.pow(Math.sin(a)*1.0/0.45,2)));rbcP.push(new THREE.Vector2(x,y*th));}
const RBCG=new THREE.LatheGeometry(rbcP,48);RBCG.rotateX(Math.PI/2);
const RBC=new THREE.InstancedMesh(RBCG,new THREE.MeshPhysicalMaterial({color:0xc8222a,roughness:0.35,clearcoat:0.7,clearcoatRoughness:0.3,sheen:0.6,sheenColor:new THREE.Color(0xff8080)}),700);bs.add(RBC);
const RB=[];for(let i=0;i<700;i++)RB.push([rnd()*6.283,0.95+Math.sqrt(rnd())*1.6,rnd()*200-100,rnd()*6,rnd()*6,0.4+rnd()*0.4,i/700]);
const chB=chain(bs,camB,{bloom:0.4,aperture:0.0006,focus:4,grade:[1.02,1.0,0.98]});chB.fx.vig.value=0.75;

// ================= RENDER =================
const CUTS=[S[1],S[2],S[3],S[4],S[5],CTA];
window.renderFrame=function(t){let svg='';labs=[];let capY=1440;const yonsOn=t<S[1]-0.2||t>=CUP0;if(yonsOn)capY=930;
 const L=(x,y,txt,a,o={})=>labs.push(Object.assign({x,y,t:txt,a},o));let flash=0,zb=0,ch,fcol=[1,1,1];
 const mode=t<S[1]?'hook':t<S[2]?'climb':t<S[3]?'jar':t<S[4]?'sick':t<S[5]?'everest':t<CTA?'rbc':'cta';R.toneMappingExposure=1.0;
 const mbv=whip(t,CUTS,[1,0.3],0.2,0.075);
 if(mode==='hook'||mode==='climb'||mode==='sick'||mode==='cta'){ch=chV;CLOUD.material.uniforms.gt.value=t;CLOUD2.material.uniforms.gt.value=t+20;PLUME.upd(t,1,[0.9,0.3]);
  const G=GIRL.position;GIRL.userData.P.update(t);GIRL.visible=mode!=='climb';HIK.forEach(h=>h.visible=mode==='climb');
  const tel=t<1.4?sm(t/1.0)*(1-sm((t-1.1)/0.3)):0;TCOL.visible=TRING.visible=SPARK.m.visible=mode==='hook'&&t<2.2;TCOL.position.copy(G).add(V3(0,30,0));TCOL.material.opacity=tel*0.25;TCOL.scale.set(1+tel*0.3,1,1+tel*0.3);
  TRING.position.copy(G).add(V3(0,0.05,0));const rr=t<1.2?1:1+(t-1.2)*14;TRING.scale.setScalar(rr);TRING.material.opacity=t<1.2?tel:Math.max(0,1-(t-1.2)*1.2);
  for(let i=0;i<SPARK.N;i++){const s=SPARK.Sd[i];const a=s[0]+t*3;const y=((s[1]*4-t*3)%4+4)%4;SPARK.P.set([G.x+Math.cos(a)*(0.6+s[2]),G.y+y,G.z+Math.sin(a)*(0.6+s[2])],i*3);}SPARK.g.attributes.position.needsUpdate=true;SPARK.m.material.opacity=t<1.6?1:Math.max(0,1-(t-1.6)*2);
  GIRL.visible=GIRL.visible&&(mode!=='hook'||t>1.15);
  if(mode==='hook'){flash=Math.max(t<0.25?0.5*(1-t/0.25):0,Math.exp(-Math.abs(t-1.2)*10)*0.7);fcol=[0.85,0.92,1];
   rig(camV,[[0,[G.x+3,G.y+1.4,G.z+6],[G.x,G.y+1.4,G.z],34,0.05],[1.3,[G.x+4,G.y+1.6,G.z+5],[G.x,G.y+1.2,G.z],32,0],[tPun,[G.x+14,G.y+6,G.z+16],[G.x,G.y+2,G.z],34,-0.03],[S[1]+0.3,[G.x+60,G.y+30,G.z+80],[0,330,0],38,-0.06]],t,0.05,13);
   L(540,230,'TELEPORT',fin(t,0.2,tPun-0.1),{c:1});if(t>=tPun-0.2){L(540,230,'PUNCAK MAHAMERU',fin(t,tPun-0.1,S[1]+0.1),{c:1});}
  } else if(mode==='climb'){const T0=S[1],T1=S[2];HIK.forEach((h,i)=>{const s=0.55+(t-T0)*0.004-i*0.008;const a=0.35;const r=lerp(420,60,s);const x=Math.cos(a)*r+i*1.5,z=Math.sin(a)*r;h.position.set(x,volH(x,z),z);h.rotation.y=-a-Math.PI/2+Math.PI;h.userData.P.update(t+i*0.3);});
   const H0=HIK[0].position;rig(camV,[[T0,[H0.x+6,H0.y+1.5,H0.z+8],[H0.x,H0.y+1.4,H0.z],34,0.03],[tAtap,[H0.x+20,H0.y+10,H0.z+30],[H0.x-10,H0.y+8,H0.z-6],36,0],[tTiga,[H0.x+180,H0.y+90,H0.z+260],[0,250,0],40,-0.03],[T1+0.3,[260,380,380],[0,340,0],40,-0.06]],t,0.06,14);
   L(540,230,'FILM 5 CM',fin(t,T0+0.05,tAtap-0.1),{c:1});L(540,320,'mendaki berhari-hari',fin(t,tMend-0.1,tAtap-0.1));
   if(t>=tAtap-0.2){L(540,230,'ATAP PULAU JAWA',fin(t,tAtap-0.1,T1+0.1),{c:1});}
   const alt=t<tTiga?lerp(0,2100,sm((t-T0)/(tTiga-T0))):lerp(2100,3676,eo((t-tTiga)/(tMet-tTiga+0.3)));L(80,560,'ketinggian',fin(t,T0+0.3,T1+0.1),{b:nfmt(alt)+' MDPL',c:'#F2D9A6'});
  } else if(mode==='sick'){const T0=S[3],T1=S[4];const w=sm((t-T0)/0.8);const k=w*(0.6+0.4*Math.sin(t*3.1));
   rig(camV,[[T0,[G.x+2.2,G.y+1.6,G.z+2.8],[G.x,G.y+1.5,G.z],32,0.08*k],[T1,[G.x+1.4,G.y+1.7,G.z+2.2],[G.x,G.y+1.4,G.z],34,-0.1]],t,0.12*w,15);camV.up.set(Math.sin(Math.sin(t*1.7)*0.12*w),1,0).normalize();camV.lookAt(G.x,G.y+1.5,G.z);
   zb=0.25+0.25*Math.sin(t*2.3)*w;chV.fx.sat.value=lerp(0.9,0.55,w);chV.fx.vig.value=0.6+0.3*w*(0.5+0.5*Math.sin(t*2.3));
   L(540,230,'PUSING',fin(t,tPus-0.1,tMual-0.1),{c:'#ff9a8b'});if(t>=tMual-0.2)L(540,230,'MUAL',fin(t,tMual-0.1,tTanda-0.1),{c:'#ff9a8b'});if(t>=tTanda-0.2){L(540,230,'PENYAKIT KETINGGIAN',fin(t,tTanda-0.1,T1+0.1),{c:1});}
  } else {chV.fx.sat.value=0.9;chV.fx.vig.value=0.6;rig(camV,[[CTA,[G.x+5,G.y+2,G.z+7],[G.x,G.y+2.2,G.z],34,0.02],[T_END,[G.x-3,G.y+2.6,G.z+8],[G.x,G.y+2.6,G.z],36,-0.03]],t,0.04,16);
   L(540,230,'MENURUTMU…',sm((t-CTA-0.1)/0.4),{c:1});if(t>=CTA+0.3){L(540,470,'<span>A</span>mendaki pelan-pelan',sm((t-CTA-0.3)/0.4));L(540,600,'<span>B</span>teleport ke puncak',sm((t-CTA-0.9)/0.4));}}
  if(mode!=='sick'){chV.fx.sat.value=0.9;}
  {const gy=volH(camV.position.x,camV.position.z)+2.5;if(camV.position.y<gy){camV.position.y=gy;camV.lookAt(mode==='climb'?HIK[0].position.clone().add(V3(0,1.4,0)):G.clone().add(V3(0,1.5,0)));}}chV.bok.uniforms.focus.value=camV.position.distanceTo(mode==='climb'?HIK[0].position:G);
 } else if(mode==='jar'){ch=chO;const T0=S[2],T1=S[3];const show=sm((t-tDua+0.4)/0.8);
  MOL.forEach(m=>{const vis=m.j===0||(m.ox?m.i<20:m.i<40)||show<0.5;const drop=m.j===1&&((m.ox&&m.i>=20)||(!m.ox&&m.i>=40));
   const sp=0.9;for(let k=0;k<3;k++){}const x=Math.sin(t*sp*(0.6+m.v[0])+m.r)*0.95,y=1.9+Math.sin(t*sp*(0.5+m.v[1])+m.r*2)*1.6,z=Math.cos(t*sp*(0.7+m.v[2])+m.r*3)*0.95;
   m.g.position.set(JARS[m.j].position.x+x*(0.95),y,z);m.g.rotation.set(t*m.v[0]*3,t*m.v[1]*3,m.r);const sc=drop?Math.max(0.0001,1-show):1;m.g.scale.setScalar(sc);m.g.visible=sc>0.001;});
  rig(camO,[[T0,[0,3,21],[0,2,0],30,0.04],[tTar,[-1.5,2.8,18],[0,2.1,0],30,0],[tDua,[1.8,2.6,17.5],[0,2.1,0],32,-0.02],[T1+0.3,[0,4,16.5],[0,2.1,0],34,0.03]],t,0.02,17);chO.bok.uniforms.focus.value=camO.position.distanceTo(V3(0,2,0));
  L(540,230,'SETIAP TARIKAN NAPAS',fin(t,T0+0.05,tDua-0.1),{c:1});if(t>=tDua-0.2)L(540,230,'± 2/3 OKSIGEN',fin(t,tDua-0.1,T1+0.1),{c:1});
  const a=proj(V3(-1.45,4.4,0),camO),b=proj(V3(1.45,4.4,0),camO);const al=fin(t,T0+0.4,T1+0.1);L(a.x,a.y-40,'PANTAI',al);L(b.x,b.y-40,'MAHAMERU',al,{c:'#F2D9A6'});
  const pa=proj(V3(-1.45,-0.1,0),camO),pb=proj(V3(1.45,-0.1,0),camO);L(pa.x,pa.y+60,'O₂ 100%',al,{c:'#ff8a7a'});L(pb.x,pb.y+60,'O₂ ± '+Math.round(lerp(100,64,show))+'%',al,{c:'#ff8a7a'});
 } else if(mode==='everest'){ch=chX;const T0=S[4],T1=S[5];SNOWP.upd(t,1.2,[1,0.2]);
  rig(camX,[[T0,[1400,500,1600],[0,700,0],34,0.06],[tSep,[700,700,900],[0,820,0],32,0.02],[tTab,[300,840,420],[0,860,0],30,-0.03],[T1+0.3,[120,900,200],[0,880,0],30,-0.08]],t,2.0,18);
  L(540,230,'PUNCAK EVEREST',fin(t,T0+0.05,tSep-0.1),{c:1});L(540,320,'8.849 meter',fin(t,T0+0.4,tSep-0.1));
  if(t>=tSep-0.2){L(540,230,'OKSIGEN ± 1/3',fin(t,tSep-0.1,tPing-0.1),{c:'#ff9a8b'});}
  if(t>=tPing-0.2){L(540,230,'BISA PINGSAN',fin(t,tPing-0.1,T1+0.1),{c:'#ff9a8b'});L(540,320,'dalam hitungan menit',fin(t,tPing+0.3,T1+0.1));
   const a=fin(t,tPing,T1+0.1);const ang=((t-tPing)*1.2)%(Math.PI*2);svg+=`<g opacity="${a.toFixed(2)}"><circle cx="540" cy="620" r="90" fill="none" stroke="#E8DCC0" stroke-width="6"/><line x1="540" y1="620" x2="${540+Math.sin(ang)*70}" y2="${620-Math.cos(ang)*70}" stroke="#ff9a8b" stroke-width="7" stroke-linecap="round"/><rect x="526" y="510" width="28" height="18" rx="4" fill="#E8DCC0"/></g>`;}
  flash=t<T0+0.25?0.4*(1-(t-T0)/0.25):0;fcol=[1,1,1];
 } else {ch=chB;const T0=S[5],T1=CTA;const m4=new THREE.Matrix4(),q=new THREE.Quaternion();const more=sm((t-tAgar)/2.0);const vis=Math.floor(lerp(260,700,more));
  for(let i=0;i<700;i++){const r=RB[i];const z=((r[2]+t*9*r[5])%200+200)%200-100;q.setFromEuler(new THREE.Euler(r[3]+t*r[5],r[4]+t*0.6*r[5],0));const s=i<vis?(i<260?1:sm((more*700-i+30)/60)):0;
   m4.compose(V3(Math.cos(r[0])*r[1],Math.sin(r[0])*r[1],-z),q,V3(s*0.5,s*0.5,s*0.5));RBC.setMatrixAt(i,m4);}RBC.instanceMatrix.needsUpdate=true;
  rig(camB,[[T0,[0.6,0.4,6],[0,0,-6],40,0.1],[tSel,[-0.8,-0.3,4],[0,0,-6],38,-0.1],[T1+0.3,[0.4,0.6,2],[0,0,-8],40,0.15]],t,0.05,19);bL.position.copy(camB.position).add(V3(0,1,-2));
  L(540,230,'NAIK PELAN-PELAN',fin(t,T0+0.05,tSel-0.1),{c:1});if(t>=tSel-0.2){L(540,230,'SEL DARAH MERAH',fin(t,tSel-0.1,T1+0.1),{c:'#ff9a8b'});L(540,320,'makin banyak',fin(t,tSel+0.3,T1+0.1));}
  ACC(t,'aklimatisasi',tMak+0.3,tSel-0.2,1250);
 }
 for(const c of [camV,camO,camX,camB])c.updateMatrixWorld();
 document.getElementById('ov').innerHTML=svg;
 ch.fx.gt.value=t;ch.fx.flash.value=(Math.min(flash,0.9))*0.45;ch.fx.fcol.value.set(...fcol);ch.fx.zb.value=zb;ch.fx.mb.value.set(mbv[0],mbv[1]);ch.fx.fade.value=t>T_END-0.5?sm((t-(T_END-0.5))/0.45):0;
 caption(t,capY);labels(labs);ch.render();return true;};
window._TH={camV,chV,camO,chO,camX,chX,camB,chB};if(location.hash=='#clean'){for(const id of ['cap','labels','ov','hov','tag'])document.getElementById(id).style.visibility='hidden';}window.ready=true;
