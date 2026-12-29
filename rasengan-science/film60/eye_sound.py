# eye_sound.py OUT.wav : the slow throw, the eye that turns into tiles, iris muscles, the choice, a photon in the dark, the flash, the sea, the ball through the net, and back to the start. No samples, follows the finished film second by second.
import sys, wave, os, numpy as np
P = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film59', 'pulse_sound.py')).read().split('# air: slow wind')[0].replace("'TE = 41.8'", "'TE = 51.15'").replace('default_rng(59)', 'default_rng(60)'); exec(P)
def tick(f, g): m, x = X(.05); return (np.sin(pi2 * f * x) * np.exp(-x * 120) + .5 * noise(m) * np.exp(-x * 400)) * g
def tone(d, f0, f1, g): m, x = X(d); u = x / d; return np.sin(pi2 * np.cumsum(f0 * (f1 / f0) ** u) / SR) * np.sin(np.pi * u) ** 1.2 * g
def bounce(g): m, x = X(.35); return (np.sin(pi2 * np.cumsum(190 * np.exp(-x * 9) + 85) / SR) * np.exp(-x * 13) + noise(m) * np.exp(-x * 150) * .4) * g
def swish(g): m, x = X(.55); s = band(noise(m), 3600 * np.exp(-x * 2.2) + 600, .9); return s / rms(s) * np.minimum(1, x / .02) * np.exp(-x * 7) * g
def heart(a, g=.34): put(fx, a, boom(g, .7)); put(fx, a + .22, boom(g * .6, .6))
on = env((0, 1), (3.9, 1), (4.0, .1), (9.5, .1), (9.8, .5), (11.9, .6), (12, 1), (17.2, 1), (17.4, .05), (21.55, .05), (21.75, 1), (24.95, 1), (25.1, 0), (33.35, 0), (33.6, 1), (TE, 1)); dark = env((0, .5), (3.9, .6), (4.1, .7), (9.6, .6), (9.9, .3), (12, 0), (17.2, 0), (17.4, 1), (21.6, .8), (21.8, 0), (TE, .4)); sea = env((24.9, 0), (25.1, 1), (33.3, 1), (33.6, 0))
gust = np.interp(t, np.arange(0, TE + 1, .9), R.uniform(.35, 1.1, len(np.arange(0, TE + 1, .9))))
for c in (0, 1): w = band(noise(), 330 * (.7 + .6 * gust), .8); r = band(noise(), 5200, .9); q = band(noise(), 120, .8); s = band(noise(), 260, .7); bed[:, c] += w / rms(w) * .032 * gust * on + r / rms(r) * .010 * gust ** 2 * on + q / rms(q) * .030 * dark + s / rms(s) * .055 * sea
bed += st((np.sin(pi2 * 55 * t) + .6 * np.sin(pi2 * 82.6 * t)) * .020 * dark * (.7 + .3 * np.sin(pi2 * .4 * t)))
# time nearly stops: heart, a held breath of air that climbs, cut off before the ball leaves the hand
[heart(a) for a in (.12, 1.15, 2.05, 2.85, 3.5)]; m, x = X(3.8); u = x / 3.8; put(fx, .15, np.sin(pi2 * np.cumsum(140 * 3.2 ** u) / SR) * u ** 1.6 * np.minimum(1, (3.8 - x) / .03) * .10); put(fx, 1.2, whoosh(2.75, 300, 3000, .13, .97)); [put(fx, a, glass(f, .06, 1.6), q) for a, f, q in ((.3, 587, -.4), (1.6, 698, .4), (2.6, 880, 0))]
# the tiles turn over, from the pupil outwards
put(fx, 3.96, boom(.55, 1.6)); m, x = X(1.35); u = x / 1.35; put(fx, 3.98, np.tanh(1.5 * np.sin(pi2 * np.cumsum(70 * 6 ** u) / SR)) * np.sin(np.pi * u) * .13); put(fx, 4.0, whoosh(1.15, 350, 3800, .22, .7))
for i in range(60): k = i / 59; put(fx, 4.07 + .97 * k ** .8, tick(1500 + 2600 * k + R.uniform(-200, 200), .05 + .07 * R.random()), R.uniform(-1, 1) * (.2 + .8 * k))
[put(fx, 5.05, glass(f, .10, 1.8), q) for f, q in ((392, -.4), (587, .4), (988, 0))]
# iris muscles: pull open, squeeze shut; then a pattern that will not stay
put(fx, 5.55, tone(.8, 90, 120, .10)); put(fx, 6.53, whoosh(.42, 260, 1100, .18)); put(fx, 6.53, tone(.42, 150, 330, .12)); put(fx, 7.10, whoosh(.42, 1100, 240, .18)); put(fx, 7.10, tone(.42, 330, 120, .13)); [put(fx, 8.22 + .048 * i, tick(1500 + 60 * i, .06), R.uniform(-.6, .6)) for i in range(16)]; put(fx, 8.2, tone(.82, 180, 520, .08)); put(fx, 9.0, crack(.30, 1700)); put(fx, 9.0, tone(.6, 480, 90, .16)); put(fx, 9.02, boom(.30, .9))
# her eyes open
put(fx, 9.98, whoosh(.5, 300, 1700, .20)); put(fx, 10.6, tone(.7, 420, 900, .06)); put(fx, 11.2, glass(784, .10, 1.8))
# A or B: one thing lands in each hand, then a clock while you choose
for a, f, q in ((13.05, 523, -.5), (15.0, 784, .5)): put(fx, a - .12, whoosh(.32, 400, 1700, .15), q); put(fx, a, glass(f, .16), q); put(fx, a + .02, boom(.22, .7), q * .6)
[put(fx, a, tick(1900 if i % 2 else 1400, .20), .1) for i, a in enumerate((16.36, 16.61, 16.86, 17.08))]
# one grain of light floats in, lands, a ring goes through the eye
put(fx, 17.3, whoosh(.6, 1800, 300, .13, .3)); put(fx, 18.0, tone(2.75, 1400, 1850, .035), -.5); [put(fx, a, glass(f, .05, 1.2), q) for a, f, q in ((18.2, 1568, -.6), (19.1, 1760, -.3), (20.0, 1976, -.1))]; put(fx, 20.86, glass(1175, .22, 2.6)); put(fx, 20.86, boom(.42, 1.4)); put(fx, 20.92, whoosh(.8, 2600, 400, .14, .12))
# storm of pictures, quicker and quicker, then the flash
a, step = 21.68, .20
while a < 22.9: put(fx, a, whoosh(.22, 700, 2600, R.uniform(.08, .13), .5), R.uniform(-.9, .9)); a += step; step = max(.075, step * .92)
put(fx, 21.97, whoosh(1.0, 300, 4200, .20, .95)); put(fx, 22.97, crack(.5, 4200)); put(fx, 22.97, boom(.55, 1.5)); put(fx, 22.99, glass(1319, .16, 1.8))
# under the sea: plunge, bubbles, one small bell per sensor, two balls that look the same
put(fx, 24.87, whoosh(.5, 2600, 260, .26, .35)); put(fx, 25.0, splash(.9, .30)); put(fx, 25.02, boom(.40, 1.6))
for _ in range(80): a = R.uniform(25.1, 33.2); f = R.uniform(260, 900); m, x = X(.12); put(fx, a, np.sin(pi2 * f * (x + 2.8 * x ** 2)) * np.sin(np.pi * x / .12) * R.uniform(.02, .07), R.uniform(-.8, .8))
put(fx, 27.42, boom(.26, 1.0)); [put(fx, 28.25 + .09 * i, glass(440 * 2 ** (k / 12), .075, 1.4), -.8 + 1.6 * i / 11) for i, k in enumerate((0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24, 26))]; [put(fx, 29.75 + .16 * i, glass(f, .10, 1.2), q) for i, (f, q) in enumerate(((523, -.4), (659, 0), (784, .4)))]; put(fx, 30.95, tone(.5, 300, 520, .08)); put(fx, 31.9, tone(.9, 420, 240, .12)); put(fx, 32.6, tone(.7, 330, 180, .11))
# the ball again: who can tell?
put(fx, 33.45, bounce(.45)); put(fx, 33.85, bounce(.22)); put(fx, 35.2, glass(784, .10)); put(fx, 35.2, tone(.8, 300, 620, .05)); put(fx, 35.85, boom(.32, 1.1))
# the brain reads the body: the points light up, the path is drawn dot by dot
put(fx, 37.2, whoosh(.4, 400, 1500, .14)); [put(fx, 37.55 + .10 * i, glass(660 * 2 ** (k / 12), .07, 1.0), -.5 + .15 * i) for i, k in enumerate((0, 3, 5, 7, 10, 12))]
for i in range(28): k = i / 27; put(fx, 38.2 + 1.75 * k, tick(900 + 1500 * np.sin(np.pi * min(1, k * .9)), .07), -.5 + 1.1 * k)
put(fx, 40.05, glass(1175, .13, 1.6), .5); put(fx, 40.3, whoosh(.68, 350, 2600, .18, .96))
# answer B
put(fx, 40.98, boom(.42, 1.4)); put(fx, 41.0, whoosh(.5, 300, 1300, .13)); [put(fx, 41.95 + .05 * i, glass(f, .10, 2.0), q) for i, (f, q) in enumerate(((294, -.4), (440, .4), (587, 0)))]; [put(fx, R.uniform(41.1, 42.5), tick(R.uniform(2200, 5200), R.uniform(.02, .06)), R.uniform(-.8, .8)) for _ in range(40)]
# the ball leaves the hand and falls through the net
put(fx, 42.45, whoosh(.35, 350, 1600, .20, .8)); put(fx, 42.70, tick(420, .25)); put(fx, 42.74, whoosh(.75, 1200, 500, .11, .2), .2); put(fx, 43.62, swish(.44), .1); put(fx, 43.62, boom(.40, 1.3)); [put(fx, 43.66 + .05 * i, glass(f, .13, 2.2), q) for i, (f, q) in enumerate(((587, -.3), (880, .3), (1175, 0)))]
# last chord, then the heart leads back to the first second
put(fx, 44.36, whoosh(.4, 400, 1500, .13)); e = env((45.4, 0), (46.3, 1), (48.9, .9), (49.9, 0)); s = sum(np.sin(pi2 * f * t + k) * (.6 + .4 * np.sin(pi2 * (.23 + .05 * k) * t + k)) for k, f in enumerate((130.8, 196, 293.7, 392))); fx += st(s * e * .022); [put(fx, a, glass(f, .08), q) for a, f, q in ((45.8, 659, -.3), (46.75, 988, .3), (47.95, 523, -.4), (48.9, 784, .4))]
put(fx, 49.66, whoosh(.45, 1500, 300, .15, .3)); heart(50.25)
out = bed + conv(bed, ir(1.4, 1400)) * .2 + fx + conv(fx, ir(2.0, 1100)) * .24; out *= np.minimum(1, (TE - t) / .06)[:, None]; out = np.tanh(out * 1.3) * .95
f = wave.open(sys.argv[1], 'wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((out * 32767).astype('<i2').tobytes()); f.close()
