from cloth import *
rs=np.random.RandomState(11);J=joints(sx=.012);C=Char('raya',J,1.05,(0,1.590,.012))
P=dict(D,ew=.0218,eu=.0128,el=.0088,tilt=.13,er=.0255,ez=.0535,jaw=.0185,jw=.042,face=.0610,chin=-.088,cheek=.0245,nose=.88,nw=1.05,nl=.001,mw=.0235,lip=1.2,smile=.0045,neck=.038)
SKN=(.74,.50,.36)
C.head(P,dict(skin=SKN,lip=(.62,.29,.25),blush=.8,line=.8),((.50,.27,.10),(.22,.10,.04)),browkw=dict(n=26,th=1.05,lift=.002,angle=.002),lashw=1.5)
C.mats.update(hair=dict(c=(.27,.165,.125),t='hair.png',n='hair_n.png',ns=.8,r=.52,ao=(.25,.2,.2)),brow=dict(c=(.12,.075,.06),r=.7),
 jacket=dict(c=(.78,.30,.12),t='heather.png',n='nylon_n.png',ns=.5,r=.62,ao=(.30,.12,.12)),dark=dict(c=(.16,.17,.20),t='heather.png',n='canvas_n.png',ns=.6,r=.8),knit=dict(c=(.90,.84,.72),t='heather.png',n='knit_n.png',ns=1.0,r=.95,ao=(.35,.26,.22)),
 pant=dict(c=(.35,.37,.27),t='worn.png',n='twill_n.png',ns=.6,r=.9),boot=dict(c=(.40,.25,.15),t='worn.png',n='leather_n.png',ns=.6,r=.6),sole=dict(c=(.09,.085,.09),r=.85),lace=dict(c=(.85,.25,.12),r=.7),
 pack=dict(c=(.20,.32,.34),t='worn.png',n='canvas_n.png',ns=.7,r=.85),roll=dict(c=(.78,.66,.44),t='worn.png',n='canvas_n.png',ns=.6,r=.9),metal=dict(c=(.72,.73,.75),m=1,r=.28),lamp=dict(c=(1,.95,.8),r=.1,e=(1,.85,.55),es=2.2),brass=dict(c=(.78,.56,.26),m=1,r=.3))
HLr=([-.13,-.06,-.02,.012,.03,.06,.1],[-.066,-.056,-.018,.018,.048,.074,.084])
C.sdf('HairCap',haircap(P,HLr,.006),(-.11,-.09,-.13),(.11,.15,.11),.002,'hair',['Head'],dec=.4,head=1,us=20)
R=[]   # pulled back into a high ponytail
TIE=np.array([0,.062,-.118])
for p in roots(430,HLr,.007):
    v=TIE-p;l=np.linalg.norm(v);R.append((p,v/l+rs.randn(3)*.07,min(l*1.12+.01,.125),.0085+rs.rand()*.003,.36,.007+.005*rs.rand()))
C.add('Hair',locks(R,lambda p,d,t:(TIE-p)/(np.linalg.norm(TIE-p)+1e-6),SK,rs,12),'hair',root=.7,dec=.6)
R=[]
for i in range(60):
    a=rs.rand()*2*np.pi;q=TIE+[.016*np.cos(a),.016*np.sin(a),-.004];R.append((q,(np.cos(a)*.6,.75+np.sin(a)*.4,-1.),.25+.06*rs.rand(),.0105+.004*rs.rand(),.45,.012))
w=rs.rand(60)*6
C.add('Pony',locks(R,lambda p,d,t:(np.sin(t*9+p[1]*8)*.28-p[0]*5,-1.35 if t>.13 else .3,-.55+1.1*t+.35*np.sin(t*8)),SK,rs,20),'hair',root=.75,b=['Head'],dec=.7)
C.add('HairTie',circle((0,0,0),.019,.0055,24),'lace');q=C.parts[-1];q['v']=((q['v']-C.hc)@np.array([[1,0,0],[0,.8,.6],[0,-.6,.8]])).astype(f)+C.hc+(TIE+[0,.006,-.008]).astype(f)
R=[]   # face framing strands and side fringe
for s,n in((1,9),(-1,8)):
    for i in range(n):
        t=i/n;p=np.array([s*(.004+.060*t),.090-.045*t**2,.076-.040*t]);R.append((p,(s*1.3,.10-.5*t,.55),.100+.035*t+  .014*rs.rand(),.0068,.42,.008+.004*rs.rand()))
