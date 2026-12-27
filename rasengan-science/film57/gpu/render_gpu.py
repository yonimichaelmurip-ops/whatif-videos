# render_gpu.py [--test] [--ss 2] : renders the pond part of EP 57 on the graphics card, then makes two nearly lossless mp4 files.
# Needs: pip install playwright pillow imageio-ffmpeg, and Google Chrome or Edge. Resumable: frames that exist are skipped.
import sys, os, time, base64, threading, functools, subprocess, io, argparse
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); ap = argparse.ArgumentParser(); ap.add_argument('--test', action='store_true'); ap.add_argument('--ss', default='2'); ap.add_argument('--channel', default='chrome'); a = ap.parse_args()
FPS, KOL, CTA, END = 60, 21.45, 30.58, 39.8167; F = os.path.join(D, 'frames_v3'); O = os.path.join(D, 'out_v3'); os.makedirs(F, exist_ok=True); os.makedirs(O, exist_ok=True)
class H(SimpleHTTPRequestHandler):
    def log_message(s, *x): pass
srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=os.path.join(D, 'web'))); threading.Thread(target=srv.serve_forever, daemon=True).start()
todo = [f for f in range(round(END * FPS)) if not KOL <= f / FPS < CTA]
if a.test: todo = [60, 390, 590, 730, 1008, 1202, 2352]
with sync_playwright() as p:
    b = p.chromium.launch(channel=a.channel, headless=True, args=['--headless=new', '--use-angle=d3d11', '--ignore-gpu-blocklist', '--enable-gpu', '--force_high_performance_gpu', '--disable-background-timer-throttling'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1920}); pg.on('pageerror', lambda e: print('ERR', e, flush=True)); pg.on('console', lambda m: print(m.type, m.text[:300], flush=True) if m.type == 'error' else None)
    pg.goto(f'http://127.0.0.1:{srv.server_port}/film57.html?manual&clean&ss={a.ss}'); pg.wait_for_function('window.ready', timeout=300000)
    g = pg.evaluate("(()=>{const g=RAS.R.getContext(),e=g.getExtension('WEBGL_debug_renderer_info');return e?g.getParameter(e.UNMASKED_RENDERER_WEBGL):'?'})()"); print('GPU:', g, flush=True)
    if 'NVIDIA' not in g.upper(): sys.exit('Not on the NVIDIA card. Set Chrome to High performance in Windows Settings > Display > Graphics, or pass --channel msedge.')
    pg.evaluate('renderFrame(1)'); t0 = time.time(); n = 0
    for f in todo:
        o = os.path.join(F, f's{f:04d}.jpg')
        if os.path.exists(o) and not a.test: continue
        d = pg.evaluate(f"(renderFrame({f}/60),document.querySelector('#c').toDataURL('image/jpeg',.98))"); im = Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).resize((1080, 1920), Image.LANCZOS); im.save(o + '.tmp', 'JPEG', quality=97, subsampling=0); os.replace(o + '.tmp', o); n += 1
        if n % 60 == 0 or a.test: print(f, 'frames', n, 'speed', round(n / (time.time() - t0), 2), 'fps', flush=True)
    b.close()
if a.test: sys.exit()
import imageio_ffmpeg; ff = imageio_ffmpeg.get_ffmpeg_exe(); one, two = [f for f in todo if f < 1287], [f for f in todo if f > 1287]
for name, l in (('pond1', one), ('pond2', two)):
    assert all(os.path.exists(os.path.join(F, f's{f:04d}.jpg')) for f in l), 'frames missing'
    subprocess.run([ff, '-y', '-loglevel', 'error', '-framerate', '60', '-start_number', str(l[0]), '-i', os.path.join(F, 's%04d.jpg'), '-frames:v', str(len(l)), '-c:v', 'libx264', '-crf', '10', '-preset', 'medium', '-pix_fmt', 'yuv444p', os.path.join(O, name + '.mp4')], check=True); print(name, l[0], l[-1], len(l), os.path.getsize(os.path.join(O, name + '.mp4')))
print('DONE')
