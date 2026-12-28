import sys; src=open('/tmp/fx/thumbs60.py').read().split("X=sys.argv[1]")[0]; exec(src)
from PIL import ImageOps
def pad(p,n,o):      # move the picture down so the headline does not cover the subject
    im=Image.open(p).convert('RGB').resize((1080,1920)); q=Image.new('RGB',(1080,1920)); q.paste(ImageOps.flip(im.crop((0,0,1080,n))).filter(ImageFilter.GaussianBlur(6)),(0,0)); q.paste(im,(0,n)); q.save(o,quality=96); return o
OR=(255,150,90); T=(120,40,20,240),(255,232,220); CH='/tmp/fx/ct58f/c2100.png'; N='/tmp/fx/th/2026-12-28_karet_'
make(pad('th/k48.jpg',150,'th/a.jpg'),58,[('PUKULAN KARET',OR,1),('ITU NYATA?',W,0)],[(735,131,'SAINS DI BALIK ANIME #4',*T)],CH,N+'youtube.jpg')
make('th/k174.jpg',58,[('±100 KM/JAM',Y,1),('DARI MULUT INI',W,0)],[(735,131,'SAINS DI BALIK ANIME #4',*T)],CH,N+'tiktok.jpg')
make(pad('th/k2094.jpg',130,'th/c.jpg'),58,[('KARET ATAU',W,0),('BAJA?',Y,1)],[(735,131,'SAINS DI BALIK ANIME #4',*T)],CH,N+'instagram.jpg')
