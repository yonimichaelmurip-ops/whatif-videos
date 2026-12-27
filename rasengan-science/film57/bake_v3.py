# poses v2: elbows bend, wrist close to the body. Saves meshes + joints + head transform
import subprocess,sys,time,json,base64,re
import numpy as np
from playwright.sync_api import sync_playwright
src=open('/home/user/whatif-videos/rasengan-science/film57/bake_poses.py').read()
JS=re.search(r"JS='''(.*?)'''",src,re.S).group(1)
h=open('/tmp/fx/web/scene_27.html').read()
a="function holdL(k,T,f=V3(0.25,0.05,1)){armIK(HERO,'Left',HERO.localToWorld(T.clone()),V3(0.7,-1,-0.25)";assert a in h
h=h.replace(a,"function holdL(k,T,f=V3(0.25,0.05,1)){armIK(HERO,'Left',HERO.localToWorld(T.clone()),V3(0.7,-1,-0.25)")
open('/tmp/fx/web/bake_27.html','w').write(h)
JT='''()=>{const {HERO,THREE}=window._X;const o={};for(const n of ['LeftUpperArm','LeftLowerArm','LeftHand','RightUpperArm','RightLowerArm','RightHand'])o[n]=HERO.getObjectByName(n).getWorldPosition(new THREE.Vector3()).toArray();const h=HERO.getObjectByName('Head');let b=null;HERO.traverse(m=>{if(m.isSkinnedMesh&&m.name==='Head')b=m;if(m.isSkinnedMesh&&!b)b=m;});const i=b.skeleton.bones.findIndex(x=>x.name==='Head');let hb=b.skeleton.bones[i];o.head=new THREE.Matrix4().multiplyMatrices(hb.matrixWorld,b.skeleton.boneInverses[i]).multiply(b.bindMatrix).toArray();return o;}'''
s=subprocess.Popen([sys.executable,'-m','http.server','8795','-d','/tmp/fx/web'],stdout=-3,stderr=-3);time.sleep(1)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
  pg=b.new_page(viewport={'width':270,'height':480});pg.goto('http://localhost:8795/bake_27.html?timing=timing_27.json&ep=57&ss=1&palm='+sys.argv[1]+'&palml='+sys.argv[2]);pg.wait_for_function('window.ready===true',timeout=60000)
  pg.set_default_timeout(60000);r={}
  for k,t,turn in (('A',8.6,1),('B',14.6,1),('B2',15.6,1),('C',32.8,0)):
   pg.evaluate(f'renderFrame({t})');r[k]=pg.evaluate(JS,turn);r[k]['j']=pg.evaluate(JT);print(k,{a:np.round(v,3).tolist() for a,v in r[k]['j'].items() if a!='head'},flush=True)
finally:s.terminate()
D=lambda s,t:np.frombuffer(base64.b64decode(s),t)
e=lambda a,t:base64.b64encode(a.astype(t).tobytes()).decode()
sub={};out={'j':{},'idx':{}}
for k in r:
  hand=np.array(r[k]['hand']);m={}
  for l in r[k]['list']:
    if l['name'].startswith(('Sole','Shoe','Ankle','Arm')):continue
    p=D(l['pos'],'<f4').reshape(-1,3).astype(float)-hand;n=D(l['nor'],'<f4').reshape(-1,3);idx=D(l['idx'],'<u4').reshape(-1,3)
    if k=='A':
      if l['name']=='Pants':
        y=p[:,1]+hand[1];idx=idx[(y[idx]>0.62).any(1)]
      sub[l['name']]=np.unique(idx)
    u=sub[l['name']];m[l['name']]=[e(p[u],'<f4'),e(np.round(n[u]*127),'i1')]
  out[k]=m;out['j'][k]={a:v for a,v in r[k]['j'].items()};out['j'][k]['hand']=hand.tolist()
json.dump(out,open('/tmp/fx/poses_v3.json','w'))
