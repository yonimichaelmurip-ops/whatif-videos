# aura_sound.py OUT.wav : the wind of the Rasengan and the lightning of the Chidori, layer by layer, following the picture second by second
# wind = rumble + body + whistle + air + a stereo whoosh on every turn + leaves/spray; lightning = strike + boom + chirps + arcs + zaps + sizzle + buzz + distant thunder; both in one forest reverb
import sys, wave, numpy as np
SR = 48000; TE = 39.8167; N = int(TE * SR); t = np.arange(N) / SR; R = np.random.default_rng(57)
S1, PAD, S2, LIMA, S3, S4, BURST, KOL, CTA, CHI = 4.47, 7.73, 8.92, 11.92, 13.83, 18.42, 19.95, 21.45, 30.58, 32.2
env = lambda *p: np.interp(t, [a for a, _ in p], [b for _, b in p])
rms = lambda x: np.sqrt(np.mean(x ** 2)) + 1e-9
def band(x, f, q):      # band-pass whose middle moves with f(t): overlapping pieces
    f = np.broadcast_to(f, len(x)); L = 2048; H = L // 2; w = np.hanning(L + 1)[:L]; o = np.zeros(len(x) + L); fr = np.fft.rfftfreq(L, 1 / SR) + 1e-3; xx = np.concatenate([x, np.zeros(L)])
    for a in range(0, len(x), H):
        c = f[min(a + H, len(f) - 1)]; o[a:a + L] += np.fft.irfft(np.fft.rfft(xx[a:a + L] * w) / (1 + q * q * (fr / c - c / fr) ** 2), L)
    return o[:len(x)]
def put(o, at, x, pan=0.):
    a = max(0, int(at * SR)); m = min(len(x), len(o) - a)
    if m > 0: o[a:a + m, 0] += x[:m] * np.sqrt((1 - pan) / 2); o[a:a + m, 1] += x[:m] * np.sqrt((1 + pan) / 2)
def ir(sec, bright):      # forest / valley echo, different left and right
    m = int(sec * SR); x = np.arange(m) / SR; h = np.stack([band(R.standard_normal(m), bright, .5) for _ in 'LR'], 1) * np.exp(-x * 6.9 / sec)[:, None]; h[:int(.018 * SR)] = 0; return h / np.sqrt((h ** 2).sum(0))
def conv(x, h): n = len(x) + len(h); return np.fft.irfft(np.fft.rfft(x, n, axis=0) * np.fft.rfft(h, n, axis=0), n, axis=0)[:len(x)]
noise = lambda m=N: R.standard_normal(m)

