from head import *
import pickle,time
from multiprocessing import Pool
def joints(hc=(0,1.60,.01),sx=0,k=1.0,legx=0):
    """gi skeleton; sx widens shoulders, k scales body height"""
    J=dict(Hips=((0,.996,.007),(0,1.086,.011)),Spine=((0,1.086,.011),(0,1.199,.007)),Chest=((0,1.199,.007),(0,1.355,-.003)),Neck=((0,1.385,-.005),(0,1.471,0)),Head=((0,1.471,0),(0,1.557,0)))
    for s,n in((1,'Left'),(-1,'Right')):
        q=lambda x,y,z:(s*x,y,z)
        J[n+'Shoulder']=(q(.023,1.353,-.002),q(.109+sx,1.331,0));J[n+'UpperArm']=(q(.109+sx,1.331,0),q(.177+sx,1.109,-.007));J[n+'LowerArm']=(q(.177+sx,1.109,-.007),q(.222+sx,.869,.016));J[n+'Hand']=(q(.222+sx,.869,.016),q(.246+sx,.626,.04))
        J[n+'UpperLeg']=(q(.104,.962,.005),q(.131,.543,.011));J[n+'LowerLeg']=(q(.131,.543,.011),q(.143,.136,-.011));J[n+'Foot']=(q(.143,.136,-.011),q(.193,-.166,.259))
    return {n:(tuple(np.array(a)*k),tuple(np.array(b)*k)) for n,(a,b) in J.items()}
ARM=['LeftShoulder','LeftUpperArm','LeftLowerArm','LeftHand','RightShoulder','RightUpperArm','RightLowerArm','RightHand']
TOR=['Hips','Spine','Chest'];LEG=['Hips','LeftUpperLeg','LeftLowerLeg','RightUpperLeg','RightLowerLeg']
def frame(x,y,z,a,b):
    a=np.array(a,f);b=np.array(b,f);v=b-a;L=np.linalg.norm(v);v/=L;t=((x-a[0])*v[0]+(y-a[1])*v[1]+(z-a[2])*v[2])/L
    ux=np.cross(v,[0,0,1]);ux/=np.linalg.norm(ux);uz=np.cross(ux,v);px,py,pz=x-a[0],y-a[1],z-a[2]
    return t.astype(f),np.arctan2(px*uz[0]+py*uz[1]+pz*uz[2],px*ux[0]+py*ux[1]+pz*ux[2]).astype(f),L
def sleeve(x,y,z,J,r,amp=.006,cuff=1.0,fr=1.0,cut=None):
    X=np.abs(x);a,b=J['LeftUpperArm'];c=J['LeftLowerArm'][1]
    a=(a[0]-.012,a[1]-.006,a[2]);e=np.array(c)+(np.array(c)-np.array(b))*.3
    d=smin(cap(X,y,z,a,b,r[0],r[1]),cap(X,y,z,b,tuple(e),r[1],r[2]),.02)
    t1,g1,_=frame(X,y,z,a,b);t2,g2,L=frame(X,y,z,b,c);n=noise(x,y,z,14.)
    m=gauss(t1-1.0,.38)+.55*gauss(t2-.95*cuff,.16)
    w=ridge(fr*(t1*17+1.3*np.cos(g1-1.0))+n*2.2)*m+.5*ridge(fr*t1*9-1.6*np.cos(g1+.6)+n*2)*np.clip(1-m,0,1)*.8
    d=d-amp*w
    if cut:d=np.maximum(d,(t2-cut-.05)*.24)
    return d,t2
