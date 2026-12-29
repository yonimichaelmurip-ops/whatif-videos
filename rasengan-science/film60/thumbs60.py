# film60/thumbs60.py (run in /tmp/fx after the narrator layer) : three thumbnails for EP 60 in the usual design
import sys; src=open('/tmp/fx/thumbs60.py').read().split("X=sys.argv[1]")[0]; exec(src)
from PIL import ImageOps
def pad(p,n,o):
    im=Image.open(p).convert('RGB').resize((1080,1920)); q=Image.new('RGB',(1080,1920)); q.paste(ImageOps.flip(im.crop((0,0,1080,n))).filter(ImageFilter.GaussianBlur(6)),(0,0)); q.paste(im,(0,n)); q.save(o,quality=96); return o
VI=(214,180,255); T=(60,20,110,240),(235,220,255); CH='/tmp/fx/ct60f/c0090.png'; N='/tmp/fx/th/2026-12-30_mata_'; S='SAINS DI BALIK ANIME #6'; A='/tmp/rs/th60/'
make(pad(A+'4.95.jpg',60,'th/a60.jpg'),60,[('MATA',W,0),('SHARINGAN',VI,1),('BISA NYATA?',W,0)],[(735,131,S,*T)],CH,N+'youtube.jpg')
make(pad(A+'3.4.jpg',210,'th/b60.jpg'),60,[('BOLA INI MASUK',W,0),('ATAU TIDAK?',Y,1)],[(735,131,S,*T)],CH,N+'tiktok.jpg')
make(pad(A+'5.15.jpg',150,'th/c60.jpg'),60,[('MATA SUPER',VI,1),('MUNGKINKAH?',W,0)],[(735,131,S,*T)],CH,N+'instagram.jpg')
