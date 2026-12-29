# make.py OUT.json : a natural hand and arm for the character (Yoni, 30 Dec 2026, photo of a real hand as goal).
# Form and joints: "generic-hand" of WebXR Input Profiles (MIT licence, github.com/immersive-web/webxr-input-profiles). Added here: forearm and upper arm grown out of the wrist, smooth surface, knuckles, nails, palm lines, blood colour.
# Hand frame: x = to the thumb, y = along the fingers, z = out of the palm. Metres, wrist at 0.
import json, struct, sys, os, io, base64, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
D = os.path.dirname(os.path.abspath(__file__)); b = open(D + '/generic-hand-right.glb', 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); B = b[28 + n:]
def acc(i): a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; k = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]; t = {5121: 'u1', 5123: '<u2', 5125: '<u4', 5126: '<f4'}[a['componentType']]; return np.frombuffer(B, t, a['count'] * k, v.get('byteOffset', 0) + a.get('byteOffset', 0)).reshape(-1, k)
p = j['meshes'][0]['primitives'][0]; A = p['attributes']; P = acc(A['POSITION']).astype(float); J = acc(A['JOINTS_0']).astype(int); Wt = acc(A['WEIGHTS_0']).astype(float); F = acc(p['indices']).reshape(-1, 3).astype(int)
names = [j['nodes'][i]['name'] for i in j['skins'][0]['joints']]; T = {x['name']: np.array(x.get('translation', [0, 0, 0]), float) for x in j['nodes']}; SC = .92; O = np.array([.039, .056, .009]); fr = lambda q: np.stack([-(q[..., 2] - O[2]), -(q[..., 1] - O[1]), -(q[..., 0] - O[0])], -1) * SC; P = fr(P)
FN = ['index-finger', 'middle-finger', 'ring-finger', 'pinky-finger']; JT = [[fr(T[f'{f}-{k}']) for k in ('phalanx-proximal', 'phalanx-intermediate', 'phalanx-distal', 'tip')] for f in FN] + [[fr(T['thumb-' + k]) for k in ('metacarpal', 'phalanx-proximal', 'phalanx-distal', 'tip')]]
seg = {}      # glb joint -> 0 palm, 1 + finger * 3 + part
for i, f in enumerate(FN):
    for k, q in enumerate(('phalanx-proximal', 'phalanx-intermediate', 'phalanx-distal', 'tip')): seg[f'{f}-{q}'] = 1 + i * 3 + min(k, 2)
