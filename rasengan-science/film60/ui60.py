# ui.py OUT fps a b [times] : transparent text layer, same picture is linked instead of drawn again
import sys,os,threading,functools
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
class H(SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='/tmp/fx/web'));threading.Thread(target=srv.serve_forever,daemon=True).start()
out=sys.argv[1];os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');pg=b.new_page(viewport={'width':1080,'height':1920});pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto(f'http://127.0.0.1:{srv.server_port}/ui60.html');pg.wait_for_function('window.ready',timeout=30000)
    if sys.argv[2]=='t':
        for t in sys.argv[3].split(','):pg.evaluate(f'ui({t})');pg.screenshot(path=f'{out}/{t}.png',omit_background=True)
    else:
        fps=int(sys.argv[2]);last=None;lf=None
        for f in range(int(sys.argv[3]),int(sys.argv[4])):
            s=pg.evaluate(f'ui({f/fps})');fn=f'{out}/u{f:04d}.png'
            if os.path.exists(fn):os.remove(fn)
            if s==last:os.link(lf,fn)
            else:pg.screenshot(path=fn,omit_background=True);last=s;lf=fn
    b.close()
