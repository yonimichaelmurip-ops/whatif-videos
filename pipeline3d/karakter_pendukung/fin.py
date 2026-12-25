import json,subprocess
L=[];bg={'prof':'#6f8b96','raya':'#7f9a9a','kiko':'#7c93a8'}
for n,H,hy in(('prof',1.76,1.565),('raya',1.76,1.545),('kiko',1.33,1.12)):
    c=dict(bg=bg[n],env=.6,ki=3.3,exp=1.05)
    s=H/1.76
    L.append(dict(c,out=f'f_{n}_a.jpg',w=2400,h=1500,items=[dict(f=n+'.glb',x=-.95*s),dict(f=n+'.glb',x=0,ry=.75),dict(f=n+'.glb',x=.95*s,ry=3.14)],cam=[0,1.05*s,5*s],tgt=[0,.90*s,0],fov=23.5))
    L.append(dict(c,out=f'f_{n}_b.jpg',w=2400,h=1300,items=[dict(f=n+'.glb',x=-.24,ry=.12),dict(f=n+'.glb',x=.24,ry=.85)],cam=[0,hy+.02,2.2],tgt=[0,hy-.03,0],fov=14.5))
L.append(dict(out='f_group.jpg',w=2400,h=1500,bg='#6d8894',env=.55,ki=3.3,exp=1.05,items=[dict(f='prof.glb',x=-1.02,z=-.12,ry=.22),dict(f='gi.glb',x=-.32,ry=.08),dict(f='kiko.glb',x=.30,z=.28,ry=-.1),dict(f='raya.glb',x=.98,z=-.1,ry=-.3)],cam=[0,1.05,5.2],tgt=[0,.88,0],fov=22.5))
json.dump(L,open('fin.json','w'))
