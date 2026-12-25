from cloth import *
rs=np.random.RandomState(23);J=joints(sx=.006);C=Char('kiko',J,1.0,(0,1.168,.012));C.sc=np.array([.80,.715,.80],f)
P=dict(D,ew=.0232,eu=.0148,el=.0108,tilt=.05,ex=.0345,ey=-.004,er=.0275,ez=.0505,jaw=.021,jw=.042,face=.068,chin=-.079,cz=.050,cheek=.030,nose=.74,nw=1.15,nl=.0005,mw=.0225,my=-.0525,lip=.8,smile=.0065,neck=.030)
C.head(P,dict(skin=(.86,.63,.47),lip=(.78,.42,.37),blush=1.5,freck=.55,line=.6),((.38,.22,.09),(.17,.09,.04)),browkw=dict(n=20,th=.85,lift=.007,angle=-.007),lashw=1.0)
C.mats.update(hair=dict(c=(.36,.22,.14),t='hair.png',n='hair_n.png',ns=.8,r=.5,ao=(.30,.2,.17)),brow=dict(c=(.22,.13,.09),r=.7),
 rain=dict(c=(.96,.72,.13),t='heather.png',n='nylon_n.png',ns=.35,r=.38,ao=(.55,.27,.08)),lining=dict(c=(.93,.89,.80),t='heather.png',n='knit_n.png',ns=.8,r=.95),
 tee=dict(c=(.23,.42,.55),t='heather.png',n='knit_n.png',ns=.6,r=.9),jean=dict(c=(.24,.34,.47),t='worn.png',n='twill_n.png',ns=.7,r=.9),boot=dict(c=(.72,.16,.13),t='heather.png',r=.28,ao=(.35,.1,.1)),sole=dict(c=(.90,.86,.78),r=.7),
 wood=dict(c=(.55,.34,.18),t='worn.png',r=.5),cord=dict(c=(.90,.86,.76),r=.9),strap=dict(c=(.30,.17,.11),t='worn.png',n='leather_n.png',ns=.6,r=.6),brass=dict(c=(.78,.56,.26),m=1,r=.28),lens=dict(c=(.18,.42,.50),r=.04,m=.35),
 rw=dict(c=(.93,.92,.88),r=.35),rr=dict(c=(.80,.20,.15),r=.35))
HLk=([-.13,-.06,-.02,.012,.03,.06,.1],[-.064,-.054,-.018,.012,.040,.066,.076])
C.sdf('HairCap',haircap(P,HLk,.006),(-.11,-.09,-.13),(.11,.15,.11),.002,'hair',['Head'],dec=.4,head=1,us=20)
CW=np.array([.012,.122,-.045]);R=[]   # tousled hair radiating from crown
for p in roots(400,HLk,.006):
    if abs(p[0])<.074 and p[2]>.028 and p[1]<.121:continue
    v=p-CW;v/=np.linalg.norm(v)+1e-6;R.append((p,v+rs.randn(3)*.42+(p-SK[0])*1.5,.062+.035*rs.rand(),.0120+.005*rs.rand(),.42,.005+.012*rs.rand()))
def fl(p,d,t):
    v=p-CW;v/=np.linalg.norm(v)+1e-6;o=(p-SK[0])*8;return v+o*(.02+.34*t)+[0,-.35-.75*t,0]+d*.9
C.add('Hair',locks(R,fl,SK,rs,12),'hair',root=.68,dec=.6)
R=[]
for i in range(34):
    x=(i/33*2-1)*.066;R.append(((x,.086-6*x*x,.080-6.0*x*x),(x*7+.5*rs.rand(),.32,.9),.058+.022*rs.rand(),.0105,.42,.010+.006*rs.rand()))
