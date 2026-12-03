"""render beberapa still -> satu lembar kontak (skala kecil) untuk dicek"""
import sys, importlib.util, os, subprocess, io
from PIL import Image, ImageDraw
vid, out = sys.argv[1], sys.argv[2]; ts = [float(x) for x in sys.argv[3:]]
spec = importlib.util.spec_from_file_location('v', os.path.abspath(vid)); sys.path.insert(0, os.path.dirname(os.path.abspath(vid)))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
ims = []
for t in ts:
    r = subprocess.run(['rsvg-convert', '-f', 'png'], input=m.frame(t).encode(), capture_output=True)
    if r.returncode: print(t, r.stderr.decode()[:300]); continue
    png = r.stdout
    im = Image.open(io.BytesIO(png)).convert('RGB').resize((360, 640)); ImageDraw.Draw(im).text((8, 8), f'{t:.2f}', fill=(255, 0, 0)); ims.append(im)
cols = min(5, len(ims)); rows = (len(ims) + cols - 1) // cols
S = Image.new('RGB', (360 * cols, 640 * rows), 'white')
for i, im in enumerate(ims): S.paste(im, (360 * (i % cols), 640 * (i // cols)))
S.save(out)
