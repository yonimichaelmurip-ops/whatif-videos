import sys,json,base64,threading,http.server,functools
from playwright.sync_api import sync_playwright
# args: json file: list of {out,...}
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/tmp/k/web');H.log_message=lambda*a:0
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page()
  g.on('console',lambda m:m.type=='error' and print(m.text));g.on('pageerror',lambda e:print(e));g.goto(f'http://127.0.0.1:{s.server_port}/v.html');g.wait_for_function('window.ok',timeout=60000)
  for o in json.load(open(sys.argv[1])):
    open(o['out'],'wb').write(base64.b64decode(g.evaluate('o=>shot(o)',o).split(',')[1]))
  b.close()
