# shoot57.py part parts OUT ss fps [a-b,...] : pond frames, resumable, any order
import sys,os,time,base64,threading,functools
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
class H(SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
i,n,out,ss,fps=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4],int(sys.argv[5]);os.makedirs(out,exist_ok=True)
KOL,CTA,END=21.45,30.58,39.8167;rg=[tuple(map(int,x.split('-'))) for x in sys.argv[6].split(',')] if len(sys.argv)>6 else [(0,10**6)]
todo=[f for f in range(round(END*fps)) if not KOL<=f/fps<CTA and any(a<=f<=b for a,b in rg)];todo=[f for f in todo[i::n] if not os.path.exists(f'{out}/s{f:04d}.jpg')]
if not todo:sys.exit()
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='/tmp/fx/web'));threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':1080,'height':1920});pg.on('pageerror',lambda e:print('ERR',e,flush=True))
    pg.goto(f'http://127.0.0.1:{srv.server_port}/film57.html?manual&clean&ss={ss}');pg.wait_for_function('window.ready',timeout=120000)
    pg.evaluate('renderFrame(1)')
    for f in todo:
        d=pg.evaluate(f"(renderFrame({f}/{fps}),document.querySelector('#c').toDataURL('image/jpeg',.96))");t=f'{out}/t{os.getpid()}';open(t,'wb').write(base64.b64decode(d.split(',')[1]));os.replace(t,f'{out}/s{f:04d}.jpg')
    b.close()
