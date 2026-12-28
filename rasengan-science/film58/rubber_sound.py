# rubber_sound.py OUT.wav : morning in the plantation, stretching rubber, the snap, heartbeat, tongue. No samples, follows the picture second by second.
import sys, wave, numpy as np
SR = 48000; TE = 41.4667; N = int(TE * SR); t = np.arange(N) / SR; R = np.random.default_rng(58); pi2 = 2 * np.pi
env = lambda *p: np.interp(t, [a for a, _ in p], [b for _, b in p]); rms = lambda x: np.sqrt(np.mean(x ** 2)) + 1e-9; noise = lambda m=N: R.standard_normal(m)
def band(x, f, q):
    f = np.broadcast_to(f, len(x)); L = 2048; H = L // 2; w = np.hanning(L + 1)[:L]; o = np.zeros(len(x) + L); fr = np.fft.rfftfreq(L, 1 / SR) + 1e-3; xx = np.concatenate([x, np.zeros(L)])
    for a in range(0, len(x), H): c = f[min(a + H, len(f) - 1)]; o[a:a + L] += np.fft.irfft(np.fft.rfft(xx[a:a + L] * w) / (1 + q * q * (fr / c - c / fr) ** 2), L)
    return o[:len(x)]
def put(o, at, x, pan=0.):
    a = max(0, int(at * SR)); m = min(len(x), len(o) - a)
    if m > 0: o[a:a + m, 0] += x[:m] * np.sqrt((1 - pan) / 2); o[a:a + m, 1] += x[:m] * np.sqrt((1 + pan) / 2)
def conv(x, h): n = len(x) + len(h); return np.fft.irfft(np.fft.rfft(x, n, axis=0) * np.fft.rfft(h, n, axis=0), n, axis=0)[:len(x)]
def ir(sec, bright): m = int(sec * SR); x = np.arange(m) / SR; h = np.stack([band(noise(m), bright, .5) for _ in 'LR'], 1) * np.exp(-x * 6.9 / sec)[:, None]; h[:int(.018 * SR)] = 0; return h / np.sqrt((h ** 2).sum(0))
X = lambda d: (int(d * SR), np.arange(int(d * SR)) / SR)
bed, fx = np.zeros((N, 2)), np.zeros((N, 2))
# ---- air, leaves, birds, drops
gust = np.interp(t, np.arange(0, TE + 1, .8), R.uniform(.4, 1.1, len(np.arange(0, TE + 1, .8))))
for c in (0, 1): w = band(noise(), 520 * (.7 + .5 * gust), .8); l = band(noise(), 4300, .9); bed[:, c] += w / rms(w) * .030 * gust + l / rms(l) * .012 * gust ** 2
T = .3
while T < TE - .5:
    p, f0 = R.uniform(-.9, .9), R.uniform(2300, 4600); g = R.uniform(.010, .032)
    for _ in range(R.integers(2, 6)): m, x = X(R.uniform(.05, .13)); u = x / x[-1]; f = f0 * (1 + R.uniform(-.12, .22) * np.sin(np.pi * u * R.uniform(.6, 1.6))); put(bed, T, np.sin(pi2 * np.cumsum(f) / SR) * np.sin(np.pi * u) ** .7 * g, p); T += R.uniform(.09, .19)
    T += R.exponential(1.0)
for _ in range(26): m, x = X(.09); f = R.uniform(900, 1900); put(bed, R.uniform(0, TE - .2), np.sin(pi2 * f * (x + 2.2 * x ** 2)) * np.exp(-x * 60) * R.uniform(.02, .06), R.uniform(-.8, .8))
# ---- rubber voices
def squeak(d, f0, f1, g, rough=.5):      # skin of rubber under pull: stick and slip, the pitch climbs
    m, x = X(d); u = x / d; f = f0 * (f1 / f0) ** (u ** 1.2) * (1 + .05 * np.interp(x, np.arange(0, d + .05, .03), R.uniform(-1, 1, len(np.arange(0, d + .05, .03))))); p = np.cumsum(f) / SR; s = 2 * (p % 1) - 1; s = band(s, f * 3.2, 1.3) + .6 * band(s, f * 6.5, 2.2); gate = np.interp(x, np.arange(0, d + .03, .018), R.uniform(1 - rough, 1, len(np.arange(0, d + .03, .018)))); low = band(noise(m), 160 + 200 * u, 1.4); return (s / rms(s) * .55 * gate + low / rms(low) * .35) * np.minimum(1, x / .08) * np.minimum(1, (d - x) / .06) * (.35 + .65 * u) * g
