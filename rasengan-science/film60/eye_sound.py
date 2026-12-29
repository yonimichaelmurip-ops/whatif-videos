# eye_sound.py OUT.wav : a photon in the dark, the eye that turns into tiles, iris muscles, a storm of pictures, the free throw, the brain, the sea. No samples, follows the picture second by second.
import sys, wave, os, numpy as np
P = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film59', 'pulse_sound.py')).read().split('# air: slow wind')[0].replace("'TE = 41.8'", "'TE = 44.75'").replace('default_rng(59)', 'default_rng(60)'); exec(P)
def tick(f, g): m, x = X(.05); return (np.sin(pi2 * f * x) * np.exp(-x * 120) + .5 * noise(m) * np.exp(-x * 400)) * g
def tone(d, f0, f1, g): m, x = X(d); u = x / d; return np.sin(pi2 * np.cumsum(f0 * (f1 / f0) ** u) / SR) * np.sin(np.pi * u) ** 1.2 * g
def bounce(g): m, x = X(.35); return (np.sin(pi2 * np.cumsum(190 * np.exp(-x * 9) + 85) / SR) * np.exp(-x * 13) + noise(m) * np.exp(-x * 150) * .4) * g
on = env((0, 0), (3.9, 0), (4.4, .45), (5.4, .2), (12.8, .25), (13.2, 1), (28.8, 1), (29.05, 0), (35.25, 0), (35.5, 1), (44.75, 1)); dark = env((0, 1), (3.9, .8), (4.4, .3), (5.4, .7), (12.7, .6), (13, 0), (TE, 0)); sea = env((28.7, 0), (29.1, 1), (35.15, 1), (35.45, 0))
gust = np.interp(t, np.arange(0, TE + 1, .9), R.uniform(.35, 1.1, len(np.arange(0, TE + 1, .9))))
for c in (0, 1): w = band(noise(), 330 * (.7 + .6 * gust), .8); r = band(noise(), 5200, .9); q = band(noise(), 120, .8); s = band(noise(), 260, .7); bed[:, c] += w / rms(w) * .032 * gust * on + r / rms(r) * .010 * gust ** 2 * on + q / rms(q) * .030 * dark + s / rms(s) * .055 * sea
bed += st((np.sin(pi2 * 55 * t) + .6 * np.sin(pi2 * 82.6 * t)) * .020 * dark * (.7 + .3 * np.sin(pi2 * .4 * t)))
# one grain of light floats in, lands, a ring goes through the eye
put(fx, .1, tone(2.5, 1400, 1850, .035), -.5); [put(fx, a, glass(f, .05, 1.2), p) for a, f, p in ((.3, 1568, -.6), (1.1, 1760, -.3), (1.9, 1976, -.1))]; put(fx, 2.62, glass(1175, .22, 2.6)); put(fx, 2.62, boom(.42, 1.6)); put(fx, 2.68, whoosh(1.1, 2600, 400, .14, .12))
put(fx, 4.45, whoosh(.45, 300, 1700, .20)); put(fx, 4.95, tone(.5, 420, 900, .06))
# the tiles turn over, from the pupil outwards
put(fx, 5.38, boom(.55, 1.6)); m, x = X(1.5); u = x / 1.5; put(fx, 5.42, np.tanh(1.5 * np.sin(pi2 * np.cumsum(70 * 6 ** u) / SR)) * np.sin(np.pi * u) * .13); put(fx, 5.45, whoosh(1.3, 350, 3800, .22, .7))
for i in range(64): k = i / 63; put(fx, 5.52 + 1.1 * k ** .8, tick(1500 + 2600 * k + R.uniform(-200, 200), .05 + .07 * R.random()), R.uniform(-1, 1) * (.2 + .8 * k))
[put(fx, 6.62, glass(f, .10, 2.2), p) for f, p in ((392, -.4), (587, .4), (988, 0))]
# iris muscles: pull open, squeeze shut; then a pattern that will not stay
put(fx, 8.0, tone(.9, 90, 120, .10)); put(fx, 9.2, whoosh(.5, 260, 1100, .18)); put(fx, 9.2, tone(.5, 150, 330, .12)); put(fx, 10.05, whoosh(.45, 1100, 240, .18)); put(fx, 10.05, tone(.45, 330, 120, .13)); [put(fx, 11.38 + .05 * i, tick(1500 + 60 * i, .06), R.uniform(-.6, .6)) for i in range(16)]; put(fx, 11.4, tone(.85, 180, 520, .08)); put(fx, 12.2, crack(.30, 1700)); put(fx, 12.2, tone(.7, 480, 90, .16)); put(fx, 12.22, boom(.30, .9))
# storm of pictures, quicker and quicker, then the flash
a, step = 12.95, .30
while a < 17.5: put(fx, a, whoosh(.26, 700, 2600, R.uniform(.07, .13), .5), R.uniform(-.9, .9)); a += step; step = max(.085, step * .955)
put(fx, 16.6, whoosh(1.0, 300, 4200, .20, .95)); put(fx, 17.6, crack(.5, 4200)); put(fx, 17.6, boom(.55, 1.5)); put(fx, 17.62, glass(1319, .16, 1.8)); put(fx, 17.05, whoosh(.5, 300, 900, .08))
# the ball, the look ahead, the throw
put(fx, 19.0, bounce(.40)); put(fx, 20.4, glass(784, .10)); put(fx, 20.4, tone(.8, 300, 620, .05)); put(fx, 22.75, whoosh(.9, 300, 700, .08))
for i in range(26): k = i / 25; put(fx, 23.35 + 1.62 * k, tick(900 + 1500 * np.sin(np.pi * min(1, k * .9)), .07), -.5 + 1.1 * k)
put(fx, 24.98, glass(1175, .13, 1.6), .5); put(fx, 25.35, whoosh(.6, 350, 1600, .20, .85)); put(fx, 25.92, tick(420, .20)); put(fx, 25.95, whoosh(.9, 1200, 500, .10, .2), .2); m, x = X(.42); s = band(noise(m), 3600 * np.exp(-x * 2.2) + 600, .9); put(fx, 26.83, s / rms(s) * np.minimum(1, x / .02) * np.exp(-x * 8) * .34, .4); put(fx, 26.86, glass(1568, .10, 1.2), .4)
# brain: soft sparks
put(fx, 26.9, boom(.30, 1.2)); put(fx, 26.95, whoosh(.5, 300, 1300, .13)); [put(fx, R.uniform(27, 28.9), tick(R.uniform(2200, 5200), R.uniform(.02, .06)), R.uniform(-.8, .8)) for _ in range(46)]; [put(fx, a, glass(f, .08), p) for a, f, p in ((27.3, 523, -.3), (28.0, 784, .3))]
# under the sea: plunge, bubbles, one small bell per color
put(fx, 28.85, whoosh(.5, 2600, 260, .26, .35)); put(fx, 28.98, splash(.9, .30)); put(fx, 29.0, boom(.40, 1.6))
for _ in range(60): a = R.uniform(29.1, 35.1); f = R.uniform(260, 900); m, x = X(.12); put(fx, a, np.sin(pi2 * f * (x + 2.8 * x ** 2)) * np.sin(np.pi * x / .12) * R.uniform(.02, .07), R.uniform(-.8, .8))
[put(fx, 29.5 + .11 * i, glass(440 * 2 ** (k / 12), .075, 1.4), -.8 + 1.6 * i / 11) for i, k in enumerate((0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24, 26))]; [put(fx, 31.95 + .2 * i, glass(f, .10, 1.2), p) for i, (f, p) in enumerate(((523, -.4), (659, 0), (784, .4)))]; put(fx, 32.6, tone(.9, 420, 300, .10)); put(fx, 33.3, tone(.8, 330, 210, .10))
# super brain, A or B, the last chord
put(fx, 35.2, whoosh(.4, 300, 2400, .22, .8)); put(fx, 35.36, boom(.50, 1.8)); [put(fx, 35.4 + .06 * i, glass(f, .09, 2.2), p) for i, (f, p) in enumerate(((294, -.4), (440, .4), (587, 0)))]; [put(fx, R.uniform(35.5, 36.9), tick(R.uniform(2200, 5200), .045), R.uniform(-.8, .8)) for _ in range(26)]
put(fx, 37.05, whoosh(.4, 400, 1500, .14), -.4); put(fx, 37.1, glass(523, .15), -.5); [put(fx, 37.2 + .13 * i, whoosh(.2, 900, 2600, .05, .5), -.6) for i in range(9)]; put(fx, 38.40, whoosh(.4, 400, 1500, .14), .4); put(fx, 38.44, glass(784, .15), .5); put(fx, 38.6, bounce(.20), .5)
e = env((39.6, 0), (40.6, 1), (43.9, .9), (44.75, 0)); s = sum(np.sin(pi2 * f * t + k) * (.6 + .4 * np.sin(pi2 * (.23 + .05 * k) * t + k)) for k, f in enumerate((130.8, 196, 293.7, 392))); fx += st(s * e * .022); [put(fx, a, glass(f, .08), p) for a, f, p in ((39.85, 659, -.3), (40.95, 988, .3), (42.1, 523, -.4), (43.2, 784, .4))]; put(fx, 40.0, whoosh(.6, 300, 1100, .09), .3)
out = bed + conv(bed, ir(1.4, 1400)) * .2 + fx + conv(fx, ir(2.0, 1100)) * .24; out *= np.minimum(1, (TE - t) / .4)[:, None]; out = np.tanh(out * 1.3) * .95
f = wave.open(sys.argv[1], 'wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((out * 32767).astype('<i2').tobytes()); f.close()
