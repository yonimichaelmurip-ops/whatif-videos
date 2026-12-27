// ===== 27 Des (EP #57, Sains di Balik Anime EP 3): Rasengan dan plasma berputar tercepat — 60 fps, sinematik (rim light, DOF, partikel, angin) =====
// Tokoh 3D: karakter Gi Putih milik Yoni. Bola pusaran, kilat, hutan bambu, tornado dan penumbuk partikel = desain sendiri (tanpa rupa tokoh/anime).
const CTA=S[S.length-1];const WT=TJ.groups;
const fin=(t,a,b,f=0.3)=>sm((t-a)/f)*(1-sm((t-b+f)/f));
let labs=[];const CUP0=CTA-3.6;
const wT=(s,after=0)=>{for(const g of WT)for(const x of g.w)if(x.t>=after&&x.w.startsWith(s))return x.t;return null;};
{const st=document.createElement('style');st.textContent=`#cnt{position:absolute;left:0;width:1080px;top:150px;text-align:center;font-family:'MON';font-weight:800;pointer-events:none}
#cnt .q{font-size:64px;line-height:1.1;color:#fff;-webkit-text-stroke:11px #0b1420;paint-order:stroke fill}
#cnt .a{font-size:118px;line-height:1.0;color:#FFD54A;-webkit-text-stroke:15px #0b1420;paint-order:stroke fill;white-space:nowrap}
#cnt .ab{font-size:70px;line-height:1.05;color:#fff;-webkit-text-stroke:13px #0b1420;paint-order:stroke fill;margin:16px 0;white-space:nowrap}
#cnt .ab i{font-style:normal;display:inline-block;width:90px;height:90px;line-height:90px;border-radius:20px;margin-right:18px;color:#fff;-webkit-text-stroke:0;font-size:62px;vertical-align:middle}
#ser{position:absolute;left:0;width:1080px;top:64px;text-align:center;pointer-events:none}#ser span{display:inline-block;font-family:'MON';font-weight:800;font-size:34px;letter-spacing:.04em;color:#111;background:#FFD54A;border-radius:14px;padding:8px 22px;border:4px solid #0b1420}`;document.head.appendChild(st);
 for(const [id,h] of [['cnt',''],['ser','<span>SAINS DI BALIK ANIME · EP 3</span>']]){const d=document.createElement('div');d.id=id;d.innerHTML=h;document.body.appendChild(d);}document.getElementById('tag').style.display='none';}
