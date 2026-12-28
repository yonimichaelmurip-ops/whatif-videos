# mix_levels.py VOICE AURA SFX OUT [voice=.76] [visual=.34] : Yoni's slider mix.
# Voice and visual sound are first brought to the same loudness, then set to their slider (so 34/76 = 7 dB under the voice). The visual sound makes room in the speech range only while he talks.
import sys, subprocess, re, numpy as np
from scipy.signal import butter, sosfiltfilt, resample_poly
import os
V, A, F, O = sys.argv[1:5]; kv, kf = (float(x) for x in (sys.argv[5:7] or (.76, .34))); SR = 48000; TE = float(os.environ.get('TE', 39.8167)); N = int(TE * SR)
def load(p, f='anull'): x = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-i', p, '-af', f, '-ar', str(SR), '-ac', '2', '-f', 'f32le', '-'], capture_output=True).stdout, '<f4').reshape(-1, 2).astype(float); return np.pad(x[:N], ((0, max(0, N - len(x))), (0, 0)))
def save(p, x): subprocess.run(['ffmpeg', '-nostdin', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', p], input=x.astype('<f4').tobytes(), check=True)
def lufs(x): r = subprocess.run(['ffmpeg', '-nostdin', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'ebur128', '-f', 'null', '-'], input=x.astype('<f4').tobytes(), capture_output=True).stderr.decode(); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
def smooth(e, at, rl):      # level follower: quick up, slow down, 1 ms steps
    s = e[:len(e) // 48 * 48].reshape(-1, 48).mean(1); o = np.empty_like(s); y = 0; a, r = np.exp(-1 / at), np.exp(-1 / rl)
    for i, x in enumerate(s): k = a if x > y else r; y = k * y + (1 - k) * x; o[i] = y
    return np.interp(np.arange(len(e)), np.arange(len(o)) * 48 + 24, o)
v = load(V, 'highpass=f=75'); f = .9 * load(A) + (.5 * load(F) if F != '-' else 0); ref = -18
lv = np.sqrt(smooth((f ** 2).mean(1), 25, 220)) + 1e-4; g = (lv / np.median(lv[lv > 2e-3])) ** -.6; g = np.clip(g, .3, 2.6); f *= g[:, None]      # quiet wind up, bursts down: always there, never on top
v *= 10 ** ((ref - lufs(v)) / 20)
talk = np.clip(np.sqrt(smooth((v ** 2).mean(1), 12, 170)) / .05, 0, 1); mid = sosfiltfilt(butter(2, [600, 4500], 'band', fs=SR, output='sos'), f, axis=0)
f = f - mid * (.80 * talk)[:, None]; f *= 10 ** ((ref - lufs(f)) / 20); v *= kv; f *= kf; m = v + f; m *= 10 ** ((-14 - lufs(m)) / 20)
pk = np.abs(m).max(1); lim = np.minimum(1, .80 / np.maximum(pk, 1e-6)); w = 240; from_ = np.lib.stride_tricks.sliding_window_view(np.pad(lim, w, mode='edge'), 2 * w + 1).min(1); h = np.hanning(2 * w + 1); lim = np.convolve(np.pad(from_, w, mode='edge'), h / h.sum(), 'valid'); m *= lim[:, None]
save(O, m); save(O.replace('.wav', '_voice.wav'), v); save(O.replace('.wav', '_visual.wav'), f); print('voice', lufs(v), 'visual', lufs(f), 'mix', lufs(m), 'peak', round(20 * np.log10(np.abs(m).max()), 2), 'limiter min', lim.min().round(2))
for a, b in ((0, 4), (5, 7), (9, 11), (12, 13.6), (14, 18), (19.9, 20.8), (24, 28), (32.2, 33.2), (34, 39)): i = slice(int(a * SR), int(b * SR)); d = lambda x: round(10 * np.log10((x[i] ** 2).mean() + 1e-12), 1); print(a, b, 'voice', d(v), 'visual', d(f), 'under', round(d(v) - d(f), 1))
