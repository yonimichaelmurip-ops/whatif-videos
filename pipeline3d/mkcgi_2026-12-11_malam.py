import sys
src=open('/home/user/whatif-videos/pipeline3d/scene_malam.html').read()
def rep(s,a,b,cnt=1):
    assert s.count(a)==cnt,(s.count(a),a[:80]);return s.replace(a,b)
s=src
# ---- renderer: physically-correct, softer exposure
s=rep(s,"R.toneMappingExposure=1.0;","R.toneMappingExposure=1.05;")
# ---- environment: custom space HDR-ish env with warm accretion ring + cool starlight (reflections on visor/suit)
s=rep(s,"const ENV=pmrem.fromScene(new RoomEnvironment(R),0.04).texture;",
"""const ENV=(()=>{const es=new THREE.Scene();es.background=new THREE.Color(0x02030a);
 const ring=new THREE.Mesh(new THREE.TorusGeometry(30,4,16,96),new THREE.MeshBasicMaterial({color:new THREE.Color(9,3.6,1.2)}));ring.rotation.x=Math.PI/2;ring.position.set(0,-2,-60);es.add(ring);
 const sky=new THREE.Mesh(new THREE.SphereGeometry(90,32,16),new THREE.MeshBasicMaterial({color:new THREE.Color(0.05,0.07,0.14),side:THREE.BackSide}));es.add(sky);
 const top=new THREE.Mesh(new THREE.PlaneGeometry(80,80),new THREE.MeshBasicMaterial({color:new THREE.Color(0.5,0.6,0.9),side:THREE.DoubleSide}));top.position.set(20,70,40);top.lookAt(0,0,0);es.add(top);
 return pmrem.fromScene(es,0.02).texture;})();""")
# ---- post chain: grain, chromatic aberration, anamorphic-ish streak, filmic grade
s=rep(s,"const b=new UnrealBloomPass(new THREE.Vector2(W/2,H/2),bloom,0.7,0.85);","const b=new UnrealBloomPass(new THREE.Vector2(W/2,H/2),bloom,0.6,0.86);")
s=rep(s,"uniforms:{tDiffuse:{value:null},flash:{value:0},","uniforms:{tDiffuse:{value:null},ft:{value:0},flash:{value:0},")
s=rep(s,"fragmentShader:`uniform sampler2D tDiffuse;uniform float flash,fade,vig,sat,zb;","fragmentShader:`uniform sampler2D tDiffuse;uniform float flash,fade,vig,sat,zb,ft;")
s=rep(s,"else c=texture2D(tDiffuse,vUv).rgb;",
"else{float ca=0.0018*dot(d,d)*4.0;c=vec3(texture2D(tDiffuse,vUv+d*ca).r,texture2D(tDiffuse,vUv).g,texture2D(tDiffuse,vUv-d*ca).b);}\n"
"")
s=rep(s,"c=mix(c,fcol,flash);c*=1.0-fade;gl_FragColor=vec4(c,1.0);}`});",
"c=mix(c,fcol,flash);c=c*vec3(1.02,1.0,0.97)+vec3(0.0,0.001,0.004);float g=fract(sin(dot(vUv*vec2(1080.0,1920.0)+ft*37.0,vec2(12.9898,78.233)))*43758.5453);c+=(g-0.5)*0.022;c*=1.0-fade;gl_FragColor=vec4(c,1.0);}`});")
# ---- black hole shader: richer stars + milky way, turbulent disk, doppler beaming, photon ring glow
s=rep(s,"""  float neb=pow(max(0.0,0.5+0.5*sin(d.x*3.0+sin(d.y*4.0)*1.5)*cos(d.z*2.0+d.y)),3.0);c+=vec3(0.03,0.015,0.05)*neb+vec3(0.006,0.012,0.03)*pow(1.0-abs(d.y),4.0);return c;}""",
"""  float neb=pow(max(0.0,0.5+0.5*sin(d.x*3.0+sin(d.y*4.0)*1.5)*cos(d.z*2.0+d.y)),3.0);c+=vec3(0.03,0.015,0.05)*neb+vec3(0.006,0.012,0.03)*pow(1.0-abs(d.y),4.0);
  vec3 mwn=normalize(vec3(0.35,1.0,0.25));float band=exp(-pow(dot(d,mwn)/0.16,2.0));float dust=0.55+0.45*sin(d.x*23.0+sin(d.z*17.0)*2.0)*sin(d.z*19.0+d.y*11.0);
  float fine=0.0;{vec3 q=d*600.0;vec3 id=floor(q);float r=h1(id+5.0);if(r>0.93){vec3 f=fract(q)-0.5;fine=smoothstep(0.35,0.0,length(f))*(r-0.93)*8.0;}}
  c+=band*(vec3(0.022,0.018,0.026)*(0.4+0.8*dust)+vec3(0.85,0.8,0.9)*fine*1.0)+vec3(0.5,0.55,0.7)*fine*0.12;
  float cs=pow(max(0.0,dot(d,normalize(vec3(-0.8,0.3,-0.5)))),6.0);c+=vec3(0.02,0.008,0.03)*cs*(0.6+0.4*dust);return c;}
 float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.0-2.0*f);float a=h1(vec3(i,0.0)),b=h1(vec3(i+vec2(1,0),0.0)),c=h1(vec3(i+vec2(0,1),0.0)),e=h1(vec3(i+vec2(1,1),0.0));return mix(mix(a,b,f.x),mix(c,e,f.x),f.y);}""")
