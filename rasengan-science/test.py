#!/usr/bin/env python3
"""test.py OUT_FOLDER : runs the page 10 s live, then takes every word off and on (all words before it on) and measures the difference.
W and H set the size. Console errors, or a word that changes too little, make it fail. Runs three browsers at once, about a minute."""
import os, sys, subprocess, concurrent.futures as cf
from playwright.sync_api import sync_playwright
W, H = int(os.environ.get('W', 360)), int(os.environ.get('H', 640)); out = sys.argv[1]; os.makedirs(out, exist_ok=True)
PAGE = 'file://' + os.path.join(os.path.dirname(os.path.abspath(__file__)), 'index.html'); ARGS = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']
def job(kind):
    bad = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=ARGS); pg = b.new_page(viewport={'width': W, 'height': H})
        pg.on('console', lambda m: bad.append(m.text[:200]) if m.type in ('error', 'warning') and 'GPU stall' not in m.text else None); pg.on('pageerror', lambda e: bad.append(str(e)))
        if kind == 'live':
            pg.set_viewport_size({'width': 240, 'height': 426}); pg.goto(PAGE); pg.wait_for_function('window.RAS', timeout=60000); pg.wait_for_timeout(10000); a = pg.evaluate('RAS.t'); pg.click('#words button:nth-child(7)'); pg.wait_for_timeout(1500); r = [f"live loop: t={a:.1f}, click turned word 7 {'off' if not pg.evaluate('RAS.WORDS[6].on') else 'on: FAIL'}"]
        else:
            r = []; pg.goto(PAGE + '?manual&clean'); pg.wait_for_function('window.RAS', timeout=60000)
            pg.evaluate('for(let i=0;i<10;i++)RAS.seek(i)')          # ten seconds of simulation
            for n in kind:
                for s, k in (('off', n - 1), ('on', n)): pg.evaluate(f'RAS.WORDS.forEach((w,i)=>RAS.toggle(i,i<{k}));RAS.snap();RAS.seek(9.984);RAS.seek(10)'); pg.screenshot(path=f'{out}/{n:02d}_{s}.png')
                d = subprocess.run(['compare', '-metric', 'RMSE', f'{out}/{n:02d}_off.png', f'{out}/{n:02d}_on.png', 'null:'], capture_output=True, text=True).stderr; v = float(d.split('(')[1][:-1]); r.append(f"word {n:2d} {pg.evaluate(f'RAS.WORDS[{n-1}].name'):24s} difference {v:.3f}{'' if v > .02 else '  TOO SMALL'}")
        b.close()
    return r, bad
with cf.ProcessPoolExecutor(3) as ex: res = list(ex.map(job, ['live', (1, 2, 3, 4), (5, 6, 7, 8), (9, 10, 11, 12)]))
bad = [x for _, b in res for x in b]; lines = [x for r, _ in res for x in r]; print(*lines, sep='\n'); print('console errors:', bad or 'none'); sys.exit(bool(bad) or any('TOO' in x or 'FAIL' in x for x in lines))
