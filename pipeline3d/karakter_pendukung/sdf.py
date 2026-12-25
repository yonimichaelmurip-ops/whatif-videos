import numpy as np
from skimage.measure import marching_cubes
f=np.float32;MARG=.03
def ln(x,y,z):return np.sqrt(x*x+y*y+z*z)
def smin(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def smax(a,b,k):return -smin(-a,-b,k)
def ell(x,y,z,c,r):
    a,b,d=(x-c[0])/r[0],(y-c[1])/r[1],(z-c[2])/r[2]
    k0=np.sqrt(a*a+b*b+d*d)+1e-6;k1=np.sqrt((a/r[0])**2+(b/r[1])**2+(d/r[2])**2)+1e-6
    return k0*(k0-1)/k1
def sph(x,y,z,c,r):return ln(x-c[0],y-c[1],z-c[2])-r
def seg(x,y,z,a,b):
    a=np.array(a,f);b=np.array(b,f);v=b-a
    t=((x-a[0])*v[0]+(y-a[1])*v[1]+(z-a[2])*v[2])/v.dot(v);tc=np.clip(t,0,1)
    return ln(x-a[0]-v[0]*tc,y-a[1]-v[1]*tc,z-a[2]-v[2]*tc),t
def cap(x,y,z,a,b,ra,rb=None):
    d,t=seg(x,y,z,a,b);rb=ra if rb is None else rb
    return d-(ra+(rb-ra)*np.clip(t,0,1))
def box(x,y,z,c,h,r=0):
    a,b,d=np.abs(x-c[0])-h[0]+r,np.abs(y-c[1])-h[1]+r,np.abs(z-c[2])-h[2]+r
    return ln(np.maximum(a,0),np.maximum(b,0),np.maximum(d,0))+np.minimum(np.maximum(a,np.maximum(b,d)),0)-r
def rect(x,y,c,h,r=0):
    a,b=np.abs(x-c[0])-h[0]+r,np.abs(y-c[1])-h[1]+r
    return np.sqrt(np.maximum(a,0)**2+np.maximum(b,0)**2)+np.minimum(np.maximum(a,b),0)-r
def poly(x,y,P):
    d=np.full_like(x,1e9);s=np.ones_like(x);n=len(P)
    for i in range(n):
        ax,ay=P[i];bx,by=P[i-1];ex,ey=bx-ax,by-ay;wx,wy=x-ax,y-ay
        t=np.clip((wx*ex+wy*ey)/(ex*ex+ey*ey),0,1);d=np.minimum(d,(wx-ex*t)**2+(wy-ey*t)**2)
        c=np.stack([y>=ay,y<by,ex*wy>ey*wx]);s=np.where(c.all(0)|(~c).all(0),-s,s)
    return s*np.sqrt(d)
def rings(x,y,z,R,p=2.0):
    """R rows: y,rx,rz,cz  (sorted ascending y); superellipse exponent p"""
    R=np.array(R,f);yy=np.linspace(R[0,0],R[-1,0],400);from scipy.interpolate import PchipInterpolator as PC;rx,rz,cz=[np.interp(y,yy,PC(R[:,0],R[:,i])(yy)) for i in(1,2,3)]
    q=(np.abs(x/rx)**p+np.abs((z-cz)/rz)**p)**(1/p)
    d=(q-1)*np.minimum(rx,rz);return smax(d,np.maximum(R[0,0]-y,y-R[-1,0]),.02).astype(f)
_r=np.random.RandomState(7).rand(32,32,32).astype(f)*2-1
def noise(x,y,z,s):
    x,y,z=x*s+100,y*s+100,z*s+100
    i,j,k=np.floor(x).astype(int),np.floor(y).astype(int),np.floor(z).astype(int);u,v,w=x-i,y-j,z-k
    u,v,w=[a*a*(3-2*a) for a in (u,v,w)];o=0
    for a in (0,1):
        for b in (0,1):
            for c in (0,1):o=o+_r[(i+a)&31,(j+b)&31,(k+c)&31]*(u if a else 1-u)*(v if b else 1-v)*(w if c else 1-w)
    return o.astype(f)
def ridge(ph):  # soft cloth fold, crests rounded and valleys narrow
    s=np.sin(ph);return np.sqrt(s*s+.06)-.55
def gauss(a,s):return np.exp(-(a/s)**2)
def mesh(fn,lo,hi,h,B=8):
    lo=np.array(lo,f);hi=np.array(hi,f);n=(np.ceil((hi-lo)/h/B).astype(int))
    c=np.stack(np.meshgrid(*[np.arange(k) for k in n],indexing='ij'),-1).reshape(-1,3)
    p=lo+(c*B+B/2-.5)*h;d=np.asarray(fn(*p.T.astype(f)),f)
    V=np.repeat(np.repeat(np.repeat(d.reshape(n),B,0),B,1),B,2).astype(f)
    act=c[np.abs(d)<B*h*.87*1.7+MARG]
    o=np.stack(np.meshgrid(*[np.arange(B)]*3,indexing='ij'),-1).reshape(-1,3)
    for s in range(0,len(act),800):
        a=act[s:s+800];q=(a[:,None]*B+o[None]).reshape(-1,3);pp=(lo+q*h).astype(f)
        V[q[:,0],q[:,1],q[:,2]]=fn(*pp.T)
    V[0]=V[-1]=1;V[:,0]=V[:,-1]=1;V[:,:,0]=V[:,:,-1]=1
    v,t,_,_=marching_cubes(V,0);return (v*h+lo).astype(f),t[:,::-1].astype(np.int32)
def tube(P,W,TH,seg=10,up=None,groove=0,twist=0):
    """flattened tapered lock. P (n,3) path, W half widths, TH half thickness, up: outward normals (n,3)"""
    P=np.array(P,float);n=len(P);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
    U=np.array(up,float);U=U-(U*T).sum(1)[:,None]*T;U/=np.linalg.norm(U,axis=1)[:,None]+1e-9;S=np.cross(T,U)
    a=np.linspace(0,2*np.pi,seg,endpoint=False);v=[];uv=[]
    for i in range(n):
        g=1+groove*np.cos(a*5+twist)
        v.append(P[i]+S[i]*(np.cos(a)*W[i]*g)[:,None]+U[i]*(np.sin(a)*TH[i]*g)[:,None])
    v=np.concatenate(v);F=[]
    for i in range(n-1):
        for j in range(seg):
            k=(j+1)%seg;A,B_,C,D=i*seg+j,i*seg+k,(i+1)*seg+k,(i+1)*seg+j;F+=[[A,B_,C],[A,C,D]]
    F+=[[0,j+1,j] for j in range(1,seg-1)];e=(n-1)*seg;F+=[[e,e+j,e+j+1] for j in range(1,seg-1)]
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    uv=np.stack([np.tile(np.abs(a/np.pi-1),n),np.repeat(L*4,seg)],1);t=np.repeat(np.linspace(0,1,n),seg)
    return v.astype(f),np.array(F,np.int32),uv.astype(f),t.astype(f)
def join(L):
    v=[];t=[];u=[];q=[];o=0
    for a,b,c,d in L:v.append(a);t.append(b+o);u.append(c);q.append(d);o+=len(a)
    return np.concatenate(v),np.concatenate(t),np.concatenate(u),np.concatenate(q)