C.add('Fringe',locks(R,lambda p,d,t:(np.sign(p[0]+1e-3)*(1.55-2.7*t),-.62-1.2*t,.10-.45*t),(SK[0],SK[1]*[1.0,1,1.0]),rs,14),'hair',root=.8)
# headlamp : conforming band
def band(o,th,w,tilt=.18,y0=.066):
    def fn(x,y,z):
        d=ell(x,y,z,SK[0],SK[1]+o);yy=y-y0-tilt*(z-.02);return smax(shell(d-th,th+.004),np.abs(yy)-w,.002)
    return fn
C.sdf('Band',band(.0145,.003,.0095),(-.13,-.02,-.15),(.13,.16,.13),.0018,'dark',['Head'],dec=.4,head=1)
LC=np.array([0,.082,.1005])
C.sdf('LampBody',lambda x,y,z:smin(box(x,y,z,LC,(.019,.0135,.007),.005),smax(ln(x,y-LC[1]-.001,0)-.0125,np.abs(z-.111)-.0075,.002),.003),(-.03,.05,.08),(.03,.11,.13),.0011,'metal',['Head'],dec=.5,head=1)
C.sdf('Lamp',lambda x,y,z:ell(x,y,z,(0,LC[1]+.001,.1175),(.0100,.0100,.0045)),(-.02,.06,.105),(.02,.1,.13),.001,'lamp',['Head'],dec=.5,head=1)
# --- jacket
TR=[(.88,.186,.144,.002),(.95,.178,.138,.006),(1.02,.150,.114,.010),(1.10,.142,.108,.010),(1.20,.153,.116,.010),(1.27,.158,.112,.008),(1.33,.146,.093,.0),(1.38,.105,.074,-.006),(1.43,.068,.062,-.006),(1.50,.064,.062,-.004)]
def torso(x,y,z):return rings(x,y,z,TR,2.2)
def core(x,y,z,mode=0):
    a=np.arctan2(x,z);n=noise(x,y,z,8.)
    d=torso(x,y,z)-.0045*ridge(y*36+np.cos(a*2)*1.6+n*2.6)*np.clip((1.24-y)/.1,0,1)-.004*n
    s,t=sleeve(x,y,z,J,(.061,.054,.046),.0075,fr=1.1);sl=s<d
    if mode==1:return d,t*0-9,sl&False,d
    if mode==2:return s,t,sl|True,s
    return smin(d,s,.03),t,sl,d
HEM=.895
def flat(d,y,z):return np.where(z>0,d,9)
def strapr(x,y,z):   # backpack strap region in front/back
    X=np.abs(x);c=np.where(z>-.02,np.interp(y,[1.04,1.18,1.34,1.42],[.128,.104,.088,.084]),.086);return np.maximum(np.abs(X-c)-.0165,np.where(z>-.02,1.05-y,1.20-y)).astype(f)
def jacket(x,y,z,raw=0,mode=1):
    d,t,sl,dt=core(x,y,z,0 if raw else mode);
    if mode==2:
        d=d-.004*np.clip((t-.86)/.02,0,1);return np.maximum(shell(d,.008),(t-1.0)*.24)
    dc=d;X=np.abs(x);F=lambda r:np.where(z>0,r,1)
    d=raise_(d,F(np.maximum(np.abs(x)-.013,1.215-y-.33)),.0028)      # placket
    d=d+.0025*np.where(sl,0,1)*(gauss(y-1.275+.10*X,.0016)*(z>0)+gauss(y-1.29,.0016)*(z<0))
    for c,h in(((.092,1.205),(.034,.037)),((.098,.985),(.042,.042))):
        q=F(rect(X,y,c,h,.007));d=raise_(d,q,.0065,.003);fl=F(rect(X,y,(c[0],c[1]+h[1]-.012),(h[0]+.003,.014),.005));d=raise_(d,fl,.0035)
    d=np.where(sl,d-.004*np.clip((t-.86)/.02,0,1),d-.0045*np.clip((HEM+.034-y)/.004,0,1))
    if raw:return d,t,sl
    s=shell(d,.008);s=np.maximum(s,HEM-y);s=np.maximum(s,y-1.40-.10*np.minimum(z,0)*0)
    v=X-(y-1.215)*.36;return np.maximum(s,np.where(z>.0,np.minimum(-np.maximum(v,1.215-y),1),-1))
