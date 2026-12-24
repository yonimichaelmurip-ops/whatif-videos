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
const HERO='#E8661E';const LOOKP=new URLSearchParams(location.search).get('look')||'k';const LOOKK=LOOKP==='k';const KAR=LOOKK?await loadG('assets/karakter.glb'):null;const LOOKC=LOOKP==='c';const LOOKA=LOOKP!=='b';const ORANGE=await loadT(LOOKC?'assets/hero_silver.png':LOOKA?'assets/michelle_jacket.png':'assets/michelle_orange.png');const PUFF=LOOKC?await (await fetch('assets/hero_puffs.json')).json():null;ORANGE.flipY=false;
const {RoundedBoxGeometry}=await import('three/addons/geometries/RoundedBoxGeometry.js');
const fabric=(base,line)=>ctex(512,512,(g,w,h)=>{g.fillStyle=base;g.fillRect(0,0,w,h);for(let y=0;y<h;y+=4){g.fillStyle=`rgba(0,0,0,${0.08+rnd()*0.06})`;g.fillRect(0,y,w,1.5);}for(let x=0;x<w;x+=4){g.fillStyle=`rgba(255,255,255,${0.04+rnd()*0.04})`;g.fillRect(x,0,1.5,h);}g.strokeStyle=line;g.lineWidth=5;g.setLineDash([10,8]);g.strokeRect(14,14,w-28,h-28);},[2,2]);
const packM=new THREE.MeshPhysicalMaterial({map:fabric('#2c3a4a','rgba(200,210,220,0.5)'),bumpMap:fabric('#808080','rgba(40,40,40,1)'),bumpScale:0.6,roughness:0.85,sheen:0.5,sheenColor:new THREE.Color(0x6a7a90)});
const strapM=new THREE.MeshStandardMaterial({color:0x1b1f24,roughness:0.7});const metalM=new THREE.MeshStandardMaterial({color:0xb8bcc2,metalness:0.9,roughness:0.3});
const matM=new THREE.MeshStandardMaterial({color:0x3f6e5a,roughness:0.8,map:ctex(256,256,(g,w,h)=>{g.fillStyle='#3f6e5a';g.fillRect(0,0,w,h);for(let x=0;x<w;x+=16){g.fillStyle='rgba(0,0,0,0.25)';g.fillRect(x,0,3,h);}},[1,1])});
function hikerGear(p){const B=p.userData.P.bones;const add=(bone,obj)=>{if(!bone)return;const ws=bone.getWorldScale(V3(0,0,0));obj.scale.multiplyScalar(1/ws.x);bone.add(obj);};
 p.updateMatrixWorld(true);
 const buckM=new THREE.MeshStandardMaterial({color:0x2a2622,metalness:0.2,roughness:0.7,envMapIntensity:0.2});const pk=new THREE.Group();const body=new THREE.Mesh(new RoundedBoxGeometry(0.36,0.5,0.2,6,0.07),packM);pk.add(body);
 const lid=new THREE.Mesh(new RoundedBoxGeometry(0.34,0.12,0.22,5,0.05),packM);lid.position.set(0,0.3,0.0);pk.add(lid);
 const pocket=new THREE.Mesh(new RoundedBoxGeometry(0.26,0.2,0.08,5,0.035),packM);pocket.position.set(0,-0.08,-0.12);pk.add(pocket);
 for(const sx of[-1,1]){const sp=new THREE.Mesh(new RoundedBoxGeometry(0.08,0.24,0.12,4,0.03),packM);sp.position.set(sx*0.21,-0.05,0);pk.add(sp);const bk=new THREE.Mesh(new THREE.BoxGeometry(0.035,0.04,0.012),buckM);bk.position.set(sx*0.09,0.05,-0.105);pk.add(bk);}
 const mat=new THREE.Mesh(new THREE.CylinderGeometry(0.075,0.075,0.44,24),matM);mat.rotation.z=Math.PI/2;mat.position.set(0,-0.3,0.01);pk.add(mat);
 for(const sx of[-1,1]){const st=new THREE.Mesh(new THREE.TorusGeometry(0.13,0.016,6,24,Math.PI*1.15),strapM);st.position.set(sx*0.1,0.12,0.13);st.rotation.set(0,Math.PI/2,0);pk.add(st);}
 pk.position.set(0,1.2,-0.2);pk.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true;}});p.add(pk);p.userData.pack=pk;
 const pole=new THREE.Group();const sh=new THREE.Mesh(new THREE.CylinderGeometry(0.011,0.009,1.15,10),metalM);sh.position.y=-0.5;pole.add(sh);const gr=new THREE.Mesh(new THREE.CylinderGeometry(0.02,0.018,0.14,12),strapM);gr.position.y=0.02;pole.add(gr);
 pole.rotation.set(0,0,Math.PI);pole.position.set(0,0.06,0.02);pole.traverse(o=>{if(o.isMesh)o.castShadow=true;});add(B.RightHand,pole);
 return p;}
function dressKarakter(p){const P=p.userData.P,B=P.bones;const pose0=P.pose;P.set('stand');P.update(0);p.updateMatrixWorld(true);
 const NM=['Hips','Spine','Spine1','Spine2','Neck','Head','LeftShoulder','LeftArm','LeftForeArm','LeftHand','RightShoulder','RightArm','RightForeArm','RightHand','LeftUpLeg','LeftLeg','LeftFoot','LeftToeBase','RightUpLeg','RightLeg','RightFoot','RightToeBase'];
 const bones=NM.map(n=>B[n]);const L=b=>p.worldToLocal(b.getWorldPosition(V3(0,0,0)));const pos=bones.map(L);
 const nxt={Hips:'Spine',Spine:'Spine1',Spine1:'Spine2',Spine2:'Neck',Neck:'Head',LeftShoulder:'LeftArm',LeftArm:'LeftForeArm',LeftForeArm:'LeftHand',RightShoulder:'RightArm',RightArm:'RightForeArm',RightForeArm:'RightHand',LeftUpLeg:'LeftLeg',LeftLeg:'LeftFoot',LeftFoot:'LeftToeBase',RightUpLeg:'RightLeg',RightLeg:'RightFoot',RightFoot:'RightToeBase'};
 const seg=NM.map((n,i)=>{const a=pos[i];let b;if(nxt[n])b=pos[NM.indexOf(nxt[n])];else if(n==='Head')b=a.clone().add(V3(0,0.2,0));else if(n.endsWith('Hand'))b=a.clone().add(a.clone().sub(pos[NM.indexOf(n.replace('Hand','ForeArm'))]).multiplyScalar(0.5));else b=a.clone().add(V3(0,-0.02,0.08));return [a,b];});
 const allow={Kepala:['Neck','Head'],Rambut:['Head'],Baju_dalam:['Hips','Spine','Spine1','Spine2','Neck','LeftShoulder','RightShoulder'],Jaket:['Spine','Spine1','Spine2','Neck','LeftShoulder','RightShoulder','LeftArm','RightArm'],
  Lengan_Kanan:['LeftShoulder','LeftArm','LeftForeArm','LeftHand','RightShoulder','RightArm','RightForeArm','RightHand'],Lengan_Kiri:['LeftShoulder','LeftArm','LeftForeArm','LeftHand','RightShoulder','RightArm','RightForeArm','RightHand'],
  Celana:['Hips','LeftUpLeg','LeftLeg','RightUpLeg','RightLeg'],Sabuk:['Hips','Spine'],Kaki_Kanan:['LeftLeg','LeftFoot','RightLeg','RightFoot'],Kaki_Kiri:['LeftLeg','LeftFoot','RightLeg','RightFoot'],Sepatu_Kanan:['LeftFoot','LeftToeBase','RightFoot','RightToeBase'],Sepatu_Kiri:['LeftFoot','LeftToeBase','RightFoot','RightToeBase']};
 const skel=new THREE.Skeleton(bones);const tmp=V3(0,0,0),ab=V3(0,0,0);
 const dseg=(v,[a,b])=>{ab.subVectors(b,a);const l2=ab.lengthSq()||1e-9;const t=Math.max(0,Math.min(1,tmp.subVectors(v,a).dot(ab)/l2));return v.distanceTo(a.clone().addScaledVector(ab,t));};
 KAR.scene.traverse(o=>{if(!o.isMesh)return;const al=(allow[o.name]||NM).map(n=>NM.indexOf(n)).filter(i=>i>=0&&bones[i]);const ge=o.geometry.clone();ge.applyMatrix4(o.matrixWorld);const pa=ge.attributes.position;const n=pa.count;
  const si=new Uint16Array(n*4),sw=new Float32Array(n*4);const v=V3(0,0,0);
  for(let k=0;k<n;k++){v.fromBufferAttribute(pa,k);let b1=-1,d1=1e9,b2=-1,d2=1e9;for(const i of al){const d=dseg(v,seg[i]);if(d<d1){b2=b1;d2=d1;b1=i;d1=d;}else if(d<d2){b2=i;d2=d;}}
   let w1=1/Math.pow(d1+0.01,4),w2=b2>=0?1/Math.pow(d2+0.01,4):0;const ws=w1+w2;si[k*4]=b1;sw[k*4]=w1/ws;si[k*4+1]=Math.max(0,b2);sw[k*4+1]=w2/ws;}
  ge.setAttribute('skinIndex',new THREE.Uint16BufferAttribute(si,4));ge.setAttribute('skinWeight',new THREE.Float32BufferAttribute(sw,4));
  const m=o.material.clone();m.metalness=0;m.roughness=0.82;m.envMapIntensity=0.3;m.userData.kar=true;if(m.map)m.map.colorSpace=THREE.SRGBColorSpace;
  const sm=new THREE.SkinnedMesh(ge,m);sm.castShadow=sm.receiveShadow=true;sm.frustumCulled=false;p.add(sm);sm.updateMatrixWorld(true);sm.bind(skel,sm.matrixWorld);});
 p.traverse(o=>{if(o.isSkinnedMesh&&!o.material.userData.kar)o.visible=false;});P.set(pose0);P.update(0);return p;}
