import sys; src=open('/tmp/fx/thumbs60.py').read().split("X=sys.argv[1]")[0]; exec(src)
from PIL import ImageOps
P='parts/'  # clean stills written by gpu/join.py
def pad(p,n,o):
    im=Image.open(p).convert('RGB').resize((1080,1920)); q=Image.new('RGB',(1080,1920)); q.paste(ImageOps.flip(im.crop((0,0,1080,n))).filter(ImageFilter.GaussianBlur(6)),(0,0)); q.paste(im,(0,n)); q.save(o,quality=96); return o
BL=(125,205,255); T=(18,58,120,240),(225,240,255); CH='/tmp/fx/ct60/c2100.png'
make(pad(P+'s1968.jpg',90,'/tmp/fx/th/a.jpg'),57,[('RASENGAN',BL,1),('ITU NYATA?',W,0)],[(735,131,'SAINS DI BALIK ANIME #3',*T)],CH,'/tmp/fx/th/2026-12-27_rasengan_youtube.jpg')
make(pad(P+'s1040.jpg',190,'/tmp/fx/th/b.jpg'),57,[('20.000×',Y,1),('GRAVITASI BUMI',W,0)],[(630,131,'RASENGAN NYATA',*T)],CH,'/tmp/fx/th/2026-12-27_rasengan_tiktok.jpg')
make('/tmp/fx/fr57/s1700.jpg',57,[('LEBIH CEPAT',W,0),('DARI TORNADO',Y,1)],[(630,131,'RASENGAN NYATA',*T)],CH,'/tmp/fx/th/2026-12-27_rasengan_instagram.jpg')
