"""Generator warga: python3 warga.py <nama>"""
import sys,zlib;from cloth import *
def rgb(h):return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
SK_=dict(terang=(.90,.70,.57),kuning=(.88,.67,.51),sawo=(.78,.55,.40),cokelat=(.66,.44,.31),gelap=(.58,.38,.27))
BR=((.40,.23,.10),(.18,.09,.04));DK=((.26,.15,.08),(.10,.05,.03))
W=dict(perempuan=dict(ew=.0215,eu=.0126,el=.0088,tilt=.12,er=.0253,jaw=.0185,jw=.042,face=.0615,chin=-.088,cheek=.0245,nose=.88,mw=.0225,lip=1.15,smile=.0045,neck=.037),
 lelaki=dict(ew=.0200,eu=.0105,el=.0078,tilt=.04,er=.0245,jaw=.024,jw=.052,face=.068,chin=-.093,nose=1.05,nw=1.1,mw=.0235,lip=.85,smile=.0035,neck=.045),
 anak=dict(ew=.0230,eu=.0146,el=.0106,tilt=.05,ex=.0345,ey=-.004,er=.0275,ez=.0505,jaw=.021,jw=.042,face=.068,chin=-.079,cz=.050,cheek=.030,nose=.74,nw=1.15,mw=.0215,my=-.0525,lip=.85,smile=.006,neck=.030))