C.sleeves(lambda x,y,z:jacket(x,y,z,0,2),'jacket',us=7)
C.sdf('Jacket',jacket,(-.32,.86,-.2),(.32,1.48,.2),.0027,'jacket',TOR,dec=.24,us=7,wk=.022)
def collar(x,y,z):   # stand-up open collar / hood roll
    d=rings(x,y,z,[(1.34,.100,.080,-.004),(1.385,.080,.074,-.004),(1.43,.078,.076,-.002),(1.47,.086,.084,-.004)],2.);d=shell(d-.006-.002*noise(x,y,z,22),.011)
    d=smax(d,np.abs(y-1.408)-.044-.14*np.minimum(z,0)*-.0,.005);X=np.abs(x);return smax(d,np.where(z>0,(.028+(y-1.36)*.42)-X,-1),.004)
C.sdf('CollarJ',collar,(-.13,1.33,-.13),(.13,1.48,.13),.0022,'jacket',['Chest'],dec=.35,us=7)
def hood(x,y,z):
    a=np.arctan2(np.abs(x),-(z+.012));r=ln(x*.92,0,z+.012);c=.083+.018*np.cos(np.clip(a,0,1.57))
    q=np.sqrt((r-c)**2+((y-1.402+.05*(a/1.7)**2-.0)*.82)**2)-(.034*np.cos(np.clip(a/1.9,0,1)*1.5)+.004);return q-.004*ridge(a*7+noise(x,y,z,20)*2)
C.sdf('Hood',hood,(-.16,1.31,-.17),(.16,1.46,.06),.0025,'jacket',['Chest'],dec=.3,us=7)
C.sdf('Zip',lambda x,y,z:np.maximum(smax(jacket(x,y,z,1)[0]-.0016-.0008*np.sign(np.sin(y*1400)),np.abs(x)-.0032,.001),np.where(z>0,np.abs(y-1.057)-.157,1)),(-.02,.88,.05),(.02,1.24,.2),.0011,'metal',TOR,dec=.4)
def knit(x,y,z):
    d=rings(x,y,z,[(1.10,.12,.09,.01),(1.24,.135,.098,.010),(1.31,.115,.080,.002),(1.375,.066,.060,-.002),(1.41,.050,.052,.0),(1.5,.048,.051,.002)],2.1);d=d-.0045*np.clip((y-1.412)/.006,0,1);a=np.arctan2(x,z-.0);return smax(d-.0014*np.cos(a*34)*(y>1.40),np.maximum(y-1.468,1.13-y),.007)
C.sdf('Knit',knit,(-.15,1.12,-.12),(.15,1.49,.13),.0017,'knit',['Chest','Neck'],dec=.4,us=10)
# --- backpack
def strap(x,y,z):
    d,_,sl=jacket(x,y,z,1);r=strapr(x,y,z);return smax(np.maximum(d-.0085,-(d-.001)),np.maximum(r,1.04-y),.004)
C.sdf('Strap',strap,(-.17,1.03,-.17),(.17,1.44,.2),.0022,'dark',TOR,dec=.35)
def buck(x,y,z):
    d,_,_=jacket(x,y,z,1);X=np.abs(x);return smax(np.maximum(d-.0125,-(d-.003)),np.where(z>0,np.abs(rect(X,y,(.108,1.158),(.017,.010),.003))-.0028,1),.0015)
C.sdf('Buckle',buck,(-.15,1.13,.06),(.15,1.19,.19),.0013,'brass',TOR,dec=.4)
def pack(x,y,z):
    n=noise(x,y,z,12)*.004;d=box(x,y,z,(0,1.155,-.178),(.118,.150,.062),.042)-n;d=smin(d,box(x,y,z,(0,1.09,-.238),(.085,.072,.030),.024)-n,.012)
    X=np.abs(x);d=smin(d,box(X,y,z,(.128,1.085,-.175),(.022,.062,.040),.018)-n,.010);d=d+.003*gauss(box(x,y,z,(0,1.285,-.178),(.2,.045,.2)),.0025)
    return d-.003*np.clip(1-np.abs(y-1.135)/.018,0,1)*(z<-.24)