s=rep(s,"""float n=0.55+0.45*sin(ang*3.0-t*6.0/sqrt(rq)+rq*2.2)*sin(rq*5.0+ang*2.0);float tmp=pow(2.6/rq,1.5);""",
"""float sw=ang-t*1.6/(rq*sqrt(rq))-log(rq)*1.8;vec2 pc=vec2(cos(sw),sin(sw))*rq;float tb=vn(vec2(rq*3.2,sw*6.0))*0.55+vn(vec2(rq*9.0,sw*15.0))*0.3+vn(vec2(rq*22.0,sw*31.0))*0.15;float n=0.25+0.95*tb*(0.75+0.25*sin(rq*7.0+tb*4.0));float tmp=pow(2.6/rq,1.5);""")
s=rep(s,"""vec3 dc=mix(vec3(1.0,0.32,0.06),vec3(1.0,0.93,0.78),tmp);float dop=1.0+0.6*dot(normalize(vec3(-q.z,0.0,q.x)),normalize(v));""",
"""float dop=1.0+0.75*dot(normalize(vec3(-q.z,0.0,q.x)),normalize(v));vec3 dc=mix(vec3(1.0,0.28,0.05),vec3(1.0,0.9,0.75),tmp);dc=mix(dc,vec3(0.75,0.85,1.0),clamp(dop-1.4,0.0,1.0)*0.6);""")
s=rep(s,"if(r<1.0){return 1.0;}if(r>45.0)break;}","if(r<1.0){return 1.0;}if(r>45.0)break;}\n  {float rmin=length(h)/1.0;col+=vec3(1.0,0.72,0.45)*0.9*exp(-pow((rmin-2.6)/0.08,2.0))*disk*(1.0-a);}")
# ---- astronaut: PBR suit (woven fabric normal map, seams, joint rings), gold reflective visor, life-support pack
s=rep(s,"""function astronaut(){const g=new THREE.Group();const W_=PM(0xa9adb5,0.6),D=PM(0x333a44,0.5);""",
"""const FAB=(()=>{const mkc=(f)=>{const c=document.createElement('canvas');c.width=c.height=512;f(c.getContext('2d'));return c;};
 const col=mkc(x=>{x.fillStyle='#e9e7e2';x.fillRect(0,0,512,512);for(let i=0;i<9000;i++){const v=200+rnd()*40|0;x.fillStyle=`rgba(${v},${v},${v-6},0.25)`;x.fillRect(rnd()*512,rnd()*512,2,2);}
  x.strokeStyle='rgba(120,118,112,0.55)';x.lineWidth=3;for(const y of [128,384]){x.beginPath();x.moveTo(0,y);x.lineTo(512,y);x.stroke();}x.setLineDash([6,6]);x.lineWidth=1.5;x.strokeStyle='rgba(90,88,84,0.6)';for(const y of [122,134,378,390]){x.beginPath();x.moveTo(0,y);x.lineTo(512,y);x.stroke();}
  for(let i=0;i<14;i++){x.fillStyle=`rgba(150,140,120,${0.05+rnd()*0.08})`;x.beginPath();x.arc(rnd()*512,rnd()*512,10+rnd()*40,0,7);x.fill();}});
 const nrm=mkc(x=>{const im=x.createImageData(512,512);for(let y=0;y<512;y++)for(let X=0;X<512;X++){const wx=Math.sin(X*1.3)*0.5,wy=Math.sin(y*1.3+((X>>2)&1)*1.6)*0.5;const sy=(Math.abs(y-128)<3||Math.abs(y-384)<3)?1.5*Math.sign(y%256-128):0;const k=(y*512+X)*4;im.data[k]=128+wx*40;im.data[k+1]=128+(wy+sy)*40;im.data[k+2]=255;im.data[k+3]=255;}x.putImageData(im,0,0);});
 const tc=new THREE.CanvasTexture(col);tc.colorSpace=THREE.SRGBColorSpace;tc.wrapS=tc.wrapT=THREE.RepeatWrapping;tc.anisotropy=8;const tn=new THREE.CanvasTexture(nrm);tn.wrapS=tn.wrapT=THREE.RepeatWrapping;tn.anisotropy=8;return {tc,tn};})();
function suitMat(rep=[1,1]){const a=FAB.tc.clone(),b=FAB.tn.clone();a.needsUpdate=b.needsUpdate=true;a.repeat.set(...rep);b.repeat.set(...rep);
 return new THREE.MeshPhysicalMaterial({color:0xffffff,map:a,normalMap:b,normalScale:new THREE.Vector2(0.6,0.6),roughness:0.82,sheen:0.8,sheenRoughness:0.6,sheenColor:new THREE.Color(0xdfe6ff),envMapIntensity:1.0});}
function astronaut(){const g=new THREE.Group();const W_=suitMat([2,2]),D=new THREE.MeshPhysicalMaterial({color:0x2b2f36,roughness:0.45,metalness:0.2,clearcoat:0.3});
 const MET=new THREE.MeshPhysicalMaterial({color:0xb8bcc4,metalness:1,roughness:0.28});const RED=new THREE.MeshPhysicalMaterial({color:0xb3262b,roughness:0.6});const BLU=new THREE.MeshPhysicalMaterial({color:0x1f4fa8,roughness:0.5});""")
