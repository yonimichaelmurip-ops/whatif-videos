import os,sys
from PIL import Image
FR,CH,OUT='/tmp/fx/fr','/tmp/fx/char_malam','/tmp/fx/comp'
os.makedirs(OUT,exist_ok=True)
def sm(x):x=min(1,max(0,x));return x*x*(3-2*x)
def vis(t):
    a=1-sm((t-2.15)/0.25)
    a=max(a,sm((t-10.0)/0.25)*(1-sm((t-13.75)/0.25)))
    a=max(a,sm((t-39.13)/0.25))
    return a
i,n=int(sys.argv[1]),int(sys.argv[2])
for f in range(758*i//n,758*(i+1)//n):
    im=Image.open(f'{FR}/s{f:04d}.jpg').convert('RGBA');a=vis(f/15)
    if a>0.001:
        c=Image.open(f'{CH}/c{f:04d}.png').convert('RGBA')
        if a<0.999:
            al=c.getchannel('A').point(lambda v:int(v*a));c.putalpha(al)
        im.alpha_composite(c)
    im.convert('RGB').save(f'{OUT}/m{f:04d}.jpg',quality=94)
