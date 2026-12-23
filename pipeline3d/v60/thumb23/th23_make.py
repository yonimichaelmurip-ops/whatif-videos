from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
AB=lambda s:ImageFont.truetype('/root/.fonts/ArchivoBlack.ttf',s)
im=Image.open('/tmp/fx/t6_2x.jpg').convert('RGB').resize((1080,1920),Image.LANCZOS)
im=ImageEnhance.Contrast(im).enhance(1.12);im=ImageEnhance.Color(im).enhance(1.15).convert('RGBA')
# sand plume at worm base (where it breaks the dune)
# darken middle band for title legibility
h=1920;g=Image.new('L',(1,h))
for y in range(h):
    v=0
    if 620<y<1200:v=int(120*(1-abs(y-910)/290)**0.8)
    g.putpixel((0,y),v)
blk=Image.new('RGBA',(1080,h),(20,10,4,255));blk.putalpha(g.resize((1080,h)));im.alpha_composite(blk)
tp=Image.new('L',(1,300));[tp.putpixel((0,y),int(150*(1-y/300))) for y in range(300)];b2=Image.new('RGBA',(1080,300),(10,14,30,255));b2.putalpha(tp.resize((1080,300)));im.alpha_composite(b2)
d=ImageDraw.Draw(im);d.rounded_rectangle((60,96,400,166),18,fill=(255,213,74,255));d.text((230,131),'WHAT IF! #53',font=AB(40),fill=(17,17,17),anchor='mm')
def st(xy,s,f,fill,blur=14):
    sh=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(sh).text((xy[0],xy[1]+8),s,font=f,fill=(0,0,0,220),anchor='mm');im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(im).text(xy,s,font=f,fill=fill,anchor='mm')
W,Y=(255,255,255),(255,213,74)
y=735
for ln,col,big in [('CACING',W,0),('RAKSASA',Y,1),('MUSTAHIL?',W,0)]:
    f=AB(190 if big else 128)
    while d.textlength(ln,font=f)>1000:f=AB(f.size-6)
    st((540,y),ln,f,col);y+=int(f.size*1.05)
f=AB(40);s='RATUSAN METER';w=d.textlength(s,font=f);x,yy=60+w/2+24,1235
d.rounded_rectangle((x-w/2-24,yy-38,x+w/2+24,yy+38),14,fill=(30,30,30,230));d.text((x,yy),s,font=f,fill=(255,236,200),anchor='mm')
c=Image.open('/tmp/fx/char_23/c1180.png').convert('RGBA');c=c.crop(c.getbbox());P=90
sh=Image.new('RGBA',(c.width+2*P,c.height+2*P),(8,6,12,0));al=Image.new('L',sh.size,0);al.paste(c.getchannel('A').point(lambda v:int(v*0.55)),(P,P));sh.putalpha(al.filter(ImageFilter.GaussianBlur(28)))
im.alpha_composite(sh,(1080-c.width-18-P,1920-c.height+22-P));im.alpha_composite(c,(1080-c.width,1920-c.height))
im.convert('RGB').save('/tmp/fx/th/2026-12-23_cacing_youtube.jpg',quality=93)