s=rep(s,"""const pack=new THREE.Mesh(new THREE.BoxGeometry(0.55,0.65,0.25),W_);pack.position.set(0,1.3,-0.3);g.add(pack);""",
"""const pack=new THREE.Mesh(new THREE.BoxGeometry(0.62,0.78,0.3,4,4,2),suitMat([1,1]));pack.position.set(0,1.33,-0.36);g.add(pack);
 for(const [x,y] of [[-0.18,1.55],[0.18,1.55],[0,1.05]]){const bx=new THREE.Mesh(new THREE.BoxGeometry(0.16,0.1,0.05),D);bx.position.set(x,y,-0.53);g.add(bx);}
 const hose=new THREE.Mesh(new THREE.TorusGeometry(0.2,0.025,12,40,Math.PI),D);hose.position.set(0.22,1.3,0.05);hose.rotation.set(0,Math.PI/2,0);g.add(hose);
 const cp_=new THREE.Mesh(new THREE.BoxGeometry(0.36,0.2,0.1),D);cp_.position.set(0,1.18,0.32);g.add(cp_);for(let i=0;i<4;i++){const k=new THREE.Mesh(new THREE.CylinderGeometry(0.022,0.022,0.03,16),i%2?RED:BLU);k.rotation.x=Math.PI/2;k.position.set(-0.12+i*0.08,1.18,0.38);g.add(k);}
 const flag=new THREE.Mesh(new THREE.PlaneGeometry(0.16,0.1),new THREE.MeshPhysicalMaterial({color:0xffffff,map:ctex(64,40,(x,w,h)=>{x.fillStyle='#d4202a';x.fillRect(0,0,w,h/2);x.fillStyle='#f4f4f4';x.fillRect(0,h/2,w,h/2);}),roughness:0.7}));flag.position.set(-0.36,1.62,0.08);flag.rotation.y=-1.25;g.add(flag);
 const ring=(y,r)=>{const m=new THREE.Mesh(new THREE.TorusGeometry(r,0.035,12,40),MET);m.rotation.x=Math.PI/2;m.position.y=y;g.add(m);};ring(1.7,0.27);ring(0.92,0.3);""")
s=rep(s,"new THREE.SphereGeometry(0.255,48,32,-0.9,1.8,0.9,1.0)","new THREE.SphereGeometry(0.262,64,40,Math.PI/2-1.05,2.1,0.72,1.2)")
s=rep(s,"visor.position.set(0,1.95,0.07);","visor.position.set(0,1.95,0.055);")
s=rep(s,"""const helm=new THREE.Mesh(new THREE.SphereGeometry(0.3,48,32),W_);helm.position.y=1.95;g.add(helm);""",
"""const helm=new THREE.Mesh(new THREE.SphereGeometry(0.3,64,48),new THREE.MeshPhysicalMaterial({color:0xf2f2f0,roughness:0.22,clearcoat:1,clearcoatRoughness:0.08}));helm.position.y=1.95;g.add(helm);
 const lamp=new THREE.Mesh(new THREE.CylinderGeometry(0.04,0.045,0.07,20),MET);lamp.rotation.x=Math.PI/2;lamp.position.set(0.2,2.13,0.17);g.add(lamp);const lg_=new THREE.Mesh(new THREE.CircleGeometry(0.032,20),new THREE.MeshBasicMaterial({color:new THREE.Color(3,3,2.6)}));lg_.position.set(0.2,2.13,0.206);g.add(lg_);""")