const dressHero=p=>{if(LOOKK)return dressKarakter(p);p.traverse(o=>{if((o.isMesh||o.isSkinnedMesh)&&o.material&&o.material.map){o.material.map=ORANGE;o.material.normalScale&&o.material.normalScale.set(1.3,1.3);if(LOOKA){o.material.metalness=0;o.material.metalnessMap=null;o.material.roughnessMap=null;o.material.roughness=0.9;o.material.specularIntensity=0.25;o.material.envMapIntensity=0.15;}else{o.material.roughness=0.75;o.material.envMapIntensity=0.35;}o.material.needsUpdate=true;}});if(LOOKC)silverHero(p);else hikerGear(p);};
const hoodM=new THREE.MeshStandardMaterial({color:0xd8601e,map:fabric('#d8601e','rgba(120,40,10,0.5)'),bumpMap:fabric('#808080','rgba(40,40,40,1)'),bumpScale:0.4,roughness:0.95,side:THREE.DoubleSide});
function hood(p){const g=new THREE.Group();const sh=new THREE.Mesh(new THREE.SphereGeometry(0.2,40,28,Math.PI*0.62,Math.PI*1.76,0,Math.PI*0.66),hoodM);sh.scale.set(1.5,1.35,1.5);g.add(sh);
 const col=new THREE.Mesh(new THREE.TorusGeometry(0.115,0.04,12,32),hoodM);col.rotation.x=Math.PI/2;col.position.set(0,-0.17,0);g.add(col);
 g.position.set(0,1.56,-0.03);g.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true;}});p.add(g);
 const B=p.userData.P.bones;const H=B.Head;p.userData.hoodUpd=()=>{if(!H)return;H.updateWorldMatrix(true,false);const w=H.getWorldPosition(V3(0,0,0));p.worldToLocal(w);g.position.set(w.x,w.y+0.02,w.z-0.04);};}
let puffDone=false;const hairM=new THREE.MeshStandardMaterial({color:0xd4d2ea,roughness:0.55,metalness:0,envMapIntensity:0.3});
function follow(p,bone,obj,restC){p.updateMatrixWorld(true);const pq=p.getWorldQuaternion(new THREE.Quaternion()).invert();const hq=pq.clone().multiply(bone.getWorldQuaternion(new THREE.Quaternion()));const off=V3(...restC).sub(p.worldToLocal(bone.getWorldPosition(V3(0,0,0)))).applyQuaternion(hq.clone().invert());const qOff=hq.clone().invert();p.add(obj);
 return ()=>{bone.updateWorldMatrix(true,false);const pq2=p.getWorldQuaternion(new THREE.Quaternion()).invert();const q=pq2.multiply(bone.getWorldQuaternion(new THREE.Quaternion()));obj.quaternion.copy(q).multiply(qOff);obj.position.copy(p.worldToLocal(bone.getWorldPosition(V3(0,0,0)))).add(off.clone().applyQuaternion(q));};}
function silverHero(p){const B=p.userData.P.bones;p.traverse(o=>{if(o.isSkinnedMesh&&o.material){o.material.needsUpdate=true;}});
 if(!puffDone){p.traverse(o=>{if(o.isSkinnedMesh&&!puffDone){const pa=o.geometry.attributes.position;const c=PUFF.c;for(const i of PUFF.idx){const x=pa.getX(i)-c[0],y=pa.getY(i)-c[1],z=pa.getZ(i)-c[2];const d=Math.hypot(x,y,z);const nd=Math.min(d,0.1+(d-0.1)*0.1);pa.setXYZ(i,c[0]+x/d*nd,c[1]+y/d*nd,c[2]+z/d*nd);}for(const i of (PUFF.hide||[]))pa.setXYZ(i,0,1.48,-0.03);for(const i of PUFF.side){const x=pa.getX(i);pa.setX(i,Math.sign(x)*Math.min(Math.abs(x),0.092));}pa.needsUpdate=true;o.geometry.computeBoundingSphere();puffDone=true;}});}
 const hg=new THREE.Group();const cap=new THREE.Mesh(new THREE.SphereGeometry(0.106,32,20,0,Math.PI*2,0,Math.PI*0.6),hairM);cap.scale.set(1.02,1.05,1.1);cap.position.set(0,0.01,-0.01);hg.add(cap);
 const lock=(pts,r0,flat=0.6)=>{const cv=new THREE.CatmullRomCurve3(pts.map(a=>V3(...a)));const TS=18,RS=8;const ge=new THREE.TubeGeometry(cv,TS,r0,RS,false);const pa=ge.attributes.position;
  for(let a=0;a<=TS;a++){const u=a/TS;const c=cv.getPointAt(u);const k=Math.max(0.05,1-Math.pow(u,1.4))*(0.75+0.25*Math.sin(Math.min(1,u*4)*Math.PI/2));for(let b=0;b<=RS;b++){const id=a*(RS+1)+b;const v=V3(pa.getX(id),pa.getY(id),pa.getZ(id)).sub(c).multiplyScalar(k);pa.setXYZ(id,c.x+v.x,c.y+v.y*1.0,c.z+v.z*flat+ (v.z*(1-flat))*0);}}
  ge.computeVertexNormals();const m=new THREE.Mesh(ge,hairM);hg.add(m);return m;};
 const r2=rnd;
 // crown locks sweeping back to the tie
 for(let i=0;i<22;i++){const a=(i/21-0.5)*2.6;const sx=Math.sin(a),cz=Math.cos(a);const y0=0.02+r2()*0.02;
  lock([[sx*0.1,y0,cz*0.085],[sx*0.095,0.085,cz*0.02],[sx*0.04,0.118,-0.06],[sx*0.012,0.1,-0.1]],0.03,0.55);}
 // bangs framing the face
 for(const [sx,len,w] of [[-0.075,0.16,0.026],[0.075,0.16,0.026],[-0.095,0.2,0.024],[0.095,0.2,0.024],[-0.045,0.11,0.022],[0.05,0.1,0.02],[-0.105,0.23,0.02],[0.105,0.23,0.02]]){
  lock([[sx*0.6,0.095,0.06],[sx*1.0,0.06,0.1],[sx*1.15,0.06-len*0.5,0.095],[sx*1.2+Math.sign(sx)*0.01,0.06-len,0.07]],w,0.5);}
 // high ponytail
 const tie=new THREE.Mesh(new THREE.TorusGeometry(0.026,0.011,8,20),strapM);tie.position.set(0,0.105,-0.105);tie.rotation.x=0.9;hg.add(tie);
 const TG=new THREE.Group();const hgSave=hg;
 for(let i=0;i<16;i++){const a=r2()*Math.PI*2,rr=r2()*0.018;const ox=Math.cos(a)*rr,oz=Math.sin(a)*rr;const L=0.3+r2()*0.12;const sw=(r2()-0.5)*0.08;
  const m=lock([[ox,0.0,oz],[ox*1.5+sw*0.3,0.05,-0.05+oz],[ox*2+sw,0.01,-0.12+oz],[ox*2.4+sw*1.5,-L*0.6,-0.12+oz],[ox*2+sw*2,-L,-0.08+oz]],0.03,0.75);hg.remove(m);TG.add(m);}
 TG.traverse(o=>{if(o.isMesh){o.castShadow=true;}});p.add(TG);const tieP=V3(0,0.112,-0.1);
 hg.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true;}});
 const u1=follow(p,B.Head,hg,[0,1.5,-0.02]);
 const belt=new THREE.Group();const band=new THREE.Mesh(new THREE.TorusGeometry(0.1,0.016,10,48),strapM);band.rotation.x=Math.PI/2;band.scale.set(1.08,0.82,1);belt.add(band);
 const knot=new THREE.Mesh(new RoundedBoxGeometry(0.06,0.05,0.035,3,0.012),strapM);knot.position.set(0,0,0.085);belt.add(knot);
 for(const sx of[-1,1]){const tail=new THREE.Mesh(new RoundedBoxGeometry(0.045,0.2,0.012,2,0.005),strapM);tail.position.set(sx*0.022,-0.11,0.09);tail.rotation.z=sx*0.12;belt.add(tail);}
 belt.traverse(o=>{if(o.isMesh)o.castShadow=true;});const u2=follow(p,B.Hips,belt,[0,0.965,0.0]);
 p.userData.hoodUpd=()=>{u1();u2();TG.position.copy(tieP).applyQuaternion(hg.quaternion).add(hg.position);};p.userData.hoodUpd();return p;}
