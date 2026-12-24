import numpy as np
from PIL import Image,ImageDraw,ImageFilter
g=np.load('/tmp/mi/geo.npz');P,UV,I=g['P'],g['UV'],g['I']
S=1024
orig=np.asarray(Image.open('/tmp/mi/2_Ch03_1001_Diffuse.png').convert('RGB').resize((S,S),Image.LANCZOS)).astype(np.int16)
lab=Image.new('L',(S,S),0);dr=ImageDraw.Draw(lab)
def region(c):
    x,y,z=c;ax=abs(x)
    if (y>1.40 and ax<0.3):return 1
    if y<0.09:return 9
    if y<0.935 and ax<0.3:return 8
    if y<0.99 and ax<0.3:return 7
    if ax>=0.43:return 6
    if ax>=0.40:return 5
    if ax>0.2:return 4
    if y>1.36:
        return 5 if (z>0.02 and y<1.43) else 2
    if y<1.12:return 3
    if y<1.14:return 5
    if z>0.0 and ax<0.055:return 3
    if z>0.0 and ax<0.075:return 5
    return 4
for t in I:
    c=P[t].mean(0);r=region(c)
    pts=[(float(u*S),float(v*S)) for u,v in UV[t]]
    dr.polygon(pts,fill=r*20)
comp=np.load('/tmp/mi/comp.npy')
hz=Image.new('L',(S,S),0);dh=ImageDraw.Draw(hz)
for t in I:
    x,y,z=P[t].mean(0)
    if comp[t[0]]==15794:zone=2
    elif comp[t[0]]==6450 and y>1.40 and (z<-0.01 or y>1.575):zone=2
    elif comp[t[0]]==6450 and (y>1.40 or (y>1.355 and z>-0.03 and abs(x)<0.08)):zone=1
    else:continue
    dh.polygon([(float(u*S),float(v*S)) for u,v in UV[t]],fill=zone*100)
hz=np.asarray(hz.filter(ImageFilter.MaxFilter(3)))//100
_raw=np.asarray(lab)//20;_dil=np.asarray(lab.filter(ImageFilter.MaxFilter(5)))//20;lab=np.where(_raw>0,_raw,_dil)
o=orig.astype(np.float32);L=o.mean(2)
R,G,B=o[...,0],o[...,1],o[...,2]
out=o.copy()
def put(mask,col,ref):
    m=mask
    if not m.any():return
    sh=np.clip(L[m]/max(ref,1),0.7,1.2)
    out[m]=np.array(col)[None,:]*sh[:,None]
skinref=np.median(L[(lab==6)]) if (lab==6).any() else 120
put(lab==6,(236,196,170),skinref)
for k,col in [(2,(28,30,36)),(3,(26,28,33)),(4,(34,44,74)),(5,(40,128,132)),(7,(20,20,22)),(9,(26,26,28))]:
    m=lab==k;put(m,col,np.median(L[m]) if m.any() else 100)
m=lab==8;put(m,(232,230,224),np.median(L[m]))
# head: by colour
h=lab==1
skin=h&(R>=G)&(G>=B-5)&(R-B>18)&(L>40)&(L<230)&~((R>150)&(G<90))
red=h&(R>140)&(G<90)&(B<90)
hair=h&~skin&~red&(L<110)
fz=(hz==1);hzz=(hz==2)
lines=fz&(L<0.42*np.median(L[fz]))
fsk=fz&~lines
put(fsk,(238,198,172),np.median(L[fsk]))
out[lines]=np.array([70,52,48])[None,:]*np.ones((lines.sum(),1))
put(hzz,(206,204,230),np.median(L[hzz]))
A=np.full((S,S),255,np.uint8);A[(hair|red)]=0
rows=np.arange(S)[:,None]*np.ones((1,S));redall=(R>140)&(G<95)&(B<95)&(rows<0.2*S);A[redall]=0
from PIL import ImageDraw as _D
im2=Image.fromarray(np.clip(out,0,255).astype(np.uint8));d2=_D.Draw(im2)
for (cx,cy) in [(0.7+243/450*0.3,214/525*0.35),(0.7+243/450*0.3,297/525*0.35)]:
    X,Y=cx*S,cy*S
    d2.ellipse([X-6,Y-13,X+6,Y+13],fill=(240,240,240))
    d2.ellipse([X-5.5,Y-6,X+5.5,Y+6],fill=(50,165,215));d2.ellipse([X-2.5,Y-2.5,X+2.5,Y+2.5],fill=(15,20,30))
    d2.arc([X-7,Y-14,X+7,Y+14],start=-100,end=100,fill=(45,32,30),width=3)
out=np.asarray(im2).astype(np.float32)
rgba=np.dstack([np.clip(out,0,255).astype(np.uint8),A]);Image.fromarray(rgba,'RGBA').save('/home/user/whatif-videos/pipeline3d/assets/hero_silver.png')
Image.fromarray((lab*20).astype(np.uint8)).save('/tmp/mi/lab.png')
# hair-puff vertices to shrink: head verts whose uv pixel is hair/red and far from head centre
hc=np.array([0,1.49,-0.02])
uvp=np.clip((UV*S).astype(int),0,S-1)
isH=(hair|red)[uvp[:,1],uvp[:,0]]
d=np.linalg.norm(P-hc,axis=1)
sel=np.where((P[:,1]>1.40)&(np.abs(P[:,0])<0.3)&(d>0.112)&~((P[:,2]>0.04)&(np.abs(P[:,0])<0.1)&(P[:,1]<1.58)))[0]
import json;side=np.where((P[:,1]>1.40)&(np.abs(P[:,0])>0.105)&(np.abs(P[:,0])<0.4)&(P[:,1]<1.75))[0]
comp=np.load('/tmp/mi/comp.npy');hide=np.where(np.isin(comp,[8527,9250,9284,9302,9562,9757,11996,12336]))[0]
side=np.where((comp==15794)&(np.abs(P[:,0])>0.095)&(P[:,1]>1.42))[0]
json.dump({'c':hc.tolist(),'idx':[],'side':side.tolist(),'hide':hide.tolist()},open('/home/user/whatif-videos/pipeline3d/assets/hero_puffs.json','w'))
print(len(sel),d[sel].max() if len(sel) else 0)
