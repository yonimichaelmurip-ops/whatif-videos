# aura_sound.py OUT.wav : the wind of the Rasengan and the "thousand birds" of the Chidori, following the picture second by second
import sys, wave, numpy as np
SR = 48000; TE = 39.8167; N = int(TE * SR); t = np.arange(N) / SR; R = np.random.default_rng(57)
S1, PAD, S2, LIMA, S3, S4, BURST, KOL, CTA, CHI = 4.47, 7.73, 8.92, 11.92, 13.83, 18.42, 19.95, 21.45, 30.58, 32.2
env = lambda *p: np.interp(t, [a for a, _ in p], [b for _, b in p])
def band(x, f, q):      # band-pass whose middle moves with f(t): overlapping pieces
    L = 2048; H = L // 2; w = np.hanning(L); o = np.zeros(len(x) + L); fr = np.fft.rfftfreq(L, 1 / SR) + 1e-3; xx = np.concatenate([x, np.zeros(L)])
    for a in range(0, len(x), H):
        c = f[min(a + H, len(f) - 1)]; o[a:a + L] += np.fft.irfft(np.fft.rfft(xx[a:a + L] * w) / (1 + q * q * (fr / c - c / fr) ** 2), L)
    return o[:len(x)]
# wind: turns/s, brightness and strength follow the ball, the small wind that grows out of the hand, and the burst
spin = env((0, 5), (S1, 5), (S1 + 1, 3.6), (PAD, 4), (S2 - .2, 7), (S2 + .3, 3), (LIMA + .4, 5.5), (S3 - .2, 11), (S3 + .4, 6), (S4, 6), (BURST, 13), (KOL, 4), (CTA, 5.5), (TE, 6))
mid = env((0, 620), (S1, 640), (S1 + 1, 480), (PAD, 520), (S2 - .2, 900), (S2 + .4, 1250), (LIMA + .4, 420), (S3 - .2, 1500), (S3 + .4, 680), (S4, 700), (BURST, 1500), (KOL, 500), (CTA, 640), (TE, 700))
amp = env((0, .0), (.15, .9), (S1, .75), (S1 + 1, .95), (PAD, .7), (S2 - .1, 1.0), (S2 + .4, .22), (10.2, .6), (LIMA + .4, 1.05), (S3 - .4, 1.15), (S3 - .1, 1.1), (S3 + .4, .7), (S4, .7), (BURST - .1, 1.5), (BURST + .05, 1.7), (BURST + .9, .35), (KOL - .1, .0), (CTA, .0), (CTA + .3, .85), (CHI, .75), (CHI + .5, .55), (TE - .5, .55), (TE, .0))
ph = 2 * np.pi * np.cumsum(spin) / SR; turn = .5 + .5 * np.sin(ph); n1, n2, n3 = (R.standard_normal(N) for _ in range(3))
w = band(n1, mid * (.75 + .6 * turn), 2.4) * (.45 + .75 * turn ** 1.6) + .55 * band(n2, mid * 2.6 * (.8 + .4 * turn), 1.6) * (.3 + .7 * turn) + .8 * band(n3, mid * .32, 1.2)
w /= np.sqrt(np.mean(w[:SR * 4] ** 2)) + 1e-9; hum = np.sin(2 * np.pi * np.cumsum(92 + 5 * np.sin(ph)) / SR) + .5 * np.sin(2 * np.pi * np.cumsum(184 + 9 * np.sin(ph)) / SR)
W = np.tanh((w * .17 + hum * .05) * amp); pan = .45 * np.sin(ph) * np.where(t < CTA, .8, .4) - np.where(t > CTA, .35, .1); wl, wr = W * np.sqrt((1 - pan) / 2) * 1.3, W * np.sqrt((1 + pan) / 2) * 1.3
# Chidori: quick chirps that fall over each other, sharp cracks, a rough mains buzz underneath
c = np.zeros(N + SR); T = CHI - .25
while T < TE - .1:
    d = R.uniform(.022, .055); m = int(d * SR); x = np.arange(m) / m; f0 = R.uniform(3000, 5200); f = f0 * (1 + R.uniform(.25, .6) * np.sin(np.pi * x * R.uniform(.7, 1.4))); g = np.sin(np.pi * x) ** .8 * R.uniform(.35, 1)
    a = int(T * SR); c[a:a + m] += g * (np.sin(2 * np.pi * np.cumsum(f) / SR) + .35 * np.sin(4 * np.pi * np.cumsum(f) / SR)); T += R.uniform(.012, .038)
k = np.zeros(N + SR)
for T in np.sort(R.uniform(CHI - .2, TE - .15, int((TE - CHI) * 26))):
    m = int(R.uniform(.004, .05) * SR); a = int(T * SR); k[a:a + m] += R.standard_normal(m) * np.exp(-np.arange(m) / (m / 5)) * R.uniform(.2, 1) ** 2
k = band(k[:N], np.full(N, 2600.), .5); k /= np.abs(k).max(); buzz = np.sign(np.sin(2 * np.pi * 100 * t)) * .5 + np.sin(2 * np.pi * 200 * t); buzz = band(buzz * (.6 + .4 * R.standard_normal(N)), np.full(N, 900.), .7); buzz /= np.abs(buzz).max()
e = env((CHI - .3, 0), (CHI - .02, .5), (CHI + .05, 1.7), (CHI + .5, 1.1), (33.3, .8), (36.6, .75), (37.5, .9), (TE - .5, .8), (TE, 0)) * (.8 + .2 * np.sin(2 * np.pi * 9 * t)); C = np.tanh((c[:N] * .13 + k * .75 + buzz * .16) * e)
L, Rr = wl + C * .62, wr + C * .92; out = np.stack([L, Rr], 1); out /= max(1, np.abs(out).max() / .95)
f = wave.open(sys.argv[1], 'wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((out * 32767).astype('<i2').tobytes()); f.close()
