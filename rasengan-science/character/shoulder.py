# shoulder.py IN.glb OUT.glb : narrower, sloping shoulders (asked by Yoni, 2026-12-28: "not like a robot"). Arms, bones and both clips move in with them.
import sys,json,struct,numpy as np
D=float(sys.argv[3]) if len(sys.argv)>3 else .022; SL=float(sys.argv[4]) if len(sys.argv)>4 else .026; CH=float(sys.argv[5]) if len(sys.argv)>5 else 0      # CH: ribs under the arms wider on each side (m), waist unchanged
d=bytearray(open(sys.argv[1],'rb').read());n=struct.unpack('<I',d[12:16])[0];j=json.loads(d[20:20+n]);T={5126:'<f4',5123:'<u2',5125:'<u4',5121:'u1'};C={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def view(i):
    a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];return np.frombuffer(d,T[a['componentType']],a['count']*C[a['type']],28+n+v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,C[a['type']])
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
nodes=j['nodes'];par={c:i for i,x in enumerate(nodes) for c in x.get('children',[])};nm=lambda i:nodes[i].get('name','')
def loc(i):
    x=nodes[i];M=np.eye(4);q=x.get('rotation',[0,0,0,1]);a,b,c,w=q;R=np.array([[1-2*(b*b+c*c),2*(a*b-c*w),2*(a*c+b*w)],[2*(a*b+c*w),1-2*(a*a+c*c),2*(b*c-a*w)],[2*(a*c-b*w),2*(b*c+a*w),1-2*(a*a+b*b)]]);M[:3,:3]=R*np.array(x.get('scale',[1,1,1]));M[:3,3]=x.get('translation',[0,0,0]);return M
def world(i): return world(par[i])@loc(i) if i in par else loc(i)
drop=SL*.45
for m in nodes:
    if 'mesh' not in m or 'skin' not in m or not m.get('name','').startswith(('Shirt','Arm')):continue
    for pr in j['meshes'][m['mesh']]['primitives']:
        A=pr['attributes'];P=view(A['POSITION']);N=view(A['NORMAL']);J=view(A['JOINTS_0']);W=view(A['WEIGHTS_0']).astype(float);jt=[nm(k) for k in j['skins'][m['skin']]['joints']];arm=np.isin(J,[k for k,x in enumerate(jt) if x.endswith(('UpperArm','LowerArm','Hand'))]) if not m['name'].startswith('Arm') else np.ones(J.shape,bool)
        w=(W*arm).sum(1);o=P.astype(float).copy();s=np.sign(o[:,0]);ax=abs(o[:,0]);y=o[:,1];cloth=m['name'].startswith('Shirt')
        if cloth:
            top=sm(1.27,1.40,y);cap=sm(.070,.185,ax)*top;cx=.176+(1.26-y)*.30;k=1-.05*w;g=w+(1-w)*sm(.070,.132,ax)*sm(1.10,1.24,y)*(1-sm(1.36,1.42,y));k=1-.05*g*sm(.14,.17,ax);De=.022+(D-.022)*np.maximum(np.maximum(sm(.088,.135,ax),1-sm(1.33,1.385,y)),w);ax2=cx+(ax-cx)*k-De*g*(1+.55*top*sm(.13,.20,ax));y2=y-SL*cap-drop*g*(1-cap*.55);z2=o[:,2]*(1-.05*w*top);ax2=ax2+CH*(1-w)*sm(.045,.105,ax)*sm(1.09,1.20,y)*(1-sm(1.27,1.36,y))      # g: the side of the chest moves along, so the armpit does not fold. De: the collar keeps its place whatever the shoulders do
        else: ax2=ax-D;y2=y-drop;z2=o[:,2]
        P[:,0]=s*ax2;P[:,1]=y2;P[:,2]=z2
        if cloth:
            I=view(pr['indices']).reshape(-1,3);u,inv=np.unique(o.round(6),axis=0,return_inverse=True);inv=inv.ravel()
            def vn(Q):
                t=Q[I];f=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);r=np.zeros((len(u),3))
                for e in range(3):np.add.at(r,inv[I[:,e]],f)
                return (r/np.maximum(np.linalg.norm(r,axis=1,keepdims=True),1e-12))[inv]
            r=N+vn(P.astype(float))-vn(o);N[:]=r/np.maximum(np.linalg.norm(r,axis=1,keepdims=True),1e-9)      # keeps the fine seams of the old normals
            q=(abs(P[:,1]-1.35)<.01);print(m['name'],'half width at 1.35 m:',round(float(abs(P[q,0]).max()),3) if q.any() else '-','all',round(float(abs(P[:,0]).max()),3))
        a=j['accessors'][A['POSITION']];a['min']=[float(x) for x in P.min(0)];a['max']=[float(x) for x in P.max(0)]
sh={'Left':np.array([-D,-drop,0]),'Right':np.array([D,-drop,0])};up={}
for i,x in enumerate(nodes):
    if nm(i) in('LeftUpperArm','RightUpperArm'):up[i]=np.linalg.inv(world(par[i])[:3,:3])@sh[nm(i)[:-8]]
done=set()
for a in j['animations']:
    for c in a['channels']:
        if c['target']['path']=='translation' and c['target']['node'] in up:
            k=a['samplers'][c['sampler']]['output']
            if k not in done: done.add(k);v=view(k);v[:]=v+up[c['target']['node']]
for i,v in up.items(): nodes[i]['translation']=[float(q) for q in np.array(nodes[i]['translation'])+v]
done=set()
for s in j['skins']:
    k=s['inverseBindMatrices']
    if k in done: continue
    done.add(k);M=view(k)
    for e,b in enumerate(s['joints']):
        for f in sh:
            if nm(b) in(f+'UpperArm',f+'LowerArm',f+'Hand'): m4=M[e].reshape(4,4).T.astype(float);t=np.eye(4);t[:3,3]=-sh[f];M[e]=(m4@t).T.reshape(16)
b=json.dumps(j,separators=(',',':')).encode();b+=b' '*(-len(b)%4);body=bytes(d[20+n:]);open(sys.argv[2],'wb').write(b'glTF'+struct.pack('<II',2,20+len(b)+len(body))+struct.pack('<I',len(b))+b'JSON'+b+body)
