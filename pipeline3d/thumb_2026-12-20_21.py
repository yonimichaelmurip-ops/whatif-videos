# Thumbnails EP #50 (mengecil) & EP #51 (petir): clean 3D frame + headline + Uncle Yons (unchanged design)
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
AB=lambda s:ImageFont.truetype('/root/.fonts/ArchivoBlack.ttf',s)
def load(p,c=1.12):
    im=Image.open(p).convert('RGB').resize((1080,1920),Image.LANCZOS)
    im=ImageEnhance.Contrast(im).enhance(c);im=ImageEnhance.Color(im).enhance(1.12);return im.convert('RGBA')
def make(bgp,ep,lines,tags,char,out):
    im=load(bgp);h=900;gr=Image.new('L',(1,h))
    for y in range(h):gr.putpixel((0,y),int(215*(1-y/h)**1.5))
    blk=Image.new('RGBA',(1080,h),(0,0,0,255));blk.putalpha(gr.resize((1080,h)));im.alpha_composite(blk,(0,0))
    d=ImageDraw.Draw(im);d.rounded_rectangle((60,96,400,166),18,fill=(255,213,74,255));d.text((230,131),f'WHAT IF! #{ep}',font=AB(40),fill=(17,17,17),anchor='mm')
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
C20='/tmp/fx/char20/c0560.png';C21='/tmp/fx/char21/c0540.png'
make('/tmp/fx/clean/th20.jpg',50,[('KAMU MENGECIL',W,0),('SEUKURAN',W,0),('SEMUT?',Y,1)],[(250,1060,'1,7 M → 1 CM',(30,30,30,230),(255,236,200))],C20,'/tmp/fx/th/2026-12-20_mengecil_youtube.jpg')
make('/tmp/fx/clean/th20.jpg',50,[('SETINGGI',W,0),('1 CM?',Y,1)],[(250,1060,'SEMUT = RAKSASA',(30,30,30,230),(255,236,200))],C20,'/tmp/fx/th/2026-12-20_mengecil_tiktok.jpg')
make('/tmp/fx/clean/th20.jpg',50,[('HARGA MAHAL',W,0),('JADI KECIL',Y,1)],[(250,1060,'4 FAKTA SAINS',(30,30,30,230),(255,236,200))],C20,'/tmp/fx/th/2026-12-20_mengecil_instagram.jpg')
make('/tmp/fx/clean/th21a.jpg',51,[('TERSAMBAR',W,0),('PETIR,',W,0),('SELAMAT?',Y,1)],[(270,1080,'30.000 °C',(20,40,90,235),(220,235,255))],C21,'/tmp/fx/th/2026-12-21_petir_youtube.jpg')
make('/tmp/fx/clean/th21a.jpg',51,[('9 DARI 10',Y,1),('SELAMAT',W,0)],[(270,1080,'BOGOR KOTA PETIR',(20,40,90,235),(220,235,255))],C21,'/tmp/fx/th/2026-12-21_petir_tiktok.jpg')
make('/tmp/fx/clean/th21b.jpg',51,[('BEKAS PETIR',W,0),('DI KULIT',Y,1)],[(270,1080,'BUNGA LICHTENBERG',(120,20,30,235),(255,225,225))],C21,'/tmp/fx/th/2026-12-21_petir_instagram.jpg')
