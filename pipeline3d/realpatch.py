import sys,re
X=sys.argv[1];W='/tmp/fx/web/'
s=open(W+f'scene_{X}.html').read();lib=open(W+'_real.js').read()
def cut(s,a,b):i=s.index(a);j=s.index(b,i);return s[:i]+s[j:]
def rep(s,a,b):
    assert a in s,(X,a[:60]);return s.replace(a,b)
first=re.search(r'\n// ===== (?!.*(post chain|captions))',s).start()+1
def ins(s,assets):return s[:first]+lib+f"await loadReal({assets!r});\n"+s[first:]
if X=='12pagi':
    s=ins(s,['head'])
    s=rep(s,"br.add(hd);const hr=new THREE.Mesh(new THREE.SphereGeometry(0.23,32,32,0,6.283,0,1.5),PM(0x15110e,0.5));hr.position.set(0,1.0,-0.5);hr.rotation.x=-1.2;br.add(hr);",
      "hd.visible=false;{const hh=realHead();const bb=new THREE.Box3().setFromObject(hh);hh.scale.setScalar(0.3/bb.getSize(V3()).y);hh.rotation.set(-1.45,0,0.6);hh.position.set(0,0.98,-0.5);br.add(hh);const hr=new THREE.Mesh(new THREE.SphereGeometry(0.135,32,24,0,6.283,0,1.7),PM(0x1a1410,0.7));hr.position.set(0,0.93,-0.66);hr.rotation.x=-1.2;br.add(hr);}")
    a=s.index("const brainU=");b=s.index("const stem=");e=s.index("\n",b)+1
    s=s[:a]+"const brain=realBrain();bn.add(brain);const brainU=brain.userData.U;\n"+s[e:]
    s=rep(s,"brain.rotation.y=Math.sin(t*0.3)*0.15;","brain.rotation.y=-0.85+Math.sin(t*0.3)*0.15;")
    s=rep(s,"brain.localToWorld(V3(0.55*0.86,-0.15*0.74,0.5*1.08))","brain.localToWorld(V3(0.5,-0.3,0.3))")
if X=='12malam':
    s=ins(s,['michelle','moon'])
    s=rep(s,"fragmentShader:NOISE0+`uniform float type,glow;uniform vec3 sun;varying vec3 vP;varying vec3 vN;","fragmentShader:NOISE0+`uniform float type,glow;uniform vec3 sun;uniform sampler2D mt;varying vec3 vP;varying vec3 vN;")
    s=rep(s,"if(type<0.5){float m=smoothstep(0.05,0.25,fbm(p*2.0));c=mix(vec3(0.38,0.38,0.40),vec3(0.75,0.74,0.72),m);float cr=smoothstep(0.55,0.6,fbm(p*9.0));c*=1.0-0.2*cr;}",
      "if(type<0.5){vec2 uv=vec2(atan(p.z,-p.x)/6.2832+0.5,asin(clamp(p.y,-1.0,1.0))/3.1416+0.5);c=pow(texture2D(mt,uv).rgb,vec3(2.2))*1.25;}")
    s=rep(s,"uniforms:{type:{value:type},sun:","uniforms:{mt:{value:ASSET.moon},type:{value:type},sun:")
    s=rep(s,"reader.userData.arms.forEach((a,j)=>{a.rotation.x=-1.0;a.rotation.z=(j?-1:1)*0.3;});","reader.userData.arms.forEach((a,j)=>{a.rotation.x=-1.0;a.rotation.z=(j?-1:1)*0.3;});reader.visible=false;const readerR=realPerson('michelle','sit');readerR.position.set(-1,-0.2,0.55);readerR.rotation.y=0.4;ns.add(readerR);{const lp=new THREE.PointLight(0xffc488,6,5,1.5);lp.position.set(0.2,1.9,2.0);ns.add(lp);}")
    s=rep(s,"bookR.position.set(-1,1.45,0.98);bookR.rotation.set(-0.9,0.4,0);","bookR.position.set(-0.9,0.8,0.86);bookR.rotation.set(-0.25,0.4,0);bookR.scale.set(0.7,1,0.7);")
    s=rep(s,"window.renderFrame=function(t){","window.renderFrame=function(t){readerR.userData.P.update(t);")
EUV="vec2 euv=vUv;"
EU="varying vec2 vUv;uniform sampler2D eday,ecl,esp,enight;"
EUN="eday:{value:ASSET.eDay},ecl:{value:ASSET.eCloud},esp:{value:ASSET.eSpec},enight:{value:ASSET.eNight},"
def rx(s,a,b,new):
    i=s.index(a);j=s.index(b,i)+len(b);return s[:i]+new+s[j:]
if X=='13pagi':
    s=ins(s,['earth'])
    s=rep(s,"uniforms:{kind:{value:kind},","uniforms:{"+EUN+"kind:{value:kind},")
    s=rep(s,"fragmentShader:NOISE0+`uniform float kind,amb,heat;","fragmentShader:NOISE0+`"+EU+"uniform float kind,amb,heat;")
    s=rx(s,"  else{float l=fbm(p*1.8+vec3(3.0));","rim*1.1;}","  else{"+EUV+"c=pow(texture2D(eday,euv).rgb,vec3(2.0))*1.6;float cl=texture2D(ecl,euv).a;c=mix(c,vec3(0.95),cl*0.85);atm=vec3(0.35,0.6,1.0)*rim*1.1;}")
