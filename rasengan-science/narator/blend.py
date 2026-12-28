# blend.py HEAD BODY SCENE OUT T_END T_OUT T_IN [a-b,..] : head + 3D body -> one layer (85% size), coloured by the scene behind him, rim light, dense soft shadow
# SCENE is a pattern such as fr57/s%04d.jpg with 60 fps numbers (as all numbers here); a missing frame uses the nearest one
import sys, os, math, glob, re, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageFilter
HEAD, BODY, SC, OUT = sys.argv[1:5]; TE, TO, TI = map(float, sys.argv[5:8]); W, H = 1080, 1920; S = 1.15 * 0.85
RG = [tuple(map(int, x.split('-'))) for x in sys.argv[8].split(',')] if len(sys.argv) > 8 else [(0, round(TE * 60))]
sm = lambda x: (lambda y: y * y * (3 - 2 * y))(min(1, max(0, x)))
have = sorted(int(re.findall(r'(\d+)\.\w+$', p)[0]) for p in glob.glob(re.sub(r'%\d*d', '*', SC)))
def scene(f): return Image.open(SC % min(have, key=lambda g: abs(g - f))).convert('RGB').resize((W // 4, H // 4), Image.BILINEAR)
def look(im, a):      # colours of the scene around him
    q = np.asarray(im, float) / 255; y0, x0 = int(1050 / 4), int(420 / 4); r = q[y0:, x0:]; L = r @ [.2126, .7152, .0722]; w = np.clip(L, .04, .8)[..., None]
    c = (r * w).sum((0, 1)) / w.sum(); l = float(c @ [.2126, .7152, .0722]); left = q[int(950 / 4):int(1650 / 4), int(200 / 4):int(560 / 4)].reshape(-1, 3); k = left @ [.2, .4, .4]; hot = left[k >= np.quantile(k, .85)].mean(0); return np.r_[c / max(l, .02), l, hot]
def one(f):
    t = f / 60; dst = f'{OUT}/c{f:04d}.png'
    if os.path.exists(dst): return
    if t < TO - 0.4: a, dy = 1, 0
    elif t < TO: u = sm((t - TO + 0.4) / 0.4); a, dy = 1 - u, 260 * u
    elif t < TI + 0.15: a, dy = 0, 0
    else: u = sm((t - TI - 0.15) / 0.45); a, dy = u, 260 * (1 - u)
    hp, bp = f'{HEAD}/h{f:04d}.png', f'{BODY}/b{f:04d}.png'
    if a <= 0 or not os.path.exists(hp) or not os.path.exists(bp): Image.new('RGBA', (W, H)).save(dst); return
    b = Image.open(bp).convert('RGBA'); ch = Image.new('RGBA', b.size)
    for l in (b, Image.open(hp).convert('RGBA').resize(b.size, Image.LANCZOS), Image.open(bp.replace('/b', '/f')).convert('RGBA')): ch.alpha_composite(l)
    n = (round(780 * S), round(770 * S)); ch = ch.resize(n, Image.LANCZOS); bob = 5 * math.sin(2 * math.pi * t / 1.7) * .85; x, y = round(W - 600 * S - 34 - 90 * S), round(H - 760 * S + 34 - 10 * S + bob + dy)
    L = Image.new('RGBA', (W, H)); L.paste(ch, (x, y)); A = L.getchannel('A'); al = np.asarray(A, float) / 255
    e = np.mean([look(scene(f + d), 0) for d in (-12, -6, 0, 6, 12)], 0); tint, lum, hot = e[:3], e[3], e[4:]; tint = 1 + (tint / max(tint.max(), 1e-3) * 1.12 - 1) * .55; ex = .86 + .38 * min(1, lum / .42) ** .8 if lum < .42 else 1.2; ex = min(ex, 1.08) * .92
    c = np.asarray(L, float)[..., :3] / 255; g = c @ [.2126, .7152, .0722]; c = g[..., None] + (c - g[..., None]) * .90; c = c * tint * ex
    sh = lambda im, dx, dy_, r: np.asarray(im.transform(im.size, Image.AFFINE, (1, 0, -dx, 0, 1, -dy_)).filter(ImageFilter.GaussianBlur(r)), float) / 255
    far = np.clip(al - sh(A, -46, -14, 26), 0, 1); c *= (1 - .55 * far)[..., None]      # away from the light: darker
    yy = np.linspace(0, 1, H)[:, None]; c *= (1 - .34 * np.clip((yy - .80) / .20, 0, 1) ** 1.3)[..., None]
    rim = np.clip(al - sh(A, 9, 5, 5), 0, 1) ** 1.2; hot = (hot / max(hot.max(), .05)) ** 1.8; rim = rim * np.clip((g - .06) / .10, 0, 1); c = c + rim[..., None] * hot * .70 * (1 - c)      # light of the ball and the sky on his edge
    c = np.clip(c, 0, 1); near, wide = sh(A, 16, 20, 12), sh(A, 34, 46, 52); s = np.clip(.62 * near + .62 * wide, 0, .86) * (1 - al); oa = al + s * (1 - al); rgb = c * al[..., None] + np.array([.015, .017, .028]) * (s * (1 - al))[..., None]; rgb = rgb / np.maximum(oa, 1e-4)[..., None]
    Image.fromarray((np.dstack([rgb, oa * a]).clip(0, 1) * 255 + .5).astype('u1'), 'RGBA').save(dst, compress_level=2)
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    with ProcessPoolExecutor(int(os.environ.get('P', 4))) as e: list(e.map(one, [f for a, b in RG for f in range(a, b, int(os.environ.get('STEP', 1)))], chunksize=4))