const nfmt=n=>Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.');
function cloudLayer(y,size,col,dens=0.6){const m=new THREE.Mesh(new THREE.PlaneGeometry(size,size,1,1),new THREE.ShaderMaterial({uniforms:{gt:{value:0},col:{value:new THREE.Color(col)},sun:{value:new THREE.Color(0xffc890)},d:{value:dens}},transparent:true,depthWrite:false,side:THREE.DoubleSide,fog:false,
 vertexShader:`varying vec2 vU;void main(){vU=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}`,
 fragmentShader:NOISE0+`uniform float gt,d;uniform vec3 col,sun;varying vec2 vU;void main(){vec2 p=vU*14.0;float n=fbm(vec3(p.x+gt*0.02,p.y,gt*0.03))*0.5+0.5;float n2=fbm(vec3(p*3.1,gt*0.05+3.0))*0.5+0.5;
  float a=smoothstep(0.38,0.7,n*0.85+n2*0.3)*d;vec3 c=mix(col*0.75,col,n2)+sun*pow(n2,3.0)*0.35;float edge=smoothstep(0.5,0.3,length(vU-0.5));gl_FragColor=vec4(c,a*edge);}`}));m.rotation.x=-Math.PI/2;m.position.y=y;return m;}
const smokeTex=ctex(256,256,(g,w,h)=>{for(let i=0;i<60;i++){const x=w/2+(rnd()-0.5)*90,y=h/2+(rnd()-0.5)*90,r=30+rnd()*60;const q=g.createRadialGradient(x,y,0,x,y,r);const v=150+rnd()*80;q.addColorStop(0,`rgba(${v},${v-8},${v-14},0.18)`);q.addColorStop(1,`rgba(${v},${v},${v},0)`);g.fillStyle=q;g.fillRect(0,0,w,h);}});
function plume(sc,N,base,col=0x9a9088){const ps=[];for(let i=0;i<N;i++){const m=new THREE.Sprite(new THREE.SpriteMaterial({map:smokeTex,color:col,transparent:true,depthWrite:false,opacity:0}));m.userData={ph:i/N,r:rnd(),a:rnd()*6.283};sc.add(m);ps.push(m);}
 return {ps,upd(t,str=1,wind=[1,0]){ps.forEach(m=>{const d=m.userData;const age=(t*0.09+d.ph)%1;const h=age*140*str;m.position.set(base.x+wind[0]*h*0.9+Math.cos(d.a)*age*20,base.y+h,base.z+wind[1]*h*0.9+Math.sin(d.a)*age*20);m.scale.setScalar(12+age*90*str);m.material.opacity=0.65*sm(age/0.08)*(1-age)*str;m.material.rotation=d.a+age;});}};}

// ================= VOLCANO (Semeru) =================
const vs=new THREE.Scene();const camV=new THREE.PerspectiveCamera(34,W/H,0.3,8000);vs.fog=new THREE.FogExp2(0xc8b0a8,0.00055);
const vSunD=V3(0.55,0.17,0.75).normalize();const VSKY=new THREE.Mesh(new THREE.SphereGeometry(5000,64,32),skyMat(0x34507c,0xffb27a,vSunD,0xffd090,1.2));vs.add(VSKY);
const vHemi=new THREE.HemisphereLight(0x8fa8ff,0x3a3048,0.38);vs.add(vHemi);const vSun=sunLight(vs,0xffc898,5.2,vSunD.clone().multiplyScalar(300),40);vSun.shadow.mapSize.set(2048,2048);
const SUMMIT=V3(0,368,0);// 1 unit = 10 m
const volH=(x,z)=>{const r=Math.hypot(x,z);const a=Math.atan2(z,x);const cone=368*Math.exp(-Math.pow(r/420,1.05))-4;const cr=-14*Math.exp(-Math.pow(r/26,2));
 const w=fbmJ(x*0.004,1,z*0.004,3)*3.5;const g1=Math.pow(Math.abs(Math.sin(a*14+w)),0.35);const g2=Math.pow(Math.abs(Math.sin(a*37+w*1.7)),0.5);
 const gul=-(1-g1)*16*smoothstepJ(40,220,r)*(1-smoothstepJ(500,800,r))-(1-g2)*5*smoothstepJ(30,160,r);
 const crag=ridgeJ(x*0.02,z*0.02,5)*10*smoothstepJ(20,60,r)*(1-smoothstepJ(150,320,r));
 return cone+cr+gul+crag+fbmJ(x*0.01,2,z*0.01,4)*8*smoothstepJ(30,200,r)+fbmJ(x*0.07,3,z*0.07,3)*2.2;};
