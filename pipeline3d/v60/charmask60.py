# Uncle Yons overlay: slide out after hook, slide in before CTA, soft drop shadow so he blends with the scene
import sys,os
from PIL import Image,ImageFilter
src,dst,n,t_out,t_in=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5])
os.makedirs(dst,exist_ok=True)
sm=lambda x:(lambda y:y*y*(3-2*y))(min(1,max(0,x)))
EMPTY=Image.new('RGBA',(1080,1920),(0,0,0,0))
for f in range(n):
    t=f/int(os.environ.get('CF','15'))
    if t<t_out-0.4: a,dy=1,0
    elif t<t_out: u=sm((t-t_out+0.4)/0.4); a,dy=1-u,int(260*u)
    elif t<t_in+0.15: a,dy=0,0
    else: u=sm((t-t_in-0.15)/0.45); a,dy=u,int(260*(1-u))
    fp=f'{src}/c{f:04d}.png'
    if a<=0 or not os.path.exists(fp): EMPTY.save(f'{dst}/c{f:04d}.png');continue
    im=Image.open(fp).convert('RGBA')
    al=im.getchannel('A')
    sh=Image.new('RGBA',im.size,(8,6,12,0));sh.putalpha(al.point(lambda v:int(v*0.55)).filter(ImageFilter.GaussianBlur(28)))
    out=Image.new('RGBA',im.size,(0,0,0,0));out.alpha_composite(sh,(-18,22));out.alpha_composite(im)
    if a<1: out.putalpha(out.getchannel('A').point(lambda v:int(v*a)))
    o2=Image.new('RGBA',im.size,(0,0,0,0));o2.paste(out,(0,dy),out);o2.save(f'{dst}/c{f:04d}.png')
