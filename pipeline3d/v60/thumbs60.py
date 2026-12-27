# thumbs60.py X : thumbnails YT/TikTok/IG from clean 2x frames + headline + Uncle Yons (design unchanged)
import sys,json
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
W,Y,R=(255,255,255),(255,213,74),(255,140,120)
X=sys.argv[1];T=json.load(open(f'/tmp/fx/web/timing_{X}.json'));CTA=T['sec_start'][-1]
CH=f'/tmp/fx/char_{X}/c{int(round((CTA+0.6)*30)):04d}.png'
DK=(30,30,30,230);LT=(255,236,200)
J={'22':('2026-12-22_gurun',52,[('3.2',[('BUMI JADI',W,0),('PLANET',W,0),('GURUN?',Y,1)],[(270,1080,'SEPERTI DI DUNE',DK,LT)]),('7.2',[('MINUM',W,0),('KERINGAT',Y,1),('SENDIRI?',W,0)],[(270,1080,'ASTRONAUT SUDAH',DK,LT)]),('24.6',[('SAHARA',Y,1),('DULU HIJAU',W,0)],[(270,1080,'4 FAKTA GURUN',DK,LT)])]),
 '23':('2026-12-23_cacing',53,[('3.0',[('CACING',W,0),('RAKSASA',Y,1),('MUSTAHIL?',W,0)],[(270,1080,'RATUSAN METER',DK,LT)]),('19.0',[('×10 UKURAN',W,0),('×1.000',R,1),('BERAT',W,0)],[(270,1080,'HUKUM KUBUS-PERSEGI',DK,LT)]),('31.5',[('KENAPA PAUS',W,0),('BISA RAKSASA?',Y,1)],[(270,1080,'4 FAKTA SAINS',(20,40,90,235),(220,235,255))])]),
 '24':('2026-12-24_mahameru',54,[('3.4',[('TELEPORT KE',W,0),('MAHAMERU?',Y,1)],[(270,1080,'3.676 MDPL',DK,LT)]),('22.0',[('PUSING',R,1),('DI PUNCAK',W,0)],[(270,1080,'PENYAKIT KETINGGIAN',DK,LT)]),('35.5',[('KENAPA',W,0),('HARUS PELAN?',Y,1)],[(270,1080,'SEL DARAH MERAH',(120,20,30,235),(255,225,225))])]),
 '25':('2026-12-25_komet',55,[('21.5',[('KOMET PECAH',W,0),('21 KEPING',Y,1)],[(270,1080,'INI NYATA, 1994',(20,40,90,235),(220,235,255))]),('3.0',[('KALAU JATUH',W,0),('KE KOTAMU?',Y,1)],[(270,1080,'SEPERTI YOUR NAME',DK,LT)]),('29.6',[('BEKASNYA',W,0),('SELUAS BUMI',Y,1)],[(270,1080,'JUPITER 1994',(20,40,90,235),(220,235,255))])]),
 '26':('2026-12-26_hollow-purple',56,[('14.0',[('MASSA',W,0),('IMAJINER',(201,155,255),1),('ITU NYATA?',W,0)],[(330,1080,'SAINS DI BALIK ANIME #2',(60,20,110,235),(235,220,255))]),('12.5',[('MAKIN CEPAT',Y,1),('SAAT ENERGINYA',W,0),('HABIS',W,0)],[(270,1080,'HOLLOW PURPLE',(60,20,110,235),(235,220,255))]),('19.5',[('LEBIH CEPAT',W,0),('DARI CAHAYA',Y,1)],[(330,1080,'SAINS DI BALIK ANIME #2',(60,20,110,235),(235,220,255))])]),
 '27':('2026-12-27_rasengan',57,[('n_39.2',[('RASENGAN',(127,208,255),1),('ITU NYATA?',W,0)],[(330,1080,'SAINS DI BALIK ANIME #3',(16,60,120,235),(220,240,255))]),('n_0',[('LEBIH KECIL',Y,1),('DARI ATOM',W,0)],[(270,1080,'RASENGAN NYATA',(16,60,120,235),(220,240,255))]),('scene_27_28',[('RASENGAN NYATA',(127,208,255),0),('10 MILIAR',Y,1),('TRILIUN×',Y,1)],[(330,1080,'LEBIH CEPAT DARI TORNADO',(16,60,120,235),(220,240,255))])])}
name,ep,items=J[X];import os;os.makedirs('/tmp/fx/th',exist_ok=True)
for (t,lines,tags),pf in zip(items,['youtube','tiktok','instagram']):
    make(f'/tmp/fx/st/{t}.jpg' if '_' in t else f'/tmp/fx/st/scene_{X}_{t}.jpg',ep,lines,tags,CH,f'/tmp/fx/th/{name}_{pf}.jpg')
print('ok',X)