def trousers(x,y,z,J,hip,r,amp=.007,crease=0,top=1.02,k=1.,stack=1.):
    X=np.abs(x);a,b=J['LeftUpperLeg'];c=J['LeftLowerLeg'][1];a=(a[0]*.86,a[1],a[2])
    d=smin(cap(X,y,z,a,b,r[0],r[1]),cap(X,y,z,b,(c[0],c[1]-.14*k,c[2]+.004),r[1],r[2]),.03)
    d=smin(d,rings(x,y,z,hip,2.2),.035)
    n=noise(x,y,z,9./k);g=np.arctan2(z-c[2],X-c[0]);yy=y/k
    m=.8*gauss(yy-.55,.09)+stack*1.1*gauss(yy-.13,.07)+.7*gauss(yy-.86,.07)*(z>0)
    d=d-amp*ridge(yy*46+1.5*np.cos(g+.7)+n*2.6)*m-amp*.5*n*np.clip(1-m,0,1)
    if crease:d=d-crease*gauss(X-np.interp(y,[c[1],b[1],a[1]],[c[0],b[0],a[0]]),.005)*np.clip(z/.03,0,1)*(yy<.85)
    return smax(d,y-top,.004)
def shoe(x,y,z,c,L=.25,w=.046,boot=0,k=1.,lg=(-.002,.040)):
    """returns upper, sole. c=(x,z) heel centre"""
    X=np.abs(x)-c[0];Z=z-c[1];a,b=.0,L-w*1.15
    pl=ln(X-.006*np.clip(Z/L,0,1),0*X,Z-np.clip(Z,a,b));wd=w*np.interp(Z,[-.04,.03,.11,.19],[.80,.78,1.0,.92]) if k==1 else w*np.interp(Z/k,[-.04,.03,.11,.19],[.84,.82,1.0,.95])
    d2=pl-wd;h=.026*k;sole=smax(d2-.004*k,np.abs(y-h/2)-h/2,.004*k)
    sole=smax(sole,-(np.minimum(np.abs(y-h*.55)-.0012*k,0)*0+np.abs(y-h*.60)-.0011*k+np.abs(d2-.004*k)*.4),.001) if 1 else sole
    top=np.interp(Z/k,[-.05,.0,.05,.09,.14,.2,.24],[.095,.10,.092,.074,.058,.048,.036]).astype(f)*k
    up=smax(d2+.0+np.clip(y-h,0,1)*.18,y-top,.03*k)*.85;up=smax(up,h*.8-y,.003)
    if boot:
        s=cap(X,y,Z,(0,.06*k,.012),(lg[0],boot,lg[1]),w*1.0,w*1.28);s=smax(s,y-boot,.006);up=smin(up,s,.03*k)
    return up,sole
def raise_(d,r,h,e=.0022):
    '''conforming patch of thickness h where region field r<0, soft edge'''
    return d-h*np.clip(.5-r/e/2,0,1)
def opencut(d,dt,t,y,th,cut):
    a=shell(d,th);b=np.maximum(shell(dt,th),(cut-.035-t)*.24);return np.where(y<1.15,np.minimum(np.maximum(a,(t-cut)*.24),b),a)
def shell(d,th):return np.maximum(d,-(d+th))
HL=([-.13,-.06,-.02,.012,.03,.06,.1],[-.062,-.052,-.018,.014,.05,.078,.088])
SK=(np.array([0,.038,-.012]),np.array([.083,.092,.099]))
def haircap(P,HL=HL,off=.006):
    H=head_fn(P)
    def fn(x,y,z):
        d=ell(x,y,z,SK[0],SK[1]+off);return smax(d,(np.interp(z,*HL).astype(f)+.004*noise(x,y,z,60)-y)*.7,.008)
    return fn
def roots(n,HL=HL,off=.004,drop=0):
    i=np.arange(n)+.5;ph=np.arccos(1-2*i/n);th=np.pi*(1+5**.5)*i
    q=np.stack([np.cos(th)*np.sin(ph),np.cos(ph),np.sin(th)*np.sin(ph)],1);p=SK[0]+q*(SK[1]+off)
    return p[p[:,1]>np.interp(p[:,2],*HL)+drop]
