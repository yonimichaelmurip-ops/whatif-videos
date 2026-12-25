from cloth import *
rs=np.random.RandomState(5);J=joints(sx=.024);C=Char('prof',J,1.04,(0,1.605,.018))
P=dict(D,nose=1.22,nw=1.2,nl=-.002,eu=.0095,el=.0070,tilt=-.10,ew=.0195,er=.0235,ez=.054,jaw=.025,jw=.053,face=.069,cheek=.026,mw=.022,lip=.75,smile=.004,wr=1.,neck=.044)
C.head(P,dict(skin=(.87,.66,.53),lip=(.74,.45,.39),blush=1.1,stub=(.70,.62,.57,.35)),((.30,.42,.40),(.12,.22,.24)),browkw=dict(n=24,th=1.75,lift=.001,ln_=.019),lashw=.7)
G=(.74,.745,.76)
C.mats.update(hair=dict(c=G,t='hair.png',n='hair_n.png',ns=.7,r=.5,ao=(.22,.21,.24)),beard=dict(c=(.86,.855,.85),t='hair.png',n='hair_n.png',ns=.7,r=.55,ao=(.30,.27,.27)),brow=dict(c=(.62,.61,.62),r=.7),
 coat=dict(c=(.84,.88,.92),t='heather.png',n='twill_n.png',ns=.45,r=.82,ao=(.20,.23,.30)),vest=dict(c=(.10,.38,.40),t='heather.png',n='knit_n.png',ns=.9,r=.9),shirt=dict(c=(.93,.90,.84),t='heather.png',n='canvas_n.png',ns=.3,r=.85,ao=(.3,.27,.25)),
 tie=dict(c=(.86,.55,.13),t='heather.png',n='twill_n.png',ns=.5,r=.6),pant=dict(c=(.33,.25,.21),t='worn.png',n='twill_n.png',ns=.6,r=.9),shoe=dict(c=(.30,.15,.08),t='worn.png',n='leather_n.png',ns=.5,r=.42),sole=dict(c=(.10,.07,.06),r=.8),
 gold=dict(c=(.80,.58,.28),m=1,r=.25),glass=dict(c=(.75,.9,.95),r=.03,a=.14),btn=dict(c=(.25,.28,.32),r=.35),pen=dict(c=(.75,.15,.12),r=.3),metal=dict(c=(.75,.76,.78),m=1,r=.25),lace=dict(c=(.13,.07,.05),r=.8))
# hair: swept back, thin on top, fuller sides
HLp=([-.13,-.06,-.02,.012,.028,.05,.1],[-.062,-.052,-.018,.016,.062,.098,.112])
C.sdf('HairCap',haircap(P,HLp,.0045),(-.11,-.09,-.13),(.11,.15,.1),.002,'hair',['Head'],dec=.4,head=1,us=20)
R=[]
for p in roots(420,HLp):
    x,y,z=p;side=np.clip((abs(x)-.03)/.05,0,1);top=1-side
    d=np.array([x*2,.45*top+.1,-1.]);l=.075+.03*rs.rand()+.02*side;R.append((p,d+rs.randn(3)*.16,l,.0095+rs.rand()*.004,.34,.004+.007*rs.rand()+.004*side))
def fl(p,d,t):
    s=np.sign(p[0]);sd=min(abs(p[0])/.08,1);return (s*.35*sd*(1+t),-.35-.75*sd*t if p[2]>-.05 else -.95,-1.+.65*(p[2]<-.06)+.25*t)
C.add('Hair',locks(R,fl,SK,rs,12),'hair',root=.62,dec=.6)
# beard + moustache
H=head_fn(P)
def surf(th,y):
    r=np.full(len(th),.14)
    for _ in range(40):r=r-np.clip(H((np.sin(th)*r).astype(f),y.astype(f),(np.cos(th)*r+.0).astype(f)),-.004,.01)
    return np.stack([np.sin(th)*r,y,np.cos(th)*r],1)
R=[];BS=(np.array([0,-.062,.012]),np.array([.062,.058,.074]))
n=330;th=(rs.rand(n)*2-1)*1.62;u=rs.rand(n)
lo=np.full(n,-.108);hi=np.interp(np.abs(th),[0,.22,.42,.75,1.2,1.62],[-.076,-.074,-.052,-.040,-.022,.012]);yy=hi+(lo-hi)*u*np.interp(np.abs(th),[0,1.,1.62],[1,.8,.5])
for p,a,q in zip(surf(th,yy),th,u):
    l=np.interp(abs(a),[0,.6,1.2,1.62],[.070,.058,.036,.026])*(.8+.4*rs.rand());R.append((p,(np.sin(a)*.6,-1,np.cos(a)*.75)+rs.randn(3)*.12,l,.0062+.003*rs.rand(),.42,.003+.006*rs.rand()))
