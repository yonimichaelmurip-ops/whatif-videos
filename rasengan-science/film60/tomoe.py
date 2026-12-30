# tomoe.py IMAGE OUT.js : measures the eye picture Yoni sent (30 Dec 2026): distance picture of the three commas + colour from the centre to the edge
import sys, io, base64, numpy as np
from PIL import Image
from scipy import ndimage as nd
im = Image.open(sys.argv[1]).convert('RGB'); a = np.asarray(im, float); H, W = a.shape[:2]; r0 = W / 2; yy, xx = np.mgrid[0:H, 0:W]; X = (xx + .5 - W / 2) / r0; Y = -(yy + .5 - H / 2) / r0; R = np.hypot(X, Y); red = a[..., 0]
# colour by radius, commas left out
prof = []
for i in range(48):
    q = (R >= i / 48 - .006) & (R < (i + 1) / 48 + .006); v = a[q]; keep = v[v[:, 0] > 60] if .22 < (i + .5) / 48 < .93 else v; prof.append(np.median(keep if len(keep) > 5 else v, 0) / 255)
n = 1536; big = nd.zoom(red, n / W, order=3); yy, xx = np.mgrid[0:n, 0:n]; x = (xx + .5) / n * 2 - 1; y = -((yy + .5) / n * 2 - 1); r = np.hypot(x, y); m = (nd.gaussian_filter(big, 3) < 82) & (r > .27) & (r < .925); lab, k = nd.label(m); s = nd.sum(m, lab, range(1, k + 1)); m = np.isin(lab, 1 + np.argsort(s)[-3:]); print('commas', sorted(s)[-4:])
for j in np.argsort(s)[-3:] + 1: c = nd.center_of_mass(lab == j); print('  centre', round(c[1] / n * 2 - 1, 3), round(1 - c[0] / n * 2, 3))
d = (nd.distance_transform_edt(m) - nd.distance_transform_edt(~m)) / (n / 2); d = nd.gaussian_filter(d, 2)[1::3, 1::3]; N = d.shape[0]; e = np.clip(d / .2 * 127 + 128, 0, 255).astype('u1'); b = io.BytesIO(); Image.fromarray(e).save(b, 'PNG', optimize=True)
open(sys.argv[2], 'w').write('// made by tomoe.py: distance to the three commas (128 = edge, 127 steps = .2 of the iris radius) and colour from centre to edge\nexport const TOMOE = "data:image/png;base64,' + base64.b64encode(b.getvalue()).decode() + '";\nexport const PROFILE = ' + str([[round(float(q), 3) for q in p] for p in prof]) + ';\n'); print(N, len(b.getvalue())); print([round(float(p[0]), 2) for p in prof])