if X=='14pagi':
    s=ins(s,['earth'])
    s=rep(s,"const earthMat=new THREE.ShaderMaterial({uniforms:{","const earthMat=new THREE.ShaderMaterial({uniforms:{"+EUN)
    s=rep(s,"fragmentShader:NOISE0+`uniform vec3 sunW;uniform float lit,ice,amb;","fragmentShader:NOISE0+`"+EU+"uniform vec3 sunW;uniform float lit,ice,amb;")
    s=rx(s,"float l=fbm(p*1.8+vec3(3.0));vec3 c=","c=mix(c,vec3(1.0),cl*0.75*(1.0-ice*0.6));",EUV+"float l=(1.0-texture2D(esp,euv).r)*0.5;vec3 c=pow(texture2D(eday,euv).rgb,vec3(2.0))*1.6;float cl=texture2D(ecl,euv).a;c=mix(c,vec3(0.95),cl*0.85*(1.0-ice*0.6));")
    s=rep(s,"step(0.1,l)*smoothstep(0.6,0.8,fbm(p*50.0))","texture2D(enight,euv).r*1.6")
if X=='13malam':
    s=ins(s,['earth','michelle'])
    s=rep(s,"new THREE.ShaderMaterial({uniforms:{},vertexShader:`varying vec3 vP;varying vec3 vN;varying vec3 vW;","new THREE.ShaderMaterial({uniforms:{"+EUN+"},vertexShader:`varying vec3 vP;varying vec3 vN;varying vec3 vW;")
    s=rep(s,"fragmentShader:NOISE0+`varying vec3 vP;varying vec3 vN;varying vec3 vW;void main(){vec3 p=normalize(vP);float l=fbm(p*6.0);","fragmentShader:NOISE0+`"+EU+"varying vec3 vP;varying vec3 vN;varying vec3 vW;void main(){vec3 p=normalize(vP);"+EUV+"float l=(1.0-texture2D(esp,euv).r)*0.2;")
    s=rep(s,"c+=vec3(1.0,0.7,0.35)*city*0.6;","c+=vec3(1.0,0.7,0.35)*city*0.3+pow(texture2D(enight,euv).rgb,vec3(2.0))*vec3(1.0,0.8,0.55)*1.2;")
RF="window.renderFrame=function(t){"
if X=='13siang':
    s=ins(s,['soldier','michelle'])
    s=rep(s,"const person=human(0,0,0x3e7cc4,0);person.scale.setScalar(0.78);","const person=human(0,0,0x3e7cc4,0);person.scale.setScalar(0.78);realize(person,'michelle','idle');")
    s=rep(s,RF,RF+"updReals(t);")
if X=='13malam':
    s=rep(s,"s=ins(s,['earth'])","") if False else s
    s=rep(s,"watcher.userData.arms.forEach((a,j)=>{a.position.y=1.15;a.rotation.x=0.6;a.rotation.z=(j?-1:1)*0.35;});","watcher.userData.arms.forEach((a,j)=>{a.position.y=1.15;a.rotation.x=0.6;a.rotation.z=(j?-1:1)*0.35;});realize(watcher,'michelle','floor',{hip:0.42});")
    s=rep(s,RF,RF+"updReals(t);")
if X=='14siang':
    s=ins(s,['soldier','michelle','head'])
    s=rep(s,"h.userData.legs.forEach(l=>l.rotation.x=-1.4);kids.push(h);}","h.userData.legs.forEach(l=>l.rotation.x=-1.4);realize(h,'michelle','sit');kids.push(h);}")
    s=rep(s,"const you=human(2.6,2.6,0xd84b3e,-2.4);you.scale.setScalar(0.72);","const you=human(2.6,2.6,0xd84b3e,-2.4);you.scale.setScalar(0.72);const ghosts0=null;")
    s=rep(s,"return g;});","return g;});realize(you,'michelle','idle');",) if "return g;});" in s else s
    s=rep(s,RF,RF+"{const yp=you.userData.real.userData.P;const w=t>10.9&&t<13.9;if(w&&yp.pose!=='walk')yp.set('walk');if(!w&&yp.pose!=='idle')yp.set('idle');}updReals(t);")
if X=='14malam':
    s=ins(s,['soldier'])
    s=rep(s,"hB.scale.setScalar(0.985);","hB.scale.setScalar(0.985);realize(hA,'soldier','idle');realize(hB,'soldier','idle',{off:0.7});")
    s=rep(s,RF,RF+"updReals(t);")

if X=='14siang':
    s=rep(s,"st.rotation.x=0.3;brain.add(st);}","st.rotation.x=0.3;brain.add(st);}\nbrain.children.forEach(c=>c.visible=false);const RB=realBrain();RB.scale.setScalar(1.12);brain.add(RB);br.add(new THREE.HemisphereLight(0xfff0ea,0x302430,1.3));{const kB=new THREE.DirectionalLight(0xffe2d2,2.4);kB.position.set(2,4,6);br.add(kB);const rB=new THREE.DirectionalLight(0x9a80ff,1.2);rB.position.set(-4,1,-4);br.add(rB);}")
    s=rep(s,"brain.rotation.x=0.1;","brain.rotation.x=0.1;RB.userData.U.pulse.value=brainMat.uniforms.pulse.value;RB.userData.U.bt.value=t;")
    s=rep(s,"hd.castShadow=true;bs.add(hd);","hd.castShadow=true;bs.add(hd);hd.visible=false;{const hh=realHead();const bb=new THREE.Box3().setFromObject(hh);hh.scale.setScalar(0.28/bb.getSize(V3()).y);hh.rotation.set(-1.45,0,0.5);hh.position.set(0,0.92,-1.08);bs.add(hh);}")
    s=rep(s,"hr.rotation.x=-2.3;","hr.rotation.x=-2.3;hr.scale.setScalar(0.7);hr.position.set(0,0.9,-1.16);")

if X in('13pagi','14pagi','13malam'):s=s.replace('void main(){vP=position;','varying vec2 vUv;void main(){vUv=uv;vP=position;')
open(W+f'scene_{X}_r.html','w').write(s)
