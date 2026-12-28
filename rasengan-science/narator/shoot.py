# shoot.py OUT SS PROCS t1,t2.. | a-b (frames, 60 fps) : body pictures b####.png (all) and f####.png (what is in front of the head). Skips finished frames.
import sys, os, base64, threading, functools
from concurrent.futures import ProcessPoolExecutor
def run(a):
    out, ss, fs = a
    from playwright.sync_api import sync_playwright
    from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
    class H(SimpleHTTPRequestHandler):
        def log_message(s, *a): pass
    srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory='/tmp/fx/web')); threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']); g = b.new_page(viewport={'width': 400, 'height': 400}); g.on('pageerror', lambda e: print('ERR', e, flush=True)); g.on('console', lambda m: print('C', m.text[:900], flush=True) if m.type == 'error' else None)
        g.goto(f'http://127.0.0.1:{srv.server_port}/nar.html?ss={ss}{os.environ.get("NQ", "")}'); g.wait_for_function('window.ready', timeout=60000)
        for f in fs:
            if os.path.exists(f'{out}/f{f:04d}.png'): continue
            r = g.evaluate(f'body({f / 60})')
            for n, d in zip('bf', r): open(f'{out}/{n}{f:04d}.png', 'wb').write(base64.b64decode(d))
        b.close()
if __name__ == '__main__':
    out, ss, n, s = sys.argv[1:5]; os.makedirs(out, exist_ok=True); F = []
    for x in s.split(','):
        if '-' in x: a, b = map(int, x.split('-')); F += range(a, b)
        else: F.append(round(float(x) * 60))
    n = min(int(n), len(F))
    with ProcessPoolExecutor(n) as e: list(e.map(run, [(out, ss, F[i::n]) for i in range(n)]))