# ---------------- roster
Y=dict(
 sari=dict(g='perempuan',skin='kuning',s=(.95,.965,.95),hair='hijab',hijab='B8607A',top='tunik',tc='E9DFCF',hem=.60,bot='rok',bc='5B4A5E',shoe='7A4B3A',belt=0),
 joko=dict(g='lelaki',skin='sawo',s=(1.10,.98,1.14),belly=.035,hair='pendek',hc='1E1917',hat='peci',kumis=1,top='kemeja',pat='batik1.png',us=5,short=1,bot='celana',bc='2B2A30',shoe='241C1A',face=dict(cheek=.028,jaw=.028,jw=.055,wr=.45)),
 andi=dict(g='lelaki',skin='kuning',s=(.99,1.0,.98),hair='belah',hc='221A17',top='kemeja',tc='A9C4DC',dasi='7A2230',tuck=1,bot='celana',bc='3A4252',shoe='3B241A',kaca='1F1F24',lanyard=1),
 maya=dict(g='perempuan',skin='terang',s=(.93,.975,.94),hair='bob',hc='2A1C18',top='blazer',tc='7C2F45',inner='EFE7DA',hem=.86,bot='celana',bc='3B3A45',slim=1,shoe='1F1B1E'),
 bagas=dict(g='lelaki',skin='cokelat',s=(1.0,1.02,1.0),hair='keriting',hc='1D1513',top='hoodie',tc='5E7F64',bot='celana',bc='4A5F7D',shoe='ECE7DC',sneak='D9D4C8',face=dict(smile=.0055,lip=1.2,nw=1.25,face=.065,jaw=.021)),
 dewi=dict(g='perempuan',skin='sawo',s=(.92,.955,.92),hair='panjang',hc='33211A',top='kaus',pat='stripe.png',us=4,short=1,bot='celana',bc='5C7FA3',slim=1,shoe='F0EBE0',sneak='C94F4F',face=dict(smile=.006)),
 nenek=dict(g='perempuan',skin='sawo',s=(.97,.90,1.02),hair='sanggul',hc='B9B6B4',brow='8C8785',top='kebaya',pat='floral.png',tc='A9C7BE',us=5,hem=.80,bot='sarung',bpat='parang.png',shoe='6A4630',kaca='B98B4A',wr=.95,stoop=1,face=dict(ew=.0195,eu=.0095,el=.0072,tilt=-.08,cheek=.027,jaw=.022,lip=.8)),
 karto=dict(g='lelaki',skin='gelap',s=(.97,.955,.97),hair='pendek',hc='A9A6A2',brow='8F8B86',janggut=1,hat='caping',top='kemeja',pat='plaid.png',us=5,bot='pendek',bc='6B5B45',shoe='kaki',wr=1.,face=dict(tilt=-.06,cheek=.021,face=.064,jaw=.021)),
 dina=dict(g='perempuan',skin='terang',s=(.95,.975,.95),hair='hijab',hijab='3E7C86',top='jas',tc='EDF1F4',inner='4E9AA3',hem=.62,bot='celana',bc='4E9AA3',shoe='F2F2F0',sneak='D8E3E4',steto=1),
 ujang=dict(g='lelaki',skin='gelap',s=(1.08,1.0,1.06),hair='pendek',hc='1A1513',hat='helm',brewok=1,top='kaus',tc='3F4A5C',rompi=1,bot='celana',bc='7B6A4E',shoe='8A5A2E',boot=1,face=dict(jaw=.027,jw=.056,nw=1.25)),
 rafi=dict(g='anak',skin='sawo',s=(.78,.69,.78),hair='pendek',hc='1F1714',hat='topi',top='kemeja',tc='F3F1EA',short=1,tuck=1,saku=1,sdtie=1,bot='pendek',bc='B3242B',shoe='1D1C20',kaos='F0EEE6',tas='2E5E9E'),
 nina=dict(g='anak',skin='kuning',s=(.76,.66,.76),hair='kuncir',hc='3A251C',top='gaun',tc='E98CA0',pat='floral.png',us=6,hem=.60,short=1,bot='legging',bc='F0E9DF',shoe='D8506B',face=dict(smile=.0075)),
)
def build(name):
    c=Y[name];rs=np.random.RandomState(zlib.crc32(name.encode())%9999);kid=c['g']=='anak';fem=c['g']=='perempuan';sc=np.array(c['s'],f)
    J=joints(sx=-.004 if fem else(.0 if kid else .016));C=Char(name,J,1.02 if kid else 1.04,(0,1.471*sc[1]+(.116 if kid else .122),.012+.012*c.get('stoop',0)));C.sc=sc
    sx=-.004 if fem else(.0 if kid else .016)
    P=dict(D);P.update(W[c['g']]);P.update(c.get('face',{}));P['noear']=c['hair']=='hijab';P['wr']=c.get('wr',P.get('wr',0))
    if 'face' not in c or 1:
        for k,a in(('jaw',.0012),('cheek',.0015),('nose',.05),('ew',.0004),('mw',.0006)):P[k]+=a*rs.randn()
    skin=SK_[c['skin']];lum=skin[0];lip=(.76*lum+.10,.40*lum+.02,.37*lum+.02) if fem else tuple(np.array(skin)*[.92,.68,.66])
    C.head(P,dict(skin=skin,lip=lip,blush=1.3 if kid else .8 if fem else .6,line=.75 if fem else .5,stub=(.45,.36,.33,.30) if c.get('brewok') else None),BR if lum>.8 else DK,
        browkw=dict(n=22,th=(.85 if fem or kid else 1.35),lift=.004 if kid else .001,angle=-.004 if kid else 0),lashw=1.4 if fem else .9)
    M=C.mats;hc=rgb(c.get('hc','221A17'));al=lambda k,a=.22:tuple(np.clip(np.array(k)*a+.02,0,1))
    M['hair']=dict(c=hc,t='hair.png',n='hair_n.png',ns=.8,r=.5,ao=al(hc,.6));M['brow']=dict(c=rgb(c['brow']) if 'brow' in c else tuple(np.array(hc)*.8),r=.7)
    fab=lambda k,t='heather.png',n='twill_n.png',**q:dict(dict(c=k,t=t,n=n,ns=.5,r=.88,ao=tuple(np.array(k)*.30+.03)),**q)
    dark=fab(rgb('26262B'));head=dict(head=1,us=18);hat=c.get('hat');style=c['hair']
    ST=c.get('short');top=c['top'];hem=c.get('hem',.965 if c.get('tuck') else .885);belly=c.get('belly',0)
    # ---------- torso fields
    if fem:TR=[(.50,.215,.185,.0),(.70,.200,.165,.0),(.86,.182,.142,.000),(.95,.168,.128,.006),(1.04,.140,.106,.010),(1.12,.136,.103,.012),(1.21,.150,.118,.014),(1.27,.152,.110,.008),(1.33,.140,.090,.0),(1.38,.100,.072,-.006),(1.43,.062,.058,-.006),(1.5,.056,.056,-.004)]
    elif kid:TR=[(.50,.235,.20,.0),(.70,.205,.172,.0),(.88,.176,.140,.004),(1.02,.160,.128,.010),(1.16,.158,.122,.008),(1.27,.158,.114,.002),(1.33,.142,.094,-.002),(1.38,.100,.074,-.006),(1.43,.062,.060,-.006),(1.5,.056,.058,-.004)]
    else:TR=[(.70,.185,.15,.0),(.88,.168,.130,.006),(1.02,.160,.126,.010),(1.12,.162,.124,.010),(1.22,.172,.122,.008),(1.29,.172,.112,.003),(1.345,.150,.092,-.003),(1.385,.104,.074,-.006),(1.43,.066,.060,-.006),(1.5,.060,.058,-.004)]
    TR=[(y,rx+belly*.6*np.exp(-((y-1.02)/.13)**2),rz+belly*np.exp(-((y-1.03)/.12)**2),cz+belly*.7*np.exp(-((y-1.03)/.12)**2)) for y,rx,rz,cz in TR]
    outer=top in('blazer','jas','hoodie');gr=.010 if outer else .0
    LONG=hem<.8;am=dict(kaus=.6,hoodie=1.3).get(top,1.)
    def torso(x,y,z,g=0.):
        a=np.arctan2(x,z);n=noise(x,y,z,8.);dn=np.clip((1.0-y)/.35,0,1)*(1 if LONG else 0)
        w=np.clip(1-np.abs(y-1.02)/.13,0,1)
        return rings(x,y,z,TR,2.2)-g-gr-.010*dn*np.sin(a*9+n*2)-am*(.0030*n+.0042*ridge(y*34+np.cos(a*2)*1.7+n*3)*w*(1-dn))
    SR=(.056,.050,.040) if fem else (.066,.062,.056) if kid else (.055,.053,.046)
    if top in('hoodie','jas','blazer'):SR=(SR[0]+.004,SR[1]+.007,SR[2]+.007)
    if top in('tunik','kebaya'):SR=(.058,.055,.052)
    if ST:SR=(SR[0]+.002,SR[1]+.012,SR[2]+.010)
    A,B_=J['LeftUpperArm']
    def slv(x,y,z,th=.0075):
        s,t=sleeve(x,y,z,J,SR,.0065,fr=1.0);s=s-gr*.3
        if ST:
            t1,_,L=frame(np.abs(x),y,z,A,B_);cut=.80 if not kid else .78;s=s-.0022*np.clip((t1-cut+.075)/.02,0,1);return np.maximum(shell(s,th),(t1-cut)*L)
        s=s-.003*np.clip((t-.84)/.02,0,1)*(top not in('tunik','kebaya'))
        if top=='hoodie':s=s+.007*np.clip((t-.88)/.03,0,1)
        return np.maximum(shell(s,th),(t-(.93 if top in('jas','blazer') else .97))*.24)
    X_=lambda x:np.abs(x);FR=lambda r,z:np.where(z>0,r,1)
    # materials for top
    tc=rgb(c.get('tc','FFFFFF'));pat=c.get('pat');us=c.get('us',9)
    M['top']=fab(tc,pat or 'heather.png','knit_n.png' if top in('kaus','hoodie') else 'canvas_n.png' if top in('kemeja','tunik','kebaya','gaun') else 'twill_n.png',ns=.45);M['top']['ao']=tuple(np.array(tc)*(.34 if not pat else .30)+.03)
    pk=dict(proj='cyl',us=us) if pat else dict(us=us)
    neck={'kaus':0,'kemeja':1,'tunik':0,'hoodie':0,'kebaya':2,'gaun':0,'blazer':3,'jas':3}[top]
    vb=dict(blazer=1.10,jas=1.13).get(top,1.24)
    def openw(y):return np.interp(y,[.5,.86,vb-.02,1.40,1.46],[.10,.05 if top=='blazer' else .075,.012 if top=='blazer' else .055,.050,.052]).astype(f)
    LP=[(.034,1.475),(.060,1.462),(.088,1.405),(.079,1.380),(.103,1.366),(.090,1.29),(.040,vb+.01),(.018,vb+.01)]
    def body(x,y,z,raw=0):
        d=torso(x,y,z);X=np.abs(x)
        if neck in(1,2):
            pl=FR(np.maximum(np.abs(x-.001)-.0135,y-1.42),z);d=raise_(d,pl,.0026)
        if c.get('saku') or (top=='kemeja' and not pat):
            q=FR(rect(x,y,(.078,1.215),(.029,.033),.006),z);d=raise_(d,q,.0032);d=d+.0016*(q<0)*gauss(y-1.236,.0014)
        if top=='hoodie':
            q=FR(poly(X,y,[(0,1.075),(.062,1.075),(.108,1.02),(.108,.945),(0,.945)]),z);d=raise_(d,q,.0075,.004)
            d=d+.006*np.clip((.945-y)/.01,0,1)*(1+.12*np.sin(np.arctan2(x,z)*70))
        if neck==3:
            d=raise_(d,FR(poly(X,y,LP),z),.005)
            for hx,hy,hw,hh in((.092,.985,.042,.012),) if top=='blazer' else((.108,.90,.046,.055),):d=raise_(d,FR(rect(X,y,(hx,hy),(hw,hh),.006),z),.0042)
            if top=='jas':d=raise_(d,FR(rect(x,y,(.098,1.215),(.030,.034),.006),z),.0038)
        if not c.get('tuck') and top!='hoodie':d=d+.0016*gauss(y-hem-.022,.0013)
        if raw:return d
        s=np.maximum(shell(d,.0075),hem+(.0 if top!='kebaya' else .10*np.clip(.05-z,0,.1))-y)
        if neck==0:
            r=ln(x,0,z+.004);col=1.412 if top!='gaun' else 1.395
            s=np.maximum(s,y-col-.10*np.minimum(z,0)*-1+.45*np.maximum(z,0))
        elif neck in(1,2):
            s=np.maximum(s,y-1.425);v=X-(y-(1.352 if neck==1 else 1.27))*(.42 if neck==1 else .34);s=np.maximum(s,np.where(z>0,-np.maximum(v,(1.352 if neck==1 else 1.27)-y),-1))
        else:
            s=np.maximum(s,y-1.458+.35*np.maximum(z,0));s=np.maximum(s,np.where(z>.02,openw(y)-X if top=='jas' else np.where(y>vb,openw(y)-X,np.where(y<.96,(.96-y)*.22-X,-1)),-1))
        return s
    legs=['LeftUpperLeg','RightUpperLeg'];lo=hem-.03
    C.sleeves(slv,'top',us=us)
    C.sdf('Baju',body,(-.29,lo,-.25),(.29,1.49,.27),.0028,'top',TOR+(legs if hem<.92 else []),dec=.26,wk=.03 if LONG else .02,**pk)
    if neck==0 and top!='gaun':    # rib collar
        def rib(x,y,z):
            col=1.412;q=y-col+.45*np.maximum(z,0);d=torso(x,y,z)-.0025;return smax(shell(d,.008),np.abs(q+.004)-.0075,.003)
        if top!='hoodie':C.sdf('Kerah',rib,(-.12,1.33,-.12),(.12,1.45,.13),.0019,'top',['Chest'],dec=.4,us=9)
    if neck==1:
        def kr(x,y,z):
            X=np.abs(x);d=rings(x,y,z,[(1.34,.094,.082,-.002),(1.39,.076,.070,-.002),(1.425,.062,.064,.001),(1.462,.056,.062,.003),(1.5,.056,.062,.003)]);d=smax(shell(d-.005,.0055),y-1.458+.28*np.maximum(z,0),.003)
            d=smax(d,1.405-np.clip(z*.55,0,.046)-y,.003);return smax(d,np.where(z>0,(.006+(1.455-y)*.30)-X,-1),.003)
        C.sdf('Kerah',kr,(-.12,1.33,-.1),(.12,1.48,.12),.0018,'top',['Chest','Neck'],dec=.45,us=us)
        M['btn']=dict(c=(.92,.90,.85) if not pat else (.25,.16,.10),r=.35)
        def bt(x,y,z):
            b=np.min([ln(x,y-q,0)-.0056 for q in np.arange(1.33,hem+.02,-.072)],0);return smax(body(x,y,z,1)-.0030,np.where(z>0,b,1),.0015)
        if not c.get('dasi') and not c.get('rompi'):C.sdf('Kancing',bt,(-.02,hem,.04),(.02,1.35,.26),.0013,'btn',TOR,dec=.5)
    if neck in(0,1,2) or 1:   # neck opening filler: undershirt for open collars
        if neck in(1,2,3) :
            ic=rgb(c.get('inner','F0ECE2' if neck!=2 else 'E9DCC8'));M['inner']=fab(ic,n='knit_n.png',ns=.4);lo2=(.905 if top=='blazer' else .80) if neck==3 else 1.22
            colr=1.40 if neck==3 else 1.385
            C.sdf('Dalaman',lambda x,y,z:np.maximum(np.maximum(rings(x,y,z,TR,2.2)+.004,lo2-y),y-colr+.55*np.maximum(z,0)),(-.2,lo2-.01,-.15),(.2,1.44,.2),.0033,'inner',TOR,dec=.3)
    if top in('blazer',):
        M['btn']=dict(c=(.16,.10,.10),r=.3);C.sdf('Kancing',lambda x,y,z:smax(body(x,y,z,1)-.0055,np.where(z>0,np.minimum(ln(x-.004,y-1.075,0),ln(x-.004,y-1.0,0))-.0085,1),.002),(-.02,.97,.05),(.03,1.1,.2),.0013,'btn',TOR,dec=.5)
    if top=='hoodie':
        def hd(x,y,z):
            a=np.arctan2(np.abs(x),-(z+.012));r=ln(x*.92,0,z+.012);cc=.090+.020*np.cos(np.clip(a,0,1.57));w=np.cos(np.clip(a/2.7,0,1)*1.5)
            q=np.sqrt((r-cc)**2+((y-1.400+.050*(a/2.4)**2)*.80)**2)-(.036*w+.010);return q-.004*ridge(a*6+noise(x,y,z,20)*2)*w
        C.sdf('Hood',hd,(-.17,1.28,-.19),(.17,1.47,.13),.0026,'top',['Chest'],dec=.3,us=9);M['tali']=dict(c=(.92,.90,.84),r=.9)
        for q in(1,-1):C.sdf('Tali%d'%q,lambda x,y,z,q=q:smax(np.maximum(body(x,y,z,1)-.0065,np.abs(x-q*(.034+.05*(y-1.24)))-.0032),np.where(z>0,np.abs(y-1.275)-.065,1),.002),(-.06,1.2,.03),(.06,1.36,.18),.0014,'tali',['Chest'],dec=.5)
    if c.get('dasi') or c.get('sdtie'):
        M['dasi']=fab(rgb(c.get('dasi','B3242B')),r=.55);end=1.0 if c.get('dasi') else 1.13
        def ds(x,y,z):
            w=np.interp(y,[end,end+.035,1.36],[.002,.031,.014]);d=np.maximum(body(x,y,z,1)-.0075,.0-body(x,y,z,1));d=smax(d,np.where(z>0,np.maximum(np.abs(x)-w,end-y),1),.003);d=np.maximum(d,y-1.372)
            zk=.070;return smin(d,ell(x,y,z,(0,1.372,zk+.002),(.0155,.015,.012)),.004)
        C.sdf('Dasi',ds,(-.05,end-.02,.03),(.05,1.40,.25),.0016,'dasi',TOR,dec=.4,us=14)
    if c.get('lanyard'):
        M['lany']=fab(rgb('2F7FB5'));M['card']=dict(c=(.95,.95,.93),r=.3);M['foto']=dict(c=(.30,.50,.65),r=.4)
        C.sdf('Lanyard',lambda x,y,z:smax(np.maximum(body(x,y,z,1)-.0095,-body(x,y,z,1)),np.where(z>-.02,np.maximum(np.abs(np.abs(x)-np.interp(y,[1.115,1.40],[.003,.080]))-.0055,np.maximum(1.115-y,y-1.398)),1),.002),(-.11,1.1,-.04),(.11,1.45,.2),.0018,'lany',['Chest','Spine'],dec=.4)
        for n,h,g,m in(('Kartu',(.026,.036),.0125,'card'),('Foto',(.010,.012),.0135,'foto')):C.sdf(n,lambda x,y,z,h=h,g=g:smax(np.maximum(body(x,y,z,1)-g,-body(x,y,z,1)+.004),FR(rect(x,y,(0,1.080),h,.003),z),.0015),(-.04,1.03,.05),(.04,1.13,.2),.0016,m,['Spine'],dec=.4)
    if c.get('steto'):
        M['karet']=dict(c=(.10,.11,.13),r=.4);M['logam']=dict(c=(.78,.79,.80),m=1,r=.22)
        def stt(x,y,z):
            b=body(x,y,z,1);p=np.sqrt((np.maximum(b,-.02)-.010)**2+(np.abs(x)-np.interp(y,[1.20,1.27,1.36,1.42],[.030,.066,.092,.086]))**2)-.0050;return np.maximum(p,np.maximum(1.175-y-.03*(x>0),np.where(z<-.05,1.0,-1.)))
        C.sdf('Steto',stt,(-.13,1.13,-.09),(.13,1.47,.21),.0018,'karet',['Chest'],dec=.35)
        C.sdf('StetoKepala',lambda x,y,z:smax(np.maximum(body(x,y,z,1)-.017,-body(x,y,z,1)),np.where(z>0,ln(x-.022,y-1.140,0)-.017,1),.003),(-.01,1.1,.05),(.06,1.18,.22),.0015,'logam',['Chest'],dec=.5)
    if c.get('rompi'):
        M['rompi']=fab(rgb('F07A1E'),r=.7);M['refl']=dict(c=(.88,.90,.84),r=.25,m=.3);M['reflY']=dict(c=(.86,.92,.20),r=.5)
        def rp(x,y,z):
            d=torso(x,y,z,.010);X=np.abs(x);s=np.maximum(shell(d,.006),np.maximum(.90-y,y-1.40));s=np.maximum(s,np.where(z>0,(.012+np.clip(y-1.2,0,1)*.38)-X,-1));return np.maximum(s,X-np.interp(y,[1.16,1.22,1.36,1.42],[.30,.158,.128,.12]))
        C.sdf('Rompi',rp,(-.24,.88,-.2),(.24,1.44,.22),.0028,'rompi',TOR,dec=.26)
        def rf(g,w):
            def fn(x,y,z):
                d=torso(x,y,z,.010);X=np.abs(x);r=np.minimum(np.minimum(np.abs(y-.965),np.abs(y-1.09)),np.where(y>1.09,np.abs(X-.098),1))-w;s=np.maximum(np.maximum(d-g,-d-.003),r);s=np.maximum(s,np.maximum(.9-y,y-1.385));return np.maximum(s,np.where(z>0,(.014+np.clip(y-1.2,0,1)*.38)-X,-1))
            return fn
        C.sdf('ReflY',rf(.0022,.0215),(-.24,.92,-.2),(.24,1.42,.22),.0026,'reflY',TOR,dec=.28);C.sdf('Refl',rf(.0038,.0125),(-.24,.92,-.2),(.24,1.42,.22),.0026,'refl',TOR,dec=.28)
    if c.get('tas'):
        M['tas']=fab(rgb(c['tas']),n='canvas_n.png',ns=.7);M['tali2']=dark
        def tk(x,y,z):
            n=noise(x,y,z,12)*.004;d=box(x,y,z,(0,1.13,-.185),(.125,.155,.062),.045)-n;d=smin(d,box(x,y,z,(0,1.06,-.245),(.09,.07,.026),.024)-n,.012);return d+.003*gauss(box(x,y,z,(0,1.26,-.185),(.2,.045,.2)),.0025)
        C.sdf('Tas',tk,(-.17,.95,-.29),(.17,1.32,-.1),.003,'tas',['Chest','Spine'],dec=.28,wk=.05)
        def tl(x,y,z):
            X=np.abs(x);d=smin(torso(x,y,z),sleeve(x,y,z,J,SR,.0065)[0],.03);cc=np.where(z>-.02,np.interp(y,[1.0,1.18,1.34,1.42],[.130,.106,.090,.086]),.088);return smax(np.maximum(d-.0085,-d),np.maximum(np.abs(X-cc)-.0155,1.02-y),.004)
        C.sdf('TaliTas',tl,(-.17,1.0,-.18),(.17,1.45,.2),.0023,'tali2',TOR,dec=.32)
    # ---------- bottoms
    bot=c['bot'];bc=rgb(c.get('bc','FFFFFF'));M['bot']=fab(bc,c.get('bpat','worn.png'));sl=c.get('slim') or bot=='legging'
    hip=[(.80,.134,.106,.0),(.88,.150+belly*.3,.116+belly*.4,.002+belly*.3),(.95,.142+belly*.5,.110+belly*.8,.006+belly*.6),(1.02,.134+belly*.5,.102+belly*.8,.010+belly*.6)]
    if not fem and not kid:hip=[(a,b+.012,c_+.008,d) for a,b,c_,d in hip]
    if c.get('tuck'):hip=[(a,b+(.02 if a>.9 else .006),c_+(.02 if a>.9 else .008),d) for a,b,c_,d in hip]
    ptop=1.005 if c.get('tuck') else max(.93,hem+.05)
    if bot in('celana','legging','pendek'):
        r=(.080,.058,.043) if sl else (.088,.072,.060);cut=.036 if not c.get('boot') else .19
        if bot=='pendek':r=(.092,.088,.082);cut=.50 if kid else .43
        if c.get('boot'):r=(.088,.070,.046)
        def pn(x,y,z):
            d=trousers(x,y,z,J,hip,r,.0045 if sl else .0075,.004 if bot=='celana' and not sl and not c.get('boot') and c['top'] in('kemeja',) else 0,ptop,1.,.7)
            if bot=='pendek':d=np.maximum(shell(d+.0,.008),y-ptop) if 0 else d
            d=d-.0018*np.clip((cut+.03-y)/.003,0,1)
            if c.get('tuck'):d=raise_(d,np.abs(y-.985)-.017,.0025)
            if not c.get('tuck'):d=np.where(y>hem-.004,np.maximum(d,torso(x,y,z)+.0125),d)
            return np.maximum(d,cut-y)
        C.sdf('Celana',pn,(-.27,cut-.02,-.17),(.27,1.03,.2),.003,'bot',LEG,dec=.25)
        if c.get('tuck'):
            M['sabuk']=dict(c=(.14,.09,.07),t='worn.png',n='leather_n.png',ns=.5,r=.5);M['gesper']=dict(c=(.80,.72,.50),m=1,r=.25)
            C.sdf('Sabuk',lambda x,y,z:smax(np.maximum(pn(x,np.minimum(y,.995),z)-.006,np.abs(y-.985)-.0135),-.1,.003) ,(-.22,.96,-.17),(.22,1.01,.2),.0024,'sabuk',['Hips'],dec=.35)
            C.sdf('Gesper',lambda x,y,z:np.maximum(pn(x,np.minimum(y,.995),z)-.0095,np.where(z>0,rect(x,y,(0,.985),(.019,.015),.003),1)),(-.03,.96,.05),(.03,1.01,.2),.0014,'gesper',['Hips'],dec=.5)
    else:   # rok / sarung
        w0=(.150,.118);bt=.095 if bot=='rok' else .105;w1=(.225,.20) if bot=='rok' else (.180,.150)
        SR_=[(bt-.05,w1[0],w1[1],.0),(.35,w1[0]*.95,w1[1]*.95,.0),(.60,.198,.158,.0),(.80,.180,.138,.0),(.92,.160,.122,.004),(1.02,.138,.106,.010)]
        def rk(x,y,z):
            a=np.arctan2(x,z);n=noise(x,y,z,6.);dn=np.clip((.9-y)/.6,0,1)
            d=rings(x,y,z,SR_,2.15)-(.012*dn*np.sin(a*(11 if bot=='rok' else 5)+n*2.2) if bot=='rok' else .006*dn*np.sin(a*5+n*3)+.004*n)
            if bot=='sarung':d=raise_(d,np.where(z>0,np.abs(x-.045+.02*(1-y))-.035,1),.006,.004)
            d=np.where(y>hem-.004,np.maximum(d,torso(x,y,z)+.0125),d);return np.maximum(np.maximum(shell(d,.008),bt-y),y-1.0)
        C.sdf('Rok',rk,(-.27,bt-.02,-.24),(.27,1.02,.24),.0032,'bot',['Hips','LeftUpperLeg','LeftLowerLeg','RightUpperLeg','RightLowerLeg'],dec=.26,wk=.075,**(dict(proj='cyl',us=4.5) if c.get('bpat') else {}))
    # ---------- feet
    stride=.45 if bot in('rok','sarung') else .75 if name in('karto',) else .9
    if c['shoe']=='kaki' or bot=='sarung' :
        a=np.load('foot.npz')
        for q in(1,-1):
            v=a['v'].copy();v[:,1]+=.008;v[:,0]*=q;C.parts.append(dict(n='Kaki',v=(v*sc).astype(f),t=a['t'],m='skin',us=6,b=[('Left' if q>0 else 'Right')+z for z in('LowerLeg','Foot')]))
        M['sandal']=dict(c=(.30,.19,.12) if c['shoe']=='kaki' else rgb(c['shoe']),t='worn.png',n='leather_n.png',ns=.5,r=.7);foot=np.load('foot.npz')['v']
        C.sdf('Sandal',lambda x,y,z:shoe(x,y,z,(.153,-.052),.225,.050)[1]*1.0,(-.25,-.01,-.13),(.25,.04,.21),.0022,'sandal',['LeftFoot','RightFoot'],dec=.4)
        def tali(x,y,z):
            X=np.abs(x)-.155;d=ell(X,y,z,(0,.030,.070),(.054,.040,.062));return smax(np.maximum(d,-(d+.005)),np.maximum(np.abs(z-.070-.3*np.abs(X))-.013,.012-y),.003)
        C.sdf('TaliSandal',tali,(-.23,0,.0),(.23,.09,.14),.0018,'sandal',['LeftFoot','RightFoot'],dec=.4)
        if bot=='pendek':
            # bare calves
            b0,b1=J['LeftLowerLeg'];C.sdf('Betis',lambda x,y,z:np.minimum(smin(cap(np.abs(x),y,z,(.129,.60,.012),(.139,.33,-.006),.058,.050),cap(np.abs(x),y,z,(.139,.33,-.006),(.146,.15,-.030),.050,.029),.02),1),(-.21,.14,-.08),(.21,.62,.09),.003,'skin',LEG[1:],dec=.3,us=6)
    else:
        M['sepatu']=dict(c=rgb(c['shoe']),t='heather.png',n='leather_n.png' if not c.get('sneak') else 'canvas_n.png',ns=.4,r=.5 if not c.get('sneak') else .8);M['sol']=dict(c=(.93,.91,.86) if c.get('sneak') or kid else (.10,.08,.08),r=.7);M['aks']=dict(c=rgb(c.get('sneak','EEEEEE')),r=.7)
        ht=c.get('boot') and .215
        def sf(i):
            def fn(x,y,z):
                q=shoe(x,y,z,(.146,-.050),.238 if not fem else .222,.045 if not fem else .042,ht or 0,lg=(-.008,.045));Z=z+.05;X=np.abs(x)-.146
                if i==1:return q[1]
                if i==2:s=(y-Z*.55);w=np.abs(((s+.1)%.016)-.008)-.0022;return smax(np.maximum(np.maximum(q[0]-.0035,-q[0]),w*.8),np.maximum(np.maximum(np.abs(X)-.018,.075-Z),np.maximum(Z-.155,.05-y)),.001)
                return q[0]+.0014*gauss(Z-.165+.6*X*X/.05,.0016)
            return fn
        fb=['LeftLowerLeg','LeftFoot','RightLowerLeg','RightFoot'] if ht else ['LeftFoot','RightFoot']
        C.sdf('Sepatu',sf(0),(-.24,-.01,-.13),(.24,.25 if ht else .13,.22),.0023,'sepatu',fb,dec=.35);C.sdf('Sol',sf(1),(-.24,-.01,-.13),(.24,.05,.22),.0022,'sol',['LeftFoot','RightFoot'],dec=.35)
        if c.get('sneak') or name=='rafi':C.sdf('TaliSepatu',sf(2),(-.2,.03,.0),(.2,.13,.13),.0015,'aks',['LeftFoot','RightFoot'],dec=.4)
        if bot=='pendek':
            M['kaos']=fab(rgb(c.get('kaos','F0E9DF')),n='knit_n.png')
            C.sdf('Betis',lambda x,y,z:smin(cap(np.abs(x),y,z,(.129,.62,.012),(.139,.33,-.006),.058,.050),cap(np.abs(x),y,z,(.139,.33,-.006),(.146,.05,-.025),.050,.036),.02),(-.21,.03,-.08),(.21,.69,.09),.003,'skin',LEG[1:],dec=.3,us=6)
            if bot=='pendek':C.sdf('KaosKaki',lambda x,y,z:smax(cap(np.abs(x),y,z,(.139,.33,-.006),(.146,.05,-.025),.054,.041)-.003*np.clip((y-.235)/.005,0,1),y-.262,.004),(-.21,.03,-.09),(.21,.28,.07),.0025,'kaos',LEG[1:],dec=.3)
    # ---------- hair & headwear (head space)
    HLs=([-.13,-.06,-.02,.012,.03,.06,.1],[-.055,-.045,-.008,.014,.050,.076,.086])
    if style!='hijab':
        C.sdf('HairCap',haircap(P,HLs,.0055),(-.11,-.09,-.13),(.11,.15,.11),.002,'hair',['Head'],dec=.4,**head)
    under={'peci':.048,'helm':.045,'topi':.052,'caping':.060}.get(hat,9);R=[];ell_g=lambda p:(p-SK[0])
    if style in('pendek','belah'):
        part=np.array([.035 if style=='belah' else .008,.13,-.02 if style=='belah' else -.05])
        for p in roots(430,HLs,.005):
            if p[1]>under:continue
            v=p-part;v[2]*=.6 if style=='belah' else 1;v/=np.linalg.norm(v)+1e-6;long=np.clip((p[1]-.02)/.08,0,1);R.append((p,v+rs.randn(3)*.22,(.030+.040*long)*(1+.3*rs.rand()),.0085+.003*rs.rand(),.38,.004+.006*rs.rand()+.006*long))
        C.add('Hair',locks(R,lambda p,d,t:(p-part)/(np.linalg.norm(p-part)+1e-6)+[0,-.55-.3*t,-.2]+ell_g(p)*(1.0),SK,rs,10),'hair',root=.68,dec=.6)
        if hat is None:
            R=[((x,.088-5*x*x,.080-5.5*x*x),((1 if x<.035 else -1)*.0+(-.9 if x<.035 else .9),.75,.45),.066,.0095,.42,.014+.006*rs.rand()) for x in np.linspace(-.060,.060,24)]
            C.add('Jambul',locks(R,lambda p,d,t:(d[0]*1.1,.5-1.5*t,-.35-.2*t),SK,rs,12),'hair',root=.8)
    if style=='keriting':
        L=[]
        for p in roots(330,HLs,.004):
            nn=(p-SK[0])/SK[1]**2;nn/=np.linalg.norm(nn);u=np.cross(nn,rs.randn(3));u/=np.linalg.norm(u);w=np.cross(nn,u);h=np.clip((p[1]+.03)/.12,.25,1)
            for k in range(2):
                t=np.linspace(0,2*np.pi*1.35,15);rq=.0088+.0035*rs.rand();o=p+nn*(.004+.018*k*h+.006*rs.rand())+(u*rs.randn()+w*rs.randn())*.003;Q=o+np.outer(np.cos(t)*rq,u)+np.outer(np.sin(t)*rq,w)+np.outer(t*.0018,nn);q=.0044*np.sin(np.linspace(.35,2.9,15))**.5;L.append(tube(Q,q,q,7,np.tile(nn,(15,1))))
        C.add('Hair',join(L),'hair',root=.8,dec=.75)
    if style in('bob','panjang'):
        ll=.15 if style=='bob' else .27;part=np.array([.022,.13,.0])
        for p in roots(520,HLs,.007):
            v=p-part;v/=np.linalg.norm(v)+1e-6;h=np.clip((p[1]+.05)/.18,0,1)
            if p[1]<-.02 and p[2]>-.02:continue
            R.append((p,v+rs.randn(3)*.08,(ll*(.62+.55*h))*(1+.10*rs.rand()),.0090+.003*rs.rand(),.36,.010+.007*rs.rand()+.004*h))
        BK=(np.array([0,.018,-.016]),np.array([.084,.115,.096]))
        def fh(p,d,t):
            sd=np.sign(p[0]-(.022 if p[1]>.04 else 0));fr=np.clip((p[2]-.0)/.035,0,1)*(p[1]>-.055 if True else 1);wide=abs(p[0])<.080
            x=sd*(1.9*fr*wide+.25*np.clip(p[1]*12,0,1))+(p[0]*(0 if p[1]>-.06 else (-6 if style=='bob' else .4)));return (x,-1.15+.55*fr*wide,-.30*(p[2]>-.05)-.35*fr)
        C.add('Hair',locks(R,fh,BK,rs,20),'hair',root=.72,dec=.6)
        R=[]
        for s_,x0,x1 in((-1,.016,-.060),(1,.026,.062)):
            for i in range(16):
                x=x0+(x1-x0)*i/15;R.append(((x,.094-5.0*(x-.02)**2,.076-6.5*x*x),(s_*1.6,.10,.15),(.135 if style=='bob' else .23)*(1+.2*rs.rand()),.0080,.4,.010+.006*rs.rand()))
        C.add('Poni',locks(R,fh,BK,rs,20),'hair',root=.8)
    if style in('sanggul','kuncir'):
        ties=[np.array([0,.045,-.120])] if style=='sanggul' else [np.array([.088,.035,-.030]),np.array([-.088,.035,-.030])]
        for p in roots(430,HLs,.007):
            T_=min(ties,key=lambda q:np.linalg.norm(q-p));v=T_-p;l=np.linalg.norm(v)
            if l>.012:R.append((p,v/l+rs.randn(3)*.07,min(l*1.1+.008,.13),.0085+rs.rand()*.003,.36,.007+.004*rs.rand()))
        C.add('Hair',locks(R,lambda p,d,t:(min(ties,key=lambda q:np.linalg.norm(q-p))-p)*20,SK,rs,12),'hair',root=.7,dec=.6)
        if style=='sanggul':
            L=[]
            for i in range(26):
                a=np.linspace(0,2*np.pi,22)+i*.24;r0=.006+.030*(i%13)/12;z0=.030*np.sqrt(np.clip(1-(r0/.040)**2,0,1));Q=np.stack([r0*np.cos(a),r0*np.sin(a)+.047,-.128-z0+.004*np.sin(a*2)],1);nn=np.stack([np.cos(a)*r0*20,np.sin(a)*r0*20,-np.ones(22)],1);L.append(tube(Q,np.full(22,.0062),np.full(22,.0046),8,nn))
            L.append(locks([((.030*np.cos(a),.047+.030*np.sin(a),-.116),(-np.sin(a),np.cos(a),0),.09,.010,.6,.008) for a in np.linspace(0,6.28,14)],lambda p,d,t:(-(p[1]-.047)*30,p[0]*30,-.05),SK,rs,12))
            C.add('Sanggul',join(L),'hair');M['konde']=dict(c=(.82,.62,.28),m=1,r=.28);C.add('Konde',wire([(-.06,.075,-.135),(0,.052,-.160),(.058,.030,-.140)],.0022),'konde',noao=1)
            C.add('KondeUjung',(lambda v,t:(v,t,np.zeros((len(v),2),f),np.zeros(len(v),f)))(*mesh(lambda x,y,z:sph(x,y,z,(-.062,.076,-.134),.0065),(-.08,.06,-.15),(-.05,.09,-.12),.001)),'konde')
        else:
            M['ikat']=dict(c=(.93,.45,.55),r=.5);R=[]
            for q in ties:
                s=np.sign(q[0])
                for i in range(26):a=rs.rand()*6.28;R.append((q+[s*.006,.010*np.cos(a),.010*np.sin(a)],(s*1.2,.7*np.cos(a)+.4,.7*np.sin(a)),.115+.03*rs.rand(),.0088,.45,.012))
                C.add('Ikat',circle((0,0,0),.0125,.0062,20),'ikat');w=C.parts[-1];v=(w['v']-C.hc);w['v']=(np.stack([v[:,2],v[:,1],v[:,0]],1)*1.0+C.hc+(q+[s*.004,0,0])*C.hs).astype(f)
            C.add('Kuncir',locks(R,lambda p,d,t:(np.sign(p[0])*(1.0-2.1*t),.3-2.4*t,.0),SK,rs,14),'hair',root=.8)
            R=[((x,.088-6*x*x,.081-6.0*x*x),(x*5,.30,.9),.056+.012*rs.rand(),.0100,.42,.010+.005*rs.rand()) for x in np.linspace(-.062,.062,28)]
            C.add('Poni',locks(R,lambda p,d,t:(p[0]*4,-.6-1.3*t,.35-.4*t),SK,rs,12),'hair',root=.8)
    if style=='hijab':
        M['hijab']=fab(rgb(c['hijab']),r=.75,n='canvas_n.png',ns=.3);S_=sc;hs=C.hs;hcn=C.hc
        def hj(x,y,z):   # evaluated in head space; body fields need body space
            bx,by,bz=(x*hs+hcn[0])/S_[0],(y*hs+hcn[1])/S_[1],(z*hs+hcn[2])/S_[2];X=np.abs(x);a=np.arctan2(x,z)
            d=ell(x,y,z,(0,.036,-.016),(.0975,.107,.114));d=smin(d,cap(x,y,z,(0,-.045,-.012),(0,-.13,-.012),.080,.078),.04)
            g=smin(rings(bx,by,bz,TR,2.2),sleeve(bx,by,bz,J,SR,.0)[0],.04)-gr
            dr=np.maximum((g-.015),1.225+.55*np.abs(bx)-.10*np.maximum(-bz,0)-by);d=smin(d,dr/hs*.9,.045)
            n=noise(x,y,z,14.);fo=np.clip((-.02-y)/.06,0,1);d=d-.0052*fo*ridge(26*(y*1.7+.55*X)+n*2.2+(x>0)*1.3)-.0022*(1-fo)*ridge(a*5+y*30+n*2)*np.clip((.0-z)/.03,0,1)
            face=np.sqrt((x/(.0635+.012*np.clip((.03-y)/.1,0,1)*0))**2+((y+.012)/.082)**2)-1;face=np.where(y<-.012,np.sqrt((x/.0635)**2+((y+.012)/.0835)**2)-1,face)*.064
            d=d-.0030*gauss(face-.006,.005)*(z>0)
            s=np.maximum(shell(d,.006),np.where(z>.0,-face,-1));s=np.maximum(s,1.232+.55*np.abs(bx)-.10*np.maximum(-bz,0)-by) if 1 else s
            return s
        C.sdf('Hijab',hj,(-.26,-.42,-.20),(.26,.16,.24),.0026,'hijab',['Head','Neck','Chest'],dec=.26,wk=.035,**head)
        M['ciput']=fab(tuple(np.array(rgb(c['hijab']))*.55));C.sdf('Ciput',lambda x,y,z:np.maximum(shell(ell(x,y,z,SK[0],SK[1]+.0055),.004),np.maximum(.052-y+.0*z,.03-z)),(-.1,.03,.02),(.1,.14,.11),.0018,'ciput',['Head'],dec=.35,**head)
    if hat=='peci':
        M['peci']=dict(c=(.055,.05,.06),t='heather.png',n='canvas_n.png',ns=.25,r=.95,ao=(.35,.35,.35))
        C.sdf('Peci',lambda x,y,z:(lambda yy:smax(np.maximum(ell(x,0*y,z,(0,0,-.012),(.0935,1,.1115))+.05*np.clip(yy-.05,0,.2)-.0015*(yy<.062),-ell(x,0*y,z,(0,0,-.012),(.086,1,.104))*(yy<.10)-(yy>=.10)),np.maximum(.043-yy,yy-.142+.006*np.clip(1-np.abs(x)/.02,0,1)),.004))(y-.16*(z+.0)),(-.12,.0,-.15),(.12,.19,.13),.002,'peci',['Head'],dec=.35,**head)
    if hat=='caping':
        M['caping']=dict(c=(.86,.69,.40),t='woven.png',n='woven_n.png',ns=.9,r=.85,ao=(.35,.22,.12));M['calp']=dict(c=(.45,.28,.14),r=.8)
        def cone(x,y,z):r=ln(x,0,z+.012);return (y-.196)*.86+r*.52,r
        C.sdf('Caping',lambda x,y,z:(lambda q:smax(smax(shell(q[0]-.0012*np.cos(q[1]*330),.0055),q[1]-.232,.003),-.1,.001))(cone(x,y,z)),(-.25,.03,-.26),(.25,.215,.24),.0024,'caping',['Head'],dec=.3,head=1,us=5)
        C.sdf('TepiCaping',lambda x,y,z:np.sqrt((ln(x,0,z+.012)-.230)**2+(y-.0535)**2)-.0055,(-.25,.03,-.26),(.25,.07,.24),.0022,'calp',['Head'],dec=.35,**head)
        C.add('TaliCaping',wire([(-.09,.09,-.01),(-.083,-.02,.012),(-.055,-.085,.030),(0,-.112,.045),(.055,-.085,.030),(.083,-.02,.012),(.09,.09,-.01)],.0020,(0,.3,1),40),'calp',noao=1)
    if hat=='helm':
        M['helm']=dict(c=(.96,.78,.12),r=.28,ao=(.45,.28,.05));SH=SK[1]+[.021,.024,.026]
        def hm(x,y,z):
            yy=y-.12*z;d=ell(x,y,z,SK[0],SH);d=smin(d,d-.0,.001)-.0055*np.clip(1-np.abs(np.abs(x)-0)/.010,0,1)*(yy>.05)-.0035*np.clip(1-np.abs(np.abs(x)-.034)/.006,0,1)*(yy>.06)
            s=np.maximum(shell(d,.005),.046-yy);b=np.maximum(np.maximum(d-np.where(z>.03,.034*np.clip((z-.03)/.05,0,1),0)-.010,-d-.003),np.abs(yy-.046)-.0032);return smin(s,b,.004)
        C.sdf('Helm',hm,(-.14,.01,-.17),(.14,.19,.17),.002,'helm',['Head'],dec=.35,**head)
    if hat=='topi':
        M['topi']=fab(rgb('B3242B'),r=.8);M['topiW']=fab(rgb('F3F1EA'))
        def tp(x,y,z):
            yy=y-.10*z;d=ell(x,y,z,SK[0],SK[1]+[.0155,.017,.0165]);a=np.arctan2(x,z+.012);d=d+.0016*gauss(np.sin(a*3),.05)*(yy>.06);s=np.maximum(shell(d,.004),.050-yy);return smin(s,sph(x,y,z,(0,SK[0][1]+.111,-.012),.006),.002)
        C.sdf('Topi',tp,(-.12,.02,-.15),(.12,.17,.12),.002,'topi',['Head'],dec=.35,**head)
        C.sdf('LidahTopi',lambda x,y,z:np.maximum(np.maximum(ell(x,0*y,z,(0,0,.055),(.074,1,.105)),-ell(x,y,z,SK[0],SK[1]+[.012,.014,.013])),np.maximum(np.abs(y-.062-.10*(z-.08)+5.0*x*x)-.0028,.03-z)),(-.1,.0,.02),(.1,.09,.18),.0018,'topiW' if 0 else 'topi',['Head'],dec=.35,**head)
    if c.get('kaca'):
        M['bingkai']=dict(c=rgb(c['kaca']),r=.3,m=.6 if name=='nenek' else 0);M['glass']=dict(c=(.75,.9,.95),r=.03,a=.10);w=.0013 if name=='nenek' else .0021
        for s in(1,-1):
            g=(s*.0342,.001,.0955);C.add('Kacamata',circle(g,.0252,w,48,.0225),'bingkai',noao=1);C.add('Gagang',wire([(s*.0592,.004,.0945),(s*.077,.006,.06),(s*.088,.008,.005),(s*.0895,.006,-.012),(s*.088,-.012,-.030)],w,(0,1,0)),'bingkai',noao=1)
            a=np.linspace(0,2*np.pi,40,endpoint=False);v=np.r_[[g],np.stack([g[0]+.0248*np.cos(a),g[1]+.0222*np.sin(a),np.full(40,g[2])],1)].astype(f);C.add('Lens',(v,np.array([[0,i+1,(i+1)%40+1] for i in range(40)],np.int32),v[:,:2],np.zeros(41,f)),'glass',noao=1)
        C.add('Jembatan',wire([(-.0095,.003,.0955),(0,.0065,.1015),(.0095,.003,.0955)],w),'bingkai',noao=1)
    if c.get('kumis') or c.get('janggut'):
        H=head_fn(P)
        def surf(th,y):
            r=np.full(len(th),.14)
            for _ in range(40):r=r-np.clip(H((np.sin(th)*r).astype(f),y.astype(f),(np.cos(th)*r).astype(f)),-.004,.01)
            return np.stack([np.sin(th)*r,y,np.cos(th)*r],1)
        R=[]
        if c.get('kumis'):
            for s in(1,-1):
                x=np.linspace(.002,.021,14)
                for row in range(2):
                    for p in surf(np.arcsin(x/.1)*s,-.0445-.0028*row-.10*x):R.append((p+[0,0,.0006],(s*.7,-.8,.3)+rs.randn(3)*.08,.013+.004*rs.rand(),.0032,.5,.003))
        if c.get('janggut'):
            th=(rs.rand(80)*2-1)*.30
            for p in surf(th,-.085-.018*rs.rand(80)):R.append((p,(0,-1,.35)+rs.randn(3)*.15,.045+.02*rs.rand(),.0042,.45,.004))
        C.add('Kumis',locks(R,lambda p,d,t:(np.sign(p[0])*.3 if c.get('kumis') else -p[0]*8,-1,-.1),(np.array([0,-.05,.012]),np.array([.066,.06,.080])),rs,9),'hair',root=.75)
    C.arms(sx);C.save({});p=pickle.load(open(f'out/{name}.pkl','rb'));p['stride']=stride;pickle.dump(p,open(f'out/{name}.pkl','wb'))
if __name__=='__main__':
    for n in sys.argv[1:]:build(n)
