# sfx60.py TIMING.json EVENTS.json OUT.wav
# Procedural sound design (no samples): ambience bed per scene + foley/SFX on visual events.
# EVENTS.json: {"T_END":..,"beds":[[t0,t1,"wind|space|hall"],...],"fx":[[t,"whoosh|boom|hum_blue|hum_red|rise|rustle|pop|chime|zip|crackle|rumble|ping|riser",dur,gain],...]}
import sys, json, numpy as np
SR = 48000
rng = np.random.default_rng(56)

def noise(n): return rng.standard_normal(n).astype(np.float32)

def lp(x, fc):  # one-pole low-pass (vectorised via cumulative filter in chunks is overkill; use FFT brickwall-ish soft)
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / np.sqrt(1 + (f / fc) ** 4); return np.fft.irfft(X, len(x)).astype(np.float32)

def bp(x, f0, q=1.0):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR) + 1e-3
    X *= 1 / (1 + q * q * (f / f0 - f0 / f) ** 2); return np.fft.irfft(X, len(x)).astype(np.float32)

def sweep_bp(x, f_start, f_end, q=2.0, seg=1024):
    """time-varying band-pass by overlapping FFT segments"""
    out = np.zeros_like(x); win = np.hanning(seg * 2).astype(np.float32); n = len(x)
    for i in range(0, n, seg):
        a = max(0, i - seg // 2); b = min(n, a + seg * 2); chunk = x[a:b]
        if len(chunk) < 16: continue
        u = i / max(1, n - 1); fc = f_start * (f_end / f_start) ** u
        y = bp(chunk, fc, q) * win[:len(chunk)]; out[a:b] += y
    return out / 1.0

def env_adsr(n, a, r, shape=2.0):
    t = np.arange(n) / SR; d = n / SR
    e = np.minimum(1, t / max(a, 1e-3)) * np.clip((d - t) / max(r, 1e-3), 0, 1) ** shape
    return e.astype(np.float32)

def norm(x, peak=1.0):
    m = np.max(np.abs(x)) + 1e-9; return (x / m * peak).astype(np.float32)

def stereo(x, pan=0.0, width=0.0):
    l = x * np.sqrt(0.5 * (1 - pan)); r = x * np.sqrt(0.5 * (1 + pan))
    if width > 0:
        d = int(SR * 0.012 * width); r = np.concatenate([np.zeros(d, np.float32), r[:-d]]) if d > 0 else r
    return np.stack([l, r], 1)

# ---------------- generators ----------------
def g_whoosh(d, up=False):
    n = int(d * SR); x = noise(n); x = sweep_bp(x, 2500 if not up else 300, 300 if not up else 2800, 1.5)
    t = np.linspace(0, 1, n); e = np.sin(np.pi * t) ** 1.5; return norm(x * e, 0.9)

def g_boom(d):
    n = int(d * SR); t = np.arange(n) / SR
    f = 34 + 50 * np.exp(-t * 9); ph = 2 * np.pi * np.cumsum(f) / SR
    sub = np.sin(ph) * np.exp(-t * 2.2)
    crack = lp(noise(n), 2500) * np.exp(-t * 7) * 0.7
    body = lp(noise(n), 300) * np.exp(-t * 1.6) * 0.9
    return norm(sub + crack + body, 1.0)

def g_hum(d, f0, grit=0.0, vib=5.0):
    n = int(d * SR); t = np.arange(n) / SR
    ph = 2 * np.pi * (f0 * t + 0.6 * np.sin(2 * np.pi * vib * t) / vib)
    x = np.sin(ph) + 0.5 * np.sin(2 * ph + 0.3) + 0.25 * np.sin(3 * ph) + grit * np.sign(np.sin(ph)) * 0.3
    x += lp(noise(n), f0 * 6) * 0.25
    trem = 0.8 + 0.2 * np.sin(2 * np.pi * 7.3 * t)
    return norm(x * trem * env_adsr(n, 0.25, 0.5, 1.0), 0.8)

def g_rise(d, f0=180, f1=900):
    n = int(d * SR); t = np.arange(n) / SR; f = f0 * (f1 / f0) ** (t / d); ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.4 * np.sin(1.5 * ph) + sweep_bp(noise(n), 400, 4000, 2.5) * 0.6
    return norm(x * (t / d) ** 1.6, 0.85)

def g_rustle(d):
    n = int(d * SR); x = bp(noise(n), 3200, 0.8); g = np.abs(lp(noise(n), 18)); g = g / (g.max() + 1e-9)
    return norm(x * g * env_adsr(n, 0.05, 0.25), 0.5)

def g_pop(d=0.18, f=820):
    n = int(d * SR); t = np.arange(n) / SR; x = np.sin(2 * np.pi * f * t * (1 + 0.4 * np.exp(-t * 40))) * np.exp(-t * 22)
    return norm(x + bp(noise(n), 3000, 2) * np.exp(-t * 60) * 0.3, 0.7)

def g_chime(d=1.6, f=880):
    n = int(d * SR); t = np.arange(n) / SR; x = 0
    for k, a in [(1, 1), (2.01, 0.45), (2.76, 0.3), (5.4, 0.12)]: x = x + a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (2.2 + k))
    return norm(x, 0.7)

