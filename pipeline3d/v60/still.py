# still.py SCENE TIMES(comma) [SS]  -> /tmp/fx/st/<scene>_<t>.jpg ; draw loop not used
import sys,os,time,subprocess
from playwright.sync_api import sync_playwright
sc,ts=sys.argv[1],sys.argv[2];ss=int(sys.argv[3]) if len(sys.argv)>3 else 1
os.makedirs('/tmp/fx/st',exist_ok=True);PORT=8790
srv=subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'-d','/tmp/fx/web'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
  pg=b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=ss)
  pg.on('console',lambda m:print('console:',m.text));pg.on('pageerror',lambda e:print('pageerror:',e))
  t0=time.time();pg.goto(f'http://localhost:{PORT}/{sc}');pg.wait_for_function('window.ready===true',timeout=150000);print('load',round(time.time()-t0,1))
  for t in ts.split(','):
   t0=time.time();pg.evaluate(f'renderFrame({t})');pg.screenshot(path=f'/tmp/fx/st/{sc.split(".")[0].split("?")[0]}_{t}.jpg',type='jpeg',quality=85);print(t,round(time.time()-t0,2))
  b.close()
finally: srv.terminate()
