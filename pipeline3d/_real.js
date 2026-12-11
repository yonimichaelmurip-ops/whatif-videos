// ===== realistic assets library (three.js example assets: Michelle, Soldier, LeePerrySmith, NASA-style planet maps) =====
const {GLTFLoader}=await import('three/addons/loaders/GLTFLoader.js');const SkU=await import('three/addons/utils/SkeletonUtils.js');
const gltfL=new GLTFLoader();const texL=new THREE.TextureLoader();
const loadG=(u)=>new Promise((res,rej)=>gltfL.load(u,res,undefined,rej));const loadT=(u,srgb=true)=>new Promise((res,rej)=>texL.load(u,t=>{if(srgb)t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;res(t);},undefined,rej));
const ASSET={};
async function loadReal(list){for(const k of list){
 if(k==='michelle')ASSET.michelle=await loadG('assets/Michelle.glb');
 if(k==='soldier')ASSET.soldier=await loadG('assets/Soldier.glb');
 if(k==='head'){ASSET.head=await loadG('assets/LeePerrySmith.glb');ASSET.headMap=await loadT('assets/Map-COL.jpg');ASSET.headNrm=await loadT('assets/Infinite-Level_02_Tangent_SmoothUV.jpg',false);}
 if(k==='earth'){ASSET.eDay=await loadT('assets/earth_atmos_2048.jpg');ASSET.eNrm=await loadT('assets/earth_normal_2048.jpg',false);ASSET.eSpec=await loadT('assets/earth_specular_2048.jpg',false);ASSET.eCloud=await loadT('assets/earth_clouds_1024.png');ASSET.eNight=await loadT('assets/earth_lights_2048.png');}
 if(k==='moon')ASSET.moon=await loadT('assets/moon_1024.jpg');
 if(k==='water')ASSET.water=await loadT('assets/waternormals.jpg',false);}}
// ---- people ----
// pose: 'idle','walk','run','samba','sit','lie','stand'
function realPerson(kind,pose='idle'){const src=ASSET[kind];const root=SkU.clone(src.scene);root.traverse(o=>{if(o.isMesh||o.isSkinnedMesh){o.castShadow=true;o.receiveShadow=true;o.frustumCulled=false;if(o.material){o.material=o.material.clone();o.material.envMapIntensity=0.6;}}if(o.name==='vanguard_visor')o.visible=false;});
 const mixer=new THREE.AnimationMixer(root);const clips={};if(ASSET.soldier&&kind!=='soldier')ASSET.soldier.animations.forEach(c=>{const c2=c.clone();c2.tracks=c2.tracks.filter(k=>k.name.endsWith('.quaternion')&&!k.name.startsWith('mixamorigHips')&&!k.name.startsWith('mixamorig:Hips'));clips[c.name]=c2;});src.animations.forEach(c=>clips[c.name]=c);
 const bones={};root.traverse(o=>{if(o.isBone)bones[o.name.replace('mixamorig:','').replace('mixamorig','')]=o;});
 const g=new THREE.Group();g.add(root);const q0={};for(const k in bones)q0[k]=bones[k].quaternion.clone();
 const P={root,mixer,bones,pose,act:null,
  set(p){this.pose=p;mixer.stopAllAction();let c=null;
   if(p==='idle')c=clips.Idle;else if(p==='walk')c=clips.Walk;else if(p==='run')c=clips.Run;else if(p==='samba')c=clips.SambaDance;else c=clips.TPose||clips.Idle;
   if(c){this.act=mixer.clipAction(c);this.act.play();}},
  update(t){if(!(this.pose==='sit'||this.pose==='floor'||this.pose==='lie'||this.pose==='stand')){mixer.setTime(t);return;}for(const k in bones)bones[k].quaternion.copy(q0[k]);root.updateMatrixWorld(true);const b=bones;
   const rw=(n,ax,an)=>{const bn=b[n];if(!bn)return;bn.parent.updateMatrixWorld(true);const pq=bn.parent.getWorldQuaternion(new THREE.Quaternion());const gq=g.getWorldQuaternion(new THREE.Quaternion());
    const axw=ax.clone().applyQuaternion(gq);const d=new THREE.Quaternion().setFromAxisAngle(axw,an);bn.quaternion.premultiply(pq.clone().invert().multiply(d).multiply(pq));bn.updateMatrixWorld(true);};
   const X=V3(1,0,0),Z=V3(0,0,1);
   rw('LeftArm',Z,-1.3);rw('RightArm',Z,1.3);rw('LeftForeArm',X,-0.15);rw('RightForeArm',X,-0.15);
   if(this.pose==='sit'){rw('LeftUpLeg',X,-1.5);rw('RightUpLeg',X,-1.5);rw('LeftLeg',X,1.5);rw('RightLeg',X,1.5);rw('LeftForeArm',X,-1.0);rw('RightForeArm',X,-1.0);}
   if(this.pose==='floor'){rw('LeftUpLeg',X,-1.45);rw('RightUpLeg',X,-1.45);rw('LeftLeg',X,0.25);rw('RightLeg',X,0.25);rw('LeftArm',X,-0.5);rw('RightArm',X,-0.5);}
  }};
 P.set(pose==='sit'||pose==='floor'||pose==='lie'||pose==='stand'?'tpose':pose);P.pose=pose;g.userData.P=P;return g;}