s=rep(s,"""new THREE.MeshPhysicalMaterial({color:0x221500,metalness:1,roughness:0.08,clearcoat:1})""",
"""new THREE.MeshPhysicalMaterial({color:0xd9a441,metalness:1,roughness:0.05,clearcoat:1,clearcoatRoughness:0.02,envMapIntensity:2.2,iridescence:0.35,iridescenceIOR:1.5})""")
s=rep(s,"""const gl=new THREE.Mesh(new THREE.SphereGeometry(0.1,16,16),D);gl.position.y=-0.62;ag.add(gl);""",
"""const gl=new THREE.Mesh(new THREE.SphereGeometry(0.105,24,24),D);gl.scale.set(1,1.15,0.8);gl.position.y=-0.64;ag.add(gl);const wr=new THREE.Mesh(new THREE.TorusGeometry(0.11,0.025,10,32),MET);wr.rotation.x=Math.PI/2;wr.position.y=-0.54;ag.add(wr);const el=new THREE.Mesh(new THREE.TorusGeometry(0.12,0.03,10,32),suitMat([1,1]));el.rotation.x=Math.PI/2;el.position.y=-0.3;ag.add(el);""")
s=rep(s,"""const bt=new THREE.Mesh(new THREE.BoxGeometry(0.22,0.14,0.32),D);""","""const kn=new THREE.Mesh(new THREE.TorusGeometry(0.14,0.035,10,32),suitMat([1,1]));kn.rotation.x=Math.PI/2;kn.position.y=-0.4;lg.add(kn);const bt=new THREE.Mesh(new THREE.BoxGeometry(0.24,0.16,0.36,3,2,3),D);""")
# lighting for astronaut: warm key from disk, cool rim, soft fill
s=rep(s,"""const keyB=new THREE.DirectionalLight(0x9fb8ff,0.8);keyB.position.set(3,2,5);bs.add(keyB);bs.add(new THREE.AmbientLight(0x404a70,0.5));""",
"""const keyB=new THREE.DirectionalLight(0xffc89a,1.6);keyB.position.set(-2,-1.5,-3);bs.add(keyB);bs.add(keyB.target);
const rimB=new THREE.DirectionalLight(0x8fb4ff,2.4);rimB.position.set(3,3,-4);bs.add(rimB);bs.add(rimB.target);
const fillB=new THREE.DirectionalLight(0xbfd0ff,0.45);fillB.position.set(2,1,6);bs.add(fillB);bs.add(fillB.target);bs.add(new THREE.HemisphereLight(0x223355,0x331a0a,0.35));""")
s=rep(s,"const chB=chain(bs,camB,{bloom:0.45});","const chB=chain(bs,camB,{bloom:0.5});")
# lights follow astronaut each frame; Yons visible during coffee moment too
s=rep(s,"const yonsOn=t<S[1]-0.2||t>=S[5]+0.2;","const yonsOn=t<S[1]-0.2||t>=S[5]+0.2||(t>=COF0&&t<COF1);")
s=rep(s,"window.renderFrame=function(t){","const COF0=10.0,COF1=14.0;\nwindow.renderFrame=function(t){")
s=rep(s,"diskLight.position.copy(bhU.bh.value);diskLight.intensity=6*bhU.sc.value;",
"diskLight.position.copy(bhU.bh.value);diskLight.intensity=6*bhU.sc.value;for(const L_ of [keyB,rimB,fillB]){L_.target.position.copy(astroW.position);L_.target.updateMatrixWorld();}keyB.position.copy(astroW.position).add(bhU.bh.value.clone().sub(astroW.position).normalize().multiplyScalar(5));rimB.position.copy(astroW.position).add(V3(3,3,-4));fillB.position.copy(astroW.position).add(cp.clone().sub(astroW.position).normalize().multiplyScalar(5)).add(V3(1,1,0));ch.fx.ft.value=t;")
s=rep(s,"astroMats.forEach(([m,c])=>{m.color.copy(c).lerp(new THREE.Color(0.8,0.05,0.02),red);m.opacity=op;});","astroMats.forEach(([m,c])=>{m.color.copy(c).lerp(new THREE.Color(0.8,0.05,0.02),red);m.opacity=op;m.depthWrite=op>0.98;});")
open('/tmp/fx/web/scene_cgi.html','w').write(s)
print('ok')