class Char:
    def __init__(s,name,J,hs,hc):s.name=name;s.J=J;s.hs=hs;s.hc=np.array(hc,f);s.parts=[];s.jobs=[];s.mats={};s.sc=np.ones(3,f)
    def add(s,n,g,m,b=None,**k):  # tube tuple in head space -> world
        v,t,uv,tt=g;head=k.pop('head',True);v=v*s.hs+s.hc if head else v
        root=k.pop('root',None);sh=None if root is None else root+(1-root)*np.clip(tt/.55,0,1)**.8
        s.parts.append(dict(n=n,v=v.astype(f),t=t,uv=uv,m=m,b=b or ['Head'],sh=sh,noflip=1,**k))
    def sdf(s,n,fn,lo,hi,h,m,b,**k):s.jobs.append((n,fn,lo,hi,h,m,b,k))
    def head(s,P,fc,ic,h=.0016,dec=.5,browkw={},lashw=1.,rs=np.random.RandomState(1)):
        s.sdf('Head',head_fn(P),(-.13,-.24,-.13),(.13,.15,.14),h,'face',['Neck','Head'],proj='face',dec=dec,head=1)
        for q in(1,-1):
            s.add('Eye',eye_mesh(P,q),'eye',noao=0);s.add('Lash',lash(P,q,lashw),'lash')
            if browkw is not None:s.add('Brow',brow(P,q,rs,**browkw),'brow',noao=1)
        tex.face(s.name+'_face.jpg',P,**fc);tex.iris(s.name+'_iris.png',*ic)
        sk=fc['skin'];s.mats.update(face=dict(t=s.name+'_face.jpg',n='skin_n.png',ns=.1,r=.55,ao=(.50,.27,.22)),skin=dict(c=sk,n='skin_n.png',ns=.35,r=.55,ao=(.50,.27,.22)),eye=dict(t=s.name+'_iris.png',r=.07,ao=(.35,.25,.25)),lash=dict(c=(.09,.06,.055),r=.6))
    def sleeves(s,fn,m,lo=.72,h=.0028,**k):
        for q,n in((1,'Left'),(-1,'Right')):
            a,b=sorted((q*.02,q*.36));s.sdf('Sleeve_'+n[0],(lambda x,y,z,q=q:np.where(x*q>.02,fn(x,y,z),.05).astype(f)),(a,lo,-.16),(b,1.45,.16),h,m,[n+'Shoulder',n+'UpperArm',n+'LowerArm'],dec=.24,wk=.02,**k)
    def arms(s,sx,k=1.,grow=0):
        a=np.load('arm.npz');v=a['v'];
        for q in(1,-1):
            w=v.copy();w[:,0]+=sx;w[:,0]*=q;w=w*s.sc;s.parts.append(dict(n='Arm',v=w,t=a['t'],m='skin',us=6,b=[('Left' if q>0 else 'Right')+z for z in('UpperArm','LowerArm','Hand')]))
    def save(s,poses):
        global _J;_J=s.jobs;t=time.time()
        with Pool(4) as p:R=p.map(run,range(len(s.jobs)),chunksize=1)
        for (n,fn,lo,hi,h,m,b,k),(v,t_) in zip(s.jobs,R):
            if k.pop('head',0):v=v*s.hs+s.hc
            else:v=v*s.sc
            print(n,len(v),end='; ');s.parts.append(dict(n=n,v=v.astype(f),t=t_,m=m,b=b,**k))
        print('mesh',round(time.time()-t,1))
        pickle.dump(dict(parts=s.parts,joints={n:(tuple(np.array(a)*s.sc),tuple(np.array(b)*s.sc)) for n,(a,b) in s.J.items()},hs=s.hs,headc=s.hc,mats=s.mats,poses=poses),open(f'out/{s.name}.pkl','wb'))
def run(i):n,fn,lo,hi,h,*_=_J[i];return mesh(fn,lo,hi,h)
import tex
def circle(c,r,w,n=40,ry=None):
    a=np.linspace(0,2*np.pi,n+1);ry=ry or r;P=np.stack([c[0]+r*np.cos(a),c[1]+ry*np.sin(a),np.full(n+1,c[2])],1);return tube(P,np.full(n+1,w),np.full(n+1,w),8,np.tile([0,0,1.],(n+1,1)))
def wire(P,w,up=(0,0,1.),n=24,flat=1.):
    from scipy.interpolate import CubicSpline
    P=np.array(P,float);s=CubicSpline(np.linspace(0,1,len(P)),P)(np.linspace(0,1,n));return tube(s,np.full(n,w),np.full(n,w*flat),8,np.tile(up,(n,1)))