def twang(d, f, g, wob=9, dep=.25):      # a wide band let go: low tone that shakes and dies
    m, x = X(d); fr = f * (1 + dep * np.exp(-x * 2.4) * np.sin(pi2 * wob * x)) * (1 + .5 * np.exp(-x * 18)); p = pi2 * np.cumsum(fr) / SR; s = np.sin(p) + .55 * np.sin(2.01 * p) * np.exp(-x * 4) + .35 * np.sin(3.03 * p) * np.exp(-x * 7); return np.tanh(1.6 * s * np.exp(-x * 3.0) * (.7 + .3 * np.sin(pi2 * wob * x))) * g * np.minimum(1, x / .003)
def whoosh(d, f0, f1, g, peak=.6): m, x = X(d); u = x / d; e = np.where(u < peak, (u / peak) ** 2, ((1 - u) / (1 - peak)) ** 1.3); s = band(noise(m), f0 * (f1 / f0) ** u, 1.5); return s / rms(s) * e * g
def boom(g, d=1.8): m, x = X(d); s = np.sin(pi2 * np.cumsum(105 * np.exp(-x * 7) + 38) / SR) * np.exp(-x * 3.4); c = band(noise(m), 1800 * np.exp(-x * 5) + 200, .7); return (s * .9 + c / rms(c) * np.exp(-x * 9) * .34 + noise(m) * np.exp(-x * 90) * .5) * g
def wet(g, f=900): m, x = X(.16); s = band(noise(m), f * np.exp(-x * 8) + 300, 2.2); return (s / rms(s) * np.exp(-x * 26) * .4 + np.sin(pi2 * (260 * x + 900 * x ** 2)) * np.exp(-x * 30) * .5) * g
def slurp(d, g): m, x = X(d); u = x / d; s = band(noise(m), 500 + 2600 * u ** 1.6, 4); return s / rms(s) * (.5 + .5 * np.sin(pi2 * 34 * x)) * np.sin(np.pi * u ** 1.4) * g
# 0 s: the arm has just landed in front of us
put(fx, 0, boom(.45, 1.1), -.2); put(fx, 0, twang(1.6, 92, .42, 4.1), -.2); put(fx, 1.7, whoosh(.75, 400, 1500, .16), .4)
put(fx, 2.35, squeak(.4, 180, 420, .10), .3); put(fx, 2.72, whoosh(.16, 1200, 4200, .30, .7), .2); put(fx, 2.84, wet(.55), -.5); put(fx, 3.17, slurp(.32, .16), .1); put(fx, 3.45, wet(.35, 600), .4); put(fx, 3.45, whoosh(.8, 1400, 400, .15), -.3)
# opening: pulled home, then the second punch
put(fx, .60, squeak(.34, 160, 430, .20), -.3); put(fx, .90, wet(.34, 700), -.2); put(fx, 1.0, whoosh(.17, 500, 2600, .30, .8), -.3); put(fx, 1.10, boom(.36, .9), -.3); put(fx, 1.10, twang(1.1, 104, .36, 4.6), -.3)
# the noodle arm
put(fx, 4.6, squeak(.75, 90, 210, .16), -.4); put(fx, 5.15, twang(1.5, 74, .42, 2.4, .35), -.4); put(fx, 6.0, squeak(.6, 230, 100, .10), -.4); put(fx, 6.55, whoosh(.6, 300, 900, .10))
# the arm is slung back between the trees
put(fx, 7.10, whoosh(.45, 300, 1100, .20, .5), .3); put(fx, 7.75, squeak(2.6, 70, 330, .34, .7), -.3); put(fx, 10.3, squeak(.86, 330, 420, .30, .9), -.3)
for i, a in enumerate((8.10, 8.48, 8.78, 9.08, 9.55)): m, x = X(.35); put(fx, a, np.sin(pi2 * 520 * 1.16 ** i * x) * np.exp(-x * 13) * .16 + np.sin(pi2 * 1040 * 1.16 ** i * x) * np.exp(-x * 22) * .06, -.2)
m, x = X(3.4); g = np.cumsum(60 + 26 * (x / 3.4) ** 2) / SR; put(fx, 7.75, np.tanh(2 * np.sin(pi2 * g)) * (x / 3.4) ** 1.6 * np.minimum(1, (3.4 - x) / .05) * .13)
# let go: slow motion, then the snap
put(fx, 11.13, twang(2.3, 48, .40, 2.1, .3), -.3); put(fx, 11.2, whoosh(2.25, 110, 700, .22, .96)); m, x = X(1.5); u = x / 1.5; put(fx, 11.93, np.sin(pi2 * np.cumsum(120 + 620 * u ** 3) / SR) * u ** 3 * .12)
put(fx, 13.41, whoosh(.22, 700, 5200, .55, .5), 0); m, x = X(.05); put(fx, 13.46, noise(m) * np.exp(-x * 120) * .9); put(fx, 13.46, boom(.95, 2.4)); put(fx, 13.5, twang(2.4, 66, .55, 6.8, .35), -.35)
for _ in range(150): a = 13.55 + R.exponential(.55); m, x = X(R.uniform(.008, .035)); s = band(noise(m + 2048), R.uniform(2200, 6500), 1.4)[:m]; put(fx, min(a, 16), s / (abs(s).max() + 1e-9) * np.exp(-x * 90) * R.uniform(.03, .13), R.uniform(-.9, .9))
put(fx, 14.02, whoosh(.45, 1500, 500, .16), .1); put(fx, 14.35, twang(1.0, 96, .16, 5), .2)
# the trunk splits along the grain: one hard crack, then fibres tearing, then slabs landing in the leaves
def crack(g, f=900): m, x = X(.16); s = band(noise(m), f, 1.1) + .7 * band(noise(m), f * 3.4, 1.6); return s / rms(s) * (np.exp(-x * 42) + .35 * np.exp(-x * 14)) * np.minimum(1, x / .0006) * g
for a, g, f in ((13.45, .62, 700), (13.475, .5, 1300), (13.52, .42, 520), (13.60, .30, 1700), (13.71, .30, 800), (13.86, .24, 1200), (14.02, .20, 640), (14.2, .15, 1500)): put(fx, a, crack(g, f), -.35)
m, x = X(1.0); u = x / 1.0; s = band(noise(m), 380 + 500 * u, 3.0) * (R.random(m) < .012 + .03 * (1 - u)).astype(float); s = np.convolve(s, np.exp(-np.arange(900) / 130.), 'same'); put(fx, 13.5, s / rms(s) * .13 * (1 - u) ** .8, -.3)
for a, g, p_ in ((14.55, .30, -.4), (14.68, .24, .1), (14.80, .34, -.2), (14.95, .22, .3), (15.1, .26, -.5), (15.3, .15, 0)):
    m, x = X(.5); s = np.sin(pi2 * np.cumsum(130 * np.exp(-x * 14) + 62) / SR) * np.exp(-x * 15) + .55 * np.sin(pi2 * 410 * x) * np.exp(-x * 38); l = band(noise(m), 3000, .9); put(fx, a, (s + l / rms(l) * np.exp(-x * 17) * .22) * g, p_)