C.add('Fringe',locks(R,lambda p,d,t:(.35+p[0]*3,-.55-1.3*t,.45-.45*t),SK,rs,12),'hair',root=.8)
R=[((.004*i-.012,.128,-.03),(rs.randn()*.4+.12*i-.3,1,-.2+rs.randn()*.3),.055+.02*rs.rand(),.0085,.45,.006) for i in range(7)]
C.add('Cowlick',locks(R,lambda p,d,t:(d[0]*1.2,1.1-1.9*t,-.3),SK,rs,12),'hair',root=.85)
# goggles pushed up on the head
def band(x,y,z):
    d=ell(x,y,z,SK[0],SK[1]+.0165);return smax(shell(d-.0035,.0085),np.abs(y-.086-.32*(z-.03))-.0105,.002)
C.sdf('GogBand',band,(-.13,-.02,-.15),(.13,.18,.13),.0018,'strap',['Head'],dec=.4,head=1)
ax=np.array([0,.50,.866])
def gog(part):
    def fn(x,y,z):
        c=(.0335,.1120,.0945);X=np.abs(x)-c[0];q=(y-c[1])*ax[1]+(z-c[2])*ax[2]-.30*(-X);u=(y-c[1])*ax[2]-(z-c[2])*ax[1];r=ln(X*.96,u,0)
        if part==0:return smin(smax(np.maximum(r-.0275,.0205-r),np.abs(q)-.011,.004),np.maximum(cap(x,y,z,(-.012,.1155,.0995),(.012,.1155,.0995),.0055),-1),.003)
        if part==1:return smax(r-.0262,np.abs(q+.016)-.013,.004)
        return ell(X,u,q,(0,0,.002),(.0208,.0208,.0062))
    return fn
for i,m in((0,'brass'),(1,'strap'),(2,'lens')):C.sdf('Gog%d'%i,gog(i),(-.08,.05,.03),(.08,.17,.13),.0013,m,['Head'],dec=.45,head=1)
# raincoat (adult space, scaled by C.sc)
TR=[(.60,.250,.205,.0),(.72,.238,.192,.002),(.88,.214,.170,.004),(1.02,.192,.150,.006),(1.16,.182,.140,.006),(1.27,.178,.130,.002),(1.34,.156,.108,-.004),(1.39,.108,.084,-.008),(1.44,.074,.070,-.008),(1.52,.070,.068,-.008)]
HEM=.735
def core(x,y,z,mode=0):
    a=np.arctan2(x,z);n=noise(x,y,z,7.);dn=np.clip((1.05-y)/.3,0,1);d=rings(x,y,z,TR,2.2)-.012*dn*np.sin(a*8+n*2.4)-.0035*n-.004*ridge(y*30+np.cos(a*2)*2+n*3)*(1-dn)*np.clip((1.26-y)/.06,0,1)
    s,t=sleeve(x,y,z,J,(.074,.068,.064),.0095,fr=.9);sl=s<d
    if mode==1:return d,t*0-9,sl&False,d
    if mode==2:return s,t,sl|True,s
    return smin(d,s,.03),t,sl,d
def coat(x,y,z,raw=0,mode=1):
    d,t,sl,dt=core(x,y,z,mode);
    if mode==2:
        d=d-.006*np.clip((t-.77)/.02,0,1);return np.maximum(shell(d,.011),(t-.93)*.24)
    dc=d;X=np.abs(x);F=lambda r:np.where(z>0,r,1)
    d=raise_(d,F(np.abs(x-.002)-.030),.005,.003);d=raise_(d,np.maximum(1.262+.012*np.cos(X*18)-y,X-.168),.0045,.004)
    q=F(rect(X,y,(.118,.905),(.050,.060),.012));d=raise_(d,q,.006,.003);d=raise_(d,F(rect(X,y,(.118,.958),(.055,.020),.008)),.005,.003)
    d=np.where(sl,d-.006*np.clip((t-.77)/.02,0,1),d+.003*gauss(y-HEM-.03,.0018))
    if raw:return d,t,sl
    s=shell(d,.011);s=np.maximum(s,HEM-y);s=np.maximum(s,y-1.405)
    v=X-(y-1.315)*.75;return np.maximum(s,np.where(z>.0,-np.maximum(v,1.315-y),-1))
