# Head of Uncle Yons (locked 2D drawing, unchanged) as its own pictures + timing for the 3D body.
# head.py AUDIO OUT T_END CUP0 S1 [t1,t2..]   -> OUT/h####.png (60 fps, char space 780x770 from -90,-10) and OUT/head.json
import sys, os, json, subprocess, importlib.util
from concurrent.futures import ProcessPoolExecutor
audio, out, T_END, CUP0, S1 = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:6]); os.makedirs(out, exist_ok=True)
os.environ['WHATIF_AUDIO'] = audio; root = '/home/user/whatif-videos/pipeline2d'; sys.path.insert(0, root)
spec = importlib.util.spec_from_file_location('v', root + '/videos/2026-12-11_pagi.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); C = m.C; R = C.R
m.CUP0 = C.CUP0 = CUP0; C.WINK0 = T_END - 3.4
C.LEFT = [('wave', 0.25, 0.95, 2.0, 2.5), ('point', CUP0 + 3.55, CUP0 + 4.25, CUP0 + 5.0, CUP0 + 5.5), ('point', T_END - 6.0, T_END - 5.3, T_END - 4.3, T_END - 3.8)]
C.RIGHT = [('cup', CUP0, CUP0 + 0.75, CUP0 + 3.0, CUP0 + 3.5), ('thumb', T_END - 3.6, T_END - 2.9, T_END - 0.95, T_END - 0.45)]
FPS = 60; OLD = json.load(open(out + '/head.json')) if os.path.exists(out + '/head.json') else {}
def one(f):
    t = f / FPS; s = C.character(t); a = s.rfind('<g transform="translate(', 0, s.index(' 300 392)">')); b = s.rfind('<path', 0, s.index('stroke-width="62"')); g = s[a:b]
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="1560" height="1540" viewBox="-90 -10 780 770">{m.defs()}{g}</svg>'
    open(f'{out}/h{f:04d}.png', 'wb').write(subprocess.run(['rsvg-convert', '-f', 'png'], input=svg.encode(), capture_output=True, check=True).stdout)
    h = [float(x) for x in g[g.index('(') + 1:g.index(')')].split(',')]
    return f, dict(sip=round(C.sip_w(t), 4), hx=h[0], hy=h[1], talk=round(float(C.talk_amount(t)), 3))
if __name__ == '__main__':
    F = [round(float(x) * FPS) for x in sys.argv[6].split(',')] if len(sys.argv) > 6 else [f for f in range(round(T_END * FPS)) if (f / FPS < S1 + 0.7 or f / FPS > CUP0 - 0.4) and not (os.path.exists(f'{out}/h{f:04d}.png') and str(f) in OLD)]
    with ProcessPoolExecutor(4) as e: r = dict(e.map(one, F))
    p = out + '/head.json'; old = json.load(open(p)) if os.path.exists(p) else {}; old.update({str(k): v for k, v in r.items()}); json.dump(old, open(p, 'w'))
    c = f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="800" viewBox="-80 -185 160 200">{R.branded_cup(coffee_h=38, lid=True, sw=5, t=0)}</svg>'
    open(out + '/cup.png', 'wb').write(subprocess.run(['rsvg-convert', '-f', 'png'], input=c.encode(), capture_output=True, check=True).stdout); print(len(F), 'heads')
