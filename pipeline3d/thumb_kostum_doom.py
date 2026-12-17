import sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
src,out=sys.argv[1],sys.argv[2]
im=Image.open(src).convert('RGBA');A=np.array(im).astype(float);R,G,B,Al=A[...,0],A[...,1],A[...,2],A[...,3]
ox,oy=350,1153
H,W=Al.shape;yy,xx=np.mgrid[0:H,0:W]
lum=(0.3*R+0.59*G+0.11*B)/255
red=(R>120)&(G<90)&(B<90)&(Al>0)
dred=(R>70)&(R<140)&(G<40)&(B<45)&(Al>0)
cloak=(red|dred)&(yy>oy+395)
# cloak -> deep green (keep shading)
k=np.clip(lum/0.38,0,1.4)
for c,v in zip((0,1,2),(46,92,52)):A[...,c]=np.where(cloak,np.clip(v*k,0,255),A[...,c])
# shirt grey -> steel armour with vertical gradient
grey=(abs(R-G)<12)&(abs(G-B)<14)&(R>120)&(R<200)&(Al>0)&(yy>oy+400)
g=np.clip(1.25-(yy-(oy+400))/700,0.55,1.25)+0.18*np.sin((xx-ox)/18.0)*0
for c,v in zip((0,1,2),(150,158,166)):A[...,c]=np.where(grey,np.clip(v*g*(lum/0.62),0,255),A[...,c])
# waving hand -> steel gauntlet
skin=(R>170)&(G>100)&(G<170)&(B<120)&(Al>0)
hand=skin&(xx<ox+250)&(yy>oy+250)&(yy<oy+520)
for c,v in zip((0,1,2),(160,168,176)):A[...,c]=np.where(hand,np.clip(v*np.clip(0.75+0.5*(1-(yy-oy-250)/270),0.6,1.3),0,255),A[...,c])
body=Image.fromarray(A.astype(np.uint8))
# hood behind head
hood=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(hood)
cx=ox+385;top=oy-40
pts=[(cx-215,oy+430),(cx-230,oy+200),(cx-180,oy+40),(cx-60,top),(cx+70,top),(cx+190,oy+40),(cx+235,oy+200),(cx+225,oy+430)]
d.polygon(pts,fill=(14,14,14,255));
inner=[(x+(cx-x)*0.07,y+(12 if y<oy+100 else 0)) for x,y in pts]
d.polygon(inner,fill=(38,78,44,255))
# hood fold shading
d.polygon([(cx-60,top+20),(cx+70,top+20),(cx+150,oy+60),(cx-140,oy+60)],fill=(30,64,36,255))
hood=hood.filter(ImageFilter.GaussianBlur(0.6))
res=Image.new('RGBA',im.size,(0,0,0,0));res.alpha_composite(hood);res.alpha_composite(body)
d=ImageDraw.Draw(res)
# chest plate lines, rivets, gold clasp
for x in (ox+330,ox+420):d.line([(x,oy+470),(x,oy+760)],fill=(70,74,80,255),width=6)
d.line([(ox+305,oy+560),(ox+445,oy+560)],fill=(70,74,80,255),width=6)
for x,y in [(ox+325,oy+490),(ox+425,oy+490),(ox+325,oy+620),(ox+425,oy+620)]:d.ellipse((x-7,y-7,x+7,y+7),fill=(210,215,222,255),outline=(20,20,20,255),width=3)
for x in (ox+300,ox+455):d.ellipse((x-24,oy+405,x+24,oy+453),fill=(214,170,60,255),outline=(20,20,20,255),width=5)
d.line([(ox+300,oy+429),(ox+455,oy+429)],fill=(214,170,60,255),width=8)
# gauntlet ridges
for i in range(3):d.line([(ox+125+i*25,oy+300),(ox+110+i*25,oy+380)],fill=(70,74,80,255),width=4)
res.save(out)
