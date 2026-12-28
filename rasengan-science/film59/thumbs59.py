# thumbs59.py (run in /tmp/fx after the join) : three thumbnails for EP 59 in the usual design
import sys; src=open('/tmp/fx/thumbs60.py').read().split("X=sys.argv[1]")[0]; exec(src)
from PIL import ImageOps
def pad(p,n,o):
    im=Image.open(p).convert('RGB').resize((1080,1920)); q=Image.new('RGB',(1080,1920)); q.paste(ImageOps.flip(im.crop((0,0,1080,n))).filter(ImageFilter.GaussianBlur(6)),(0,0)); q.paste(im,(0,n)); q.save(o,quality=96); return o
LB=(143,216,255); T=(20,40,90,240),(220,235,255); CH='/tmp/fx/ct59f/c2100.png'; N='/tmp/fx/th/2026-12-29_kamehameha_'; S='SAINS DI BALIK ANIME #5'
make(pad('th/m840.jpg',70,'th/a59.jpg'),59,[('KAMEHAMEHA',LB,1),('BISA NYATA?',W,0)],[(735,131,S,*T)],CH,N+'youtube.jpg')
make(pad('th/m1536.jpg',60,'th/b59.jpg'),59,[('250 JOULE',Y,1),('DARI TUBUHMU',W,0)],[(735,131,S,*T)],CH,N+'tiktok.jpg')
make(pad('th/m1728.jpg',150,'th/c59.jpg'),59,[('HANCURKAN',W,1),('BULAN?',Y,1)],[(735,131,S,*T)],CH,N+'instagram.jpg')