const scoria=ctex(1024,1024,(g,w,h)=>{g.fillStyle='#7a6c64';g.fillRect(0,0,w,h);for(let i=0;i<60000;i++){const v=rnd();const c=v<0.5?`rgba(30,24,22,${0.25+rnd()*0.4})`:v<0.85?`rgba(150,135,122,${0.2+rnd()*0.35})`:`rgba(110,60,45,${0.3})`;g.fillStyle=c;const sz=1+rnd()*rnd()*9;g.beginPath();g.ellipse(rnd()*w,rnd()*h,sz,sz*(0.5+rnd()*0.5),rnd()*3,0,6.3);g.fill();}},[260,260]);
const scoriaB=ctex(1024,1024,(g,w,h)=>{g.fillStyle='#808080';g.fillRect(0,0,w,h);for(let i=0;i<50000;i++){const v=rnd()>0.5?220:30;g.fillStyle=`rgba(${v},${v},${v},${0.25+rnd()*0.3})`;const sz=1+rnd()*rnd()*9;g.beginPath();g.arc(rnd()*w,rnd()*h,sz,0,6.3);g.fill();}},[260,260]);scoriaB.colorSpace=THREE.NoColorSpace;
{const g=new THREE.PlaneGeometry(3200,3200,720,720);g.rotateX(-Math.PI/2);const p=g.attributes.position;const col=[];const c=new THREE.Color();
 for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);const y=volH(x,z);p.setY(i,y);}
 g.computeVertexNormals();const nr=g.attributes.normal;
 for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),y=p.getY(i);const n=fbmJ(x*0.02,4,z*0.02,3);const k=smoothstepJ(165,215,y+n*25);const sl=nr.getY(i);
  const streak=Math.pow(Math.abs(Math.sin(Math.atan2(z,x)*61+fbmJ(x*0.01,5,z*0.01,2)*6)),8);const ash=smoothstepJ(0.75,0.95,sl)*0.25+streak*0.18;
  const vr=lerp(0.2,0.42,k)+n*0.05+ash,vg=lerp(0.3,0.37,k)+n*0.05+ash*0.95,vb=lerp(0.16,0.34,k)+n*0.05+ash*0.9;c.setRGB(vr,vg,vb);col.push(c.r,c.g,c.b);}
 g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));
 const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({vertexColors:true,map:scoria,bumpMap:scoriaB,bumpScale:3,roughness:0.97}));m.receiveShadow=true;m.castShadow=true;vs.add(m);}
// volcanic boulders (sculpted rocks for depth + long shadows)
const rockGeo=(()=>{const g=new THREE.IcosahedronGeometry(1,3);const p=g.attributes.position;for(let i=0;i<p.count;i++){const v=V3(p.getX(i),p.getY(i),p.getZ(i));const k=0.7+fbmJ(v.x*1.6+3,v.y*1.6,v.z*1.6,4)*0.6;v.multiplyScalar(k);v.y*=0.62;p.setXYZ(i,v.x,v.y,v.z);}g.computeVertexNormals();return g;})();
const rockMat=new THREE.MeshStandardMaterial({color:0x5a4e48,map:scoria,bumpMap:scoriaB,bumpScale:4,roughness:0.95});
{const N=2600;const im=new THREE.InstancedMesh(rockGeo,rockMat,N);im.castShadow=true;im.receiveShadow=true;const m4=new THREE.Matrix4(),q=new THREE.Quaternion(),e=new THREE.Euler();let k=0;
 for(let i=0;i<N;i++){const near=i<900;const a=rnd()*6.283,r=near?8+Math.sqrt(rnd())*45:30+rnd()*260;const x=Math.cos(a)*r,z=Math.sin(a)*r;if(Math.hypot(x+6,z-22)<(near?14:2.2)&&!(Math.hypot(x+6,z-22)>4&&rnd()<0.25))continue;const s=near?0.15+Math.pow(rnd(),2.5)*1.6:0.8+Math.pow(rnd(),2)*6;
  e.set(rnd()*0.4,rnd()*6.28,rnd()*0.4);q.setFromEuler(e);m4.compose(V3(x,volH(x,z)-s*0.25,z),q,V3(s*(0.8+rnd()*0.5),s,s*(0.8+rnd()*0.5)));im.setMatrixAt(k++,m4);}im.count=k;vs.add(im);}
vSun.shadow.camera.near=150;vSun.shadow.camera.far=480;vSun.shadow.camera.left=vSun.shadow.camera.bottom=-60;vSun.shadow.camera.right=vSun.shadow.camera.top=60;vSun.shadow.mapSize.set(4096,4096);vSun.target.position.set(-6,volH(-6,22),22);vs.add(vSun.target);vSun.position.copy(vSun.target.position).add(vSunD.clone().multiplyScalar(300));vSun.shadow.camera.updateProjectionMatrix();vSun.shadow.bias=-0.0004;vSun.shadow.normalBias=0.04;
{const rim=new THREE.DirectionalLight(0x9ab8ff,1.6);rim.position.set(-0.55*300,0.25*300,-0.75*300);vs.add(rim);}
// forest on lower slopes (instanced cones)
{const N=6000;const tg=new THREE.ConeGeometry(2.2,9,7);tg.translate(0,4.5,0);const im=new THREE.InstancedMesh(tg,new THREE.MeshStandardMaterial({color:0x1f3a1c,roughness:0.9}),N);const m4=new THREE.Matrix4(),q=new THREE.Quaternion(),c=new THREE.Color();let k=0;
 for(let i=0;i<N*3&&k<N;i++){const a=rnd()*6.283,r=160+rnd()*700;const x=Math.cos(a)*r,z=Math.sin(a)*r;const y=volH(x,z);if(y>190)continue;m4.compose(V3(x,y-0.5,z),q,V3(1,0.7+rnd()*0.8,1));im.setMatrixAt(k,m4);c.setHSL(0.3+rnd()*0.05,0.35,0.1+rnd()*0.08);im.setColorAt(k,c);k++;}im.count=k;vs.add(im);}
const CLOUD=cloudLayer(150,7000,0xfff2ea,0.95);vs.add(CLOUD);const CLOUD2=cloudLayer(130,7000,0xf0e0e0,0.7);vs.add(CLOUD2);
const PLUME=plume(vs,46,V3(18,volH(18,-10)+2,-10));
const GIRL=realPerson('michelle','idle');GIRL.position.copy(V3(-6,volH(-6,22),22));GIRL.rotation.y=Math.atan2(6,-22);dressHero(GIRL);vs.add(GIRL);const GFILL=new THREE.PointLight(0xffa868,0,10,2);vs.add(GFILL);
// teleport column
const TCOL=new THREE.Mesh(new THREE.CylinderGeometry(1.2,1.2,60,32,1,true),new THREE.MeshBasicMaterial({map:ctex(64,512,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'rgba(140,200,255,0)');q.addColorStop(0.8,'rgba(170,220,255,0.9)');q.addColorStop(1,'rgba(255,255,255,1)');g.fillStyle=q;g.fillRect(0,0,w,h);}),transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide}));vs.add(TCOL);
const TRING=new THREE.Mesh(new THREE.RingGeometry(0.8,1.2,64),new THREE.MeshBasicMaterial({color:0xaad8ff,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide}));TRING.rotation.x=-Math.PI/2;vs.add(TRING);
const SPARK=(()=>{const N=500,P=new Float32Array(N*3);const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(P,3));const Sd=[];for(let i=0;i<N;i++)Sd.push([rnd()*6.283,rnd(),rnd()]);
 const m=new THREE.Points(g,new THREE.PointsMaterial({color:0xbfe4ff,size:0.18,map:GW,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));vs.add(m);return {m,P,Sd,g,N};})();
const chV=chain(vs,camV,{bloom:0.5,aperture:0.00008,focus:10,grade:[1.03,1.0,0.97]});chV.fx.vig.value=0.6;

