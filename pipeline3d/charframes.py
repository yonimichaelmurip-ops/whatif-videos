import sys, os, subprocess, importlib.util
sys_path_fix = None
from concurrent.futures import ProcessPoolExecutor
vp, out, i, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
sys.path.insert(0, '/home/user/whatif-videos/pipeline2d')
spec = importlib.util.spec_from_file_location('v', vp); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
total = int(round(m.T_END * m.DRAW_FPS))
for f in range(total * i // n, total * (i + 1) // n):
    t = f / m.DRAW_FPS
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{m.W}" height="{m.H}">' + m.defs() + m.character_layer(t) + '</svg>'
    png = subprocess.run(['rsvg-convert', '-f', 'png'], input=svg.encode(), capture_output=True, check=True).stdout
    open(os.path.join(out, f'c{f:04d}.png'), 'wb').write(png)