C.sdf('Pack',pack,(-.17,.98,-.29),(.17,1.33,-.09),.0028,'pack',['Chest','Spine'],dec=.3,us=7,wk=.05)
def pstrap(x,y,z):
    d=pack(x,y,z);X=np.abs(x);return smax(np.maximum(d-.0045,-d-.002),np.maximum(np.abs(X-.055)-.010,1.02-y),.002)
C.sdf('PackStrap',pstrap,(-.08,1.01,-.3),(.08,1.34,-.09),.0022,'dark',['Chest','Spine'],dec=.35,wk=.05)
def roll(x,y,z):
    r=ln(0,y-1.345,z+.182);a=np.arctan2(y-1.345,z+.182);d=smax(r-.046-.0025*noise(x,y,z,16)+.004*gauss(np.sin((r*95+a/2)),.25)*(np.abs(x)>.138),np.abs(x)-.150,.008);return d+.006*gauss(np.abs(x)-.055,.013)
C.sdf('Roll',roll,(-.17,1.28,-.25),(.17,1.41,-.12),.0024,'roll',['Chest','Spine'],dec=.35,us=7,wk=.05)
C.sdf('RollStrap',lambda x,y,z:smax(shell(ln(0,y-1.345,z+.182)-.0445,.006),np.abs(np.abs(x)-.055)-.009,.002),(-.08,1.27,-.26),(.08,1.42,-.11),.002,'dark',['Chest','Spine'],dec=.35,wk=.05)
# --- trousers + belt + boots
hip=[(.80,.135,.106,.0),(.88,.152,.116,.002),(.94,.140,.108,.006),(1.0,.13,.10,.008)]
def pants(x,y,z):
    d=trousers(x,y,z,J,hip,(.086,.066,.044),.0085,0,.935,1.,1.2);X=np.abs(x);r=rect(z+.0,y,(.010,.665),(.050,.062),.008);r=np.where(X>.15,r,1);d=raise_(d,r,.008,.003);d=raise_(d,np.where(X>.15,rect(z,y,(.010,.712),(.054,.017),.005),1),.004)
    d=d+.0025*gauss(y-.56-.02*np.cos(np.arctan2(z,X-.13)),.0018)*(z>0)+.0025*gauss(y-.44,.0018)*(z>0);return np.maximum(d,.188-y)
C.sdf('Pants',pants,(-.27,.13,-.16),(.27,1.02,.17),.0029,'pant',LEG,dec=.25,us=9)
def bf(i):
    def fn(x,y,z):
        a,b=shoe(x,y,z,(.146,-.058),.235,.046,.205,lg=(-.006,.051));Z=z+.058;X=np.abs(x)-.146
        if i:return b-.0025*np.sign(np.sin(Z*230))*(y<.012)
        a=a-.006*np.clip((y-.185)/.006,0,1)+.0016*gauss(Z-.155,.0016)*(y<.08);return raise_(a,np.where(Z>.04,np.abs(X)-.016,1),-.003)
    return fn
C.sdf('Boot',bf(0),(-.23,-.01,-.13),(.23,.23,.21),.0023,'boot',['LeftLowerLeg','LeftFoot','RightLowerLeg','RightFoot'],dec=.35);C.sdf('BootSole',bf(1),(-.23,-.01,-.13),(.23,.05,.21),.002,'sole',['LeftFoot','RightFoot'],dec=.4)
def lace(x,y,z):
    a,_=shoe(x,y,z,(.146,-.058),.235,.046,.205,lg=(-.006,.051));X=np.abs(x)-.146;Z=z+.058;s=(y*1.0-Z*.55);q=((s+.10)%.022)-.011;w=np.minimum(np.abs(q-X*.35),np.abs(q+X*.35))-.0022
    return smax(np.maximum(np.maximum(a-.0045,-(a+.001)),w*.8),np.maximum(np.maximum(np.abs(X)-.021,.045-Z),np.maximum(.06-y,y-.178)),.001)
C.sdf('Lace',lace,(-.2,.05,-.04),(.2,.19,.14),.0013,'lace',['LeftLowerLeg','LeftFoot','RightLowerLeg','RightFoot'],dec=.4)
C.arms(.012)
C.save({})