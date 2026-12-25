import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G, zoom
from head import eyecurve,lipy,lids,D
rs=np.random.RandomState(3)
def sv(a,n):Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).save('tex/'+n)
def nrm(h,k,n):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k
    N=np.stack([-dx,dy,np.ones_like(h)],-1);N/=np.linalg.norm(N,axis=-1)[...,None];sv(N*.5+.5,n)
def wn(s,sg):
    a=G(rs.randn(s,s),sg,mode='wrap');return a/a.std()
def fabrics():
    s=1024;y,x=np.mgrid[:s,:s]/s
    # twill, canvas, knit, leather, nylon
    tw=np.sin(2*np.pi*(x*64+y*64))*.5+np.sin(2*np.pi*x*128)*.25+wn(s,1)*.12;nrm(tw,.55,'twill_n.png')
    cv=np.sin(2*np.pi*x*80)*np.sin(2*np.pi*y*80)*.6+wn(s,1)*.15;nrm(cv,.6,'canvas_n.png')
    k=30;u=(x*k)%1;ph=(y*k*1.3//1);kn=np.abs(np.sin(np.pi*x*k))*(.7+.3*np.cos(2*np.pi*(y*39+np.abs(u-.5)*1.2)));nrm(kn,1.6,'knit_n.png')
    le=-np.abs(wn(s,5))*.6-np.abs(wn(s,2.5))*.3;nrm(G(le,1,mode='wrap'),1.2,'leather_n.png')
    ny=np.sin(2*np.pi*x*110)*.15+np.sin(2*np.pi*y*110)*.15+wn(s,14)*.9;nrm(ny,.7,'nylon_n.png')
    sk=wn(s,1.6)*.35+wn(s,4)*.3;nrm(sk,.16,'skin_n.png')
    for n,a,b in(('heather',.035,.02),('worn',.03,.045)):
        g=.90+a*wn(s,1)+b*.6*wn(s,40)+.02*wn(s,8);sv(np.repeat(g[...,None],3,2),n+'.png')
    # hair strands u across, v along
    h=G(rs.randn(1024,1024),(60,1.3),mode='wrap');h/=h.std();h2=G(rs.randn(1024,1024),(90,5),mode='wrap');h2/=h2.std()
    nrm(h*.7+h2*1.2,.55,'hair_n.png');sv(np.repeat((.80+.10*h+.09*h2)[...,None],3,2),'hair.png')
def iris(n,c1,c2):
    s=1024;y,x=(np.mgrid[:s,:s]/s-.5)*2.4;r=np.hypot(x,y);a=np.arctan2(y,x)
    fib=np.interp(a,np.linspace(-np.pi,np.pi,400),np.r_[(q:=rs.rand(399)),q[0]]);fib2=np.interp(a,np.linspace(-np.pi,np.pi,130),np.r_[(q:=rs.rand(129)),q[0]])
    R=.50;m=np.clip(r/R,0,1);C=np.array(c1)*(1-m[...,None])+np.array(c2)*m[...,None]
    I=C*(.62+.5*fib*.6+.35*fib2)[...,None]*(1.15-.35*(y>0)*np.clip(-y/R+.1,0,1))[...,None]
    I*= (1+.55*np.clip((y/R),0,1)*np.exp(-((r-.32)/.12)**2))[...,None]
    I*= (1-.75*np.clip((r-.41)/.09,0,1))[...,None]
    I=I*np.clip((r-.19)/.035,0,1)[...,None]+.008
    w=np.array([.93,.91,.90])*(1-.10*np.clip((r-.6)/.5,0,1))[...,None]*np.array([1,.97,.96])
    hl=np.clip((.085-np.hypot(x+.17,y+.20))/.02,0,1)[...,None]+.5*np.clip((.04-np.hypot(x-.16,y-.19))/.02,0,1)[...,None];I=I*(1-hl)+hl*np.array([1,1,.98])
    e=np.clip((r-.485)/.035,0,1)[...,None];sv(I*(1-e)+w*e,n)
def face(n,P,skin,lip,blush=1,freck=0,stub=None,brown=.0,line=.55):
    W,H=1536,2560;Y,X=np.mgrid[:H,:W];x=((X+.5)/W-.5)*.24;y=.16-(Y+.5)/H*.40
    x=x.astype(np.float32);y=y.astype(np.float32);sk=np.array(skin);C=np.ones((H,W,3))*sk
    def mix(m,c):
        nonlocal C;m=np.clip(m,0,1)[...,None];C=C*(1-m)+np.array(c)*m
    g=lambda a,s:np.exp(-(a/s)**2);ax=np.abs(x);red=sk*np.array([1.0,.62,.56])
    q=G(rs.randn(H//8,W//8),3);q=zoom(q/q.std(),8,order=1);C*=(1+.018*q+.012*G(rs.randn(H,W),1.2)/.24)[...,None]
    mix(.42*blush*g(np.hypot(ax-.043,(y+.028)*1.2),.020),red);mix(.34*blush*g(np.hypot(x,y+.028),.012),red);mix(.4*g(np.hypot(ax-.09,y+.004),.02),red)
    mix(.22*g(np.hypot(x,y+.09),.018),red);mix(.30*g(np.hypot((ax-P['ex'])*.8,y-P['ey']-.004),.022),sk*np.array([.72,.52,.50]))
    if stub:mix(stub[3]*np.clip((-.036-y)/.02,0,1)*np.clip((y+.13)/.03,0,1),stub[:3])
    if freck:
        for _ in range(150):
            a,b=rs.randn()*.032,-.018+rs.randn()*.010
            if abs(a)<.062:
                rr=.0006+rs.rand()*.0007;j=int((a/.24+.5)*W);i=int((.16-b)/.40*H);w=slice(i-16,i+16),slice(j-16,j+16);m=np.zeros((H,W));m[w]=g(np.hypot(x[w]-a,y[w]-b),rr)*freck;C[w]=C[w]*(1-m[w][...,None])+sk*np.array([.60,.40,.32])*m[w][...,None]
    u=x/P['mw'];b=np.clip(1-u*u,0,1);ly=lipy(x,P);L=P['lip'];up=.0074*L*b**.6*(1-.25*g(x,.004));lo=.0090*L*b**.55
    m=((y<ly+up)&(y>ly-lo)&(np.abs(u)<1)).astype(float);m=G(m,3.2);mix(m*.9,np.array(lip)*(1+.10*G(rs.randn(H,W),(9,1.5))/.09)[...,None]*.97 if 0 else lip)
    mix(.85*g(y-ly,.0008+.0003*b)*(np.abs(u)<1.04),np.array(lip)*.30)
    op=lids(x,y,P);mix(line*g(op-.0006,.0014)*(y>P['ey']-.004),sk*.22);mix(.4*g(op-.0006,.0011)*(y<=P['ey']-.004),sk*np.array([.55,.35,.33]))
    sv(C,n)
if __name__=='__main__':fabrics()
