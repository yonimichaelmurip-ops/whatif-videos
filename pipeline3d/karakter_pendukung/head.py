from sdf import *
D=dict(ew=.0205,eu=.0115,el=.0085,tilt=.10,ex=.0335,ey=.004,er=.0245,ez=.0545,jaw=.022,jw=.050,chin=-.090,cz=.052,cheek=.024,
 nose=1.0,nl=0,nw=1.0,mw=.0235,smile=.0035,my=-.0575,lip=1.0,neck=.043,face=.067,wr=0,open=0)
def eyecurve(u,P,up):
    b=np.clip(1-u*u,0,1)
    return (P['eu']*b**.55 if up else -P['el']*b**.75)+P['tilt']*u*P['ew']
def lids(x,y,P):
    u=(np.abs(x)-P['ex'])/P['ew'];uu=np.clip(u,-1,1);v=y-P['ey']
    return np.maximum(np.maximum(v-eyecurve(uu,P,1),eyecurve(uu,P,0)-v),(np.abs(u)-1)*P['ew'])
def lipy(x,P):return P['my']+P['smile']*(np.abs(x)/P['mw'])**2
def head_fn(P):
    def fn(x,y,z):
        X=np.abs(x)
        d=ell(x,y,z,(0,.038,-.012),(.083,.092,.099))
        d=smin(d,ell(x,y,z,(0,-.022,.018),(P['face'],.082,.066)),.03)
        j=np.minimum(cap(X,y,z,(P['jw'],-.045,-.002),(.012,P['chin']+.004,P['cz']-.006),P['jaw'],P['jaw']*.95),sph(x,y,z,(0,P['chin']+.006,P['cz']),P['jaw']*.95))
        d=smin(d,j,.03)
        d=smin(d,sph(X,y,z,(.036,-.028,.049),P['cheek']),.028)
        d=smin(d,cap(X,y,z,(.012,.026,.078),(.044,.028,.062),.006),.02)      # brow ridge
        d=smax(d,-sph(X,y,z,(P['ex'],P['ey'],.098),.021),.022)                # socket
        r=ln(X-P['ex'],y-P['ey'],z-P['ez'])
        lid=r-(P['er']+.0032)
        crease=gauss(r-(P['er']+.004),.004)*gauss(y-P['ey']-P['eu']-.0065,.0016)*.0012
        d=smin(d,lid,.007)+crease
        n=P['nose'];tip=(0,-.026+P['nl'],.098+.008*n)
        ns=cap(x,y,z,(0,.012,.081),tip,.0058*P['nw'],.0092*n)
        ns=smin(ns,sph(X,y,z,(.0088*n*P['nw'],-.0295+P['nl'],.0925+.003*n),.0066*n),.006)
        d=smin(d,ns,.011)
        d=smax(d,-sph(X,y,z,(.0052*n*P['nw'],-.0375+P['nl'],.0965+.004*n),.0026*n),.003)
        fr=np.clip((z-.03)/.03,0,1)
        u=x/P['mw'];b=np.clip(1-u*u,0,1);ly=lipy(x,P);L=P['lip']
        d=d-fr*.0045*gauss(x,.03)*gauss(y-P['my'],.02)
        up=.0068*L*b**.6*(1-.25*gauss(x,.004));lo=.0082*L*b**.55
        d=d-fr*b**.4*(.0030*L*gauss(y-ly-up*.5,up*.62+.0012)+.0040*L*gauss(y-ly+lo*.55,lo*.62+.0012))
        d=d+fr*(.0036*gauss(y-ly,.0011+.0004*L)*np.clip(1.12-np.abs(u),0,.25)*4+.0016*gauss(ln(X-P['mw'],y-ly-0,0),.004))
        d=d+fr*.0014*gauss(x,.0035)*gauss(y+.045,.006)
        if P['wr']:
            w=P['wr'];q=X-.017-(-.035-y)*.55
            d=d+fr*w*(.0030*gauss(q,.0028)*gauss(y+.042,.016)+.0011*gauss(np.sin((y+.006*np.cos(x*60))*430),.35)*gauss(y-.052,.014)*gauss(x,.04)
              +.0011*gauss(np.sin(np.arctan2(y-P['ey'],X-.052)*9),.3)*gauss(X-.063,.007)*gauss(y-P['ey'],.014)
              +.0018*gauss(r-(P['er']+.0085),.0022)*(y<P['ey']-.004)*gauss(X-P['ex'],.018))
        # ears
        e=ell(X*.97+(z+.012)*-.35,y+.12*(z+.012),z,(.0855,-.004,-.012),(.0095,.031,.0185))
        e=smax(e,-ell(X,y,z,(.0965,.000,-.007),(.009,.021,.0115)),.005)
        e=smin(e,ell(X,y,z,(.0885,-.006,.0025),(.005,.0075,.0045)),.004)
        if not P.get('noear'):d=smin(d,e,.007)
        d=smin(d,cap(x,y,z,(0,-.05,-.018),(0,-.17,-.024),P['neck'],P['neck']*1.06),.022)
        d=smin(d,ell(x,y,z,(0,-.215,-.018),(.085,.045,.05)),.045)
        # eye opening
        op=lids(x,y,P);op=np.maximum(op,P['ez']-.004-z);op=np.maximum(op,r-P['er']-.02)
        d=smax(d,-op,.0022);d=np.maximum(d,-(r-P['er']+.0015))
        return d
    return fn