C.add('Beard',locks(R,lambda p,d,t:(-p[0]*5*t,-1,.10-.3*t),BS,rs,10),'beard',root=.62,dec=.6)
R=[]
for s in(1,-1):
    x=np.linspace(.0015,.021,13)
    for row in range(3):
        pp=surf(np.arcsin(x/.1)*s*1.0,-.0445-.0028*row-.10*x)
        for p in pp:R.append((p+[0,0,.0008*(2-row)],(s*.9,-.55,.35)+rs.randn(3)*.08,.026+.012*rs.rand(),.0042,.5,.004))
C.add('Moustache',locks(R,lambda p,d,t:(np.sign(p[0])*1.,-.75+.9*t,-.35),(np.array([0,-.05,.012]),np.array([.066,.06,.082])),rs,9),'beard',root=.72)
# glasses
for s in(1,-1):
    c=(s*.0345,.001,.0945);C.add('Glasses',circle(c,.0255,.0013,48,.0245),'gold',noao=1)
    a=np.linspace(0,2*np.pi,40,endpoint=False);v=np.r_[[c],np.stack([c[0]+.025*np.cos(a),c[1]+.024*np.sin(a),np.full(40,c[2])],1)].astype(f);C.add('Lens',(v,np.array([[0,i+1,(i+1)%40+1] for i in range(40)],np.int32),v[:,:2],np.zeros(41,f)),'glass',noao=1)
    C.add('Temple',wire([(s*.0595,.004,.0935),(s*.077,.006,.06),(s*.088,.008,.005),(s*.0895,.006,-.012),(s*.088,-.012,-.030)],.0012,(0,1,0)),'gold',noao=1)
C.add('Bridge',wire([(-.0095,.003,.0945),(0,.0075,.1015),(.0095,.003,.0945)],.0013),'gold',noao=1)
# body
TR=[(.93,.165,.125,.015),(1.02,.160,.128,.022),(1.10,.158,.128,.022),(1.20,.168,.122,.012),(1.29,.172,.112,.004),(1.345,.150,.094,-.002),(1.385,.100,.074,-.006),(1.43,.060,.058,-.006)]
def torso(x,y,z):return rings(x,y,z,TR,2.3)
def vest(x,y,z):
    d=torso(x,y,z)-.002*noise(x,y,z,11);d=smax(d,.955-y+.35*np.maximum(.03-np.abs(x),0),.004)
    v=np.abs(x)-(y-1.235)*.42;d=smax(d,-np.maximum(np.maximum(v,1.235-y),-.02-z),.003)
    d=d-.003*(np.abs(np.abs(x)*.92-(y-1.235)*.42-.010)<.007)*(y>1.225)*(z>0)
    d=d+.0022*gauss(x-.004,.0014)*(z>0)*(y<1.235)
    return d-.0025*np.clip(1-np.abs(y-.970)/.012,0,1)*(z>0)
C.sdf('Vest',vest,(-.21,.90,-.15),(.21,1.44,.17),.003,'vest',TOR,dec=.3,us=9)
def shirt(x,y,z):return smax(torso(x,y,z)+.005,1.15-y,.004)
C.sdf('Shirt',shirt,(-.2,1.14,-.14),(.2,1.46,.16),.0035,'shirt',TOR,dec=.3)
def collar(x,y,z):
    d=rings(x,y,z,[(1.36,.074,.070,.0),(1.42,.058,.060,.003),(1.475,.055,.060,.005),(1.5,.055,.060,.005)])
    d=smax(shell(d-.004,.005),y-1.468+.25*np.maximum(z,0)-.0,.003);X=np.abs(x);lo_=1.418-np.clip((z-.0)*.45,0,.05)
    d=smax(d,lo_-y,.003);return smax(d,-(np.maximum(X-.004-(1.462-y)*.55,-z)),.003)
C.sdf('Collar',collar,(-.1,1.34,-.09),(.1,1.49,.1),.0018,'shirt',['Chest','Neck'],dec=.5)
def tie(x,y,z):
    X=np.abs(x);Z=.083;d=ell(x,y,z,(0,1.408,Z),(.012,.013,.011));w=ell(X,y,z,(.034,1.408,Z-.004),(.030,.0215,.0105));w=w-.0022*np.cos(np.arctan2(y-1.408,X)*13)*np.clip((.05-X)/.03,0,1)
    return smin(d,smax(w,X-.056,.004),.003)
C.sdf('BowTie',tie,(-.08,1.37,.05),(.08,1.45,.12),.0014,'tie',['Chest'],dec=.5,us=14)
CR=[(.40,.236,.190,.0),(.55,.224,.180,.002),(.75,.206,.165,.005),(.93,.190,.150,.012),(1.05,.180,.146,.016),(1.20,.188,.141,.010),(1.29,.190,.129,.002),(1.345,.166,.110,-.004),(1.385,.112,.088,-.008),(1.44,.074,.072,-.010),(1.5,.066,.066,-.012)]
HEM=.56
def core(x,y,z,mode=0):
    a=np.arctan2(x,z);n=noise(x,y,z,7.);dn=np.clip((1.02-y)/.42,0,1)
    d=rings(x,y,z,CR,2.25)-.011*dn*np.sin(a*9+n*2.0+3*(y-.6))-.0035*(1-dn)*ridge(y*42+np.abs(x)*55+n*3)*gauss(np.abs(x)-.13,.06)*np.clip((y-1.0)/.08,0,1)
    s,t=sleeve(x,y,z,J,(.064,.056,.054),.0065);sl=s<d;dt=d;
    if mode==1:return d,t*0-9,sl&False,d
    if mode==2:return s,t,sl|True,s
    d=smin(d,s,.028);return d,t,sl,dt
