import subprocess,sys,time,json,base64
import numpy as np
from playwright.sync_api import sync_playwright
s=subprocess.Popen([sys.executable,'-m','http.server','8795','-d','/tmp/fx/web'],stdout=-3,stderr=-3);time.sleep(1)
JS='''()=>{const {HERO,THREE}=window._X;{const h=HERO.getObjectByName('Head'),n=HERO.getObjectByName('Neck');for(const [b,a] of [[n,-0.16],[h,-0.34]]){const q=b.getWorldQuaternion(new THREE.Quaternion()),up=new THREE.Vector3(0,1,0).applyQuaternion(q.invert());b.rotateOnAxis(up,a);HERO.updateMatrixWorld(true);}}HERO.updateMatrixWorld(true);const out={list:[]};out.hand=HERO.getObjectByName('RightHand').getWorldPosition(new THREE.Vector3()).toArray();const b=(a)=>{const u=new Uint8Array(a.buffer);let s='';for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(s);};
HERO.traverse(o=>{if(!o.isSkinnedMesh)return;const g=o.geometry,P=g.attributes.position,N=g.attributes.normal,uv=g.attributes.uv,n=P.count,v=new THREE.Vector3(),w=new THREE.Vector3(),pos=new Float32Array(n*3),nor=new Float32Array(n*3);
for(let i=0;i<n;i++){v.fromBufferAttribute(P,i);w.fromBufferAttribute(N,i).multiplyScalar(0.001).add(v);o.applyBoneTransform(i,v);o.applyBoneTransform(i,w);w.sub(v);v.applyMatrix4(o.matrixWorld);w.transformDirection(o.matrixWorld);v.toArray(pos,i*3);w.toArray(nor,i*3);}
const need=!!o.material.map;const U=new Float32Array(need?n*2:0);if(need)for(let i=0;i<n;i++){U[i*2]=uv.getX(i);U[i*2+1]=uv.getY(i);}
out.list.push({name:o.name,mat:o.material.name,pos:b(pos),nor:b(nor),uv:need?b(U):'',idx:b(new Uint32Array(g.index.array))});});return out;}'''
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
  pg=b.new_page(viewport={'width':540,'height':960});pg.goto('http://localhost:8795/scene_27.html?timing=timing_27.json&ep=57&ss=1&palm=-0.27,1.07,0.44');pg.wait_for_function('window.ready===true',timeout=60000)
  pg.evaluate('renderFrame(33)' if 0 else 'renderFrame(8.6)');r=pg.evaluate(JS)
finally:s.terminate()
hand=np.array(r['hand']);out={'head':None,'m':[]};tot=0
D=lambda s,t:np.frombuffer(base64.b64decode(s),t)
for l in r['list']:
    if l['name'].startswith(('Sole','Shoe','Ankle')):continue
    p=D(l['pos'],'<f4').reshape(-1,3).astype(float)-hand;n=D(l['nor'],'<f4').reshape(-1,3);idx=D(l['idx'],'<u4').reshape(-1,3);uv=D(l['uv'],'<f4').reshape(-1,2) if l['uv'] else None
    if l['name']=='Pants':
        y=p[:,1]+hand[1];keep=(y[idx]>0.62).any(1);idx=idx[keep]
    u,inv=np.unique(idx,return_inverse=True);p=p[u];n=n[u];idx=inv.reshape(-1,3);uv=uv[u] if uv is not None else None
    c=(p.max(0)+p.min(0))/2;s=(p.max(0)-p.min(0)).max()/2
    e=lambda a,t:base64.b64encode(a.astype(t).tobytes()).decode()
    o={'n':l['name'],'t':l['mat'],'s':round(float(s),6),'c':[round(float(x),6) for x in c],'p':e(np.round((p-c)/s*32767),'<i2'),'q':e(np.round(n*127),'i1'),'i':e(idx,'<u2')}
    if uv is not None:
        lo=uv.min(0);sp=np.maximum(uv.max(0)-lo,1e-6);o['u']=e(np.round((uv-lo)/sp*65535),'<u2');o['uo']=[float(x) for x in (*lo.round(5),*sp.round(5))]
    out['m'].append(o);tot+=len(p);print(l['name'],l['mat'],len(p),len(idx),p.min(0).round(2),p.max(0).round(2))
print(hand,tot);json.dump(out,open('/home/user/whatif-videos/rasengan-science/source/hero.json','w'),separators=(',',':'))