// ================= BEACH (0 mdpl, teal world) =================
const es=new THREE.Scene();const camE=new THREE.PerspectiveCamera(34,W/H,0.1,5000);es.fog=new THREE.FogExp2(0xa6d2cf,0.0035);es.environment=ENV;
const eSunD=V3(0.7,0.62,0.35).normalize();es.add(new THREE.Mesh(new THREE.SphereGeometry(3000,48,24),skyMat(0x2f86aa,0xd8efe9,eSunD,0xfff4d8,0.7)));
es.add(new THREE.HemisphereLight(0xd2f0ff,0x6a5a4a,0.8));const eSun=sunLight(es,0xffe6c8,4.4,eSunD.clone().multiplyScalar(60),10);eSun.shadow.radius=3;eSun.shadow.bias=-0.001;window._eSun=eSun;
const EFOAM=[];const FOAMMAT=()=>new THREE.MeshBasicMaterial({map:ctex(1024,64,(g,w,h)=>{for(let i=0;i<3000;i++){g.fillStyle=`rgba(255,255,255,${0.1+rnd()*0.4})`;g.fillRect(rnd()*w,h*0.3+rnd()*h*0.4,2+rnd()*8,1+rnd()*3);}},[8,1]),transparent:true,depthWrite:false,opacity:0.5});
const beachH=(x,z)=>(z+5)*0.07+fbmJ(x*0.08,5,z*0.08,3)*0.12-0.02;
{const g=new THREE.PlaneGeometry(240,240,220,220);g.rotateX(-Math.PI/2);g.translate(0,0,60);const p=g.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,beachH(p.getX(i),p.getZ(i)));g.computeVertexNormals();
 const col=[];for(let i=0;i<p.count;i++){const z=p.getZ(i),x=p.getX(i);const wet=1-smoothstepJ(-5.2,-1.2,z+Math.sin(x*0.7)*0.4);const n=fbmJ(x*0.3,1,z*0.3,3)*0.08;col.push(lerp(0.86,0.5,wet)+n,lerp(0.78,0.46,wet)+n,lerp(0.62,0.4,wet)+n);}g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));
 const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({color:0xd6c6a0,vertexColors:true,map:noiseTex([50,50],150,60,140000),bumpMap:scoriaB,bumpScale:0.35,roughness:0.92}));m.material.bumpMap=scoriaB.clone();m.material.bumpMap.repeat.set(90,90);m.material.envMapIntensity=0.15;m.receiveShadow=true;m.castShadow=false;es.add(m);}
{const rm=new THREE.MeshStandardMaterial({color:0x4a4540,map:scoria,bumpMap:scoriaB,bumpScale:3,roughness:0.9});rm.map=scoria.clone();rm.map.repeat.set(3,3);rm.bumpMap=scoriaB.clone();rm.bumpMap.repeat.set(3,3);
 for(const [x,z,sc] of [[1.6,3.3,0.32],[0.9,3.9,0.18],[2.9,2.6,0.22],[-7,-5.5,2.2],[-4.6,-6.5,1.3],[-9.5,-3.5,1.7],[-5.8,-3.2,0.7],[6,-7,1.1],[-14,-8,3.5],[-60,-260,40],[-110,-300,55],[-48,-150,16],[-20,-185,24],[-75,-170,12]]){const r=new THREE.Mesh(rockGeo,rm);r.position.set(x,beachH(x,z)-sc*0.2,z);r.scale.set(sc*1.2,sc,sc);r.rotation.y=x;r.castShadow=r.receiveShadow=true;es.add(r);}
 for(let k=0;k<3;k++){const f=new THREE.Mesh(new THREE.PlaneGeometry(240,0.9),FOAMMAT());f.rotation.x=-Math.PI/2;f.position.set(0,0.02,-7-k*2.5);f.userData.k=k;es.add(f);EFOAM.push(f);}
 const rim=new THREE.DirectionalLight(0xbfe6ff,1.4);rim.position.set(-30,12,-40);es.add(rim);}
const SEA=new THREE.Mesh(new THREE.PlaneGeometry(6000,6000),new THREE.MeshPhysicalMaterial({color:0x2a7f80,roughness:0.12,bumpMap:noiseTex([700,700],128,110,160000),bumpScale:0.35,envMapIntensity:1.3,clearcoat:0.6}));SEA.rotation.x=-Math.PI/2;SEA.position.y=0.0;es.add(SEA);
const FOAM=new THREE.Mesh(new THREE.PlaneGeometry(240,1.4),new THREE.MeshBasicMaterial({map:ctex(1024,64,(g,w,h)=>{for(let i=0;i<4000;i++){g.fillStyle=`rgba(255,255,255,${0.1+rnd()*0.4})`;g.fillRect(rnd()*w,h*0.3+rnd()*h*0.4,2+rnd()*8,1+rnd()*3);}},[8,1]),transparent:true,depthWrite:false,opacity:0.8}));FOAM.rotation.x=-Math.PI/2;FOAM.position.set(0,0.03,-5.2);es.add(FOAM);
for(let i=0;i<22;i++){const x=-7+rnd()*5.5,z=-4+rnd()*4;rock(es,x,beachH(x,z),z,0.05+rnd()*0.18,0x8c8470);}
const GIRLB=realPerson('michelle','idle');GIRLB.position.set(0,beachH(0,0),0);GIRLB.rotation.y=0.55;dressHero(GIRLB);es.add(GIRLB);window._GB=GIRLB;const GBM=[];GIRLB.traverse(o=>{if(o.isMesh&&o.material&&(o.material.map===ORANGE||o.material.userData.kar)){o.material.emissive=new THREE.Color(0xff7a2a);o.material.emissiveMap=o.material.map;o.material.emissiveIntensity=0;GBM.push(o.material);}});window._GR=GIRL;
const ECOL=new THREE.Mesh(new THREE.CylinderGeometry(0.7,0.7,80,32,1,true),new THREE.MeshBasicMaterial({map:ctex(64,512,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'rgba(255,170,90,0)');q.addColorStop(0.7,'rgba(255,120,40,0.7)');q.addColorStop(1,'rgba(255,160,80,1)');g.fillStyle=q;g.fillRect(0,0,w,h);}),transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.BackSide,opacity:0}));ECOL.material.blending=THREE.NormalBlending;ECOL.position.set(0,40,0);es.add(ECOL);window._ECOL=ECOL;const EPL=new THREE.PointLight(0xff8a3a,0,9,2);EPL.position.set(0.3,2.6,-0.6);es.add(EPL);
const ESP=(()=>{const N=400,P=new Float32Array(N*3);const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(P,3));const Sd=[];for(let i=0;i<N;i++)Sd.push([rnd()*6.283,rnd(),rnd()]);
 const m=new THREE.Points(g,new THREE.PointsMaterial({color:0xffa060,size:0.16,map:GW,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,opacity:0}));es.add(m);window._ESP=m;return {m,P,Sd,g,N};})();
const chE=chain(es,camE,{bloom:0.45,aperture:0.0007,focus:5,grade:[0.97,1.02,1.03]});chE.fx.vig.value=0.55;

// hero light streak for the rise (the teleporting girl as an orange light)
const HSTREAK=[...Array(20).keys()].map(i=>{const s=new THREE.Sprite(new THREE.SpriteMaterial({map:GW,color:new THREE.Color(HERO),transparent:true,blending:THREE.NormalBlending,depthWrite:false,fog:false}));vs.add(s);return s;});
const GIRLR=realPerson('michelle','run');dressHero(GIRLR);GIRLR.traverse(o=>{if(o.isMesh&&o.material&&(o.material.map===ORANGE||o.material.userData.kar)){o.material=o.material.clone();o.material.emissive=new THREE.Color(0xff6a1a);o.material.emissiveMap=o.material.map;o.material.emissiveIntensity=LOOKK?0.55:1.4;}});GIRLR.visible=false;vs.add(GIRLR);
const riseP=u=>{const a0=Math.atan2(390,300),a1=Math.atan2(22,-6);const r=lerp(492,23,u);const a=lerp(a0,a0+0.25,u);let x=Math.cos(a)*r,z=Math.sin(a)*r;if(u>0.92){const k=(u-0.92)/0.08;x=lerp(x,-6,k);z=lerp(z,22,k);}return V3(x,volH(x,z)+2.2,z);};

