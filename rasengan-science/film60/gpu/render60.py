# render59.py [--test] [--fps 30] [--ss 1.5] [--n 3] [--v pv1] : EP 60 on the graphics card with n Chromes at once, then clean video pieces under 4 MB in out_<v>/
# Needs: pip install playwright pillow imageio-ffmpeg, and Google Chrome or Edge. Finished frames are skipped, so it can be started again. New picture = new --v.
import sys, os, time, base64, threading, functools, subprocess, io, argparse, glob
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
D = os.path.dirname(os.path.abspath(__file__)); ap = argparse.ArgumentParser(); ap.add_argument('--test', action='store_true'); ap.add_argument('--fps', type=int, default=30); ap.add_argument('--ss', default='1.5'); ap.add_argument('--n', type=int, default=3); ap.add_argument('--v', default='pv1'); ap.add_argument('--crf', default='17'); ap.add_argument('--channel', default='chrome'); ap.add_argument('--part', type=int, default=-1); ap.add_argument('--pieces', default='', help='only these 2 s pieces, e.g. 1,2,16'); a = ap.parse_args()
END = 51.15; N = round(END * a.fps); F, O = os.path.join(D, 'frames_' + a.v), os.path.join(D, 'out_' + a.v); os.makedirs(F, exist_ok=True); os.makedirs(O, exist_ok=True)
k = 2 * a.fps; W = sorted(int(x) for x in a.pieces.split(',')) if a.pieces else list(range((N + k - 1) // k)); TODO = [f for i in W for f in range(i * k, min(N, (i + 1) * k))]
def work(todo, test):
    from playwright.sync_api import sync_playwright; from PIL import Image
    class H(SimpleHTTPRequestHandler):
        def log_message(s, *x): pass
    srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=os.path.join(D, 'web'))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(channel=a.channel, headless=True, args=['--headless=new', '--use-angle=d3d11', '--ignore-gpu-blocklist', '--enable-gpu', '--force_high_performance_gpu', '--disable-background-timer-throttling'])
        pg = b.new_page(viewport={'width': 1080, 'height': 1920}); pg.on('pageerror', lambda e: print('ERR', e, flush=True)); pg.on('console', lambda m: print(m.type, m.text[:300], flush=True) if m.type == 'error' and '404' not in m.text else None)
        pg.goto(f'http://127.0.0.1:{srv.server_port}/film60.html?manual&clean&ss={a.ss}'); pg.wait_for_function('window.ready', timeout=300000)
        g = pg.evaluate("(()=>{const g=_F.ST.R.getContext(),e=g.getExtension('WEBGL_debug_renderer_info');return e?g.getParameter(e.UNMASKED_RENDERER_WEBGL):'?'})()"); print('GPU:', g, flush=True)
        if 'NVIDIA' not in g.upper(): sys.exit('Not on the NVIDIA card. Set Chrome to High performance in Windows Settings > Display > Graphics, or pass --channel msedge.')
        pg.evaluate('renderFrame(1)'); t0 = time.time(); n = 0
        for f in todo:
            o = os.path.join(F, ('t' if test else 's') + f'{f:04d}.jpg')
            if os.path.exists(o) and not test: continue
            d = pg.evaluate(f"(renderFrame({f}/{a.fps}),document.querySelector('#c').toDataURL('image/jpeg',.98))"); im = Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).resize((1080, 1920), Image.LANCZOS); im.save(o + '.tmp', 'JPEG', quality=97, subsampling=0); os.replace(o + '.tmp', o); n += 1
            if test: print(f, 'mean brightness', round(sum(im.convert('L').resize((40, 70)).getdata()) / 2800, 1), 'speed', round(n / (time.time() - t0), 2), flush=True)
            elif n % 60 == 0: print('part', a.part, 'frames', n, 'speed', round(n / (time.time() - t0), 2), 'fps', flush=True)
        b.close()
if a.test: work([round(t * a.fps) for t in (0, 3.5, 4.7, 7.6, 10.9, 16.4, 20.95, 23.3, 26.2, 32.6, 35.9, 39.4, 41.95, 42.9, 43.64, 45.2, 48.2, 50.9)], True); sys.exit()      # every brightness must be above 20
if a.part >= 0: work(TODO[a.part::a.n], False); sys.exit()
t0 = time.time(); P = [subprocess.Popen([sys.executable, os.path.abspath(__file__), '--part', str(i), '--n', str(a.n), '--fps', str(a.fps), '--ss', a.ss, '--v', a.v, '--channel', a.channel, '--pieces', a.pieces]) for i in range(a.n)]
if any([p.wait() for p in P]): sys.exit('a part stopped, start the same command again')
miss = [f for f in TODO if not os.path.exists(os.path.join(F, f's{f:04d}.jpg'))]; assert not miss, miss[:9]; print('RENDERED', len(TODO), 'frames in', round(time.time() - t0), 's', flush=True)
import imageio_ffmpeg; ff = imageio_ffmpeg.get_ffmpeg_exe()      # one piece = 2 s, begins with a key frame
for i, s in ((i, i * k) for i in W):
    for crf in (int(a.crf), int(a.crf) + 3, int(a.crf) + 6):
        o = os.path.join(O, f'p{i:02d}.mp4'); subprocess.run([ff, '-y', '-loglevel', 'error', '-framerate', str(a.fps), '-start_number', str(s), '-i', os.path.join(F, 's%04d.jpg'), '-frames:v', str(min(k, N - s)), '-c:v', 'libx264', '-crf', str(crf), '-preset', 'slow', '-pix_fmt', 'yuv420p', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', o], check=True)
        if os.path.getsize(o) < 3900000: break
    print(os.path.basename(o), os.path.getsize(o), 'crf', crf, flush=True)
print('DONE', O)