# ---- wind: turns/s, brightness and strength follow the ball, the small wind that grows out of the hand, and the burst
spin = env((0, 5), (S1, 5), (S1 + 1, 3.6), (PAD, 4), (S2 - .2, 7), (S2 + .3, 3), (LIMA + .4, 5.5), (S3 - .2, 11), (S3 + .4, 6), (S4, 6), (BURST, 13), (KOL, 4), (CTA, 5.5), (TE, 6))
mid = env((0, 620), (S1, 640), (S1 + 1, 480), (PAD, 520), (S2 - .2, 900), (S2 + .4, 1250), (LIMA + .4, 420), (S3 - .2, 1500), (S3 + .4, 680), (S4, 700), (BURST, 1500), (KOL, 500), (CTA, 640), (TE, 700))
amp = env((0, .0), (.15, 1.), (S1, .85), (S1 + 1, 1.0), (PAD, .8), (S2 - .1, 1.1), (S2 + .4, .28), (10.2, .7), (LIMA + .4, 1.15), (S3 - .4, 1.25), (S3 - .1, 1.2), (S3 + .4, .8), (S4, .8), (BURST - .1, 1.5), (BURST + .05, 1.8), (BURST + .9, .4), (KOL - .1, .0), (CTA, .0), (CTA + .3, .9), (CHI, .8), (CHI + .5, .55), (TE - .5, .55), (TE, .0))
big = env((0, .55), (S2 - .1, .8), (S2 + .4, .0), (10.2, .35), (LIMA, .9), (S3 - .2, 1.2), (S3 + .4, .55), (S4, .6), (BURST, 1.3), (KOL, .3), (CTA, .5), (TE, .45))      # how large the wind is: low end
ph = 2 * np.pi * np.cumsum(spin) / SR; turn = .5 + .5 * np.sin(ph); slow = np.interp(t, np.arange(0, TE + 1, .35), R.uniform(.55, 1.15, len(np.arange(0, TE + 1, .35))))      # gusts
body = band(noise(), mid * (.75 + .6 * turn), 2.4) * (.45 + .75 * turn ** 1.6); body /= rms(body)
hi = band(noise(), mid * 2.6 * (.8 + .4 * turn), 1.6) * (.3 + .7 * turn); hi /= rms(hi)
low = band(noise(), 75 + 45 * turn, 1.6); low /= rms(low)
whis = band(noise(), mid * 1.9 * (1 + .10 * np.sin(ph * .5) + .06 * np.sin(2 * np.pi * .7 * t)), 16) + .6 * band(noise(), mid * 2.85 * (1 + .08 * np.sin(ph * .5 + 1)), 20); whis /= rms(whis)
hum = np.sin(2 * np.pi * np.cumsum(92 + 5 * np.sin(ph)) / SR) + .5 * np.sin(2 * np.pi * np.cumsum(184 + 9 * np.sin(ph)) / SR) + .3 * np.sin(2 * np.pi * np.cumsum(276 + 14 * np.sin(ph)) / SR)
core = np.tanh((body * .15 + hi * .10 + whis * .085 * slow + low * .085 * big + hum * .035) * amp * (.8 + .25 * slow)); pan = .55 * np.sin(ph) * np.where(t < CTA, .85, .4) - np.where(t > CTA, .35, .1)
wind = np.stack([core * np.sqrt((1 - pan) / 2), core * np.sqrt((1 + pan) / 2)], 1) * 1.3
air = np.stack([band(noise(), 5200 * (.8 + .4 * turn), .9) for _ in 'LR'], 1); wind += air / rms(air) * (.050 * amp * (.4 + .6 * turn) * slow)[:, None]      # breath of air, wide
wh = np.zeros((N, 2)); last = 0      # one whoosh for every second or third turn, flying past from side to side
for a in np.flatnonzero(np.diff(np.floor(ph / (2 * np.pi)))):
    if a / SR - last < .30: continue
    last = a / SR; m = int(R.uniform(.28, .5) * SR); x = np.arange(m) / m; g = np.sin(np.pi * x ** .7) ** 2; f = mid[a] * R.uniform(1.0, 1.6) * (1.5 - 1.0 * x); s = band(noise(m), f, 3.2); s = s / rms(s) * g * .17 * amp[a] * R.uniform(.5, 1); d = R.choice([-1, 1]); p = np.clip(d * (2 * x - 1) * .9, -1, 1); m = min(m, N - a); wh[a:a + m, 0] += (s * np.sqrt((1 - p) / 2))[:m]; wh[a:a + m, 1] += (s * np.sqrt((1 + p) / 2))[:m]
wind += wh; tick = np.zeros((N, 2))      # leaves and drops caught by the wind
dens = np.where((t > S2 + .6) & (t < S3), 42, np.where((t > BURST) & (t < BURST + 1.2), 60, 13)) * (amp > .05); T = .2
while T < TE - .2:
    T += R.exponential(1 / max(dens[int(min(T, TE - .1) * SR)], 4)); a = min(int(T * SR), N - 1); m = int(R.uniform(.006, .03) * SR); s = band(noise(m + 2048), R.uniform(2400, 7000), 1.5)[:m] * np.exp(-np.arange(m) / (m / 4)); put(tick, T, s / (np.abs(s).max() + 1e-9) * .10 * amp[a] * R.uniform(.2, 1), R.uniform(-.9, .9))
wind += tick
m = int(1.5 * SR); x = np.arange(m) / SR      # the ball bursts: low push and a wave of air
put(wind, BURST - .02, np.sin(2 * np.pi * np.cumsum(95 * np.exp(-x * 4) + 34) / SR) * np.exp(-x * 4.2) * .75); s = band(noise(m), 2600 * np.exp(-x * 2.2) + 260, .9); put(wind, BURST - .02, s / rms(s) * np.exp(-x * 3.2) * .30)
for at, d in ((S2 - .75, .7), (S3 - .85, .8)):      # squeezed into the ball: the wind is sucked in
    m = int(d * SR); x = np.arange(m) / m; s = band(noise(m), 500 + 3600 * x ** 2, 3); put(wind, at, s / rms(s) * x ** 2.2 * .24)