// ================= AIR (one breath, gray-blue world) =================
const as_=new THREE.Scene();as_.background=new THREE.Color(0x0f1822);as_.fog=new THREE.FogExp2(0x0f1822,0.085);const camA=new THREE.PerspectiveCamera(40,W/H,0.05,300);as_.environment=ENV;
as_.add(new THREE.HemisphereLight(0xbfd8ff,0x0a0b10,0.18));{const k=new THREE.DirectionalLight(0xfff0e0,3.6);k.position.set(-6,8,5);as_.add(k);const rmL=new THREE.DirectionalLight(0x7fb8ff,0.6);rmL.position.set(-6,-2,-4);as_.add(rmL);}
const MG=new THREE.SphereGeometry(0.15,24,16);
const O2I=new THREE.InstancedMesh(MG,new THREE.MeshPhysicalMaterial({color:0xcfe6f2,roughness:0.55,clearcoat:0.15,sheen:0.6,sheenColor:new THREE.Color(0x9fd0ff)}),900);const N2I=new THREE.InstancedMesh(MG,new THREE.MeshPhysicalMaterial({color:0x5b6878,roughness:0.65,clearcoat:0.1}),2400);as_.add(O2I,N2I);
const AMOL=[];for(let i=0;i<1650;i++){AMOL.push({o:i<450,p:[(rnd()-0.5)*9,(rnd()-0.5)*16,8-rnd()*40],r:[rnd()*6,rnd()*6,rnd()*6],v:rnd(),k:rnd()});}
const HMOL=new THREE.Group();{const hm=new THREE.MeshPhysicalMaterial({color:0xE8661E,roughness:0.4,clearcoat:0.4,emissive:0x3a1200});const a=new THREE.Mesh(MG,hm);a.position.x=-0.12;const b=a.clone();b.position.x=0.12;HMOL.add(a,b);const gl=glowSpr(glowTex(255,140,60),1.2);gl.material.opacity=0.3;HMOL.add(gl);}as_.add(HMOL);
const ALV=new THREE.Mesh(new THREE.SphereGeometry(30,64,48),new THREE.MeshPhysicalMaterial({color:0xc4505a,roughness:0.5,clearcoat:0.5,map:vein0(),bumpMap:vein0(),bumpScale:1.2,side:THREE.BackSide}));ALV.position.set(0,0,-58);as_.add(ALV);
function vein0(){return ctex(1024,1024,(g,w,h)=>{g.fillStyle='#b8454f';g.fillRect(0,0,w,h);g.strokeStyle='rgba(110,20,35,0.55)';for(let i=0;i<260;i++){g.lineWidth=1+rnd()*3;g.beginPath();let x=rnd()*w,y=rnd()*h;g.moveTo(x,y);for(let k=0;k<6;k++){x+=(rnd()-0.5)*80;y+=(rnd()-0.5)*80;g.lineTo(x,y);}g.stroke();}},[4,4]);}
const chA=chain(as_,camA,{bloom:0.18,aperture:0.0003,focus:2.4,grade:[1.0,1.0,1.03]});chA.fx.vig.value=0.65;

// ================= ON-SCREEN TEXT (question, counter, answer) =================
{const st=document.createElement('style');st.textContent=`#cnt{position:absolute;left:0;width:1080px;top:150px;text-align:center;font-family:'MON';font-weight:800;pointer-events:none}
#cnt .q{font-size:58px;line-height:1.14;color:#fff;-webkit-text-stroke:10px #15110d;paint-order:stroke fill;margin-bottom:18px}
#cnt .n{font-size:132px;line-height:1.0;color:#FFD54A;-webkit-text-stroke:14px #15110d;paint-order:stroke fill;white-space:nowrap}
#cnt .n small{font-size:56px;color:#fff;margin-left:16px}
#cnt .a{font-size:112px;line-height:1.02;color:#FFD54A;-webkit-text-stroke:14px #15110d;paint-order:stroke fill;white-space:nowrap}
#cnt .s{font-size:40px;color:#fff;-webkit-text-stroke:8px #15110d;paint-order:stroke fill;margin-top:10px;text-transform:uppercase;letter-spacing:.04em}
#cnt .s.r{color:#ffb0a0}`;document.head.appendChild(st);const d=document.createElement('div');d.id='cnt';document.body.appendChild(d);}
const CNT=document.getElementById('cnt');
function hud({q=0,qa=0,n=null,na=0,sub='',sa=0,red=false,ans=0,ans2=0,unit='MDPL'}){let h='';
 if(qa>0.01)h+=`<div class="q" style="opacity:${qa.toFixed(2)}">${q}</div>`;
 if(ans>0.01){h+=`<div><div class="s" style="margin:0 0 8px;opacity:${ans.toFixed(2)}">di puncak Mahameru, tiap napas</div><div style="opacity:${ans2.toFixed(2)};transform:scale(${(0.9+0.1*eo(ans2)).toFixed(3)})"><div class="a">± 1/3 OKSIGEN</div><div class="s">hilang</div></div></div>`;}
 else if(na>0.01&&n!==null)h+=`<div style="opacity:${na.toFixed(2)}"><div class="n">${nfmt(n)}<small>${unit}</small></div>${sub?`<div class="s${red?' r':''}" style="opacity:${sa.toFixed(2)}">${sub}</div>`:''}</div>`;
 CNT.innerHTML=h;}
// ================= BLOOD VESSEL (RBC) =================
const bs=new THREE.Scene();bs.background=new THREE.Color(0x200406);bs.fog=new THREE.FogExp2(0x2a0507,0.06);const camB=new THREE.PerspectiveCamera(40,W/H,0.05,200);bs.environment=ENV;
bs.add(new THREE.HemisphereLight(0xffb0a0,0x300404,0.18));{const k=new THREE.DirectionalLight(0xffe0d0,3.2);k.position.set(-4,5,4);bs.add(k);}const bL=new THREE.PointLight(0xffd0c0,9,30,1.5);bs.add(bL);
const vein=ctex(1024,1024,(g,w,h)=>{g.fillStyle='#8a1a1c';g.fillRect(0,0,w,h);g.strokeStyle='rgba(60,5,10,0.5)';for(let i=0;i<220;i++){g.lineWidth=1+rnd()*4;g.beginPath();let x=rnd()*w,y=rnd()*h;g.moveTo(x,y);for(let k=0;k<6;k++){x+=(rnd()-0.5)*90;y+=(rnd()-0.5)*90;g.lineTo(x,y);}g.stroke();}
 for(let i=0;i<20000;i++){g.fillStyle=`rgba(${rnd()>0.5?'200,90,80':'50,5,8'},0.08)`;g.fillRect(rnd()*w,rnd()*h,2,2);}},[3,10]);
const TUBE=new THREE.Mesh(new THREE.CylinderGeometry(3,3,200,64,40,true),new THREE.MeshPhysicalMaterial({color:0x5a2a2e,map:vein,bumpMap:vein,bumpScale:2,roughness:0.55,clearcoat:0.3,side:THREE.BackSide}));TUBE.rotation.x=Math.PI/2;bs.add(TUBE);
const rbcP=[];for(let i=0;i<=24;i++){const a=i/24*Math.PI;const x=Math.sin(a)*1.0;const y=Math.cos(a);const th=0.18+0.32*Math.pow(Math.sin(a),0.6)*(1-0.55*Math.exp(-Math.pow(Math.sin(a)*1.0/0.45,2)));rbcP.push(new THREE.Vector2(x,y*th));}
const RBCG=new THREE.LatheGeometry(rbcP,48);RBCG.rotateX(Math.PI/2);
const RBC=new THREE.InstancedMesh(RBCG,new THREE.MeshPhysicalMaterial({color:0x6e0d14,roughness:0.6,clearcoat:0.25,clearcoatRoughness:0.5,sheen:0.35,sheenColor:new THREE.Color(0xff6060),bumpMap:noiseTex([2,2]),bumpScale:0.02}),700);bs.add(RBC);
const RB=[];for(let i=0;i<700;i++)RB.push([rnd()*6.283,1.45+Math.sqrt(rnd())*1.2,rnd()*200-100,rnd()*6,rnd()*6,0.4+rnd()*0.4,i/700]);
const chB=chain(bs,camB,{bloom:0.15,aperture:0.0005,focus:3,grade:[1.02,1.0,0.98]});chB.fx.vig.value=0.75;

