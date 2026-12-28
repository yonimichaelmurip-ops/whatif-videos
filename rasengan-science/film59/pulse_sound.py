# pulse_sound.py OUT.wav : night on the salt flat, the glow of a body, energy drawn into the hands, squeezed in time, the pulse, thunder, the moon. No samples, follows the picture second by second.
import sys, wave, os, numpy as np
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film58', 'rubber_sound.py')).read().split('# ---- air, leaves')[0].replace('TE = 41.4667', 'TE = 41.8').replace('default_rng(58)', 'default_rng(59)'); exec(src)
def whoosh(d, f0, f1, g, peak=.6): m, x = X(d); u = x / d; e = np.where(u < peak, (u / peak) ** 2, ((1 - u) / (1 - peak)) ** 1.3); s = band(noise(m), f0 * (f1 / f0) ** u, 1.5); return s / rms(s) * e * g
def boom(g, d=1.8): m, x = X(d); s = np.sin(pi2 * np.cumsum(105 * np.exp(-x * 7) + 38) / SR) * np.exp(-x * 3.4); c = band(noise(m), 1800 * np.exp(-x * 5) + 200, .7); return (s * .9 + c / rms(c) * np.exp(-x * 9) * .34 + noise(m) * np.exp(-x * 90) * .5) * g
def crack(g, f=900): m, x = X(.16); s = band(noise(m), f, 1.1) + .7 * band(noise(m), f * 3.4, 1.6); return s / rms(s) * (np.exp(-x * 42) + .35 * np.exp(-x * 14)) * np.minimum(1, x / .0006) * g
def glass(f, g, d=2.2): m, x = X(d); return sum(np.sin(pi2 * f * k * x + R.uniform(0, 6)) * np.exp(-x * q) * a for k, q, a in ((1, 1.8, .7), (2.01, 2.8, .35), (2.99, 4, .2), (4.2, 6, .1))) * np.minimum(1, x / .02) * g
def drop(g): m, x = X(.14); f = R.uniform(700, 1500); return np.sin(pi2 * f * (x + 2.4 * x ** 2)) * np.exp(-x * 45) * g
def splash(d, g): m, x = X(d); s = band(noise(m), 1500 * np.exp(-x * 1.4) + 700, .6); return s / rms(s) * np.minimum(1, x / .03) * np.exp(-x * 2.6) * g
st = lambda s, w=1.: np.stack([s, np.roll(s, int(.011 * SR)) * w], 1)
# air: slow wind over water, reeds, small waves, far crickets
gust = np.interp(t, np.arange(0, TE + 1, .9), R.uniform(.35, 1.1, len(np.arange(0, TE + 1, .9)))); lap = np.interp(t, np.arange(0, TE + 1, .6), R.uniform(.1, 1, len(np.arange(0, TE + 1, .6)))) ** 2
for c in (0, 1): w = band(noise(), 330 * (.7 + .6 * gust), .8); r = band(noise(), 5200, .9); l = band(noise(), 800, 1.3); bed[:, c] += w / rms(w) * .034 * gust + r / rms(r) * .011 * gust ** 2 + l / rms(l) * .018 * lap
cr = np.sin(pi2 * 4150 * t) * (np.sin(pi2 * 17 * t) > .2) * (np.sin(pi2 * .55 * t) > .1); bed += st(band(cr, 4150, 6) * .010, .5)
for _ in range(34): put(bed, R.uniform(0, TE - .3), drop(R.uniform(.02, .06)), R.uniform(-.8, .8))
# 0 s: the body shines. A warm chord of thin glass tones, breathing
e = env((0, .9), (.5, 1), (2.9, .9), (3.4, .8), (4.9, .06), (7, .04), (7.7, .5), (9.6, .35), (11, .2), (12, 0)); s = sum(np.sin(pi2 * f * t + np.sin(pi2 * .21 * t * k)) * (.6 + .4 * np.sin(pi2 * (.31 + .07 * k) * t + k)) / k ** .6 for k, f in enumerate((196, 293.7, 392, 587.3, 880, 1174.7), 1)); fx += st(s * e * .038)
put(fx, 0, boom(.34, 1.4)); put(fx, 0, whoosh(1.1, 500, 3000, .22, .15)); [put(fx, a, glass(f, .10), p) for a, f, p in ((.05, 587, -.3), (.35, 880, .3), (1.05, 1175, 0), (1.9, 784, .4), (2.6, 988, -.4))]
m, x = X(1.7); put(fx, 3.35, np.sin(pi2 * np.cumsum(430 * np.exp(-x * 1.1)) / SR) * np.sin(np.pi * x / 1.7) * .13); put(fx, 3.4, whoosh(1.5, 1800, 220, .15, .2))      # switched down
for a in (6.62, 7.27): put(fx, a + .38, splash(.7, .13), .1); put(fx, a, whoosh(.4, 300, 900, .08))      # two steps in the water
# drawn into the hands: rush that climbs, sparkle, a low hum under it
e = env((7.4, 0), (8.6, .7), (10.8, 1), (12.4, 1.1), (14.6, 1.6), (15.2, .55), (17.9, .5), (18.2, .4), (19.6, .5)); f = env((7.4, 260), (11, 520), (14.6, 1500), (15.2, 600), (19.6, 600)); s = band(noise(), f, 2.4); s = s / rms(s) * (.7 + .3 * np.sin(pi2 * 11 * t)) * e * .085; h = np.tanh(2 * np.sin(pi2 * np.cumsum(env((7.4, 52), (14.6, 96), (15.3, 74), (19.6, 74))) / SR)) * e * .10; fx += st(s, .9) + st(h)
for _ in range(120): a = R.uniform(7.8, 14.9); m, x = X(.09); put(fx, a, np.sin(pi2 * R.uniform(2400, 6200) * x) * np.exp(-x * 45) * R.uniform(.012, .045), R.uniform(-.9, .9))
put(fx, 9.72, boom(.30, 1.0)); put(fx, 9.72, glass(392, .14)); put(fx, 11.2, whoosh(.5, 400, 1800, .14)); m, x = X(2.9); u = x / 2.9; put(fx, 11.7, np.sin(pi2 * np.cumsum(110 + 330 * u ** 2) / SR) * u ** 2 * .12); put(fx, 14.58, boom(.42, 1.3)); put(fx, 14.6, glass(523, .16)); put(fx, 15.3, whoosh(.45, 1500, 400, .14)); put(fx, 16.92, boom(.5, 1.6)); put(fx, 16.95, glass(330, .15, 2.6))
# squeezed in time: rings close in quicker and quicker, everything climbs into one thin tone, then silence
a, step = 19.2, .34
while a < 21.5: put(fx, a, whoosh(min(.4, step * 1.2), 2600, 500, .11, .85), R.uniform(-.5, .5)); a += step; step *= .93
m, x = X(2.1); u = x / 2.1; put(fx, 19.5, np.tanh(1.6 * np.sin(pi2 * np.cumsum(90 * 28 ** (u ** 1.5)) / SR)) * (.25 + .75 * u) * np.minimum(1, (2.1 - x) / .02) * np.minimum(1, x / .1) * .10); put(fx, 21.58, glass(2489, .11, 1.0)); put(fx, 21.58, crack(.10, 5200))
# coil, step, push; the pulse tears the air open
put(fx, 22.4, whoosh(.6, 250, 700, .13)); put(fx, 23.36, whoosh(.28, 500, 3200, .30, .8)); put(fx, 23.5, splash(.8, .24), -.2)
put(fx, 24.0, crack(.55, 2600), .2); put(fx, 24.0, boom(.40, 1.2), .2); e = env((23.98, 0), (24.03, 1), (25.4, 1.3), (25.9, .7), (26.4, 0)); s = band(noise(), 3100, 1.0); s = s / rms(s); buzz = np.tanh(3 * np.sin(pi2 * 100 * t + 2.2 * np.sin(pi2 * 50 * t))); hold = np.interp(t, np.arange(0, TE + 1, .021), R.uniform(.35, 1, len(np.arange(0, TE + 1, .021)))); fx += st((s * .11 + buzz * .10) * e * hold, .8)
for _ in range(34): put(fx, R.uniform(24.1, 25.9), crack(R.uniform(.05, .16), R.uniform(1800, 5200)), R.uniform(-.2, .9))
# thunder: one hard crack, the body of it, then rolls that go away over the water
for a, g, f in ((25.45, .95, 1600), (25.475, .7, 3400), (25.53, .5, 900), (25.62, .34, 2200), (25.75, .26, 1300)): put(fx, a, crack(g, f), .2)
put(fx, 25.46, boom(1.0, 2.6), .1); put(fx, 25.6, splash(1.6, .34), .3)
for a, g, p in ((25.9, .40, .3), (26.35, .34, -.4), (26.9, .26, .5), (27.6, .18, -.2)): m, x = X(1.9); s = band(noise(m), 130 * np.exp(-x * .7) + 45, .8); put(fx, a, s / rms(s) * np.minimum(1, x / .12) * np.exp(-x * 2.1) * g, p)
# the thin line to the moon; it does nothing; the wind stays
put(fx, 27.7, crack(.22, 2400), .2); e = env((27.7, 0), (27.85, 1), (29.4, .9), (29.8, 0)); s = sum(np.sin(pi2 * f * t) for f in (440, 441.6, 660.5, 1320)); fx += st(s * e * .022) + st(band(noise(), 2600, 2.) * .05 * e); put(fx, 28.03, glass(1568, .09, 1.6), .3); m, x = X(1.2); put(fx, 29.45, np.sin(pi2 * np.cumsum(620 * np.exp(-x * 1.6) + 60) / SR) * np.exp(-x * 2.2) * .13)
m, x = X(1.6); u = x / 1.6; tick = sum(np.where((x > a) & (x < a + .012), np.sin(pi2 * 1900 * (x - a)), 0) for a in np.arange(0, 1.5, .055)); put(fx, 30.05, tick * .09); put(fx, 31.55, boom(.46, 2.0)); put(fx, 31.6, whoosh(1.0, 420, 160, .10, .3))
# A or B, then off the ground
put(fx, 33.2, whoosh(.5, 300, 1200, .13)); put(fx, 33.35, glass(523, .14), -.4); e = env((33.2, 0), (33.5, 1), (34.4, 1), (35, 0)); fx += st(np.tanh(2 * np.sin(pi2 * 74 * t)) * e * .06 * (.7 + .3 * np.sin(pi2 * 7 * t)))
put(fx, 34.62, glass(784, .14), .4); put(fx, 34.72, whoosh(1.5, 180, 1400, .26, .35)); put(fx, 34.82, splash(1.1, .20)); e = env((35, 0), (36.2, 1), (40.8, .9), (41.8, 0)); s = sum(np.sin(pi2 * f * t + k) * (.6 + .4 * np.sin(pi2 * (.23 + .05 * k) * t + k)) for k, f in enumerate((130.8, 196, 293.7, 392))); fx += st(s * e * .020); [put(fx, a, glass(f, .07), p) for a, f, p in ((36.05, 659, -.3), (37.95, 523, -.5), (38.95, 784, .5), (40.05, 988, 0))]
for a in (35.6, 36.5, 37.6, 38.9): put(fx, a, drop(.10), .1)
out = bed + conv(bed, ir(1.4, 1400)) * .22 + fx + conv(fx, ir(2.2, 1100)) * .26; out *= np.minimum(1, (TE - t) / .4)[:, None]; out = np.tanh(out * 1.3) * .95
f = wave.open(sys.argv[1], 'wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((out * 32767).astype('<i2').tobytes()); f.close()
