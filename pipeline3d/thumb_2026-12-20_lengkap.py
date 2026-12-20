# Thumbnails versi lengkap 20 Des (satu orang kendalikan fisika): clean 3D frame + headline + Uncle Yons (unchanged design)
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
AB=lambda s:ImageFont.truetype('/root/.fonts/ArchivoBlack.ttf',s)
def load(p,c=1.12):
    im=Image.open(p).convert('RGB').resize((1080,1920),Image.LANCZOS)
    im=ImageEnhance.Contrast(im).enhance(c);im=ImageEnhance.Color(im).enhance(1.12);return im.convert('RGBA')
def make(bgp,ep,lines,tags,char,out):
    im=load(bgp);h=900;gr=Image.new('L',(1,h))
    for y in range(h):gr.putpixel((0,y),int(215*(1-y/h)**1.5))
    blk=Image.new('RGBA',(1080,h),(0,0,0,255));blk.putalpha(gr.resize((1080,h)));im.alpha_composite(blk,(0,0))
    d=ImageDraw.Draw(im);d.rounded_rectangle((60,96,400 if not ep else 480,166),18,fill=(255,213,74,255));d.text((230 if not ep else 270,131),('WHAT IF! '+ep).strip(),font=AB(40),fill=(17,17,17),anchor='mm')
    def st(xy,s,f,fill,blur=14):
        sh=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(sh).text((xy[0],xy[1]+8),s,font=f,fill=(0,0,0,210),anchor='mm');im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
        ImageDraw.Draw(im).text(xy,s,font=f,fill=fill,anchor='mm')
    y=300
    for ln,col,big in lines:
        f=AB(190 if big else 128)
        while d.textlength(ln,font=f)>1000:f=AB(f.size-6)
        st((540,y),ln,f,col);y+=int(f.size*1.05)
    for (x,yy,s,bg,fg) in tags:
        f=AB(40);w=d.textlength(s,font=f);d.rounded_rectangle((x-w/2-24,yy-38,x+w/2+24,yy+38),14,fill=bg);d.text((x,yy),s,font=f,fill=fg,anchor='mm')
    c=Image.open(char).convert('RGBA');c=c.crop(c.getbbox())
    sh=Image.new('RGBA',c.size,(8,6,12,0));sh.putalpha(c.getchannel('A').point(lambda v:int(v*0.55)).filter(ImageFilter.GaussianBlur(28)))
    im.alpha_composite(sh,(1080-c.width-18,1920-c.height+22));im.alpha_composite(c,(1080-c.width,1920-c.height))
    im.convert('RGB').save(out,quality=93)
W,Y=(255,255,255),(255,213,74)
C='/tmp/fx/charL/c0560.png';import os;os.makedirs('/tmp/fx/th',exist_ok=True)
make('/tmp/fx/st_4.0.jpg','',[('1 ORANG',Y,1),('KENDALIKAN',W,0),('FISIKA',W,0)],[(540,1080,'YANG RUSAK DULUAN: WAKTU',(30,30,30,230),(255,236,200))],C,'/tmp/fx/th/2026-12-20_lengkap_youtube.jpg')
make('/tmp/fx/st_11.0.jpg','',[('TERLEMPAR',W,0),('1.670',Y,1),('KM/JAM',W,0)],[(540,1080,'BUMI BERHENTI BERPUTAR',(120,20,30,235),(255,225,225))],C,'/tmp/fx/th/2026-12-20_lengkap_tiktok.jpg')
make('/tmp/fx/st_36.0.jpg','',[('WAKTU',Y,1),('RUSAK',W,0),('DULUAN?',W,0)],[(540,1080,'A GRAVITASI · B WAKTU',(30,30,30,230),(255,236,200))],C,'/tmp/fx/th/2026-12-20_lengkap_instagram.jpg')