const HCELL=new THREE.Group();{const c=new THREE.Mesh(RBCG,new THREE.MeshPhysicalMaterial({color:0xd8343c,emissive:0x2a0406,roughness:0.35,clearcoat:0.7,sheen:0.6,sheenColor:new THREE.Color(0xff8080)}));c.scale.setScalar(0.32);HCELL.add(c);
 const hm=new THREE.MeshPhysicalMaterial({color:0xE8661E,roughness:0.28,clearcoat:1,emissive:0x7a2800});const a=new THREE.Mesh(new THREE.SphereGeometry(0.075,20,14),hm);a.position.set(-0.06,0.03,0.14);const b=a.clone();b.position.x=0.06;HCELL.add(a,b);const gl=glowSpr(glowTex(255,140,60),0.5);gl.position.set(0,0.02,0.13);gl.material.opacity=0.6;gl.scale.setScalar(0.55);HCELL.add(gl);}bs.add(HCELL);
// ================= RENDER =================
const CUTS=[S[3],S[4]];
const Q='Teleport dari pantai ke puncak Mahameru,<br>berapa oksigen yang hilang?';
window.renderFrame=function(t){let svg='';labs=[];let capY=1440;const yonsOn=t<S[1]-0.2||t>=CUP0;if(yonsOn)capY=930;
 const L=(x,y,txt,a,o={})=>labs.push(Object.assign({x,y,t:txt,a},o));let flash=0,zb=0,ch,fcol=[1,1,1];let H={};
 const mode=t<S[1]?'hook':t<S[2]?'rise':t<S[3]?'summit':t<S[4]?'air':t<S[5]?'blood':'answer';R.toneMappingExposure=1.0;
 const mbv=whip(t,CUTS,[0,1],0.18,0.06);
 if(mode==='hook'){ch=chE;const G=GIRLB.position;GIRLB.userData.P.update(t);GIRLB.userData.hoodUpd&&GIRLB.userData.hoodUpd();SEA.material.bumpMap.offset.set(t*0.004,t*0.009);FOAM.material.opacity=0.55+0.3*Math.sin(t*1.3);FOAM.position.z=-5.2+Math.sin(t*1.3)*0.35;EFOAM.forEach(f=>{f.position.z=-7-f.userData.k*2.5+Math.sin(t*1.1+f.userData.k)*0.6;f.material.opacity=0.3+0.2*Math.sin(t*1.1+f.userData.k*2);});
  const T1=S[1];const tel=sm((t-(T1-1.3))/1.0);ECOL.material.opacity=tel*0.3;chE.fx.vig.value=0.55+0.5*tel;chE.fx.sat.value=1+0.25*tel;ECOL.scale.set(0.75,1,0.75);R.toneMappingExposure=1.0-0.22*tel;EPL.intensity=tel*30;GBM.forEach(m=>m.emissiveIntensity=tel*tel*2.4);ESP.m.material.opacity=tel;
  for(let i=0;i<ESP.N;i++){const s=ESP.Sd[i];const a=s[0]+t*3;const y=((s[1]*2.4+t*2.2)%2.4);ESP.P.set([G.x+Math.cos(a)*(0.35+s[2]*0.4),G.y+y,G.z+Math.sin(a)*(0.35+s[2]*0.4)],i*3);}ESP.g.attributes.position.needsUpdate=true;
  GIRLB.visible=t<T1-0.08;
  rig(camE,[[0,[2.6,1.45,7.0],[0.55,1.25,0],34,0.02],[tBer||1.5,[2.9,1.45,6.6],[0.5,1.25,0],34,0],[T1-1.0,[2.7,1.5,6.0],[0.45,1.3,0],35,-0.01],[T1+0.2,[1.8,2.4,3.8],[0.3,3.5,0],42,-0.03]],t,0.012,21);
  chE.bok.uniforms.focus.value=camE.position.distanceTo(G.clone().add(V3(0,1,0)));
  flash=Math.max(t<0.25?0.5*(1-t/0.25):0,sm((t-(T1-0.2))/0.2)*0.95);fcol=[1,0.97,0.92];
  H={q:Q,qa:fin(t,0.05,T1-0.2,0.3),n:0,na:sm((t-0.6)/0.4)*(1-sm((t-T1+0.2)/0.2)),sub:'pantai',sa:sm((t-(tPan||1)+0.1)/0.3)};
 } else if(mode==='rise'||mode==='summit'||mode==='answer'){ch=chV;CLOUD.material.uniforms.gt.value=t;CLOUD2.material.uniforms.gt.value=t+20;PLUME.upd(t,1,[0.9,0.3]);
  const G=GIRL.position;GIRL.userData.P.update(t);GIRL.userData.hoodUpd&&GIRL.userData.hoodUpd();TCOL.visible=TRING.visible=SPARK.m.visible=false;HSTREAK.forEach(s=>s.visible=false);
  if(mode==='rise'){const T0=S[1],T1=S[2];GIRL.visible=false;const u=clamp((t-T0)/(T1-T0-0.25));const ue=1-Math.pow(1-u,1.6);
   HSTREAK.forEach((s,i)=>{const uu=Math.max(0,ue-i*0.02);const p=riseP(uu);s.visible=true;s.position.copy(p);s.scale.setScalar((i?14:22)*(1-i*0.04)*lerp(0.1,1,1-Math.pow(ue,3)));s.material.opacity=(i?0.85:lerp(1,0.6,sm((ue-0.6)/0.15)))*(1-i*0.045);s.material.color.set(i?HERO:'#ff9a4a');});
   const hp=riseP(ue);const back=riseP(Math.max(0,ue-0.06));const dir=hp.clone().sub(back).normalize();GIRLR.visible=ue>0.6;GIRLR.userData.P.update(t*1.6);GIRLR.userData.hoodUpd&&GIRLR.userData.hoodUpd();GIRLR.position.copy(hp).add(V3(0,-2.15,0));GIRLR.rotation.set(0.35,Math.atan2(dir.x,dir.z),0);
   const rad=V3(hp.x,0,hp.z).normalize(),side=V3(-rad.z,0,rad.x);const fa=Math.pow(1-Math.pow(ue,3),2.2);const cp=hp.clone().add(rad.clone().multiplyScalar(lerp(2.0,300,fa))).add(side.multiplyScalar(lerp(4.2,170,fa))).add(V3(0,lerp(-1.3,70,fa),0));const gy=volH(cp.x,cp.z)+lerp(0.7,2.5,Math.min(1,fa*8));if(cp.y<gy)cp.y=gy;
   camV.position.copy(cp);camV.up.set(Math.sin(lerp(-0.06,0,ue)),1,0);camV.fov=lerp(48,36,ue);camV.updateProjectionMatrix();camV.lookAt(hp.clone().lerp(V3(0,340,0),lerp(0,0.45,fa)).add(V3(0,lerp(-1.0,30,fa),0)).add(rad.clone().multiplyScalar(lerp(0.8,0,Math.min(1,fa*8)))));
   const mist=Math.exp(-Math.pow((cp.y-140)/12,2));flash=Math.max(sm(1-(t-T0)/0.25)*0.95,mist*0.85);fcol=[1,0.98,0.96];
   const ua=clamp((t-T0)/(T1-T0-0.3));const alt=3676*(1-Math.pow(1-ua,2.2));const sub=t<tSek-0.1?'tanpa mendaki':t<tHut-0.1?'dalam sekejap':t<tAwan-0.1?'menembus hutan':'menembus awan';
   H={n:alt,na:1,sub,sa:1};chV.bok.uniforms.focus.value=camV.position.distanceTo(hp);
  } else if(mode==='summit'){const T0=S[2],T1=S[3];GIRL.visible=true;R.toneMappingExposure=1.08;GFILL.intensity=9;GFILL.position.copy(G).add(V3(2.4,2.4,-3.2));const w=sm((t-tPus+0.2)/0.8);const k=w*(0.6+0.4*Math.sin(t*3.1));
   const arr=sm(1-(t-T0)/0.5);HSTREAK[0].visible=arr>0.01;HSTREAK[0].position.copy(G).add(V3(0,1,0));HSTREAK[0].scale.setScalar(4*arr);HSTREAK[0].material.opacity=arr;
   const push=sm((t-(T1-0.55))/0.55);
   rig(camV,[[T0,[G.x-2.6,G.y+0.9,G.z+8.4],[G.x+0.3,G.y+1.5,G.z-2],34,0.02],[(T0+tPus)/2+0.3,[G.x+5.2,G.y+1.4,G.z+3.0],[G.x,G.y+1.35,G.z],33,0.02],[tPus,[G.x+4.2,G.y+2.5,G.z-6.0],[G.x,G.y+1.15,G.z],32,0.05*k],[T1-0.55,[G.x+3.2,G.y+2.3,G.z-5.0],[G.x,G.y+1.2,G.z],30,-0.08*k],[T1,[G.x+0.15,G.y+1.62,G.z-0.5],[G.x,G.y+1.6,G.z],34,0]],t,0.1*w,15);
   if(w>0.01&&push<0.99){camV.up.set(Math.sin(Math.sin(t*1.7)*0.12*w*(1-push)),1,0).normalize();camV.lookAt(G.x,G.y+1.5,G.z);}
   zb=(0.1+0.1*Math.sin(t*2.3))*w*(1-push)+sm((t-(T1-0.25))/0.25)*0.5;chV.fx.sat.value=lerp(0.95,0.8,w);chV.fx.vig.value=0.6+0.3*w*(0.5+0.5*Math.sin(t*2.3));
   flash=Math.max(arr*0.9,push*push*0.95);fcol=arr>0.01?[1,0.85,0.7]:[0.92,0.96,1];
   const sub=t<tPus-0.1?'atap Pulau Jawa':t<tMual-0.1?'pusing':'pusing & mual';H={n:3676,na:1,sub,sa:1,red:t>=tPus-0.1};chV.bok.uniforms.focus.value=camV.position.distanceTo(G);
  } else {const T0=S[5];GIRL.visible=true;const pb=eo((t-T0)/1.7);
   rig(camV,[[T0,[G.x+0.8,G.y+1.6,G.z+1.4],[G.x,G.y+1.4,G.z],36,0],[T0+0.9,[G.x-30,G.y+14,G.z+40],[G.x,G.y,G.z],40,-0.04],[T0+1.7,[-515,330,535],[0,300,0],40,0],[T_END,[-545,345,570],[0,305,0],39,0.01]],t,0.02,16);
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
  const hp=V3(0.05+Math.sin(t*1.3)*0.06,-0.05+Math.cos(t*1.1)*0.05,cz-2.3);HMOL.position.copy(hp);HMOL.rotation.set(t*0.7,t*0.9,0.3);camA.lookAt(hp.x*0.8,hp.y*0.8+0.15,cz-6);
  const m4=new THREE.Matrix4(),q=new THREE.Quaternion(),e=new THREE.Euler();let io=0,in2=0;const spread=lerp(1,1.22,thin);
  for(const m of AMOL){const x=(m.p[0]+Math.sin(t*(0.5+m.v)+m.r[0])*0.4)*spread,y=(m.p[1]+Math.cos(t*(0.4+m.v)+m.r[1])*0.4)*spread,z=m.p[2]+Math.sin(t*0.3+m.r[2])*0.4;
   let s=1;if(m.o)s=m.k<lerp(1.01,0.64,thin)?1:Math.max(0,1-thin*3+(m.k-0.64)*0)*0;e.set(m.r[0]+t*m.v,m.r[1]+t*0.7*m.v,0);q.setFromEuler(e);
   if(s<=0.001)continue;const off=V3(0.13,0,0).applyQuaternion(q);for(const sg of [1,-1]){m4.compose(V3(x+off.x*sg,y+off.y*sg,z+off.z*sg),q,V3(s,s,s));if(m.o)O2I.setMatrixAt(io++,m4);else N2I.setMatrixAt(in2++,m4);}}
  O2I.count=io;N2I.count=in2;O2I.instanceMatrix.needsUpdate=true;N2I.instanceMatrix.needsUpdate=true;
  chA.bok.uniforms.focus.value=2.3;flash=Math.max(sm(1-(t-T0)/0.45)*0.9,dive*dive*0.95);fcol=dive>0.01?[0.75,0.12,0.12]:[0.92,0.96,1];
  const sub=t<tTip-0.15?'oksigen di satu tarikan napas':'udara tipis di 3.676 MDPL';H={n:lerp(100,64,thin),na:1,sub,sa:1,unit:'% OKSIGEN'};
  if(t>tTar-0.2){const hq=proj(hp,camA);L(clamp(hq.x+80,60,720),clamp(hq.y-230,420,1200),'oksigen',fin(t,tTar,T1-0.6),{lx:hq.x,ly:hq.y,c:HERO});}
 } else {ch=chB;const T0=S[4],T1=S[5];const m4=new THREE.Matrix4(),q=new THREE.Quaternion();const more=sm((t-tTam)/2.0);const vis=Math.floor(lerp(220,700,more));
  for(let i=0;i<700;i++){const r=RB[i];const z=((r[2]+t*9*r[5])%200+200)%200-100;q.setFromEuler(new THREE.Euler(r[3]+t*r[5],r[4]+t*0.6*r[5],0));const s=i<vis?(i<220?1:sm((more*700-i+30)/60)):0;
   m4.compose(V3(Math.cos(r[0])*r[1],Math.sin(r[0])*r[1],-z),q,V3(s*0.5,s*0.5,s*0.5));RBC.setMatrixAt(i,m4);}RBC.instanceMatrix.needsUpdate=true;
  rig(camB,[[T0,[0.5,0.4,7],[0,0,-6],40,0.08],[tItu,[-0.6,-0.2,5],[0,0,-6],38,-0.06],[T1,[0.3,0.5,3.2],[0,0,-8],40,0.1]],t,0.04,19);bL.position.copy(camB.position).add(V3(0,1,-2));
  const hp=camB.position.clone().add(V3(0.0+Math.sin(t*1.7)*0.04,0.05+Math.cos(t*1.3)*0.03,-2.6));chB.bok.uniforms.focus.value=2.6;HCELL.position.copy(hp);HCELL.rotation.set(0.5+t*0.3,0.3,t*0.2);HCELL.visible=true;
  const out=sm((t-(T1-0.45))/0.45);flash=Math.max(sm(1-(t-T0)/0.4)*0.9,out*out*0.95);fcol=out>0.01?[1,0.97,0.94]:[0.75,0.12,0.12];zb=out*0.6;
  const sub=t<tItu-0.1?'darah kurang oksigen':t<tTam-0.1?'naik pelan-pelan':'sel darah merah bertambah';H={n:64,na:1,sub,sa:1,red:t<tItu-0.1,unit:'% OKSIGEN'};
  if(t>tDar){const hq=proj(hp,camB);L(clamp(hq.x+80,60,720),clamp(hq.y-260,420,1200),'oksigen',fin(t,tDar+0.1,tTam-0.1),{lx:hq.x,ly:hq.y,c:HERO});}
 }
 for(const c of [camV,camE,camA,camB])c.updateMatrixWorld();
 hud(H);document.getElementById('ov').innerHTML=svg;
 ch.fx.gt.value=t;ch.fx.flash.value=Math.min(flash,0.97);ch.fx.fcol.value.set(...fcol);ch.fx.zb.value=zb;ch.fx.mb.value.set(mbv[0],mbv[1]);ch.fx.fade.value=t>T_END-0.5?sm((t-(T_END-0.5))/0.45):0;
 caption(t,capY);labels(labs);ch.render();return true;};
window._TH={camV,chV,camE,chE,camA,chA,camB,chB};if(location.hash=='#clean'){for(const id of ['cap','labels','ov','hov','tag','cnt'])document.getElementById(id).style.visibility='hidden';}window.ready=true;