# ---- lightning
el = np.zeros((N, 2)); on = lambda T: float(np.interp(T, (CHI - .25, CHI, CHI + .5, 33.4, 36.6, 37.5, TE - .5, TE), (.5, 1.3, 1.1, .85, .8, 1., .85, 0)))
T = CHI - .25      # thousand birds
while T < TE - .1:
    d = R.uniform(.022, .06); m = int(d * SR); x = np.arange(m) / m; f = R.uniform(2700, 5400) * (1 + R.uniform(.25, .6) * np.sin(np.pi * x * R.uniform(.7, 1.4))); p = 2 * np.pi * np.cumsum(f) / SR; put(el, T, np.sin(np.pi * x) ** .8 * (np.sin(p) + .35 * np.sin(2 * p) + .15 * np.sin(3 * p)) * .17 * R.uniform(.3, 1) * on(T), R.uniform(-.2, .9)); T += R.uniform(.012, .036)
T = CHI - .2      # arcs: bunches of cracks, each with a bright snap and a dry body
while T < TE - .15:
    k = R.integers(2, 9); at = T; pn = R.uniform(-.3, .95); st = R.uniform(.3, 1) ** 1.5 * on(T)
    for _ in range(k):
        m = int(R.uniform(.004, .045) * SR); y = np.arange(m); s = noise(m) * np.exp(-y / (m / 6)); s = np.diff(s, prepend=0) * .7 + s * .5; put(el, at, s * .22 * st * R.uniform(.3, 1), pn); at += R.exponential(.013)
    T += R.exponential(.085)
T = CHI + .1      # zaps: a falling, rough electric tone
while T < TE - .3:
    m = int(R.uniform(.07, .22) * SR); x = np.arange(m) / m; f = R.uniform(1400, 3000) * np.exp(-x * R.uniform(1.2, 2.4)) * (1 + .12 * noise(m).cumsum() / np.sqrt(m)); s = np.tanh(3 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * (.5 + .5 * np.sign(np.sin(2 * np.pi * R.uniform(60, 140) * x * m / SR))) * (1 - x) ** 1.4; put(el, T, band(s, 2200, .6) * .13 * on(T) * R.uniform(.4, 1), R.uniform(-.1, .9)); T += R.exponential(.33)
fl = np.interp(t, np.arange(0, TE + .1, .045), R.uniform(.35, 1, len(np.arange(0, TE + .1, .045)))); e = np.interp(t, (CHI - .3, CHI, CHI + .5, 33.4, 36.6, 37.5, TE - .5, TE), (0, 1.3, 1.1, .85, .8, 1., .85, 0))
siz = band(noise(), 6800, 1.1); siz /= rms(siz); buzz = 2 * ((100 * t) % 1) - 1 + .5 * np.sign(np.sin(2 * np.pi * 200 * t)); buzz = band(buzz * (1 + .5 * noise()), 520 + 380 * fl, .8); buzz /= rms(buzz); sub = np.sin(2 * np.pi * 50 * t) * (.7 + .3 * fl)
s = (siz * .06 * fl + buzz * .055 * fl + sub * .05) * e; el += np.stack([s * .62, s * .95], 1)
def strike(at, g):      # bolt: snap, tearing, boom, rolling thunder
    m = int(2.6 * SR); x = np.arange(m) / SR; snap = noise(m) * np.exp(-x * 60); tear = band(noise(m), 1500 + 3500 * np.exp(-x * 9), .7) * np.exp(-x * 11) * (np.interp(x, np.arange(0, 2.7, .012), R.uniform(.1, 1, 225)) ** 2); boom = np.sin(2 * np.pi * np.cumsum(120 * np.exp(-x * 7) + 38) / SR) * np.exp(-x * 4.5)
    roll = band(noise(m), 85, 1.0); roll = roll / rms(roll) * np.interp(x, (0, .12, .5, .9, 1.4, 2.6), (0, .9, .45, .6, .25, 0)); put(el, at, (snap * .30 + tear / np.abs(tear).max() * .85 + boom * .75 + roll * .16) * g, .3)
m = int(.45 * SR); x = np.arange(m) / m; put(el, CHI - .45, np.sin(2 * np.pi * np.cumsum(300 + 3200 * x ** 2.5) / SR) * x ** 3 * .16 + noise(m) * x ** 4 * .10, .3)      # charging up
strike(CHI, 1.); strike(34.35, .32); strike(37.45, .45)
el = np.tanh(el * 1.05)
out = wind + conv(wind, ir(1.3, 900)) * .20 + el + conv(el, ir(1.9, 1500)) * .26; out *= np.minimum(1, (TE - t) / .4)[:, None]; out[(t > KOL + .5) & (t < CTA - .02)] *= .0
f0 = (t > KOL) & (t <= KOL + .5); out[f0] *= (1 - (t[f0] - KOL) / .5)[:, None]; out = np.tanh(out * 1.45) * .95
f = wave.open(sys.argv[1], 'wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((out * 32767).astype('<i2').tobytes()); f.close()