for k, q in enumerate(('metacarpal', 'phalanx-proximal', 'phalanx-distal', 'tip')): seg['thumb-' + q] = 13 + min(k, 2)
S = np.zeros((len(P), 16)); 
for c in range(4): np.add.at(S, (np.arange(len(P)), [seg.get(names[x], 0) for x in J[:, c]]), Wt[:, c])
S /= S.sum(1, keepdims=True)
# weld
_, u, inv = np.unique(np.round(P * 1e5).astype(int), axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); P = P[u]; S = S[u]; F = inv[F]; F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]
# open the wrist: drop the closing lid, find the loop
CUT = -.012; keep = ~(P[F][:, :, 1] < CUT).any(1); F = F[keep]
def bound(F): e = {}; [e.__setitem__((a, c), 1) for t in F for a, c in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0]))]; return {c: a for a, c in e if (c, a) not in e}      # next along the hole
nx = bound(F); st = next(iter(nx)); L = [st]
while nx[L[-1]] != st: L.append(nx[L[-1]])
print('welded', len(P), 'faces', len(F), 'wrist loop', len(L), 'of', len(nx))
# arm: rings from the wrist loop to the shoulder; the shape goes from the real wrist outline to a soft forearm (muscle on the palm and thumb side), elbow, upper arm
Lp = P[L]; c0 = Lp.mean(0); an = np.arctan2(Lp[:, 2] - c0[2], Lp[:, 0] - c0[0]); r0 = np.hypot(Lp[:, 0] - c0[0], Lp[:, 2] - c0[2]); Y = np.concatenate([[-.022, -.034], np.arange(-.048, -.49, -.0145)]); sm = lambda a, b, x: (lambda q: q * q * (3 - 2 * q))(np.clip((x - a) / (b - a), 0, 1))
half = lambda y, xs, vs: np.interp(-y, xs, vs); prev = L; newP = []; newF = []; base = len(P)
for k, y in enumerate(Y):
    a_ = half(y, [0, .03, .06, .10, .14, .18, .226, .27, .33, .40, .49], [.0265, .0262, .0270, .0300, .0330, .0338, .0325, .0322, .0338, .0352, .0362]); d_ = half(y, [0, .03, .06, .10, .14, .18, .226, .27, .33, .40, .49], [.0195, .0200, .0222, .0262, .0300, .0322, .0322, .0325, .0345, .0358, .0365])
    r = 1 / np.sqrt((np.cos(an) / a_) ** 2 + (np.sin(an) / d_) ** 2); w = sm(CUT - .004, CUT - .055, y) if False else 1 - sm(-.070, CUT, y); r = r0 * (1 - w) + r * w; r = r * (1 + .035 * np.exp(-((y + .165) / .045) ** 2) * np.cos(an - .9)); cx = c0[0] * (1 - sm(0, .10, -y)); cz = c0[2] * (1 - sm(0, .10, -y))
    ln = Lp[:, 1] - CUT if k == 0 else 0; newP.append(np.stack([cx + r * np.cos(an), y + (Lp[:, 1] - c0[1]) * (1 - sm(0, .05, -y)), cz + r * np.sin(an)], 1)); cur = list(range(base + k * len(L), base + (k + 1) * len(L)))
    for i in range(len(L)): i2 = (i + 1) % len(L); newF += [[prev[i], prev[i2], cur[i]], [prev[i2], cur[i2], cur[i]]]
    prev = cur
newP = np.concatenate(newP); tip = base + len(newP); newF += [[prev[i], prev[(i + 1) % len(L)], tip] for i in range(len(L))]; P = np.concatenate([P, newP, [[0, Y[-1] - .012, 0]]]); S = np.concatenate([S, np.eye(16)[np.zeros(len(newP) + 1, int)]]); F = np.concatenate([F, newF]); used = np.unique(F); mp = -np.ones(len(P), int); mp[used] = np.arange(len(used)); P, S, F = P[used], S[used], mp[F]
def vol(P, F): return np.einsum('ij,ij->i', P[F[:, 0]], np.cross(P[F[:, 1]], P[F[:, 2]])).sum()
if vol(P, F) < 0: F = F[:, ::-1]
e = {}; [e.__setitem__((a, c), e.get((a, c), 0) + 1) for t in F for a, c in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0]))]; print('open edges', sum((c, a) not in e for a, c in e), 'double', sum(v > 1 for v in e.values()))
def loop(P, S, F):      # Loop subdivision of a closed mesh
    E = np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), 1); op = np.concatenate([F[:, 2], F[:, 0], F[:, 1]]); U, iv = np.unique(E, axis=0, return_inverse=True); iv = iv.ravel(); X = np.concatenate([P, S], 1); s = np.zeros((len(U), X.shape[1])); np.add.at(s, iv, X[op]); c = np.bincount(iv); m = np.where((c == 2)[:, None], .375 * (X[U[:, 0]] + X[U[:, 1]]) + .125 * s, .5 * (X[U[:, 0]] + X[U[:, 1]]))
    v = np.bincount(U.ravel(), minlength=len(P)); ns = np.zeros_like(X); np.add.at(ns, U[:, 0], X[U[:, 1]]); np.add.at(ns, U[:, 1], X[U[:, 0]]); be = np.where(v == 3, 3 / 16, 3 / (8 * np.maximum(v, 1)))[:, None]; Xn = X * (1 - v[:, None] * be) + ns * be; k = len(P); a, b, d = (iv[i * len(F):(i + 1) * len(F)] + k for i in range(3)); f0, f1, f2 = F.T; Fn = np.concatenate([np.stack(q, 1) for q in ((f0, a, d), (f1, b, a), (f2, d, b), (a, b, d))]); X = np.concatenate([Xn, m]); return X[:, :3], X[:, 3:], Fn