const CNT=document.getElementById('cnt');const BLUE='#7fd0ff',VIO='#d9c8ff';
// ---------- character (Yoni's Gi Putih, own rig: Idle + Wave) ----------
const GIA=await loadG('assets/gi_putih.glb');
const WIND={uT:{value:0},uS:{value:1}};const WINDP={HairLocks:[0,0.05],HairBun:[0,0.012],BeltBow:[0,0.10],Gi:[1,0.035],Sleeve:[1,0.03],'Sleeve.001':[1,0.03],Sleeve_L:[1,0.03],Sleeve_R:[1,0.03]};
function addWind(o,mode,amp){o.geometry.computeBoundingBox();const bb=o.geometry.boundingBox;const U={uTop:{value:bb.max.y},uBot:{value:bb.min.y},uAmp:{value:amp},uMode:{value:mode}};
 o.material.onBeforeCompile=(sh)=>{Object.assign(sh.uniforms,U,WIND);sh.vertexShader='uniform float uT,uS,uTop,uBot,uAmp,uMode;\n'+sh.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
  float hh=max(uTop-uBot,1e-4);float wy=clamp((uTop-position.y)/hh,0.0,1.0);float ww=uMode>0.5?smoothstep(0.55,1.0,wy):wy;
  float ph=uT*2.3+position.y*4.0/hh+position.x*2.0/hh;float gust=0.6+0.4*sin(uT*0.7)+0.25*sin(uT*1.9+1.3);
  transformed.x+=(sin(ph)+0.35*sin(ph*2.7+0.8))*uAmp*ww*hh*uS*gust;transformed.z+=sin(ph*1.3+1.7)*uAmp*0.6*ww*hh*uS*gust;`);};
 o.material.customProgramCacheKey=()=>'wind'+mode;}
function giPerson(){const root=SkU.clone(GIA.scene);root.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true;o.frustumCulled=false;if(o.material){o.material=o.material.clone();o.material.envMapIntensity=0.3;if(o.material.color)o.material.color.multiplyScalar(0.62);const wp=WINDP[o.name]||WINDP[o.parent&&o.parent.name];if(wp)addWind(o,wp[0],wp[1]);}}});
 const mixer=new THREE.AnimationMixer(root);const A={};for(const c of GIA.animations){A[c.name]=mixer.clipAction(c);A[c.name].play();A[c.name].setEffectiveWeight(0);}
 const g=new THREE.Group();g.add(root);
 g.userData.P={update(t,wave=0){if(A.Idle)A.Idle.setEffectiveWeight(1-wave);if(A.Wave)A.Wave.setEffectiveWeight(wave);mixer.setTime(t);}};return g;}

// ---------- energy orb helpers (original design: layered glow + spinning rings + point light) ----------
// ---------- particles: drifting dust (deterministic in t, wraps inside its box) ----------
const DOT=ctex(64,64,(g,w,h)=>{const q=g.createRadialGradient(32,32,0,32,32,32);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(0.35,'rgba(255,255,255,0.55)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,w,h);});
const wrap=(v,a,b)=>a+((((v-a)%(b-a))+(b-a))%(b-a));
function dust(sc,n,B,col,size,op,wind=[0.25,0.04,0.12]){const base=new Float32Array(n*3),ph=new Float32Array(n);for(let i=0;i<n;i++){base[i*3]=B[0]+rnd()*(B[1]-B[0]);base[i*3+1]=B[2]+rnd()*(B[3]-B[2]);base[i*3+2]=B[4]+rnd()*(B[5]-B[4]);ph[i]=rnd()*6.283;}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(base.slice(),3));
 const m=new THREE.PointsMaterial({map:DOT,color:col,size,transparent:true,opacity:op,depthWrite:false,blending:THREE.AdditiveBlending,fog:true});const P=new THREE.Points(g,m);P.frustumCulled=false;sc.add(P);
 P.userData.tick=(t)=>{const a=g.attributes.position.array;for(let i=0;i<n;i++){const f=ph[i];a[i*3]=wrap(base[i*3]+wind[0]*t+Math.sin(t*0.6+f)*0.35,B[0],B[1]);a[i*3+1]=wrap(base[i*3+1]+wind[1]*t+Math.sin(t*0.9+f*2)*0.25,B[2],B[3]);a[i*3+2]=wrap(base[i*3+2]+wind[2]*t+Math.cos(t*0.5+f*3)*0.3,B[4],B[5]);}g.attributes.position.needsUpdate=true;};return P;}
const FOGT=ctex(256,256,(g,w,h)=>{for(let i=0;i<60;i++){const a=rnd()*6.283,d=rnd()*50,x=128+Math.cos(a)*d,y=128+Math.sin(a)*d*0.6,r=20+rnd()*(70-d);const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,'rgba(255,255,255,0.10)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,w,h);}});
function mist(sc,n,B,col,op,sz){const L=[];for(let i=0;i<n;i++){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:FOGT,color:col,transparent:true,opacity:op,depthWrite:false,fog:true}));const S0=sz[0]+rnd()*(sz[1]-sz[0]);s.scale.set(S0*1.8,S0*0.55,1);s.userData={x:B[0]+rnd()*(B[1]-B[0]),y:B[2]+rnd()*(B[3]-B[2]),z:B[4]+rnd()*(B[5]-B[4]),v:0.4+rnd()*0.6};sc.add(s);L.push(s);}
 return {L,tick(t){for(const s of L){const u=s.userData;s.position.set(wrap(u.x+u.v*t,B[0],B[1]),u.y+Math.sin(t*0.3+u.z)*0.2,u.z);s.material.rotation=Math.sin(t*0.1+u.x)*0.05;}}};}
// sparks: one Points cloud, positions computed per frame from t
function sparks(sc,n,size){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(n*3),3));g.setAttribute('color',new THREE.BufferAttribute(new Float32Array(n*3),3));
 const m=new THREE.PointsMaterial({map:DOT,size,vertexColors:true,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,fog:false});const P=new THREE.Points(g,m);P.frustumCulled=false;sc.add(P);
 const R=[];for(let i=0;i<n;i++){const u=rnd()*2-1,a=rnd()*6.283,q=Math.sqrt(1-u*u);R.push({d:V3(q*Math.cos(a),u,q*Math.sin(a)),k:rnd(),s:0.6+rnd()*0.8});}P.userData.R=R;return P;}
// ---------- two-bone IK so the hero can really hold the ball (works on top of Idle/Wave) ----------
const _q=new THREE.Quaternion(),_q2=new THREE.Quaternion(),UPY=V3(0,1,0);
function boneAim(b,dir,k){b.parent.updateMatrixWorld(true);b.updateMatrixWorld(true);const cur=UPY.clone().applyQuaternion(b.getWorldQuaternion(_q));const d=new THREE.Quaternion().setFromUnitVectors(cur,dir);const wq=d.multiply(b.getWorldQuaternion(_q));
 const lq=b.parent.getWorldQuaternion(_q2).invert().multiply(wq);b.quaternion.slerp(lq,k);b.updateMatrixWorld(true);}
// hand: +Y along fingers, palm normal (local axis pa) toward pn
function handSet(b,fing,pn,k,sgn){b.parent.updateMatrixWorld(true);const y=fing.clone().normalize(),x=pn.clone().addScaledVector(y,-pn.dot(y)).normalize().multiplyScalar(sgn),z=x.clone().cross(y);const wq=new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x,y,z));
 const lq=b.parent.getWorldQuaternion(_q2).invert().multiply(wq);b.quaternion.slerp(lq,k);b.updateMatrixWorld(true);}
function armIK(root,side,target,pole,fing,palm,k,sgn=1){if(k<0.001)return;const B=n=>root.getObjectByName(side+n);const U=B('UpperArm'),L=B('LowerArm'),H=B('Hand');root.updateMatrixWorld(true);
 const A=U.getWorldPosition(V3()),l1=L.getWorldPosition(V3()).distanceTo(A),l2=H.getWorldPosition(V3()).distanceTo(L.getWorldPosition(V3()));
 const d=target.clone().sub(A);const D=Math.min(d.length(),(l1+l2)*0.995);d.normalize();const a=(l1*l1-l2*l2+D*D)/(2*D),h=Math.sqrt(Math.max(0,l1*l1-a*a));const p=pole.clone().addScaledVector(d,-pole.dot(d)).normalize();
 const E=A.clone().addScaledVector(d,a).addScaledVector(p,h),T=A.clone().addScaledVector(d,D);
 boneAim(U,E.clone().sub(A).normalize(),k);boneAim(L,T.clone().sub(L.getWorldPosition(V3())).normalize(),k);handSet(H,fing,palm,k,sgn);}

// ---------- swirling energy ball (own design): 3 nested shells of streaks spinning on different axes + arc wisps ----------
const TB=glowTex(90,185,255),TV=glowTex(190,165,255),TG=glowTex(255,190,90);
function swirl(sc,size,colA=[0.25,0.62,1.0],colB=[0.85,0.97,1.0],tex=TB,lcol=0x6fc3ff){const g=new THREE.Group();const halo=glowSpr(tex,1),core=glowSpr(GW,1);g.add(halo,core);const sh=[];
 for(let i=0;i<3;i++){const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{t:{value:0},ax:{value:i*1.9+0.4},sp:{value:[7,-9,11][i]},A:{value:V3(...colA)},B:{value:V3(...colB)},k:{value:1},op:{value:[0.85,0.8,0.9][i]}},
  vertexShader:`varying vec3 p,n,v;void main(){p=normalize(position);vec4 m=modelViewMatrix*vec4(position,1.0);n=normalize(normalMatrix*normal);v=normalize(-m.xyz);gl_Position=projectionMatrix*m;}`,
  fragmentShader:NOISE0+`uniform float t,ax,sp,k,op;uniform vec3 A,B;varying vec3 p,n,v;
  void main(){float c=cos(ax),s=sin(ax);vec3 q=vec3(p.x,p.y*c-p.z*s,p.y*s+p.z*c);q=vec3(q.x*c-q.y*s,q.x*s+q.y*c,q.z);
   float a=atan(q.z,q.x)+t*sp*(1.0-0.45*abs(q.y));float w=nz(q*2.6+vec3(0.0,t*0.7,0.0));
   float l1=0.5+0.5*sin(a*3.0+q.y*7.0+w*4.5);float l2=0.5+0.5*sin(a*5.0-q.y*11.0+w*6.0+1.3);float st=pow(l1,7.0)+0.6*pow(l2,10.0);
   float f=1.0-abs(dot(n,v));float rim=pow(f,2.6);float body=0.10+0.25*pow(1.0-f,2.0);
   vec3 col=A*(body+rim*0.9)+mix(A,B,clamp(st,0.0,1.0))*st*0.85;gl_FragColor=vec4(col*k*op,1.0);}`});
  const o=new THREE.Mesh(new THREE.SphereGeometry(size*[1,0.8,0.55][i],64,48),m);g.add(o);sh.push(o);}
 const arcs=[];for(let i=0;i<9;i++){const r=size*(1.04+rnd()*0.30),len=1.2+rnd()*1.8;const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide,uniforms:{A:{value:V3(...colB)},k:{value:0.7}},vertexShader:`varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}`,fragmentShader:`uniform vec3 A;uniform float k;varying vec2 u;void main(){gl_FragColor=vec4(A*k*pow(u.x,2.0)*smoothstep(1.0,0.93,u.x),1.0);}`});
  const o=new THREE.Mesh(new THREE.TorusGeometry(r,size*0.018,5,40,len),m);const h=new THREE.Group();h.rotation.set(rnd()*6.28,rnd()*6.28,0);h.add(o);g.add(h);arcs.push({o,s:9+rnd()*6});}
 const L=new THREE.PointLight(lcol,0,26,1.8);g.add(L);sc.add(g);g.userData={halo,core,sh,arcs,L,size,
  tick(t,amp=1,k=1,li=5){g.visible=amp>0.01;const s=Math.max(0.001,amp);sh.forEach(o=>{o.scale.setScalar(s);o.material.uniforms.t.value=t;o.material.uniforms.k.value=k;});arcs.forEach(a=>{a.o.rotation.z=t*a.s;a.o.scale.setScalar(s);a.o.material.uniforms.k.value=0.8*k;});
   const f=1+0.05*Math.sin(t*17)+0.04*Math.sin(t*29.3);halo.scale.setScalar(size*6*s*f);halo.material.opacity=0.5*k;core.scale.setScalar(size*1.15*s*f);core.material.opacity=0.75*k;L.intensity=li*s*k*f;}};return g;}
// ---------- lightning ball (own design): jagged bolts re-seeded 20x per second ----------
function litBall(sc,size){const g=new THREE.Group();const halo=glowSpr(TV,1),core=glowSpr(GW,1);g.add(halo,core);const N=14*7;const im=new THREE.InstancedMesh(new THREE.CylinderGeometry(1,0.75,1,5),new THREE.MeshBasicMaterial({color:new THREE.Color(1.6,1.45,2.2),fog:false}),N);im.frustumCulled=false;g.add(im);
 const L=new THREE.PointLight(0xc9b6ff,0,26,1.8);g.add(L);sc.add(g);const m4=new THREE.Matrix4();
 g.userData={halo,core,L,tick(t,amp=1,li=5){g.visible=amp>0.01;const fr=Math.floor(t*20);const h=(a,b)=>{const s=Math.sin(a*127.1+b*311.7+fr*74.7)*43758.5453;return s-Math.floor(s);};let n=0;
  for(let b=0;b<14;b++){const u=h(b,1)*2-1,a=h(b,2)*6.283,q=Math.sqrt(1-u*u);const d=V3(q*Math.cos(a),u,q*Math.sin(a));let P=d.clone().multiplyScalar(size*0.1);const len=size*(1.0+h(b,3)*1.5)/7;
   for(let i=0;i<7;i++){const e=d.clone().add(V3(h(b,i*3+4)-0.5,h(b,i*3+5)-0.5,h(b,i*3+6)-0.5).multiplyScalar(1.7)).normalize();const Q=P.clone().addScaledVector(e,len*amp);const w=size*0.028*(1-i/8)*amp+0.0005;
    m4.compose(P.clone().add(Q).multiplyScalar(0.5),new THREE.Quaternion().setFromUnitVectors(UPY,e),V3(w,len*amp*1.05,w));im.setMatrixAt(n++,m4);P=Q;}}im.instanceMatrix.needsUpdate=true;
  const f=0.8+0.4*h(99,1);halo.scale.setScalar(size*5*amp*f);halo.material.opacity=0.55;core.scale.setScalar(size*1.3*amp*f);L.intensity=li*amp*f;}};return g;}

// ================= BAMBOO CLEARING =================
const ws=new THREE.Scene();const camW=new THREE.PerspectiveCamera(36,W/H,0.05,6000);const HAZE=0xd9b48c;ws.fog=new THREE.FogExp2(HAZE,0.0085);ws.environment=ENV;
const wSunD=V3(-0.62,0.5,-0.55).normalize();const WSKY=new THREE.Mesh(new THREE.SphereGeometry(3000,64,32),skyMat(0x2c4a72,0xf0bd86,V3(-0.5,0.16,-1).normalize(),0xffcf90,0.5));WSKY.material.fog=false;ws.add(WSKY);
ws.add(new THREE.HemisphereLight(0x9db8dc,0x3a3324,0.75));
const wSun=new THREE.DirectionalLight(0xffc288,4.2);wSun.position.copy(wSunD.clone().multiplyScalar(80));wSun.castShadow=true;wSun.shadow.mapSize.set(4096,4096);Object.assign(wSun.shadow.camera,{left:-22,right:22,top:22,bottom:-22,near:10,far:160});wSun.shadow.bias=-0.0006;wSun.shadow.radius=4;ws.add(wSun);
const KEY=new THREE.SpotLight(0xffe0bc,0,30,0.6,0.9,1.3);KEY.position.set(-3.4,3.6,4.2);KEY.target.position.set(0,1.2,0);ws.add(KEY,KEY.target);
// hills: 4 ridged silhouettes fading into haze
[[-150,26,0x55634f,3],[-300,60,0x7d8072,5],[-560,125,0xa3967e,8],[-1000,250,0xc6a985,11]].forEach(([z,h,c,s])=>{const w=-z*2.6;const g=new THREE.PlaneGeometry(w,1,260,1);const p=g.attributes.position;for(let i=0;i<p.count;i++){if(p.getY(i)>0)p.setY(i,h*(0.25+0.95*ridgeJ(p.getX(i)/w*7+s*3.1,s,5)-0.35));else p.setY(i,-20);}
 const m=new THREE.Mesh(g,new THREE.MeshBasicMaterial({color:c,fog:false}));m.position.z=z;ws.add(m);});
const gH=(x,z)=>fbmJ(x*0.07,2,z*0.07,3)*0.7*smoothstepJ(3,14,Math.hypot(x,z));
{const g=new THREE.PlaneGeometry(320,320,200,200);g.rotateX(-Math.PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,gH(p.getX(i),p.getZ(i)));g.computeVertexNormals();
 const t=ctex(2048,2048,(x,w,h)=>{x.fillStyle='#5a4c33';x.fillRect(0,0,w,h);for(let i=0;i<90000;i++){const v=rnd();x.fillStyle=v<0.45?`rgba(48,38,24,${0.1+rnd()*0.25})`:v<0.8?`rgba(128,110,72,${0.08+rnd()*0.2})`:`rgba(78,92,44,${0.1+rnd()*0.25})`;const s=1+rnd()*5;x.fillRect(rnd()*w,rnd()*h,s,s*0.7);}
  for(let i=0;i<2600;i++){x.save();x.translate(rnd()*w,rnd()*h);x.rotate(rnd()*6.28);x.fillStyle=['#8c7a45','#6f6a38','#a08a55','#4d4a28'][i%4];x.globalAlpha=0.7;x.beginPath();x.ellipse(0,0,16+rnd()*14,2.6,0,0,7);x.fill();x.restore();}},[26,26]);
 const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({color:0xb8a68a,map:t,bumpMap:t,bumpScale:2.2,roughness:0.95,envMapIntensity:0.12}));m.receiveShadow=true;ws.add(m);}
// shared vortex push: everything soft reacts to the ball
const VX={vP:{value:V3(0,1.2,0)},vK:{value:0}};
const softWind=(mat,amp,key)=>{mat.onBeforeCompile=(sh)=>{Object.assign(sh.uniforms,WIND,VX);sh.vertexShader='uniform float uT,uS,vK;uniform vec3 vP;\n'+sh.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
  vec3 ip=vec3(instanceMatrix[3]);float hy=clamp(position.y,0.0,1.0);float g0=sin(uT*1.6+ip.x*0.5+ip.z*0.35)+0.5*sin(uT*3.7+ip.x*1.3);
  vec3 off=vec3(g0*0.6+0.5,0.0,g0*0.25)*${amp.toFixed(3)}*uS*hy*hy;vec2 rr=ip.xz-vP.xz;float d=length(rr)+0.05;float pw=vK*exp(-d*0.42);vec2 rd=rr/d;off.xz+=(rd*0.55+vec2(-rd.y,rd.x)*0.75)*pw*hy*(1.0+0.35*sin(uT*21.0+d*4.0));off.y-=pw*0.35*hy;
  mat3 iq=mat3(instanceMatrix);transformed+=vec3(dot(off,iq[0])/dot(iq[0],iq[0]),dot(off,iq[1])/dot(iq[1],iq[1]),dot(off,iq[2])/dot(iq[2],iq[2]));`);};mat.customProgramCacheKey=()=>'sw'+key;};
{const N=26000;const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute([-0.5,0,0,0.5,0,0,-0.32,0.5,0.06,0.32,0.5,0.06,0,1,0.22],3));g.setAttribute('normal',new THREE.Float32BufferAttribute([0,.7,.7,0,.7,.7,0,.8,.6,0,.8,.6,0,.9,.4],3));g.setIndex([0,1,2,2,1,3,2,3,4]);
 const m=new THREE.MeshStandardMaterial({color:0xffffff,roughness:0.75,side:THREE.DoubleSide,envMapIntensity:0.15});softWind(m,0.22,'grass');const im=new THREE.InstancedMesh(g,m,N);const M=new THREE.Matrix4(),q=new THREE.Quaternion(),c=new THREE.Color();let n=0;
 for(let i=0;i<N*4&&n<N;i++){const r=1.0+Math.pow(rnd(),0.7)*24,a=rnd()*6.283,x=Math.cos(a)*r,z=Math.sin(a)*r-3;const dens=smoothstepJ(-0.15,0.35,fbmJ(x*0.35,5,z*0.35,3)+smoothstepJ(1.6,5,Math.hypot(x,z))*0.35);if(rnd()>dens)continue;
  const h=0.10+rnd()*0.22*(0.5+dens);M.compose(V3(x,gH(x,z)-0.01,z),q.setFromEuler(new THREE.Euler((rnd()-0.5)*0.5,rnd()*6.28,(rnd()-0.5)*0.5)),V3(0.012+rnd()*0.012,h,h));im.setMatrixAt(n,M);c.setHSL(0.17+rnd()*0.07,0.24+rnd()*0.14,0.22+rnd()*0.16);im.setColorAt(n,c);n++;}
 im.count=n;im.receiveShadow=true;im.frustumCulled=false;ws.add(im);}