C.sleeves(lambda x,y,z:coat(x,y,z,0,2),'rain',us=7)
C.sdf('Raincoat',coat,(-.34,.70,-.25),(.34,1.45,.25),.0031,'rain',TOR+['LeftUpperLeg','RightUpperLeg'],dec=.24,us=7,wk=.024)
def tog(part):
    def fn(x,y,z):
        d,_,_=coat(x,y,z,1);b=np.full_like(x,1)
        for yy in(1.215,1.085,.955):
            if part:q=np.maximum(np.abs(np.sqrt((np.abs(x)-.018)**2*.35+(y-yy)**2+1e-9)-.0115)-.0036,np.abs(x)-.058)
            else:q=cap(x,y,0*z,(-.004,yy-.026,0),(-.004,yy+.026,0),.0085)
            b=np.minimum(b,q)
        b=np.where(z>0,b,1);h=.0075 if part else .0165;return smax(np.maximum(d-h,-(d+.0)) if part else np.maximum(d-h,.004-d),b,.004)
    return fn
C.sdf('Toggle',tog(0),(-.03,.9,.08),(.03,1.27,.21),.0014,'wood',TOR,dec=.4);C.sdf('Cord',tog(1),(-.07,.92,.08),(.07,1.25,.21),.0014,'cord',TOR,dec=.4)
def hood(k):
    def fn(x,y,z):
        a=np.arctan2(np.abs(x),-(z+.010));r=ln(x*.9,0,z+.010);c=.098+.030*np.cos(np.clip(a,0,1.57));w=np.cos(np.clip(a/2.35,0,1)*1.5)
        q=np.sqrt(((r-c)*.9)**2+((y-1.398+.060*(a/2.2)**2+.028*w)*.72)**2)-(.046*w+.006)
        q=q-.006*ridge(a*5+noise(x,y,z,16)*2.4)*w;inn=ell(x,y,z,(0,1.455,-.055),(.082,.075,.075))
        return smax(q,-inn,.008) if k==0 else np.maximum(np.maximum(q-.0008,inn-.0022),-(inn+.004))
    return fn
C.sdf('Hood',hood(0),(-.2,1.25,-.24),(.2,1.50,.13),.0028,'rain',['Chest'],dec=.3,us=7);C.sdf('HoodLining',hood(1),(-.2,1.25,-.24),(.2,1.50,.13),.0026,'lining',['Chest'],dec=.35)
C.sdf('Tee',lambda x,y,z:smax(rings(x,y,z,[(1.2,.12,.10,.0),(1.31,.125,.092,.0),(1.38,.078,.070,-.002),(1.425,.056,.058,.002),(1.5,.052,.056,.004)],2.1)-.003*np.clip((y-1.402)/.004,0,1),np.maximum(y-1.428,1.22-y),.005),(-.14,1.2,-.12),(.14,1.45,.13),.0025,'tee',['Chest','Neck'],dec=.4)
hip=[(.80,.140,.110,.0),(.90,.150,.115,.002),(1.0,.14,.11,.004)]
C.sdf('Jeans',lambda x,y,z:np.maximum(trousers(x,y,z,J,hip,(.090,.072,.050),.009,0,.98,1.,.6),.312-y),(-.27,.24,-.16),(.27,1.0,.17),.0032,'jean',LEG,dec=.25,us=9)
def bf(i):
    def fn(x,y,z):
        a,b=shoe(x,y,z,(.146,-.066),.262,.056,.335,lg=(-.010,.066))
        if i:return b-.0025*np.sign(np.sin((z+.066)*200))*(y<.012)
        a=a-.006*np.clip((y-.300)/.006,0,1)-.002*np.clip((.046-y)/.004,0,1);return a
    return fn
C.sdf('Boot',bf(0),(-.25,-.01,-.15),(.25,.37,.23),.0026,'boot',['LeftLowerLeg','LeftFoot','RightLowerLeg','RightFoot'],dec=.35);C.sdf('BootSole',bf(1),(-.25,-.01,-.15),(.25,.05,.23),.0022,'sole',['LeftFoot','RightFoot'],dec=.4)
C.arms(.006)
C.save({})