from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import math
AB=lambda s:ImageFont.truetype('/root/.fonts/ArchivoBlack.ttf',s)
def load(p,c=1.12):
    im=Image.open(p).convert('RGB').resize((1080,1920),Image.LANCZOS)
    im=ImageEnhance.Contrast(im).enhance(c);im=ImageEnhance.Color(im).enhance(1.15);return im.convert('RGBA')
A=load('/tmp/fx/clean/thA.jpg');B=load('/tmp/fx/clean/thB.jpg')
# diagonal split: left-top Majapahit, right-bottom Sumatra future
m=Image.new('L',(1080,1920),0);d=ImageDraw.Draw(m)
x0,x1=760,320  # seam from top (x=760) to bottom (x=320)
d.polygon([(x0,0),(1080,0),(1080,1920),(x1,1920)],fill=255);m=m.filter(ImageFilter.GaussianBlur(2))
im=A.copy();im.paste(B,(0,0),m)
# glowing rift on the seam
g=Image.new('RGBA',im.size,(0,0,0,0));gd=ImageDraw.Draw(g)
for w,a in [(60,60),(30,120),(12,220),(4,255)]:
    gd.line([(x0,0),(x1,1920)],fill=(150,240,255,a),width=w)
im.alpha_composite(g.filter(ImageFilter.GaussianBlur(10)));im.alpha_composite(g.filter(ImageFilter.GaussianBlur(2)))
# top gradient for text
h=900;gr=Image.new('L',(1,h))
for y in range(h):gr.putpixel((0,y),int(215*(1-y/h)**1.5))
blk=Image.new('RGBA',(1080,h),(0,0,0,255));blk.putalpha(gr.resize((1080,h)));im.alpha_composite(blk,(0,0))
d=ImageDraw.Draw(im)
d.rounded_rectangle((60,96,400,166),18,fill=(255,213,74,255));d.text((230,131),'WHAT IF! #49',font=AB(40),fill=(17,17,17),anchor='mm')
def st(xy,s,f,fill,blur=14):
    sh=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(sh).text((xy[0],xy[1]+8),s,font=f,fill=(0,0,0,210),anchor='mm');im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(im).text(xy,s,font=f,fill=fill,anchor='mm')
y=300
for i,(ln,col) in enumerate([('PROVINSIMU',(255,255,255)),('DARI SEMESTA',(255,255,255)),('LAIN?',(255,213,74))]):
    f=AB(190 if i==2 else 132)
    while d.textlength(ln,font=f)>1000:f=AB(f.size-6)
    st((540,y),ln,f,col);y+=int(f.size*1.02)+(20 if i==1 else 0)
# small tags for each half
def tag(x,y,s,bg,fg):
    f=AB(40);w=d.textlength(s,font=f);d.rounded_rectangle((x-w/2-24,y-38,x+w/2+24,y+38),14,fill=bg);d.text((x,y),s,font=f,fill=fg,anchor='mm')
tag(235,1010,'JAWA · MAJAPAHIT',(180,40,25,235),(255,236,200))
tag(790,860,'SUMATRA · MASA DEPAN',(20,120,150,235),(220,250,255))
c=Image.open('/tmp/fx/char18/c0020.png').convert('RGBA');c=c.crop(c.getbbox())
im.alpha_composite(c,(1080-c.width,1920-c.height))
im.convert('RGB').save('/tmp/fx/th/2026-12-18_provinsi_youtube.jpg',quality=93)
im.convert('RGB').resize((540,960)).save('/tmp/fx/th/prev.jpg')