LP=[(.030,1.475),(.060,1.462),(.094,1.408),(.083,1.383),(.111,1.372),(.100,1.300),(.052,1.12),(.030,1.12)]
def openw(y):return np.interp(y,[.5,.8,1.05,1.14,1.42,1.46],[.105,.082,.062,.055,.040,.045]).astype(f)
def coat(x,y,z,mode=1):
    d,t,sl,dt=core(x,y,z,mode);
    if mode==2:
        d=d-.0022*np.clip((t-.79)/.02,0,1);return np.maximum(shell(d,.0085),(t-.965)*.24)
    dc=d;X=np.abs(x);fr=z>.0
    r=np.where(fr,poly(X,y,LP),1);d0=d
    d=raise_(d,np.where(z>0,r,1),.0055)
    for c,h in(((.135,.80),(.050,.062)),((.118,1.215),(.034,.036))):
        if c[1]>1:q=np.maximum(rect(x,y,c,h,.008),-z)
        else:q=np.where(z>0,rect(X,y,c,h,.010),1)
        d=raise_(d,q,.0042);d=d+.002*(q<0)*gauss(y-c[1]-h[1]+.016,.0014)
    d=np.where(sl,d-.0022*np.clip((t-.79)/.02,0,1),d)
    d=d+.0018*gauss(y-HEM-.022,.0012)
    s=shell(d,.0085);s=np.maximum(s,HEM-y);
    s=np.maximum(s,(y-1.462+.35*np.maximum(z,0)))
    o=np.where(z>.02,openw(y)-X,-1);return np.maximum(s,o)
C.sleeves(lambda x,y,z:coat(x,y,z,2),'coat',us=9)
C.sdf('Coat',coat,(-.33,.54,-.23),(.33,1.50,.23),.0029,'coat',TOR+['LeftUpperLeg','RightUpperLeg'],dec=.22,us=9,wk=.022)
def btn(x,y,z):
    d,*_=core(x,y,z);b=np.full_like(x,1)
    for yy in(1.08,.96,.84):b=np.minimum(b,ln(np.abs(x)*0+x-openw(yy)-.016,y-yy,0)-.0085)
    b=np.where(z>0,b,1);return smax(smax(d-.0058,-(d-.001),.001),b,.002)
C.sdf('Buttons',btn,(.03,.8,.05),(.14,1.11,.22),.0014,'btn',TOR,dec=.5)
def vb(x,y,z):
    b=np.min([ln(x,y-q,0)-.0062 for q in(1.20,1.145,1.09,1.035,.985)],0);return smax(vest(x,y,z)-.0055,np.where(z>0,b,1),.002)
C.sdf('VestButtons',vb,(-.02,.96,.08),(.02,1.22,.18),.0012,'gold',TOR,dec=.5)
def pens(k):
    def fn(x,y,z):
        zz=.128;return cap(x,y,z,(.112+k*.016,1.20,.127),(.111+k*.016,1.272+k*.004,.121),.0036)
    return fn
C.sdf('Pen',pens(0),(.09,1.18,.09),(.15,1.3,.16),.0011,'pen',['Chest'],dec=.5);C.sdf('Pen2',pens(1),(.09,1.18,.09),(.15,1.3,.16),.0011,'metal',['Chest'],dec=.5)
hip=[(.84,.140,.105,.005),(.93,.158,.115,.008),(1.0,.155,.118,.012),(1.04,.152,.118,.012)]
C.sdf('Pants',lambda x,y,z:np.maximum(trousers(x,y,z,J,hip,(.088,.068,.062),.007,.004),.035-y+.12*np.maximum(z-.02,0)*-1),(-.26,.02,-.15),(.26,1.04,.17),.003,'pant',LEG,dec=.25,us=9)
for i,m in((0,'shoe'),(1,'sole')):
    def sf(x,y,z,i=i):
        q=shoe(x,y,z,(.147,-.047),.245,.047)
        if i:return q[1]
        d=q[0];Z=z+.055;X=np.abs(x)-.147
        return d+.0014*gauss(np.abs(Z-.165+.6*X*X/.05)-.0,.0016)
    sf.__name__='s%d'%i
    C.sdf(m,sf,(-.25,-.01,-.13),(.25,.13,.24),.0022,m,['LeftFoot','RightFoot'],dec=.4)
C.arms(.024)
ARMP=lambda:0
C.save({})