# slim_arm.py IN.glb OUT.glb : forearm of the character file in proportion to the hand (asked by Yoni, 2026-12-28).
# Vertices of Arm_L / Arm_R are drawn in towards the bone line: strongest at the forearm belly, nothing at the hand.
import sys,json,struct,numpy as np
d=bytearray(open(sys.argv[1],'rb').read());n=struct.unpack('<I',d[12:16])[0];j=json.loads(d[20:20+n]);o=28+n
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def view(i,t,c):
    a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];return np.frombuffer(d,t,a['count']*c,o+v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,c),a
for m in j['nodes']:
    if not m.get('name','').startswith('Arm'):continue
    for pr in j['meshes'][m['mesh']]['primitives']:
        P,a=view(pr['attributes']['POSITION'],'<f4',3);N,_=view(pr['attributes']['NORMAL'],'<f4',3);ia=j['accessors'][pr['indices']];I,_=view(pr['indices'],{5123:'<u2',5125:'<u4'}[ia['componentType']],1);I=I.reshape(-1,3);y=P[:,1].astype(float)
        ys=np.arange(.86,1.26,.02);cen=[]
        for h in ys:
            q=P[abs(y-h)<.014];cen.append((q.min(0)+q.max(0))/2)
        cen=np.array(cen);c=lambda k:np.interp(y,ys,cen[:,k])
        k=1-.17*sm(.89,1.00,y)*(1-sm(1.10,1.24,y))-.05*sm(.865,.90,y)*(1-sm(.93,1.0,y))-.03*sm(.98,1.02,y)*(1-sm(1.05,1.10,y))
        for q in (0,2):P[:,q]=c(q)+(P[:,q]-c(q))*k
        u,inv=np.unique(P.round(6),axis=0,return_inverse=True);inv=inv.ravel();t=P[I].astype(float);fn=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);s=np.zeros((len(u),3))
        for e in range(3):np.add.at(s,inv[I[:,e]],fn)
        s/=np.maximum(np.linalg.norm(s,axis=1,keepdims=True),1e-12);w=sm(.86,.88,y)[:,None];r=N*(1-w)+s[inv]*w;N[:]=r/np.maximum(np.linalg.norm(r,axis=1,keepdims=True),1e-9)
        a['min']=[float(x) for x in P.min(0)];a['max']=[float(x) for x in P.max(0)];print(m['name'],[(round(h,2),round(float(np.ptp(P[abs(y-h)<.012][:,2]))*100,1)) for h in np.arange(.88,1.25,.03)])
b=json.dumps(j,separators=(',',':')).encode();b+=b' '*(-len(b)%4);body=bytes(d[20+n:]);out=b'glTF'+struct.pack('<II',2,20+len(b)+len(body))+struct.pack('<I',len(b))+b'JSON'+b+body;open(sys.argv[2],'wb').write(out)