def normals(P, F): q = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]); N = np.zeros_like(P); [np.add.at(N, F[:, i], q) for i in range(3)]; return N / np.linalg.norm(N, axis=1, keepdims=True)
for _ in range(2): P, S, F = loop(P, S, F)
N = normals(P, F); nrm = lambda v: v / np.linalg.norm(v)
# form: knuckles, joints, soft pads. Pushed along the normal
h = np.zeros(len(P)); back = sm(.1, -.5, N[:, 2]); front = sm(.0, .6, N[:, 2]); own = S.argmax(1)
def ball(c, r): d = np.linalg.norm((P - c), axis=1) / r; return np.exp(-d * d)
for f in range(5):
    q = JT[f]; m, pi, di, tp = q
    if f < 4: h += .0019 * ball(m + [0, -.001, -.012], .0085) * back; h += .0008 * ball(pi + [0, 0, -.007], .0065) * back; h -= .0006 * ball(m + (q[1] - m) * .5 + [0, 0, -.007], .010) * back
    else: h += .0010 * ball(pi, .013) * (N[:, 0] > 0)
    h += .0005 * ball(di, .0075) * back; mid = [m + (pi - m) * .72, pi + (di - pi) * .5, di + (tp - di) * .55]; h += sum((.0007, .0007, .0009)[k] * ball(mid[k] + [0, 0, .006], .0085) * front for k in range(3)); h -= .0007 * ball(pi + [0, 0, .008], .0045) * front + .0006 * ball(di + [0, 0, .007], .0040) * front
h += .0022 * ball([.022, .034, .016], .020) * front + .0018 * ball([-.024, .036, .010], .020) * front - .0012 * ball([0, .050, .010], .016) * front
wr = np.zeros(len(P)); P = P + N * h[:, None]; N = normals(P, F)
# nails: a thin curved plate laid on the back of the last bone, seen from the back only
NP, NN, NI, NC, NFn = [], [], [], [], []; Tn = P[F]; cen = Tn.mean(1)
def cast(o, d, near):      # first hit from outside
    t = Tn[near]; e1, e2 = t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]; h_ = np.cross(d, e2); a = (e1 * h_).sum(1); s = o - t[:, 0]; u_ = (s * h_).sum(1) / a; q = np.cross(s, e1); v = (q @ d) / a; k = (e2 * q).sum(1) / a; ok = (abs(a) > 1e-16) & (u_ >= -1e-6) & (v >= -1e-6) & (u_ + v <= 1 + 1e-6); return o + d * k[ok].min() if ok.any() else None