def g_zip(d, f0=600, f1=5000):
    n = int(d * SR); return norm(sweep_bp(noise(n), f0, f1, 4) * env_adsr(n, 0.03, d * 0.6), 0.8)

def g_crackle(d, rate=60):
    n = int(d * SR); x = np.zeros(n, np.float32); k = int(rate * d)
    for p in rng.integers(0, n - 400, k):
        L = int(rng.integers(40, 300)); x[p:p + L] += noise(L) * np.exp(-np.arange(L) / (L / 4)) * rng.uniform(0.2, 1)
    return norm(bp(x, 2200, 0.7) * env_adsr(n, 0.05, 0.3, 1), 0.7)

def g_rumble(d):
    n = int(d * SR); t = np.arange(n) / SR; x = lp(noise(n), 90) * 3 + np.sin(2 * np.pi * 41 * t) * 0.4
    return norm(x * env_adsr(n, d * 0.5, 0.6, 1), 0.9)

def g_ping(d=1.4, f=1320):
    n = int(d * SR); t = np.arange(n) / SR; x = np.sin(2 * np.pi * f * t) * np.exp(-t * 3.5); return norm(x, 0.5)

GEN = {'whoosh': lambda d: g_whoosh(d), 'whoosh_up': lambda d: g_whoosh(d, True), 'boom': g_boom,
       'hum_blue': lambda d: g_hum(d, 220, 0.0, 5), 'hum_red': lambda d: g_hum(d, 98, 0.8, 3), 'hum_purple': lambda d: g_hum(d, 146, 0.4, 4),
       'rise': g_rise, 'rustle': g_rustle, 'pop': lambda d: g_pop(), 'chime': lambda d: g_chime(d), 'zip': lambda d: g_zip(d),
       'zip_hi': lambda d: g_zip(d, 1500, 9000), 'crackle': g_crackle, 'rumble': g_rumble, 'ping': lambda d: g_ping(d)}

# ---------------- beds ----------------
def bed_wind(n):
    x = lp(noise(n), 500) * 0.8 + bp(noise(n), 900, 1.2) * 0.35
    t = np.arange(n) / SR; gust = 0.55 + 0.3 * np.sin(2 * np.pi * 0.11 * t) + 0.15 * np.sin(2 * np.pi * 0.29 * t + 1)
    return norm(x * gust, 1)

def bed_space(n):
    t = np.arange(n) / SR; x = np.sin(2 * np.pi * 55 * t) + 0.6 * np.sin(2 * np.pi * 55.7 * t) + 0.4 * np.sin(2 * np.pi * 82.5 * t)
    x = x * 0.6 + bp(noise(n), 2400, 3) * 0.15 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.2 * t))
    return norm(x, 1)

def bed_hall(n):
    t = np.arange(n) / SR; x = 0.6 * np.sin(2 * np.pi * 50 * t) + 0.3 * np.sin(2 * np.pi * 100 * t) + 0.15 * np.sin(2 * np.pi * 150 * t)
    x += lp(noise(n), 700) * 0.5
    for p in rng.integers(0, max(1, n - SR // 2), max(1, int(n / SR * 0.8))):  # water drips
        L = SR // 3; tt = np.arange(L) / SR; d = np.sin(2 * np.pi * (900 + 1400 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 18) * 1.5
        x[p:p + L] += d[:len(x) - p]
    return norm(x, 1)

BED = {'wind': bed_wind, 'space': bed_space, 'hall': bed_hall}

def main():
    ev = json.load(open(sys.argv[2])); TE = ev['T_END']; N = int(TE * SR) + SR
    out = np.zeros((N, 2), np.float32)
    for t0, t1, kind, g in ev['beds']:
        a = int(t0 * SR); b = min(N, int(t1 * SR)); n = b - a
        x = BED[kind](n); f = int(0.35 * SR); e = np.ones(n, np.float32); e[:f] = np.linspace(0, 1, f); e[-f:] = np.linspace(1, 0, f)
        out[a:b] += stereo(x * e * g, 0, 1.0)
    for t, kind, d, g, *rest in ev['fx']:
        pan = rest[0] if rest else 0.0
        x = GEN[kind](d) * g; a = int(t * SR)
        if a >= N: continue
        if a < 0: x = x[-a:]; a = 0
        s = stereo(x, pan, 0.6); L = min(len(s), N - a); out[a:a + L] += s[:L]
    out = out[:int(TE * SR)]
    import wave
    pk = np.max(np.abs(out)); out = out / max(1.0, pk / 0.95)
    w = wave.open(sys.argv[3], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out * 32767).astype('<i2').tobytes()); w.close(); print('sfx', sys.argv[3], round(len(out) / SR, 2), 'peak', round(float(pk), 3))

if __name__ == '__main__': main()