// ---- Earth / Moon ----
function realEarth(){const g=new THREE.Group();
 const m=new THREE.MeshPhongMaterial({map:ASSET.eDay,specularMap:ASSET.eSpec,specular:new THREE.Color(0x333333),shininess:15,normalMap:ASSET.eNrm,normalScale:new THREE.Vector2(0.85,-0.85)});
 const e=new THREE.Mesh(new THREE.SphereGeometry(1,128,96),m);g.add(e);
 const night=new THREE.Mesh(new THREE.SphereGeometry(1.001,128,96),new THREE.ShaderMaterial({uniforms:{map:{value:ASSET.eNight},sunDir:{value:V3(1,0,0)},k:{value:1}},transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,
  vertexShader:`varying vec2 vU;varying vec3 vN;void main(){vU=uv;vN=normalize(mat3(modelMatrix)*normal);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}`,
  fragmentShader:`uniform sampler2D map;uniform vec3 sunDir;uniform float k;varying vec2 vU;varying vec3 vN;void main(){float d=dot(normalize(vN),normalize(sunDir));float n=smoothstep(0.1,-0.2,d);gl_FragColor=vec4(texture2D(map,vU).rgb*vec3(1.0,0.8,0.55)*n*k*1.3,1.0);}`}));g.add(night);
 const cl=new THREE.Mesh(new THREE.SphereGeometry(1.008,128,96),new THREE.MeshLambertMaterial({map:ASSET.eCloud,transparent:true,depthWrite:false,opacity:0.9}));g.add(cl);
 const atm=new THREE.Mesh(new THREE.SphereGeometry(1.05,96,64),new THREE.ShaderMaterial({uniforms:{sunDir:{value:V3(1,0,0)}},side:THREE.BackSide,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,
  vertexShader:`varying vec3 vN;varying vec3 vW;void main(){vN=normalize(mat3(modelMatrix)*normal);vec4 w=modelMatrix*vec4(position,1.0);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`,
  fragmentShader:`uniform vec3 sunDir;varying vec3 vN;varying vec3 vW;void main(){vec3 V=normalize(cameraPosition-vW);float f=pow(1.0-abs(dot(normalize(vN),V)),2.5);float l=0.25+0.75*smoothstep(-0.3,0.5,dot(-normalize(vN),normalize(sunDir)));gl_FragColor=vec4(vec3(0.3,0.6,1.0)*f*l*1.6,1.0);}`}));g.add(atm);
 g.userData={e,night,cl,atm,setSun(d){night.material.uniforms.sunDir.value.copy(d);atm.material.uniforms.sunDir.value.copy(d);}};return g;}