# nerves: the heart slows down until it almost stops
b, step = 16.75, .62
while b < 21.0:
    k = np.interp(b, (16.7, 17.9, 20.4), (1, 1, .28))
    for q, g in ((0, 1), (.17, .7)): m, x = X(.24); put(fx, b + q, np.sin(pi2 * np.cumsum(72 * np.exp(-x * 9) + 40) / SR) * np.exp(-x * 13) * .62 * g * k)
    b += step; step *= 1.0 if b < 17.95 else 1.24
put(fx, 16.55, squeak(1.4, 80, 140, .10), -.2); e = env((16.4, 0), (17.3, 1), (18, 1), (20.4, .25), (21.4, 0)); s = (np.sin(pi2 * 220 * t) + .6 * np.sin(pi2 * 331 * t)) * (.6 + .4 * np.sin(pi2 * 1.6 * t)) * e * .022; fx += np.stack([s, s], 1)
# faster and faster: it gets hot
for i in range(6): a = 21.55 + i * .4833; put(fx, a, squeak(.23, 110 + 18 * i, 240 + 26 * i, .24), -.25); put(fx, a + .24, squeak(.2, 240, 120, .12), -.25)
e = env((21.7, 0), (23.4, 1), (24.2, .8), (24.9, 0)); s = band(noise(), 5200, .8); s = s / rms(s) * (.6 + .4 * (R.random(N) > .9995).cumsum() % 2) * e * .055; r = band(noise(), 140, .9); r = r / rms(r) * e * .05; fx += np.stack([s + r, s * .8 + r], 1)
put(fx, 24.2, whoosh(1.1, 350, 1300, .17), .3)
# the chameleon loads and shoots, in slow motion
put(fx, 25.8, squeak(1.8, 60, 190, .20, .8), .3); m, x = X(2.6); u = x / 2.6; put(fx, 25.85, np.sin(pi2 * np.cumsum(70 + 240 * u ** 2.4) / SR) * u ** 2 * np.minimum(1, (2.6 - x) / .03) * .14, .2)
put(fx, 28.42, boom(.55, 1.4), .1); put(fx, 28.42, twang(1.5, 88, .38, 5.2), .1); put(fx, 28.45, whoosh(1.2, 500, 2600, .34, .8), -.1); put(fx, 29.58, wet(.75), -.5); put(fx, 29.6, twang(1.2, 118, .22, 8), -.4); put(fx, 31.55, slurp(.65, .24), 0); put(fx, 32.2, wet(.5, 650), .4)
for i in range(3): put(fx, 32.38 + i * .2, wet(.2, 500), .4)
put(fx, 32.55, whoosh(1.0, 1300, 350, .17), -.3)
# rubber or steel
for a in (33.25, 34.1, 36.2, 38.0, 39.9): put(fx, a, twang(1.1, R.uniform(80, 104), .26 if a < 35 else .10, 3.4, .32), -.6)
def clang(g): m, x = X(1.9); s = sum(np.sin(pi2 * f * x + R.uniform(0, 6)) * np.exp(-x * d) * a for f, d, a in ((312, 2.6, .8), (841, 3.4, .7), (1387, 4.5, .5), (2213, 6, .4), (3402, 8, .3), (5130, 12, .2))); return (s * .32 + noise(m) * np.exp(-x * 140) * .5) * g
put(fx, 34.28, clang(.55), .6); put(fx, 35.55, whoosh(.5, 400, 1600, .12)); put(fx, 37.35, boom(.18, .7)); put(fx, 38.8, boom(.18, .7)); put(fx, 39.62, twang(.9, 130, .2, 6))
out = bed + conv(bed, ir(1.2, 1400)) * .25 + fx + conv(fx, ir(1.5, 1000)) * .22; out *= np.minimum(1, (TE - t) / .4)[:, None]; out = np.tanh(out * 1.35) * .95
f = wave.open(sys.argv[1], 'wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((out * 32767).astype('<i2').tobytes()); f.close()