nailmask = np.zeros(len(P))
for f in range(5):
    m, pi, di, tp = JT[f]; d = nrm(tp - di); zz = np.array([0, 0, 1.]) if f < 4 else np.array([-.67, .65, .34]); up = nrm(zz - d * (zz @ d)); bk = -up; sd = np.cross(d, up); near = np.where(np.linalg.norm(cen - (di + tp) / 2, axis=1) < .028)[0]; loc = P[(own == 1 + f * 3 + 2)]; end = ((loc - di) @ d).max(); wd = np.ptp((loc - di)[abs((loc - di) @ d - end * .55) < .003] @ sd) / 2; ln = end * (.50 if f < 4 else .50); a0 = end * .950 - ln; hw = wd * (.70 if f < 4 else .66); cs = np.mean([(q.min() + q.max()) / 2 for q in [(loc - di)[abs((loc - di) @ d - end * .55) < .003] @ sd]]); nu, nv = 15, 17; o0 = len(NP)
    print(f, 'finger end', round(end * 1000, 1), 'half width', round(wd * 1000, 1), 'nail', round(ln * 1000, 1))
    G = np.full((nv, nu, 3), np.nan)
    for i in range(nv):
        for k in range(nu):
            v = i / (nv - 1); x = k / (nu - 1) * 2 - 1; shape = (1 - (1 - min(1, v / .30)) ** 2.4) ** .5 if v < .30 else 1; shape = max(.42, shape) if v > 0 else .42; shape *= (1 - .20 * max(0, (v - .70) / .30) ** 2); y = a0 + ln * v + -.0026 * abs(x) ** 2.4 * float(sm(.55, 1., v)) * (1 if f < 4 else 1.2); q = di + d * y + sd * (cs + x * hw * shape); r = cast(q + bk * .03, -bk, near); G[i, k] = r if r is not None else np.nan
    for i in range(nv):      # where the finger already curves away, carry the plate on straight
        for k in range(nu):
            if np.isnan(G[i, k]).any(): G[i, k] = G[i - 1, k] + (G[i - 1, k] - G[i - 2, k])
    hb = (G - di) @ bk; mid = hb[:, nu // 2]; X = np.linspace(-1, 1, nu); fl = np.minimum.accumulate(np.r_[mid[:12], mid[11] - .00006 * np.arange(1, nv - 11) ** 1.6]) if False else np.r_[mid[:11], mid[10] + (mid[10] - mid[8]) / 2 * np.arange(1, nv - 10)]
    hb2 = np.maximum(hb, fl[:, None] - (X ** 2)[None] * hw * .34 - (abs(X) ** 5)[None] * hw * .16); lift = .00022 - .00070 * (abs(X)[None] ** 8) - .0006 * (np.linspace(1, 0, nv)[:, None] ** 14); G = G + bk * (hb2 - hb + lift)[..., None]
    gv, gu = np.gradient(G, axis=0), np.gradient(G, axis=1); nn = np.cross(gu, gv); nn /= np.linalg.norm(nn, axis=2, keepdims=True); nn *= np.sign((nn @ bk).mean())
    for i in range(nv):
        for k in range(nu):
            v = i / (nv - 1); x = X[k]; lun = float(sm(.24 - .10 * x * x, .17 - .10 * x * x, v)) if f in (4, 0, 1) else 0; edge = float(sm(.90 - .03 * x * x, .94 - .03 * x * x, v)); c = np.array([.86, .52, .44]); c = c + (np.array([.90, .70, .63]) - c) * .6 * lun; c = c + (np.array([.93, .84, .76]) - c) * .85 * edge; NP.append(G[i, k]); NN.append(nn[i, k]); NC.append(c); NFn.append(f * 3 + 2)
            if i < nv - 1 and k < nu - 1: a = o0 + i * nu + k; NI += [[a, a + 1, a + nu], [a + 1, a + nu + 1, a + nu]]
    # skin sinks a little under the plate and rises round it
    q = P - di; y = q @ d; x = q @ sd - cs; z = q @ bk; u_ = abs(x) / hw; v = (y - a0) / ln; inside = (z > 0) & (own == 1 + f * 3 + 2); k_ = np.maximum(u_ ** 3, np.where(v < .5, (abs(v - .5) * 2) ** 3, 0)); P = P + np.outer(inside * (-.0007 * sm(1.0, .75, k_) + .0005 * np.exp(-((k_ - 1.45) / .4) ** 2)) * sm(1.05, .8, v) * sm(-.4, 0, v), bk)
N = normals(P, F)
# ---------- drawing of the skin, seen from the palm (R) and from the back (G); B = blood colour palm, A = blood colour back. 0.14 mm per dot
PX = 7000; X0, Y0, XW, YH = -.066, -.050, .150, .240; W_, H_ = int(XW * PX), int(YH * PX); yy, xx = np.mgrid[0:H_, 0:W_]; xx = X0 + (xx + .5) / PX; yy = Y0 + (yy + .5) / PX; R = np.random.default_rng(6); palm = np.zeros((H_, W_)); bck = np.zeros((H_, W_)); 
def line(M, pts, w, g, ends=.18, jit=.00025):      # soft groove along a smooth curve
    pts = np.array(pts, float); n_ = 90; t = np.linspace(0, len(pts) - 1, n_); q = np.stack([np.array([catm(pts[:, c], s) for s in t]) for c in range(2)], 1); q += gaussian_filter(R.normal(0, 1, (n_, 2)), (4, 0)) * jit * 3; lo, hi = q.min(0) - 5 * w, q.max(0) + 5 * w; a, b_ = [np.clip(((v - [X0, Y0]) * PX).astype(int), 0, [W_ - 1, H_ - 1]) for v in (lo, hi)]; sl = (slice(a[1], b_[1] + 1), slice(a[0], b_[0] + 1)); x, y = xx[sl], yy[sl]; best = np.zeros_like(x)
    for i in range(n_ - 1): p0, p1 = q[i], q[i + 1]; dd = p1 - p0; l = dd @ dd + 1e-15; u_ = np.clip(((x - p0[0]) * dd[0] + (y - p0[1]) * dd[1]) / l, 0, 1); dist = np.hypot(x - p0[0] - u_ * dd[0], y - p0[1] - u_ * dd[1]); s = (i + .5) / n_; f_ = min(1, s / ends, (1 - s) / ends) if ends else 1; best = np.maximum(best, np.exp(-(dist / (w * (.6 + .4 * f_))) ** 2) * f_)
    M[sl] = np.maximum(M[sl], best * g)
def catm(v, s): i = min(int(s), len(v) - 2); u_ = s - i; a, b_, c, d = v[max(i - 1, 0)], v[i], v[i + 1], v[min(i + 2, len(v) - 1)]; return .5 * (2 * b_ + (c - a) * u_ + (2 * a - 5 * b_ + 4 * c - d) * u_ ** 2 + (3 * b_ - a - 3 * c + d) * u_ ** 3)
MC = [q[0][:2] for q in JT]
line(palm, [[.0400, .0560], [.0300, .0600], [.0155, .0520], [.0075, .0360], [.0060, .0180], [.0090, .0060]], .00062, 1.0)      # round the thumb
line(palm, [[.0400, .0575], [.0260, .0600], [.0080, .0540], [-.0110, .0440], [-.0260, .0360]], .00055, .9); line(palm, [[-.0400, .0560], [-.0270, .0600], [-.0100, .0660], [.0060, .0730], [.0140, .0830]], .00060, .95); line(palm, [[.0020, .0140], [.0000, .0300], [-.0030, .0460], [-.0020, .0600]], .00040, .45)
for _ in range(120): a = R.uniform(0, np.pi); c = np.array([R.uniform(-.034, .034), R.uniform(.008, .080)]); l = R.uniform(.002, .008); v = np.array([np.cos(a), np.sin(a)]) * l; line(palm, [c - v, c + R.normal(0, .0006, 2), c + v], .00026, R.uniform(.10, .30), .35)
for y, g in ((-.0010, .9), (-.0060, .7)): line(palm, [[-.026, y + .0015], [-.012, y - .0008], [.004, y - .0012], [.026, y + .001]], .00055, g)
def across(M, c, d, w, half_, g, wid, bow=0): s = np.array([d[1], -d[0]]); line(M, [c - s * half_ + d * bow, c - s * half_ * .5, c, c + s * half_ * .5, c + s * half_ + d * bow], wid, g, .12)
for f in range(5):
    q = [v[:2] for v in JT[f]]; wd = [.0095, .0098, .0093, .0083, .0110][f]
    for k, (a, b_) in enumerate(((0, 1), (1, 2), (2, 3))):
        d = nrm(q[b_] - q[a])
        if k == 0 and f < 4: [across(palm, q[0] + (q[1] - q[0]) * u_, d, 0, wd * 1.05, g, .00050, -.0006) for u_, g in ((.44, .9), (.50, .55))]
        if k == 1: [across(palm, q[1] + d * o, d, 0, wd, g, .00050, .0005) for o, g in ((-.0010, 1.), (.0014, .75))]; [across(bck, q[1] + d * o, d, 0, wd * (.72 - abs(o) * 40), g, .00042, (.0016 if o > 0 else -.0016) * (abs(o) / .004)) for o, g in ((-.0052, .45), (-.0034, .7), (-.0017, .9), (0, 1.), (.0017, .9), (.0034, .65), (.0050, .4))]
        if k == 2: across(palm, q[2], d, 0, wd * .92, .9, .00045, .0004); [across(bck, q[2] + d * o, d, 0, wd * .6, g, .00036, o * .3) for o, g in ((-.0020, .5), (-.0007, .8), (.0007, .8), (.0020, .5))]
for _ in range(260): c = np.array([R.uniform(-.034, .034), R.uniform(-.01, .092)]); a = R.normal(0, .5); l = R.uniform(.0012, .004); v = np.array([np.cos(a), np.sin(a)]) * l; line(bck, [c - v, c + v], .00024, R.uniform(.06, .16), .35)
def blob(c, r): return np.exp(-((xx - c[0]) ** 2 + (yy - c[1]) ** 2) / r ** 2)
rp = .18 + .50 * blob([.026, .028], .016) + .45 * blob([-.028, .034], .015) + .25 * blob([-.026, .066], .012); rb = .16 + 0 * xx
for f in range(5): q = [v[:2] for v in JT[f]]; rp += .75 * blob(q[3], .0105) + .22 * blob(q[1], .007) + .18 * blob(q[2], .006) + (.35 * blob(q[0], .012) if f < 4 else 0); rb += .55 * blob(q[1], .0075) + .30 * blob(q[2], .006) + (.55 * blob(q[0], .0085) if f < 4 else 0) + .30 * blob(q[3], .008)
from scipy.ndimage import gaussian_filter as gf; palm = np.clip(gf(palm, 5.5) * 1.15, 0, 1); bck = gf(bck, 2.0)      # palm lines only as thin soft shadows (Yoni, 30 Dec 2026)
im = Image.merge('RGB', [Image.fromarray((np.clip(v, 0, 1) * 255).astype('u1')) for v in (palm, bck, np.zeros_like(palm))]); im2 = Image.merge('RGB', [Image.fromarray((np.clip(v, 0, 1) * 255).astype('u1')) for v in (rp, rb, np.zeros_like(palm))]).resize((W_ // 6, H_ // 6)); png = lambda i: (lambda s: (i.save(s, 'PNG', optimize=True), base64.b64encode(s.getvalue()).decode())[1])(io.BytesIO()); im.save('/tmp/fx/hand2_lines.png')
# ---------- out
o3 = np.argsort(-S[:, 1:], 1)[:, :3]; w3 = np.take_along_axis(S[:, 1:], o3, 1); tot = 1 - S[:, 0]; w3 *= (tot / np.maximum(w3.sum(1), 1e-9))[:, None]; b64 = lambda a, t: base64.b64encode(np.asarray(a, t).tobytes()).decode(); i8 = lambda a: np.round(np.clip(a, -1, 1) * 127)
NI = np.array(NI); q_ = np.array(NP); fl_ = np.einsum('ij,ij->i', np.cross(q_[NI[:, 1]] - q_[NI[:, 0]], q_[NI[:, 2]] - q_[NI[:, 0]]), np.array(NN)[NI[:, 0]]) < 0; NI[fl_] = NI[fl_][:, ::-1]; print('nail faces turned', fl_.sum(), 'of', len(NI))
m = dict(pos=b64(P, '<f4'), nor=b64(i8(N), 'i1'), id=b64(F, '<u4'), si=b64(o3, 'u1'), sw=b64(np.round(w3 * 255), 'u1'), npos=b64(NP, '<f4'), nnor=b64(i8(np.array(NN)), 'i1'), nid=b64(NI, '<u4'), nf=b64(NFn, 'u1'), ncol=b64(np.array(NC), '<f4'))
json.dump(dict(L1=.240, L2=.226, rest=m, sk=[[list(map(float, np.round(v, 6))) for v in q] for q in JT], lines=png(im), blood=png(im2), box=[X0, Y0, XW, YH]), open(sys.argv[1], 'w')); print('points', len(P), 'nail', len(NP), 'length', round(P[:, 1].max(), 4), 'MB', round(os.path.getsize(sys.argv[1]) / 1e6, 2))
