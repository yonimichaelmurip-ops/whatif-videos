import subprocess,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','-m','http.server','8799','-d','/tmp/fx/web'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=2)
    pg.goto('http://localhost:8799/scene18.html?timing=timing_18.json&ep=49#clean');pg.wait_for_function('window.ready===true',timeout=180000)
    pg.evaluate("renderFrame(6.0);const T=window._TH;T.camM.position.set(5,2.2,54);T.camM.lookAt(5,8.6,0);T.camM.updateMatrixWorld();T.chM.bok.uniforms.focus.value=60;T.chM.render();")
    pg.screenshot(path='/tmp/fx/clean/thA.jpg',type='jpeg',quality=95)
    pg.evaluate("renderFrame(10.0);const T=window._TH;T.camF.position.set(-58,6,72);T.camF.lookAt(-14,20,-10);T.camF.updateMatrixWorld();T.chF.bok.uniforms.focus.value=90;T.chF.render();")
    pg.screenshot(path='/tmp/fx/clean/thB.jpg',type='jpeg',quality=95)
    b.close()
finally: srv.terminate()
