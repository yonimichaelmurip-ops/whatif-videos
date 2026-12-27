import subprocess,sys,time,json,base64
import numpy as np
from playwright.sync_api import sync_playwright
s=subprocess.Popen([sys.executable,'-m','http.server','8795','-d','/tmp/fx/web'],stdout=-3,stderr=-3);time.sleep(1)
JS='''(turn)=>{const {HERO,THREE}=window._X;if(turn){const h=HERO.getObjectByName('Head'),n=HERO.getObjectByName('Neck');for(const [b,a] of [[n,-0.16],[h,-0.34]]){const q=b.getWorldQuaternion(new THREE.Quaternion()),up=new THREE.Vector3(0,1,0).applyQuaternion(q.invert());b.rotateOnAxis(up,a);HERO.updateMatrixWorld(true);}}HERO.updateMatrixWorld(true);const out={list:[]};out.lh=HERO.getObjectByName('LeftHand').getWorldPosition(new THREE.Vector3()).toArray();out.hand=HERO.getObjectByName('RightHand').getWorldPosition(new THREE.Vector3()).toArray();const b=(a)=>{const u=new Uint8Array(a.buffer);let s='';for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(s);};
HERO.traverse(o=>{if(!o.isSkinnedMesh)return;const g=o.geometry,P=g.attributes.position,N=g.attributes.normal,uv=g.attributes.uv,n=P.count,v=new THREE.Vector3(),w=new THREE.Vector3(),pos=new Float32Array(n*3),nor=new Float32Array(n*3);
for(let i=0;i<n;i++){v.fromBufferAttribute(P,i);w.fromBufferAttribute(N,i).multiplyScalar(0.001).add(v);o.applyBoneTransform(i,v);o.applyBoneTransform(i,w);w.sub(v);v.applyMatrix4(o.matrixWorld);w.transformDirection(o.matrixWorld);v.toArray(pos,i*3);w.toArray(nor,i*3);}
const need=!!o.material.map;const U=new Float32Array(need?n*2:0);if(need)for(let i=0;i<n;i++){U[i*2]=uv.getX(i);U[i*2+1]=uv.getY(i);}
out.list.push({name:o.name,mat:o.material.name,pos:b(pos),nor:b(nor),uv:need?b(U):'',idx:b(new Uint32Array(g.index.array))});});return out;}'''
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
  pg=b.new_page(viewport={'width':540,'height':960});pg.goto('http://localhost:8795/scene_27.html?timing=timing_27.json&ep=57&ss=1&palm=-0.27,1.07,0.44&palml=0.27,1.07,0.44');pg.wait_for_function('window.ready===true',timeout=60000)
  pg.set_default_timeout(60000);r={}
  for k,t,turn in (('A',8.6,1),('B',14.6,1),('B2',15.6,1),('C',32.8,0),('C2',33.8,0)):
   pg.evaluate(f'renderFrame({t})');r[k]=pg.evaluate(JS,turn);print(k,flush=True)
finally:s.terminate()
D=lambda s,t:np.frombuffer(base64.b64decode(s),t)
e=lambda a,t:base64.b64encode(a.astype(t).tobytes()).decode()
sub={};out={}
for k in r:
  hand=np.array(r[k]['hand']);m={}
  for l in r[k]['list']:
    if l['name'].startswith(('Sole','Shoe','Ankle')):continue
    p=D(l['pos'],'<f4').reshape(-1,3).astype(float)-hand;n=D(l['nor'],'<f4').reshape(-1,3);idx=D(l['idx'],'<u4').reshape(-1,3)
    if k=='A':
      if l['name']=='Pants':
        y=p[:,1]+hand[1];idx=idx[(y[idx]>0.62).any(1)]
      sub[l['name']]=np.unique(idx)
    u=sub[l['name']];m[l['name']]=[e(p[u],'<f4'),e(np.round(n[u]*127),'i1')]
    if k!='A':print(k,l['name'],len(u),abs(p[u]-D(out['A'][l['name']][0],'<f4').reshape(-1,3)).max().round(3))
  out[k]=m;h2=r[k].get('lh');print(k,hand,h2)
out['lh']={k:(np.array(r[k]['lh'])-np.array(r[k]['hand'])).tolist() for k in r}
json.dump(out,open('/tmp/fx/poses.json','w'))
