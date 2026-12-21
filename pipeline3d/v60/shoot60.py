import sys, subprocess, time, os
from playwright.sync_api import sync_playwright
mode = sys.argv[1]
PORT = 8765 + (int(sys.argv[2]) if mode == 'part' else 9)
srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORT), '-d', '/tmp/fx/web'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        pg = b.new_page(viewport={'width': 1080, 'height': 1920}, device_scale_factor=int(os.environ.get('SS','2')))
        pg.on('console', lambda m: print('console:', m.text))
        pg.on('pageerror', lambda e: print('pageerror:', e))
        pg.goto(f'http://localhost:{PORT}/'+os.environ.get('SCENE','scene.html')+''); pg.wait_for_function('window.ready===true', timeout=300000)
        pg.evaluate('document.fonts.ready')
        if mode == 'still':
            for t in sys.argv[2].split(','):
                t0 = time.time(); pg.evaluate('window.DBG=1');pg.evaluate(f'renderFrame({t})'); pg.screenshot(path=f'/tmp/fx/st_{t}.jpg', type='jpeg', quality=90); print(t, round(time.time() - t0, 2))
        else:
            i, n, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; os.makedirs(out, exist_ok=True)
            FPS=int(os.environ.get('FPS','15'));total = int(round(float(os.environ.get('TEND','53.53333333')) * FPS))
            fl=list(range(i,total,n)) if os.environ.get('CONTIG','0')=='0' else list(range(total * i // n, total * (i + 1) // n))
            if os.environ.get('REV'):fl=fl[::-1]
            if os.environ.get('RANGE'):
                rr=[tuple(map(int,x.split('-'))) for x in os.environ['RANGE'].split(',')];fl=[f for f in fl if any(a<=f<=b for a,b in rr)]
            fl=[f for f in fl if not os.path.exists(f'{out}/s{f:04d}.jpg')]
            for f in fl:
                if os.path.exists(f'{out}/s{f:04d}.jpg'): continue
                pg.evaluate(f'renderFrame({f/FPS})'); tp=f'{out}/tmp{os.getpid()}.jpg'; pg.screenshot(path=tp, type='jpeg', quality=97); os.replace(tp,f'{out}/s{f:04d}.jpg')
        b.close()
finally:
    srv.terminate()
