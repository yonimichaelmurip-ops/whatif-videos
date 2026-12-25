import sys,base64,threading,http.server,functools,time
from playwright.sync_api import sync_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/tmp/k/web');http.server.SimpleHTTPRequestHandler.log_message=lambda*a:0
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page();g.set_default_timeout(240000)
  g.on('pageerror',lambda e:print(e));g.goto(f'http://127.0.0.1:{s.server_port}/ramai.html');g.wait_for_function('window.ok');t=time.time();print(g.evaluate('n=>siap(n)',int(sys.argv[1])),'orang, muat',round(time.time()-t,1))
  for i,q in enumerate((sys.argv[3:] if sys.argv[3]!='v' else [])):t=time.time();open(f'ramai{i}.jpg','wb').write(base64.b64decode(g.evaluate('a=>ke(a[0],a[1])',[float(q),int(sys.argv[2])]).split(',')[1]));print('frame',round(time.time()-t,1),'s')
  if sys.argv[3]=='v':
    for i in range(int(sys.argv[4]),96,3):open(f'fr/{i:04d}.jpg','wb').write(base64.b64decode(g.evaluate('a=>ke(a[0],a[1])',[i/24,int(sys.argv[2])]).split(',')[1]))
  b.close()
