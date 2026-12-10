import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
H='/root/.fonts/'
def F(n,s): return ImageFont.truetype(H+n,s)
AB=lambda s:F('ArchivoBlack-Regular.ttf',s)
def DM(s):
    f=F('DMSans-VF.ttf',s)
    try: f.set_variation_by_name('Bold')
    except Exception as e: print(e, f.get_variation_names())
    return f
def base(fr,crop_y=0,boost=1.12):
    im=Image.open(fr).convert('RGB')
    im=ImageEnhance.Contrast(im).enhance(boost); im=ImageEnhance.Color(im).enhance(1.15)
    return im.convert('RGBA')
def grad(im,top=True,h=760,a=200):
    g=Image.new('L',(1,h));
    for y in range(h): g.putpixel((0,y),int(a*(1-y/h)**1.6) if top else int(a*(y/h)**1.6))
    g=g.resize((1080,h)); blk=Image.new('RGBA',(1080,h),(0,0,0,255)); blk.putalpha(g)
    im.alpha_composite(blk,(0,0 if top else 1920-h))
def text(d,xy,s,font,fill,anchor='mm',sw=0,sf=(0,0,0)):
    d.text(xy,s,font=font,fill=fill,anchor=anchor,stroke_width=sw,stroke_fill=sf)
def shadow_text(im,xy,s,font,fill,anchor='mm',blur=14):
    sh=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(sh).text((xy[0],xy[1]+8),s,font=font,fill=(0,0,0,200),anchor=anchor)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)));ImageDraw.Draw(im).text(xy,s,font=font,fill=fill,anchor=anchor)
def yons(im,cf,scale=1.0,dx=0,dy=0):
    c=Image.open(cf).convert('RGBA');bb=c.getbbox();c=c.crop(bb)
    if scale!=1: c=c.resize((int(c.width*scale),int(c.height*scale)),Image.LANCZOS)
    im.alpha_composite(c,(1080-c.width+dx,1920-c.height+dy))
import json
cfg=json.load(open(sys.argv[1]));out=sys.argv[2];cf=cfg['char'];ep=cfg['ep']
c=cfg['yt'];im=base(c['frame']);grad(im,True,820,215);d=ImageDraw.Draw(im)
d.rounded_rectangle((60,96,400,166),18,fill=(255,213,74,255));text(d,(230,131),f'WHAT IF! #{ep}',AB(40),(17,17,17))
y=300
for i,ln in enumerate(c['lines']):
    big=i==len(c['lines'])-1;f=AB(190 if big else 150)
    while d.textlength(ln,font=f)>1000:f=AB(f.size-8)
    shadow_text(im,(540,y),ln,f,(255,213,74) if big else (255,255,255));y+=int(f.size*1.0)
yons(im,cf,1.0,0,0);im.convert('RGB').save(out+'/thumb_youtube.jpg',quality=92)
c=cfg['tt'];im=base(c['frame'],boost=1.18);grad(im,True,900,225);d=ImageDraw.Draw(im)
def block(y,s_,font,bg,fg):
    while d.textlength(s_,font=font)>840:font=AB(font.size-6)
    w=d.textlength(s_,font=font);x0=470-w/2
    d.rounded_rectangle((x0-30,y-font.size*0.62,x0+w+30,y+font.size*0.62),16,fill=bg);text(d,(x0+w/2,y),s_,font,fg)
block(300,c['lines'][0],AB(100),(230,40,40,255),(255,255,255));block(460,c['lines'][1],AB(100),(255,255,255,255),(17,17,17))
shadow_text(im,(470,620),c['sub'],DM(58),(255,255,255))
yons(im,cf,0.85,-20,0);im.convert('RGB').save(out+'/thumb_tiktok.jpg',quality=92)
c=cfg['ig'];im=base(c['frame'],boost=1.05);d=ImageDraw.Draw(im)
v=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(v).rectangle((0,560,1080,1060),fill=(0,0,0,120));im.alpha_composite(v.filter(ImageFilter.GaussianBlur(60)))
f=DM(104)
while d.textlength(c['lines'][0],font=f)>980:f=DM(f.size-6)
shadow_text(im,(540,700),c['lines'][0],f,(255,255,255),blur=18)
f=AB(150)
while d.textlength(c['lines'][1],font=f)>980:f=AB(f.size-8)
shadow_text(im,(540,830),c['lines'][1],f,(255,213,74),blur=18)
shadow_text(im,(540,960),c['lines'][2],DM(56),(255,255,255))
yons(im,cf,0.7,-20,0);im.convert('RGB').save(out+'/thumb_instagram.jpg',quality=92)