function realMoon(){return new THREE.Mesh(new THREE.SphereGeometry(1,96,64),new THREE.MeshStandardMaterial({map:ASSET.moon,bumpMap:ASSET.moon,bumpScale:0.02,roughness:1}));}
// ---- realistic brain (procedural, anatomical shape) ----
function realBrain(){const g=new THREE.Group();
 const U={pulse:{value:0},bt:{value:0},lob:{value:V3(1,-0.45,0.25).normalize()},nm:{value:new THREE.Matrix3()},t:{value:0},dim:{value:0},hurt:{value:0},hurtP:{value:V3(0.5,-0.3,0.3)},hl:{value:0}};
 const mk=(col,freq,amp,ridgeY)=>{const m=new THREE.MeshPhysicalMaterial({color:col,roughness:0.45,clearcoat:0.4,clearcoatRoughness:0.3,sheen:0.6,sheenColor:new THREE.Color(0xffd0c8),sheenRoughness:0.5});
  m.onBeforeCompile=s=>{Object.assign(s.uniforms,U);
   const F=NOISE0+`float gy(vec3 p){${ridgeY?'return abs(sin(p.y*70.0+sin(p.x*9.0)*2.0+sin(p.z*7.0)));':'vec3 q=p*'+freq+';float n=nz(q)*0.62+nz(q*2.03+vec3(3.1))*0.28+nz(q*4.1+vec3(7.7))*0.1;n+=0.15*nz(q*0.5+9.0);float c=abs(fract(n*7.0+0.5)-0.5)*2.0;return c;'}}`;
   s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vOP;'+F).replace('#include <begin_vertex>','#include <begin_vertex>\nvOP=position;transformed+=normal*'+amp+'*smoothstep(0.0,0.5,gy(position));');
   s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vOP;uniform float pulse,bt,t,dim,hurt,hl;uniform vec3 lob,hurtP;uniform mat3 nm;'+F)
    .replace('#include <normal_fragment_begin>','#include <normal_fragment_begin>\n{float e=0.004;float h0=smoothstep(0.0,0.5,gy(vOP));vec3 gr=vec3(smoothstep(0.0,0.5,gy(vOP+vec3(e,0,0)))-h0,smoothstep(0.0,0.5,gy(vOP+vec3(0,e,0)))-h0,smoothstep(0.0,0.5,gy(vOP+vec3(0,0,e)))-h0)/e;vec3 gv=normalize(nm*gr+vec3(1e-5));normal=normalize(normal-0.045*length(gr)*gv);}')
    .replace('#include <color_fragment>','#include <color_fragment>\n{float q=gy(vOP);diffuseColor.rgb*=mix(0.45,1.0,smoothstep(0.0,0.35,q));float v=smoothstep(0.6,0.8,fbm(vOP*6.0+3.0));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(0.55,0.12,0.16),v*0.3);}')
    .replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\n{float tl=smoothstep(0.55,0.9,dot(normalize(vOP*vec3(1.6,1.4,0.9)),lob));float sp=smoothstep(0.7,0.95,abs(sin(fbm(vOP*6.0+vec3(bt*1.5))*12.0)));totalEmissiveRadiance+=vec3(1.0,0.3,0.12)*tl*pulse*(0.4+1.6*sp);float hd=length(vOP-hurtP);totalEmissiveRadiance+=vec3(1.0,0.15,0.08)*hurt*2.5*smoothstep(0.4,0.0,hd)*(0.8+0.4*sin(t*8.0));totalEmissiveRadiance+=vec3(0.5,0.35,1.0)*hl*0.22*(0.5+0.5*sin(vOP.y*20.0+t*3.0));diffuseColor.rgb*=mix(1.0,0.35,dim);}');};return m;};
 const mat=mk(0xe3a8a2,'2.6','0.012',false);
 for(const s of [-1,1]){const geo=new THREE.SphereGeometry(1,256,192);const p=geo.attributes.position;for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i);
   if(x*s<0)x*=0.25;let sy=y<0?0.62:0.78;const tl=Math.exp(-Math.pow((y+0.5)/0.35,2))*Math.exp(-Math.pow((z-0.1)/0.5,2));
   p.setXYZ(i,x*(0.6+0.1*tl)+s*0.03,y*sy,z*(1.05-0.08*Math.max(0,-y)));}geo.computeVertexNormals();const m=new THREE.Mesh(geo,mat);m.position.x=s*0.02;m.castShadow=true;m.onBeforeRender=(r,sc,c)=>{U.nm.value.getNormalMatrix(new THREE.Matrix4().multiplyMatrices(c.matrixWorldInverse,m.matrixWorld));};g.add(m);}
 const cb=new THREE.Mesh(new THREE.SphereGeometry(0.42,160,96),mk(0xcf8f8c,'1.0','0.006',true));cb.onBeforeRender=(r,sc,c)=>{U.nm.value.getNormalMatrix(new THREE.Matrix4().multiplyMatrices(c.matrixWorldInverse,cb.matrixWorld));};cb.scale.set(1.3,0.6,0.8);cb.position.set(0,-0.5,-0.7);g.add(cb);
 const st=new THREE.Mesh(new THREE.CylinderGeometry(0.14,0.1,0.8,32),new THREE.MeshPhysicalMaterial({color:0xd8b0a0,roughness:0.5,sheen:0.4}));st.position.set(0,-0.85,-0.3);st.rotation.x=0.35;g.add(st);
 g.userData={U};return g;}
// ---- realistic head (Lee Perry-Smith scan) ----
function realHead(){const h=ASSET.head.scene.children[0].clone();h.material=new THREE.MeshPhysicalMaterial({map:ASSET.headMap,normalMap:ASSET.headNrm,normalScale:new THREE.Vector2(0.8,0.8),roughness:0.55,sheen:0.3,sheenColor:new THREE.Color(0xffd0b0)});h.castShadow=true;h.receiveShadow=true;return h;}

// replace a procedural human() figure with a realistic model, keeping its transform/animation hooks
const REALS=[];
function realize(h,kind='michelle',pose='stand',o={}){h.children.forEach(c=>c.visible=false);const m=realPerson(kind,pose);
 m.updateMatrixWorld(true);m.userData.P.update(0);m.updateMatrixWorld(true);const bb=new THREE.Box3().setFromObject(m,true);const sz=bb.getSize(V3());console.log("realize h",sz.y);const k=(o.H||2.2)/sz.y;m.scale.setScalar(k);
 m.position.y=pose==='sit'||pose==='floor'?(o.hip??0.88)-0.53*(o.H||2.2):0;if(o.ry)m.rotation.y=o.ry;h.add(m);
 const P=m.userData.P;REALS.push({P,off:o.off||0,speed:o.speed||1});h.userData.real=m;return m;}
function updReals(t){REALS.forEach(r=>r.P.update(t*r.speed+r.off));}
