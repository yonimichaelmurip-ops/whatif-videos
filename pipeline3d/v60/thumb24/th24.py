import sys,time,subprocess
from playwright.sync_api import sync_playwright
js=open(sys.argv[1]).read();out=sys.argv[2];ss=int(sys.argv[3]) if len(sys.argv)>3 else 1
srv=subprocess.Popen([sys.executable,'-m','http.server','8791','-d','/tmp/fx/web'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
  pg=b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=ss)
  pg.on('pageerror',lambda e:print('pageerror:',e));pg.on('console',lambda m:print('c:',m.text))
  pg.goto(f'http://localhost:8791/scene_24_th.html?timing=timing_24.json&ss={ss}#clean');pg.wait_for_function('window.ready===true',timeout=200000)
  pg.add_script_tag(content=js);pg.evaluate('renderFrame(window.TT||3.0)');pg.screenshot(path=out,type='jpeg',quality=95)
  b.close()
finally: srv.terminate()
