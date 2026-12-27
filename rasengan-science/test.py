# test.py OUT_PREFIX [SWITCH_NAME]  -> runs 10 simulated seconds, reports console errors, saves pictures (switch off / on)
import sys,os,time
from playwright.sync_api import sync_playwright
out=sys.argv[1];name=sys.argv[2] if len(sys.argv)>2 else None;W,H=int(os.environ.get('W',540)),int(os.environ.get('H',960))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':W,'height':H});err=[]
    pg.on('console',lambda m:err.append(m.text) if m.type in('error','warning') and 'GPU stall' not in m.text else None);pg.on('pageerror',lambda e:err.append(str(e)))
    pg.goto('file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'index.html'))+'?manual&test');pg.wait_for_function('window.RAS')
    t0=time.time();pg.evaluate('for(let i=0;i<=100;i++)RAS.seek(i/10)');print('10 s simulated in',round(time.time()-t0,1),'s')
    if name:
        for on in(False,True):
            pg.evaluate(f"RAS.toggle(RAS.WORDS.findIndex(w=>w.name==={name!r}),{str(on).lower()});for(let i=1;i<=20;i++)RAS.seek(RAS.t+0.05)");pg.screenshot(path=f"{out}_{'on' if on else 'off'}.png")
    else:pg.screenshot(path=out+'.png')
    print('console errors:',err or 'none')
    pg.goto(pg.url.split('?')[0]);pg.wait_for_timeout(3000);print('live loop t =',round(pg.evaluate('RAS.t'),2));print('errors after live run:',err or 'none');b.close()
