# keep_sleeves.py : works the sleeve cloth out once and keeps it next to the web files, so local tests (?kept) start at once. Run after every change of the arms or the cloth.
import base64,threading,functools
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
class H(SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
W='/tmp/fx/web';srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=W));threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page();pg.on('pageerror',lambda e:print('ERR',e));pg.on('console',lambda m:print(m.text[:200]) if m.type in('log','error') else None)
    pg.goto(f'http://127.0.0.1:{srv.server_port}/film60.html?manual&clean&ss=.2');pg.wait_for_function('window.ready',timeout=200000)
    with open(W+'/sleeve60.bin','wb') as f:
        for s in 'LR':
            n=pg.evaluate(f'SLEEVES().{s}.byteLength')
            for o in range(0,n,3<<20):f.write(base64.b64decode(pg.evaluate(f"(()=>{{const a=SLEEVES().{s},u=new Uint8Array(a.buffer,a.byteOffset+{o},Math.min({3<<20},{n}-{o}));let t='';for(let i=0;i<u.length;i+=32768)t+=String.fromCharCode(...u.subarray(i,i+32768));return btoa(t)}})()")))
    b.close()