// bamboo culms + leaves
{const prof=[];const SEG=14;for(let i=0;i<=SEG;i++){const y=i/SEG;prof.push(new THREE.Vector2(0.94,y+0.004),new THREE.Vector2(1.16,y+0.010),new THREE.Vector2(0.96,y+0.016));}
 const g=new THREE.LatheGeometry(prof,14);const tex=ctex(256,2048,(x,w,h)=>{const gr=x.createLinearGradient(0,0,0,h);x.fillStyle='#8f9a5e';x.fillRect(0,0,w,h);for(let i=0;i<5000;i++){x.fillStyle=`rgba(${rnd()>0.5?'60,70,30':'190,190,130'},${0.05+rnd()*0.12})`;x.fillRect(rnd()*w,rnd()*h,1+rnd()*2,10+rnd()*70);}for(let i=0;i<=SEG;i++){const y=h-(i+0.12)/SEG*h*0.985;x.fillStyle='rgba(225,222,180,0.55)';x.fillRect(0,y,w,8);x.fillStyle='rgba(40,40,20,0.6)';x.fillRect(0,y+8,w,5);}});
 const N=190;const m=new THREE.MeshStandardMaterial({color:0xb9b98f,map:tex,roughness:0.42,envMapIntensity:0.3});
 m.onBeforeCompile=(sh)=>{Object.assign(sh.uniforms,WIND);sh.vertexShader='uniform float uT,uS;\n'+sh.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
  vec3 ip=vec3(instanceMatrix[3]);float b=position.y*position.y;transformed.x+=(1.2+sin(uT*0.9+ip.x*0.7+ip.z)*uS*0.9)*b*(ip.x>0.0?-7.0:7.0)*0.55;`);};
 const im=new THREE.InstancedMesh(g,m,N);im.castShadow=im.receiveShadow=true;im.frustumCulled=false;const M=new THREE.Matrix4(),q=new THREE.Quaternion();const LP=[];let n=0;
 for(let i=0;i<4000&&n<N;i++){const z=6-rnd()*46,x=(rnd()-0.5)*44;const gap=3.6+Math.max(0,-z)*0.17;if(Math.abs(x)<gap||(z>1&&Math.abs(x)<4.2))continue;const h=11+rnd()*8,r=0.05+rnd()*0.05;M.compose(V3(x,gH(x,z)-0.1,z),q.identity(),V3(r,h,r));im.setMatrixAt(n++,M);LP.push([x,z,h,r]);}
 im.count=n;ws.add(im);
 const lg=new THREE.BufferGeometry();lg.setAttribute('position',new THREE.Float32BufferAttribute([0,0,0,0.5,0.35,0.03,-0.5,0.35,0.03,0,1,-0.1],3));lg.setIndex([0,1,2,2,1,3]);lg.computeVertexNormals();
 const lm=new THREE.MeshStandardMaterial({color:0xffffff,roughness:0.6,side:THREE.DoubleSide,envMapIntensity:0.2});softWind(lm,0.35,'leaf');const LN=17000;const li=new THREE.InstancedMesh(lg,lm,LN);const c=new THREE.Color();
 for(let i=0;i<LN;i++){const [x,z,h,r]=LP[Math.floor(rnd()*LP.length)];const y=0.28+Math.pow(rnd(),0.8)*0.7;const bend=1.2*y*y*(x>0?-7:7)*0.55*r;const rr=0.15+rnd()*1.5*(1-y*0.4),a=rnd()*6.283;const s=0.22+rnd()*0.26;
  M.compose(V3(x+bend+Math.cos(a)*rr,h*y-rr*0.25,z+Math.sin(a)*rr),q.setFromEuler(new THREE.Euler(Math.PI*0.62+(rnd()-0.5)*0.9,rnd()*6.28,(rnd()-0.5)*0.9)),V3(0.05,s,s));li.setMatrixAt(i,M);c.setHSL(0.19+rnd()*0.06,0.26+rnd()*0.16,0.20+rnd()*0.17);li.setColorAt(i,c);}
 li.castShadow=true;li.frustumCulled=false;ws.add(li);}
// mossy rocks
const rockGeo=(()=>{const g=new THREE.IcosahedronGeometry(1,5);const p=g.attributes.position;for(let i=0;i<p.count;i++){const v=V3(p.getX(i),p.getY(i),p.getZ(i));const k=1+0.3*fbmJ(v.x*1.5,v.y*1.5,v.z*1.5,4);p.setXYZ(i,v.x*k,v.y*k*0.72,v.z*k);}g.computeVertexNormals();return g;})();
const rockMat=new THREE.MeshStandardMaterial({color:0x7d776a,roughness:0.95,bumpMap:noiseTex([3,3]),bumpScale:3,envMapIntensity:0.15});
rockMat.onBeforeCompile=(sh)=>{sh.vertexShader='varying vec3 vOp;\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvOp=position;');sh.fragmentShader='varying vec3 vOp;\n'+NOISE0+"\n"+sh.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\nfloat ms=smoothstep(0.1,0.55,normalize(vOp).y+fbm(vOp*3.0)*0.9);diffuseColor.rgb=mix(diffuseColor.rgb*(0.75+0.5*fbm(vOp*6.0)),vec3(0.085,0.105,0.035),ms*0.85);');};
[[-2.7,-2.6,0.75],[3.1,-3.6,1.0],[-4.6,1.2,0.8],[4.3,1.9,0.6],[2.3,2.9,0.28],[-1.9,3.4,0.22],[-6,-9,1.6],[6.6,-11,1.9]].forEach(([x,z,s])=>{const m=new THREE.Mesh(rockGeo,rockMat);m.position.set(x,gH(x,z)+s*0.28,z);m.scale.setScalar(s);m.rotation.y=rnd()*6;m.castShadow=m.receiveShadow=true;ws.add(m);});
// god rays: soft additive planes from the sun side
const RAYT=ctex(256,512,(g,w,h)=>{const q=g.createLinearGradient(0,0,w,0);q.addColorStop(0,'rgba(255,255,255,0)');q.addColorStop(0.5,'rgba(255,255,255,1)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,w,h);const v=g.createLinearGradient(0,0,0,h);v.addColorStop(0,'rgba(0,0,0,0.2)');v.addColorStop(0.25,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,1)');g.globalCompositeOperation='destination-out';g.fillStyle=v;g.fillRect(0,0,w,h);});
const RAYS=[];for(let i=0;i<7;i++){const m=new THREE.Mesh(new THREE.PlaneGeometry(1.2+rnd()*2,17),new THREE.MeshBasicMaterial({map:RAYT,color:0xffcf95,transparent:true,opacity:0.1,blending:THREE.AdditiveBlending,depthWrite:false,fog:false,side:THREE.DoubleSide}));m.position.set(-7+i*2.1+rnd(),6.4,-5-rnd()*9);m.rotation.z=-0.62;ws.add(m);RAYS.push(m);}
// hero + balls
const HERO=giPerson();ws.add(HERO);
const RAS=swirl(ws,0.17),CHI=litBall(ws,0.2);
// flying leaves (spiral around the ball)
const LV=[];const LVM=new THREE.InstancedMesh((()=>{const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute([0,0,0,0.5,0.35,0.05,-0.5,0.35,0.05,0,1,-0.1],3));g.setIndex([0,1,2,2,1,3]);g.computeVertexNormals();return g;})(),new THREE.MeshStandardMaterial({color:0xffffff,roughness:0.6,side:THREE.DoubleSide}),260);LVM.castShadow=true;LVM.frustumCulled=false;ws.add(LVM);
{const c=new THREE.Color();for(let i=0;i<260;i++){LV.push({a:rnd()*6.283,r:0.7+Math.pow(rnd(),1.4)*4.6,h:rnd(),s:0.07+rnd()*0.08,sp:0.7+rnd()*0.8,f:rnd()*6});c.setHSL(0.13+rnd()*0.1,0.3,0.28+rnd()*0.2);LVM.setColorAt(i,c);}}
function leaves(t,C,amt,burst=0){const M=new THREE.Matrix4(),q=new THREE.Quaternion();LV.forEach((l,i)=>{const y0=0.15+((l.h+t*0.09*l.sp)%1)*3.2;const w=amt*2.6*l.sp/Math.max(0.6,l.r*0.6);const a=l.a+t*w;const r=l.r*(1+0.12*Math.sin(t*1.7+l.f))+burst*(3+l.sp*7)*Math.min(1,1.2/l.r+0.3);
  M.compose(V3(C.x+Math.cos(a)*r,Math.max(0.05,y0+burst*l.h*2),C.z-0.4+Math.sin(a)*r),q.setFromEuler(new THREE.Euler(t*3.1*l.sp+l.f,t*2.3+l.f*2,t*1.7*l.sp)),V3(l.s*0.28,l.s,l.s));LVM.setMatrixAt(i,M);});LVM.instanceMatrix.needsUpdate=true;}
// tornado: 4 noisy shells
const TOR=new THREE.Group();const TORM=[];for(let i=0;i<4;i++){const pr=[];for(let j=0;j<=40;j++){const h=j/40;pr.push(new THREE.Vector2((0.035+0.30*Math.pow(h,1.7))*(1+i*0.17),h));}
 const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,uniforms:{t:{value:0},op:{value:1},ti:{value:0},s:{value:i}},vertexShader:`uniform float t,s;varying vec2 u;varying vec3 n,v,o;void main(){u=uv;vec3 p=position;float h=p.y;p.x+=(sin(h*5.0+t*1.6)*0.05+sin(h*11.0-t*2.2)*0.018)*h;p.z+=cos(h*4.0+t*1.3)*0.04*h;o=position;vec4 m=modelViewMatrix*vec4(p,1.0);n=normalize(normalMatrix*normal);v=normalize(-m.xyz);gl_Position=projectionMatrix*m;}`,
  fragmentShader:NOISE0+`uniform float t,op,ti,s;varying vec2 u;varying vec3 n,v,o;void main(){float a=atan(o.z,o.x)+t*(5.0-s*0.7)+o.y*7.0;vec3 q=vec3(cos(a)*1.6,o.y*3.2-t*0.6,sin(a)*1.6);float f=fbm(q*1.5+s*4.0);float st=fbm(vec3(cos(a)*0.9,o.y*16.0,sin(a)*0.9)+s);float d=abs(dot(n,v));
   float al=clamp(0.42+f*1.5+st*0.9,0.0,1.0)*smoothstep(0.0,0.45,d)*smoothstep(1.0,0.72,o.y)*(0.80-s*0.15);float lit=0.42+0.5*clamp(-n.x*0.7+0.35,0.0,1.0)+f*0.7+st*0.5;
   vec3 c=mix(vec3(0.36,0.31,0.27),vec3(0.98,0.80,0.60),clamp(lit,0.0,1.0));c=mix(c,vec3(0.35,0.75,1.0)*(0.7+lit),ti);gl_FragColor=vec4(c,al*op);}`});
 const o=new THREE.Mesh(new THREE.LatheGeometry(pr,64),m);TORM.push(m);TOR.add(o);}ws.add(TOR);
const TDUST=mist(ws,16,[-34,34,0,7,-92,-84],0xcaa982,0.5,[14,26]);
// shock ring + inward arrows
const SHK=new THREE.Mesh(new THREE.SphereGeometry(1,64,48),new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{k:{value:0}},vertexShader:`varying vec3 n,v;void main(){vec4 m=modelViewMatrix*vec4(position,1.0);n=normalize(normalMatrix*normal);v=normalize(-m.xyz);gl_Position=projectionMatrix*m;}`,fragmentShader:`uniform float k;varying vec3 n,v;void main(){float f=pow(1.0-abs(dot(n,v)),4.0);gl_FragColor=vec4(vec3(0.55,0.85,1.0)*f*k,1.0);}`}));ws.add(SHK);
const ARR=[];{const cg=new THREE.ConeGeometry(0.034,0.075,20);cg.translate(0,-0.0375,0);const sg=new THREE.CylinderGeometry(0.013,0.013,0.11,14);sg.translate(0,-0.12,0);const am=new THREE.MeshStandardMaterial({color:0xffd54a,emissive:0xffb21a,emissiveIntensity:0.55,roughness:0.35});
 for(let i=0;i<12;i++){const g=new THREE.Group();g.add(new THREE.Mesh(cg,am),new THREE.Mesh(sg,am));const a=i/12*6.283;const d=V3(Math.cos(a),Math.sin(a),(i%2?0.25:-0.1)).normalize();g.userData.d=d;g.quaternion.setFromUnitVectors(UPY,d.clone().negate());shadowAll(g,true,false);ws.add(g);ARR.push(g);}}
// rims
const RIM=new THREE.SpotLight(0xffd0a0,0,40,0.6,0.8,1.2);RIM.position.set(-2.8,3.2,-2.6);RIM.target.position.set(0,1.2,0);const RIM2=new THREE.SpotLight(0x7fc6ff,0,40,0.6,0.8,1.2);RIM2.position.set(2.6,2.6,-2.6);RIM2.target.position.set(0,1.2,0);ws.add(RIM,RIM.target,RIM2,RIM2.target);
const WD1=dust(ws,420,[-3,3,0,3.5,-4,5],0xffe2b8,0.028,0.8),WD2=dust(ws,1100,[-12,12,0,9,-34,-4],0xffd9a8,0.10,0.5);const WM=mist(ws,9,[-22,22,0.3,1.8,-46,-12],0xf0d2ac,0.22,[9,18]);const SPW=sparks(ws,240,0.035);
const chW=chain(ws,camW,{bloom:0.55,grade:[1.0,0.99,1.02],aperture:0.0016,maxblur:0.010,dofHide:true});chW.fx.vig.value=0.6;chW.fx.con.value=0.16;chW.fx.shc.value.set(0.86,0.96,1.12);chW.fx.hic.value.set(1.06,1.0,0.92);chW.fx.ca.value=0.0025;chW.fx.sat.value=0.92;

// the droplet uses the same fluid as the Rasengan on the pond, gold while hot and then blue
function plasma(sc,size){const g=new THREE.Group();const N1=`float h1(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.x+p.y)*p.z);}
float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm(vec3 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*vn(p);p=p*2.03+1.7;a*=.5;}return s;}`;const u={t:{value:0},bl:{value:1},hot:{value:0}};
 const m=new THREE.ShaderMaterial({transparent:true,uniforms:u,vertexShader:'varying vec3 p,n,v;void main(){p=position;vec4 m=modelViewMatrix*vec4(position,1.);n=normalMatrix*normal;v=-m.xyz;gl_Position=projectionMatrix*m;}',fragmentShader:N1+`uniform float t,bl,hot;varying vec3 p,n,v;const vec3 A=vec3(0.2688,0.9601,0.1152);
    vec3 rot(vec3 q,float a){return q*cos(a)+cross(A,q)*sin(a)+A*dot(A,q)*(1.-cos(a));}
    void main(){float d=clamp(dot(normalize(n),normalize(v)),0.,1.);float rim=pow(1.-d,2.2);vec3 flat_=vec3(.10,.42,.92)*(.72+.4*max(dot(normalize(p),normalize(vec3(-.4,.8,.5))),0.));
     float h=dot(p,A);float w=t*(3.4-1.9*h*h);vec3 q=rot(p,-w);vec3 wq=q*2.2+vec3(0.,h*2.,0.);float f1=fbm(wq+t*.25);float f=fbm(q*vec3(2.6)+vec3(A*h*7.)+f1*2.6-t*.35);        // fluid: faster at the waist than at the poles, stretched along the turn
     float st=pow(smoothstep(.30,.72,f),2.2),dark=smoothstep(.55,.28,f);vec3 c=mix(vec3(.02,.20,.85),vec3(.22,.70,1.35),st)*(1.-.88*dark)+vec3(.7,1.0,1.3)*pow(st,4.)*1.0;c+=vec3(.10,.45,1.2)*rim*1.3+vec3(.45,.85,1.25)*pow(d,14.)*(.2+.8*f1);
     c=pow(c,vec3(1.35))*vec3(.55,.95,1.02);{float l=dot(c,vec3(.3,.45,.45));c=mix(c,vec3(1.9,.66,.07)*l+vec3(1.,.72,.3)*l*l*.35,hot);}gl_FragColor=vec4(mix(flat_,c,1.),mix(1.,clamp(.80+rim*.2+st*.2,0.,1.),1.)*min(bl,1.));}`});
 const o=new THREE.Mesh(new THREE.SphereGeometry(1,96,64),m);g.add(o);const L=new THREE.PointLight(0x9fd0ff,0,30,1.6);g.add(L);
 const fl=[];for(let a=0;a<26;a++){const pts=[],turns=0.9+rnd()*0.5,r=1.03+rnd()*0.10,ph0=rnd()*6.283,dir=a%2?-1:1;for(let i=0;i<=40;i++){const s=i/40,th=0.18+s*(Math.PI-0.36),ph=ph0+dir*s*turns*6.283;pts.push(V3(Math.sin(th)*Math.cos(ph)*r,Math.cos(th)*r,Math.sin(th)*Math.sin(ph)*r));}
  const fm=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{...u,o:{value:rnd()*7}},vertexShader:'varying vec2 q;void main(){q=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform float t,o,hot;varying vec2 q;void main(){float s=fract(q.x*1.5-t*.5+o);float p=pow(s,5.);vec3 c=vec3(.10,.42,.95)*.25+vec3(.6,.9,1.15)*p*1.1;c=mix(c,dot(c,vec3(.4))*vec3(1.7,.72,.12),hot);gl_FragColor=vec4(c*smoothstep(0.,.12,q.x)*smoothstep(1.,.88,q.x),1.);}'});
  const h=new THREE.Group();h.quaternion.setFromUnitVectors(V3(0,1,0),V3(rnd()-.5,rnd()-.5,rnd()-.5).normalize());const k=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),80,0.010,6),fm);h.add(k);g.add(h);fl.push({k,w:dir*(1.5+rnd()*2)});}
 sc.add(g);g.userData={tick(t,amp,hot,li){g.visible=amp>0.01;g.scale.setScalar(Math.max(0.001,amp*size));u.t.value=t;u.hot.value=hot;fl.forEach(f=>f.k.rotation.y=t*f.w);L.intensity=li*amp;L.color.setRGB(lerp(0.55,1,hot),0.78,lerp(1,0.45,hot));}};return g;}

// ================= COLLIDER (tunnel -> detector -> spinning plasma droplet) =================
const cs=new THREE.Scene();cs.background=new THREE.Color(0x04070d);const camC=new THREE.PerspectiveCamera(44,W/H,0.05,900);cs.fog=new THREE.FogExp2(0x0a1626,0.013);cs.environment=ENV;
cs.add(new THREE.HemisphereLight(0x39547c,0x0c0a08,0.5));
{// tunnel shell + ribs + magnets (z 14..190), beam pipe
 const conc=noiseTex([3,24],120,70,90000,true);const sh=new THREE.Mesh(new THREE.CylinderGeometry(6.4,6.4,190,64,1,true),new THREE.MeshStandardMaterial({color:0x4a515c,map:conc,bumpMap:conc,bumpScale:1.2,roughness:0.9,side:THREE.BackSide,envMapIntensity:0.2}));sh.rotation.x=Math.PI/2;sh.position.z=112;sh.receiveShadow=true;cs.add(sh);
 const N=26;const mag=new THREE.InstancedMesh(new THREE.TorusGeometry(3.7,0.85,20,56),new THREE.MeshStandardMaterial({color:0x1d3f78,metalness:0.55,roughness:0.42,envMapIntensity:0.5}),N),col=new THREE.InstancedMesh(new THREE.TorusGeometry(3.0,0.22,14,56),new THREE.MeshStandardMaterial({color:0xa86a34,metalness:1,roughness:0.32,envMapIntensity:0.6}),N),box=new THREE.InstancedMesh(new THREE.BoxGeometry(0.7,0.5,1.5),new THREE.MeshStandardMaterial({color:0x7b828c,metalness:0.8,roughness:0.4,envMapIntensity:0.5}),N*8);
 const led=new THREE.InstancedMesh(new THREE.BoxGeometry(0.9,0.07,0.1),new THREE.MeshBasicMaterial({color:0xffe6bd}),N*2);
 const M=new THREE.Matrix4(),q=new THREE.Quaternion();for(let i=0;i<N;i++){const z=18+i*7;M.compose(V3(0,0,z),q.identity(),V3(1,1,1.6));mag.setMatrixAt(i,M);M.compose(V3(0,0,z+1.35),q,V3(1,1,1));col.setMatrixAt(i,M);
  for(let k=0;k<8;k++){const a=k/8*6.283+0.39;q.setFromEuler(new THREE.Euler(0,0,a));M.compose(V3(Math.cos(a)*4.75,Math.sin(a)*4.75,z),q,V3(1,1,1));box.setMatrixAt(i*8+k,M);}
  for(let k=0;k<2;k++){const a=k?0.6:2.54;q.setFromEuler(new THREE.Euler(0,0,a+Math.PI/2));M.compose(V3(Math.cos(a)*5.9,Math.sin(a)*5.9,z+3.5),q,V3(1.6,1,1));led.setMatrixAt(i*2+k,M);}q.identity();}
 cs.add(mag,col,box,led);
 // detector: 12-fold end cap + barrel modules
 const cap=ctex(2048,2048,(x,w,h)=>{x.fillStyle='#10151d';x.fillRect(0,0,w,h);x.translate(w/2,h/2);for(let s=0;s<12;s++){x.save();x.rotate(s/12*6.283);for(let r=0;r<22;r++){const R0=150+r*38,a=0.235;const L=(16+rnd()*10)|0;x.strokeStyle=r%4===0?'#9a6b38':`hsl(212,28%,${L}%)`;x.lineWidth=r%4===0?7:28;x.beginPath();x.arc(0,0,R0,-a,a);x.stroke();}
   for(let r=0;r<150;r++){x.fillStyle=`rgba(200,215,235,${0.1+rnd()*0.35})`;const R0=160+rnd()*820,a=(rnd()-0.5)*0.44;x.fillRect(Math.cos(a)*R0,Math.sin(a)*R0,4,4);}x.fillStyle='#2b3340';x.fillRect(140,-7+0,880,3);x.rotate(0.2618);x.fillStyle='#050709';x.fillRect(130,-13,900,26);x.fillStyle='#46505e';x.fillRect(130,-15,900,4);x.restore();}});
 const cm=new THREE.Mesh(new THREE.RingGeometry(0.7,9.2,96,1),new THREE.MeshStandardMaterial({map:cap,bumpMap:cap,bumpScale:3,roughness:0.5,metalness:0.55,envMapIntensity:0.45}));cm.position.z=-9;cm.receiveShadow=true;cs.add(cm);
 const bm=new THREE.InstancedMesh(new THREE.BoxGeometry(1.9,0.5,2.1),new THREE.MeshStandardMaterial({color:0x33445c,metalness:0.7,roughness:0.42,envMapIntensity:0.45}),24*9);const strip=new THREE.InstancedMesh(new THREE.BoxGeometry(1.5,0.06,0.07),new THREE.MeshBasicMaterial({color:0x2f6d9e}),24*9);let n=0;const tc=new THREE.Color();
 for(let j=0;j<9;j++)for(let k=0;k<24;k++){const a=k/24*6.283,z=-8+j*2.4;q.setFromEuler(new THREE.Euler(0,0,a+Math.PI/2));M.compose(V3(Math.cos(a)*8.4,Math.sin(a)*8.4,z),q,V3(1,1+0.5*rnd(),1));bm.setMatrixAt(n,M);bm.setColorAt(n,tc.setHSL(0.6,0.25,0.5+rnd()*0.4));M.compose(V3(Math.cos(a)*8.05,Math.sin(a)*8.05,z+0.8),q,V3(1,1,1));strip.setMatrixAt(n++,M);}cs.add(bm,strip);
 const pipeM=new THREE.MeshPhysicalMaterial({color:0xaec4d6,roughness:0.08,metalness:0.1,transparent:true,opacity:0.0,visible:false,side:THREE.DoubleSide,depthWrite:false});const pp=new THREE.Mesh(new THREE.CylinderGeometry(1.05,1.05,170,40,1,true),pipeM);pp.rotation.x=Math.PI/2;pp.position.z=95;cs.add(pp);}
const cKey=new THREE.SpotLight(0xffd9a6,170,60,0.75,0.8,1.5);cKey.position.set(-6.5,7,12);cKey.target.position.set(0,0,-3);cs.add(cKey,cKey.target);cKey.castShadow=true;cKey.shadow.mapSize.set(2048,2048);
const cFol=new THREE.PointLight(0xffc27a,0,26,1.5);cs.add(cFol);const cBlue=new THREE.PointLight(0x4c9dff,90,34,1.6);cBlue.position.set(6,-4,-3);cs.add(cBlue);
function nucleus(){const g=new THREE.Group();const N=150;const im=new THREE.InstancedMesh(new THREE.SphereGeometry(0.2,26,18),new THREE.MeshStandardMaterial({color:0xffffff,metalness:0.85,roughness:0.3,envMapIntensity:0.6}),N);const c=new THREE.Color(),M=new THREE.Matrix4();for(let i=0;i<N;i++){const y=1-(i+0.5)/N*2,a=i*2.39996,l=i%3===0?0.62:0.9,q=Math.sqrt(1-y*y);M.makeTranslation(Math.cos(a)*q*l,y*l,Math.sin(a)*q*l);im.setMatrixAt(i,M);im.setColorAt(i,c.setHex(i%5<2?0xffc24a:0xb87a2c));}im.castShadow=true;g.add(im);const h=glowSpr(TG,3.4);h.material.opacity=0.28;g.add(h);g.userData={im,h};cs.add(g);return g;}
const NA=nucleus(),NB=nucleus();const DROP=plasma(cs,1.25);
// curved particle tracks (revealed outward from the collision)
const TRK=(()=>{const g=new THREE.Group();const mats=[[1.0,0.72,0.3],[0.45,0.8,1.0],[0.9,0.95,1.0]].map(c=>new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{A:{value:V3(...c)},u0:{value:0},k:{value:1}},vertexShader:`varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}`,fragmentShader:`uniform vec3 A;uniform float u0,k;varying vec2 u;void main(){if(u.x>u0)discard;float hd=smoothstep(u0-0.12,u0,u.x);gl_FragColor=vec4(A*k*(0.22+0.9*hd)*smoothstep(0.02,0.14,u.x),1.0);}`}));
 for(let i=0;i<96;i++){const a=rnd()*6.283,pz=(rnd()-0.5)*1.3,cv=(rnd()-0.5)*0.42,pts=[];for(let j=0;j<=16;j++){const s=j/16*8.6;const b=a+cv*s*0.5;pts.push(V3(Math.cos(b)*s,Math.sin(b)*s,pz*s*0.8));}g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),26,0.014+rnd()*0.012,5),mats[i%3]));}g.userData.mats=mats;cs.add(g);return g;})();
const CD=dust(cs,700,[-5,5,-5,5,-7,14],0xbfd6ff,0.05,0.5,[0.1,0.05,0.2]);const CSP=sparks(cs,240,0.09);
const chC=chain(cs,camC,{bloom:0.16,grade:[1.0,1.0,1.04],aperture:0.0011,maxblur:0.011,dofHide:true});chC.fx.vig.value=0.65;chC.fx.con.value=0.14;chC.fx.shc.value.set(0.86,0.95,1.14);chC.fx.hic.value.set(1.06,1.0,0.92);chC.fx.ca.value=0.003;

// ================= TIMELINE =================
const tSeg=wT('segala')||S[1]+1.5,tPad=wT('dipadatkan')||S[1]+3,tLima=wT('lima',S[2]),tDua=wT('dua',S[3]),tBuy=wT('buyar'),tTab=wT('ditabrakkan'),tSet=wT('setetes'),tSep=wT('sepuluh'),tChi=wT('Chidori'),tEp=wT('Episode'),tFol=wT('Follow');
const KOL=21.45;const tHit=tSet-0.15,tBurst=tBuy-0.05;const CUTS=[S[1],S[2],S[3],CTA];
const PALM=V3(...((new URLSearchParams(location.search).get("palm")||"-0.30,1.20,0.42").split(",").map(Number)));const upN=V3(0,1,0);
function holdR(k,T=PALM,f=V3(-0.25,0.05,1)){armIK(HERO,'Right',HERO.localToWorld(T.clone()),V3(-0.7,-1,-0.25),f.clone().transformDirection(HERO.matrixWorld),upN,k,SGN);}
function holdL(k,T,f=V3(0.25,0.05,1)){armIK(HERO,'Left',HERO.localToWorld(T.clone()),V3(0.7,-1,-0.25),f.clone().transformDirection(HERO.matrixWorld),upN,k,SGN);}
const SGN=+(new URLSearchParams(location.search).get('sgn')||1);
const num=(n)=>Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.');
window.renderFrame=function(t){labs=[];WIND.uT.value=t;WIND.uS.value=1;let foc=null,capY=1440;if(t<S[1]-0.2||t>=CUP0)capY=930;let flash=0,zb=0,ch,cam,fcol=[0.8,0.92,1],cnt='';
 const mode=t<S[1]?'hook':t<S[2]?'naruto':t<S[3]?'udara':t<S[4]?'gaya':t<KOL?'buyar':t<CTA?'kol':'cta';let mbv=whip(t,CUTS,[1,0.25],0.18,0.07);
 const fl=(a)=>1+a*(Math.sin(t*13.1)*0.5+Math.sin(t*23.7+1.1)*0.3+Math.sin(t*7.3)*0.2);
 if(mode!=='kol'){ch=chW;cam=camW;
  WD1.userData.tick(t);WD2.userData.tick(t);WM.tick(t);RAYS.forEach((m,i)=>m.material.opacity=0.085+0.04*Math.sin(t*0.5+i*1.7));
  const A=SPW.geometry.attributes.position.array,C=SPW.geometry.attributes.color.array,SR=SPW.userData.R;C.fill(0);const spk=(i,x,y,z,c,k)=>{A[i*3]=x;A[i*3+1]=y;A[i*3+2]=z;C[i*3]=c[0]*k;C[i*3+1]=c[1]*k;C[i*3+2]=c[2]*k;};const CB=[0.5,0.82,1.0],CV=[0.85,0.78,1.0];
  TOR.visible=false;TDUST.L.forEach(s=>s.visible=false);SHK.visible=false;ARR.forEach(a=>a.visible=false);CHI.visible=false;LVM.visible=true;HERO.position.set(0,0,0);HERO.rotation.y=0;
  let wave=0,hk=1,amp=1,palm=PALM.clone(),shk=0.03,sz=1,li=5,vk=0.55,lv=1,burst=0;KEY.intensity=26;RIM.intensity=60;RIM.color.set(0xffc890);RIM2.color.set(0x7fc6ff);RIM2.intensity=30;
  const ballY=()=>0.05+0.17*sz*amp;
  if(mode==='cta'){const e=t>=tEp-0.15?sm((t-tEp+0.15)/0.5):0;wave=e;hk=1-e;amp=sm((t-CTA+0.1)/0.5);sz=1.05;}
  if(mode==='naruto'){const g=sm((t-S[1])/0.9),c=sm((t-tPad)/0.7);sz=lerp(1.75,1.0,c)*lerp(0.75,1,g);li=6;vk=lerp(0.9,0.5,c);lv=1.6;}
  if(mode==='udara'){const c=sm((t-(tLima+0.25))/1.5);amp=sm((t-(tLima+1.35))/0.45);TOR.visible=c<0.995;if(TOR.visible){const p0=V3(5,0,-88),p1=HERO.localToWorld(palm.clone()).add(V3(0,0.03,0));const s=Math.pow(1-c,2.2)*62+0.36;TOR.position.lerpVectors(p0,p1,1-Math.pow(1-c,2.2));TOR.position.y+=Math.sin(c*3.14)*1.2;TOR.scale.set(s,s,s);TORM.forEach(m=>{m.uniforms.t.value=t;m.uniforms.ti.value=sm((c-0.45)/0.5);m.uniforms.op.value=1-sm((c-0.9)/0.1);});TDUST.tick(t*3);TDUST.L.forEach(x=>{x.visible=c<0.6;x.material.opacity=0.5*(1-sm(c/0.5));});}
   vk=0.35+0.9*c;WIND.uS.value=2.2;lv=1.8;shk=0.05+0.05*c;}
  if(mode==='gaya'){sz=1.15+0.03*Math.sin(t*31);li=6;vk=0.8;lv=2;shk=0.012;const o=HERO.localToWorld(palm.clone()).add(V3(0,0.05+0.17*sz,0));ARR.forEach((a,i)=>{a.visible=true;const ap=sm((t-S[3]-0.35-i*0.03)/0.35);const pu=0.035*Math.pow(0.5+0.5*Math.sin(t*9),2);const d=a.userData.d;a.position.copy(o).addScaledVector(d,0.235+pu+(1-ap)*0.5);a.scale.setScalar(Math.max(0.001,ap)*0.95);});}
  const bd=t-tBurst;if(mode==='buyar'){sz=1.15+0.25*sm((bd+0.6)/0.6)+0.06*Math.sin(t*47);amp=bd>0?0:1;li=7;vk=bd>0?2.6*Math.exp(-bd*1.6):0.9;burst=bd>0?1-Math.exp(-bd*2.4):0;WIND.uS.value=1+(bd>0?4*Math.exp(-bd*1.8):0);palm.y+=bd>0?0.10*Math.exp(-bd*3)*Math.min(1,bd*12):0;flash=bd>0?Math.exp(-bd*7)*0.8:0;shk=bd>0?0.03+0.09*Math.exp(-bd*3):0.02;}
  HERO.updateMatrixWorld(true);HERO.userData.P.update(t,wave);holdR(hk,palm);
  const H=HERO.getObjectByName('RightHand');const hp=H.getWorldPosition(V3());const bc=hp.clone().add(V3(-0.02,ballY()+0.03,0.09));RAS.position.copy(bc);RAS.userData.tick(t,amp*sz*(mode==='cta'?hk:1),1,li);
  if(mode==='cta'){const LT=V3(...((new URLSearchParams(location.search).get('palml')||'0.30,1.20,0.42').split(',').map(Number)));holdL(hk,LT);const h2=HERO.getObjectByName('LeftHand').getWorldPosition(V3());CHI.position.copy(h2).add(V3(0.02,0.26,0.09));CHI.userData.tick(t,sm((t-tChi+0.35)/0.35)*hk,5);RIM.color.set(0x7fc6ff);RIM2.color.set(0xc9b6ff);vk=0.45*hk;lv=1;}
  else if(mode!=='buyar'||bd<0){/* left hand relaxes near the ball in the forming beat */ if(mode==='naruto'){const k=1-sm((t-tPad-0.3)/0.6);const T=bc.clone().add(V3(0.25*sz+0.08,0.10+0.03*Math.sin(t*5),0.0));armIK(HERO,'Left',T,V3(0.8,-0.8,-0.3),V3(-0.35,0.35,1),V3(-1,-0.2,0),k*sm((t-S[1])/0.3),SGN);}}
  VX.vP.value.copy(bc);VX.vK.value=vk;leaves(t,bc,lv,burst);RIM2.intensity=30*fl(0.2);
  // sparks
  SR.forEach((r,i)=>{if(bd>0&&mode==='buyar'){const k=Math.exp(-bd*1.7);const d=(1-Math.exp(-bd*3.2))*r.s*3.2;spk(i,bc.x+r.d.x*d,bc.y+r.d.y*d-bd*bd*0.4,bc.z+r.d.z*d,CB,k*1.8);}
   else if(amp>0.05&&hk>0.05){if(mode==='cta'&&i%2){const o=CHI.position,p=(t*1.6+r.k)%1;spk(i,o.x+r.d.x*p*0.55,o.y+r.d.y*p*0.55,o.z+r.d.z*p*0.55,CV,CHI.visible?(1-p)*1.2*hk:0);return;}
    const inn=mode==='naruto'||mode==='gaya';const p=(t*0.8*r.s+r.k)%1;const rr=0.17*sz*(inn?1+3.2*Math.pow(1-p,1.5):1.05+p*1.1);const a=t*(5+r.s*3)*(inn?1:0.8)+r.k*6.28;const cx=Math.cos(a),sx=Math.sin(a);const x=r.d.x*cx-r.d.z*sx,z=r.d.x*sx+r.d.z*cx;spk(i,bc.x+x*rr,bc.y+r.d.y*rr,bc.z+z*rr,CB,(inn?p:1-p)*1.1*amp*hk);}});
  SPW.geometry.attributes.position.needsUpdate=SPW.geometry.attributes.color.needsUpdate=true;
  if(bd>0&&mode==='buyar'){SHK.visible=true;SHK.position.copy(bc);SHK.scale.setScalar(0.2+(1-Math.exp(-bd*2.6))*7);SHK.material.uniforms.k.value=1.6*Math.exp(-bd*3.4);}
  foc=bc.clone().lerp(V3(0,1.35,0.1),0.4);
  if(mode==='hook'){rig(cam,[[0,[-1.0,1.25,3.1],[-0.05,0.93,0.2],38,0.03],[S[1]+0.3,[0.25,1.2,4.1],[0.02,0.86,0.1],38,-0.02]],t,shk,41);
   cnt=`<div class="q">RASENGAN NYATA</div><div class="a">LEBIH KECIL</div><div class="q">DARI ATOM</div>`;}
  else if(mode==='naruto'){rig(cam,[[S[1],[-1.5,1.25,2.5],[-0.12,1.18,0.2],38,-0.03],[tPad,[-0.45,1.05,2.2],[-0.16,1.22,0.25],38,0.02],[S[2]+0.3,[0.55,1.2,1.9],[-0.2,1.26,0.3],37,0.03]],t,shk,42);
   cnt=t<tPad-0.12?`<div class="a" style="color:${BLUE}">DIPUTAR</div><div class="q">KE SEGALA ARAH</div>`:`<div class="a" style="color:${BLUE}">DIPADATKAN</div><div class="q">JADI BOLA</div>`;}
  else if(mode==='udara'){rig(cam,[[S[2],[-0.9,0.55,5.2],[0.35,2.2,-4],46,0.02],[tLima+0.3,[-0.5,0.7,4.4],[0.2,1.95,-4],44,-0.02],[S[3]+0.2,[-0.2,1.15,2.5],[-0.16,1.3,0.2],38,0.02]],t,shk,43);foc=V3(0,1.3,0.1);
   cnt=`<div class="q">UDARA SECEPAT TORNADO</div><div class="a">500 KM/JAM</div>`;}
  else if(mode==='gaya'){rig(cam,[[S[3],[0.5,1.42,1.95],[-0.24,1.38,0.45],34,0.03],[S[4]+0.2,[-0.75,1.45,1.75],[-0.27,1.39,0.45],32,-0.03]],t,shk,44);foc=bc.clone();
   const u=sm((t-tDua+0.25)/1.1);cnt=t<tDua-0.3?`<div class="q">SUPAYA</div><div class="a">TETAP BULAT</div>`:`<div class="a">±${num(20000*u)}×</div><div class="q">GRAVITASI BUMI</div>`;}
  else if(mode==='buyar'){const z=sm((t-(S[5]-0.55))/0.55);rig(cam,[[S[4],[-0.75,1.45,2.0],[-0.24,1.36,0.4],36,-0.02],[tBurst+0.15,[-0.2,1.1,3.6],[-0.1,1.15,0.2],40,0.02],[S[5]-0.4,[-0.1,1.2,3.1],[-0.2,1.25,0.2],38,0]],t,shk,45);
   if(z>0){cam.position.lerp(bc.clone().add(V3(0,0,0.25)),z*0.9);cam.lookAt(bc.clone().lerp(V3(-0.2,1.25,0.2),1-z));zb=z*1.4;flash=Math.max(flash,z*z*1.2);fcol=[1,0.85,0.55];foc=null;}
   cnt=t<tBurst-0.1?`<div class="q">TANPA TARIKAN ITU</div>`:`<div class="a">BUYAR</div><div class="q">KURANG DARI 0,001 DETIK</div>`;}
  else{rig(cam,[[CTA,[0.0,1.1,4.9],[0.0,0.72,0],38,0.02],[T_END,[0.0,1.1,4.3],[0.0,0.80,0],38,-0.01]],t,0.025,46);foc=V3(0,1.35,0.35);
   if(t>=tEp-0.15){const e=sm((t-tEp+0.15)/0.35);cnt=`<div class="q" style="font-size:58px;opacity:${e}">EPISODE 4 <span style="color:#FFD54A">KAMU YANG PILIH</span></div><div class="ab" style="font-size:50px;margin:12px 0;opacity:${sm((t-tEp-0.3)/0.35)}"><i style="background:#2f7fd8;width:62px;height:62px;line-height:62px;font-size:44px;margin-right:10px">1</i>KAMEHAMEHA&nbsp;&nbsp;<i style="background:#e07a1f;width:62px;height:62px;line-height:62px;font-size:44px;margin-right:10px">2</i>KARET LUFFY</div><div class="q" style="font-size:44px;color:#FFD54A;opacity:${sm((t-tFol+0.1)/0.35)}">FOLLOW BIAR NGGAK KETINGGALAN</div>`;}
   else cnt=`<div class="ab" style="opacity:${sm((t-CTA-0.15)/0.3)}"><i style="background:#2f7fd8">A</i><span style="color:${BLUE}">RASENGAN</span></div><div class="ab" style="opacity:${sm((t-tChi+0.4)/0.3)}"><i style="background:#7a55d8">B</i><span style="color:${VIO}">CHIDORI</span></div><div class="q" style="font-size:44px;opacity:${sm((t-tChi-0.2)/0.4)}">JAWAB DI KOMENTAR</div>`;}
 } else {ch=chC;cam=camC;const T0=KOL,hd=t-tHit;
  const u=clamp((t-T0)/(tHit-T0));const zA=lerp(120,0,Math.pow(u,0.8)),zB=-zA*0.9;NA.visible=NB.visible=hd<0;NA.position.set(0,0,zA);NB.position.set(0,0,zB);for(const [n,s] of [[NA,1],[NB,-1]]){n.scale.set(0.8,0.8,0.8*0.42);n.userData.im.rotation.z=t*2.2*s;}NB.visible=hd<0&&zB>-60;
  cFol.position.set(0.8,1.6,zA+2.4);cFol.intensity=hd<0?20:0;
  const da=hd>0?sm(hd/0.45):0;DROP.position.set(0,0,0);DROP.userData.tick(t*1.6,da*(1+0.02*Math.sin(t*23)),1-sm((hd-0.35)/0.9),34);TRK.visible=hd>0;const gr=hd>0?1-Math.exp(-hd*2.6):0;TRK.userData.mats.forEach(m=>{m.uniforms.u0.value=gr*1.13;m.uniforms.k.value=hd>0?0.13+0.75*Math.exp(-hd*1.5):0;});TRK.rotation.z=hd*0.05;
  CD.userData.tick(t);const A=CSP.geometry.attributes.position.array,C=CSP.geometry.attributes.color.array;C.fill(0);CSP.userData.R.forEach((r,i)=>{let x,y,z,k,c=[1,0.75,0.35];if(hd<0){const p=(t*1.4+r.k)%1;x=r.d.x*0.7*(1-p*0.5);y=r.d.y*0.7*(1-p*0.5);z=zA+0.3+p*7*r.s;k=(1-p)*0.9;}else{const p=(t*0.7*r.s+r.k)%1;const a=t*(3+r.s*4)+r.k*6.28,rr=1.0+p*2.2;x=Math.cos(a)*rr*Math.sqrt(1-r.d.y*r.d.y);y=r.d.y*rr;z=Math.sin(a)*rr*0.8;k=(1-p)*1.1*da;c=[0.55,0.85,1];}A[i*3]=x;A[i*3+1]=y;A[i*3+2]=z;C[i*3]=c[0]*k;C[i*3+1]=c[1]*k;C[i*3+2]=c[2]*k;});CSP.geometry.attributes.position.needsUpdate=CSP.geometry.attributes.color.needsUpdate=true;
  cBlue.intensity=60*fl(0.12);flash=hd>0?Math.exp(-hd*10)*0.9:0;fcol=[3.2,2.8,2.0];
  const sway=V3(Math.sin(t*1.1)*0.4,0,0);const end=V3(-2.6,1.7,8.6);const k=sm((t-(tHit-0.8))/0.75);const pA=V3(-1.6,1.25,zA+7.2).add(sway);cam.position.copy(pA).lerp(end,k);const orb=hd>0?hd:0;if(hd>-0.1){const a=-0.29+0.42*sm((orb)/3.6),yk=sm((t-(CTA-3.75))/0.8),rr=lerp(8.98,7.9,sm(orb/2))+3.0*yk;cam.position.lerp(V3(Math.sin(a)*rr,1.7-orb*0.25,Math.cos(a)*rr),sm((hd+0.1)/0.5));}
  const sh=0.03+(hd>0?0.16*Math.exp(-hd*2.4):0.03);cam.position.x+=Math.sin(t*31)*sh*0.5;cam.position.y+=Math.sin(t*37+1)*sh*0.5;const yk2=hd>0?sm((t-(CTA-3.75))/0.8):0;const la=V3(0,0.15,zA-1.5).lerp(V3(0,0.15-1.0*yk2,0),k);cam.up.set(Math.sin(0.04*Math.sin(t)),1,0);cam.fov=lerp(52,44,k);cam.updateProjectionMatrix();cam.lookAt(la);foc=hd<0?NA.position.clone():V3(0,0,0.5);
  const e=t-T0;if(e<0.35){zb=(1-e/0.35)*1.0;flash=Math.max(flash,(1-e/0.35)*0.9);fcol=[1,0.85,0.55];}
  const o2=t-(CTA-0.0);if(hd>0.2){const d2=clamp((t-(CTA-0.2))/0.2);if(d2>0)zb=0;}
  cnt=t<S[6]-0.1?`<div class="q">RASENGAN NYATA LAHIR DI</div><div class="a" style="font-size:88px">PENUMBUK PARTIKEL</div>`:t<tSep-0.15?`<div class="a" style="font-size:108px">2 INTI EMAS</div><div class="q">DITABRAKKAN</div>`:`<div class="q">BERPUTAR</div><div class="a" style="font-size:86px">10 MILIAR TRILIUN×</div><div class="q" style="font-size:54px">LEBIH CEPAT DARI TORNADO</div>`;
 }
 CNT.innerHTML=cnt;cam.updateMatrixWorld();cam.matrixWorldInverse.copy(cam.matrixWorld).invert();
 if(ch.bok){if(foc)ch.bok.uniforms.focus.value=Math.max(0.2,-foc.clone().applyMatrix4(cam.matrixWorldInverse).z);}
 ch.fx.gt.value=t;ch.fx.flash.value=Math.min(flash,0.95)*0.55;ch.fx.fcol.value.set(...fcol);ch.fx.zb.value=zb;ch.fx.mb.value.set(mbv[0],mbv[1]);ch.fx.fade.value=t>T_END-0.5?sm((t-(T_END-0.5))/0.45):0;
 caption(t,capY);labels(labs);ch.render();return true;};
if(location.hash=='#clean'){for(const id of ['cap','labels','ov','hov','tag','cnt','ser'])document.getElementById(id).style.visibility='hidden';}window._X={HERO,THREE,RAS};window.ready=true;