def eye_mesh(P,s):
    n,m=40,64;v=[];uv=[]
    for i in range(n+1):
        t=i/n*2.2
        for j in range(m):
            a=j/m*2*np.pi;rr=P['er']*(1+.045*np.exp(-(t/.42)**4)*np.cos(min(t,1.5)))
            q=np.array([np.sin(t)*np.cos(a),np.sin(t)*np.sin(a),np.cos(t)]);v.append(q*rr+[s*P['ex'],P['ey'],P['ez']]);uv.append([.5+t/2.4*np.cos(a),.5+t/2.4*np.sin(a)])
    F=[]
    for i in range(n):
        for j in range(m):
            k=(j+1)%m;F+=[[i*m+j,(i+1)*m+j,(i+1)*m+k],[i*m+j,(i+1)*m+k,i*m+k]]
    return np.array(v,f),np.array(F,np.int32),np.clip(np.array(uv,f),0,1),np.zeros(len(v),f)
def lash(P,s,w=1.0):
    L=[];u=np.linspace(-.97,1.10,26);uc=np.clip(u,-1,1);x=P['ex']+u*P['ew'];y=P['ey']+eyecurve(uc,P,1)+np.clip(u-1,0,1)*.02+.0002
    c=np.array([P['ex'],P['ey'],P['ez']]);d=np.stack([x,y,np.zeros_like(x)],1)-c;R=P['er']+.0036
    z=P['ez']+np.sqrt(np.clip(R*R-d[:,0]**2-d[:,1]**2,1e-6,None));p=np.stack([x*s,y,z],1);N=np.stack([d[:,0]*s,d[:,1],z-P['ez']],1)
    e=np.sin(np.linspace(.15,2.9,26))**.6;L.append(tube(p,.0017*w*e,.0013*w*e,8,N))
    return join(L)
def brow(P,s,rs,n=26,th=1.0,lift=0,angle=0,ln_=.013):
    H=head_fn(P);L=[]
    def sz(x,y):
        z=np.full_like(x,.13)
        for _ in range(30):z=z-np.clip(H(x.astype(f),y.astype(f),z.astype(f)),-.004,.01)
        return z
    for i in range(n):
        for row in (0,1):
            t=(i+.5*row)/n;x=.0105+t*.041;y=P['ey']+.0245+lift+.0075*np.sin(t*2.3)+angle*(t-.5)+(row-.5)*.0030*th*(1-t*.6)+rs.randn()*.0004
            a=(1.0-1.25*t)+rs.randn()*.12;k=np.linspace(0,1,6);l=ln_*(.7+.4*np.sin(t*3))
            X=x+np.cos(a)*l*k;Y=y+np.sin(a)*l*k*.55;Z=sz(X,Y)+.0009+.0011*np.sin(k*3)
            w=.0017*th*np.sin(np.linspace(.6,3.05,6));L.append(tube(np.stack([X*s,Y,Z],1),w,w*.7,6,np.tile([0,.2,1],(6,1))))
    return join(L)
def locks(roots,flow,skull,rs,n=16):
    """roots: list of (p,dir,len,w,th,opts); flow(p,d,t)->target dir ; skull: (centre, radii) push-out ellipsoid"""
    L=[]
    for p,d,l,w,th,off in roots:
        p=np.array(p,float);d=np.array(d,float);st=l/(n-1);P=[p.copy()];N=[]
        for i in range(n):
            t=i/(n-1);c,r=skull;q=(p-c)/r;nn=q/r;nn/=np.linalg.norm(nn);N.append(nn)
            if i==n-1:break
            g=np.array(flow(p,d,t),float);d=d*.62+g*.38;d/=np.linalg.norm(d)+1e-9;p=p+d*st
            q=(p-c)/(np.array(r)+off*(1-.0*t));m=np.linalg.norm(q)
            if m<1:p=c+q/m*(np.array(r)+off)
            P.append(p.copy())
        t=np.linspace(0,1,n);W=w*np.clip(np.sin(np.pi*(.05+.95*t))**.8,0.03,1);L.append(tube(P,W,W*th,12,N,.07,rs.rand()*6))
    return join(L)
