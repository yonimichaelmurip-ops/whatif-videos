import sys
from PIL import Image
src,dst,n,t_out,t_in=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5])
import os;os.makedirs(dst,exist_ok=True)
sm=lambda x:(lambda y:y*y*(3-2*y))(min(1,max(0,x)))
for f in range(n):
    t=f/15
    if t<t_out-0.4: a,dy=1,0
    elif t<t_out: u=sm((t-t_out+0.4)/0.4); a,dy=1-u,int(260*u)
    elif t<t_in+0.15: a,dy=0,0
    else: u=sm((t-t_in-0.15)/0.45); a,dy=u,int(260*(1-u))
    fp=f'{src}/c{f:04d}.png'
    if not os.path.exists(fp):
        Image.new('RGBA',(1080,1920),(0,0,0,0)).save(f'{dst}/c{f:04d}.png');continue
    im=Image.open(fp).convert('RGBA');out=Image.new('RGBA',im.size,(0,0,0,0))
    if a>0:
        if a<1: im.putalpha(im.getchannel('A').point(lambda v:int(v*a)))
        out.paste(im,(0,dy),im)
    out.save(f'{dst}/c{f:04d}.png')
