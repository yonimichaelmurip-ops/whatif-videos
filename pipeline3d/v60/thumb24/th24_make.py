from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
import json
AB=lambda s:ImageFont.truetype('/root/.fonts/ArchivoBlack.ttf',s)
im=Image.open('/tmp/fx/w1_2x.jpg').convert('RGB').resize((1080,1920),Image.LANCZOS)
im=ImageEnhance.Contrast(im).enhance(1.35);im=ImageEnhance.Color(im).enhance(1.35);im=ImageEnhance.Brightness(im).enhance(0.92)
# side shading on the cone: darker on the left (away from sun), small-res mask then upscale
m=Image.new('L',(270,480),0);d=ImageDraw.Draw(m)
d.polygon([(135,197),(0,280),(0,480),(150,480)],fill=120);m=m.filter(ImageFilter.GaussianBlur(14)).resize((1080,1920),Image.BILINEAR)
dark=Image.new('RGB',im.size,(40,26,36));im=Image.composite(dark,im,m)
# bottom vignette
v=Image.new('L',(1,1920));[v.putpixel((0,y),int(170*max(0,(y-1350)/570)**1.3)) for y in range(1920)];im=Image.composite(Image.new('RGB',im.size,(12,8,10)),im,v.resize((1080,1920)))
im=im.convert('RGBA')
# teleport beam on the summit
SX,SY=540,800
g=Image.new('RGBA',(270,480),(0,0,0,0));gd=ImageDraw.Draw(g)
for w,a in [(26,60),(14,120),(6,230)]:gd.rectangle((SX/4-w/2,0,SX/4+w/2,SY/4),fill=(150,215,255,a))
gd.ellipse((SX/4-40,SY/4-10,SX/4+40,SY/4+10),fill=(170,225,255,160))
glow=g.filter(ImageFilter.GaussianBlur(10)).resize((1080,1920),Image.BILINEAR)
core=Image.new('RGBA',(1080,1920),(0,0,0,0));cd=ImageDraw.Draw(core);cd.rectangle((SX-5,0,SX+5,SY),fill=(235,248,255,235));cd.ellipse((SX-70,SY-14,SX+70,SY+14),outline=(220,245,255,220),width=5)
fade=Image.new('L',(1,1920));[fade.putpixel((0,y),int(255*min(1,y/700))) for y in range(1920)];fade=fade.resize((1080,1920))
for L in (glow,core):
    a=ImageChops.multiply(L.getchannel('A'),fade);L.putalpha(a)
    rgb=Image.new('RGB',im.size,(0,0,0));rgb.paste(L.convert('RGB'),(0,0),a);im=Image.fromarray(__import__('numpy').minimum(255,__import__('numpy').asarray(im.convert('RGB'),dtype='uint16')+__import__('numpy').asarray(rgb,dtype='uint16')).astype('uint8')).convert('RGBA')
# top dark for title
h=700;gr=Image.new('L',(1,h));[gr.putpixel((0,y),int(190*(1-y/h)**1.4)) for y in range(h)]
blk=Image.new('RGBA',(1080,h),(14,10,30,255));blk.putalpha(gr.resize((1080,h)));im.alpha_composite(blk,(0,0))
d=ImageDraw.Draw(im);d.rounded_rectangle((60,96,400,166),18,fill=(255,213,74,255));d.text((230,131),'WHAT IF! #54',font=AB(40),fill=(17,17,17),anchor='mm')
def st(xy,s,f,fill,blur=14):
    sh=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(sh).text((xy[0],xy[1]+8),s,font=f,fill=(0,0,0,220),anchor='mm');im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(im).text(xy,s,font=f,fill=fill,anchor='mm')
W,Y=(255,255,255),(255,213,74)
y=300
for ln,col,big in [('TELEPORT KE',W,0),('MAHAMERU?',Y,1)]:
    f=AB(190 if big else 128)
    while d.textlength(ln,font=f)>1000:f=AB(f.size-6)
    st((540,y),ln,f,col);y+=int(f.size*1.05)
def tag(s,x,yy,bg,fg):
    f=AB(40);w=d.textlength(s,font=f);d.rounded_rectangle((x-w/2-24,yy-38,x+w/2+24,yy+38),14,fill=bg);d.text((x,yy),s,font=f,fill=fg,anchor='mm')
tag('3.676 MDPL',250,760,(30,30,30,230),(255,236,200))
tag('TANPA MENDAKI',290,1060,(20,60,110,235),(215,238,255))
T=json.load(open('/tmp/fx/web/timing_24.json'));CTA=T['sec_start'][-1]
c=Image.open(f'/tmp/fx/char_24/c{int(round((CTA+0.6)*30)):04d}.png').convert('RGBA');c=c.crop(c.getbbox());P=90
sh=Image.new('RGBA',(c.width+2*P,c.height+2*P),(8,6,12,0));al=Image.new('L',sh.size,0);al.paste(c.getchannel('A').point(lambda v:int(v*0.55)),(P,P));sh.putalpha(al.filter(ImageFilter.GaussianBlur(28)))
im.alpha_composite(sh,(1080-c.width-18-P,1920-c.height+22-P));im.alpha_composite(c,(1080-c.width,1920-c.height))
im.convert('RGB').save('/tmp/fx/th/2026-12-24_mahameru_youtube.jpg',quality=93)
