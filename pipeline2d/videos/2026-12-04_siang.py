"""WHAT IF! reel — versi DIRECTED. Karakter & desain 2D terkunci (render.py/render2.py), ditambah 7 prinsip:
 1 the look        : palet terkunci (LOOK), merah hanya untuk perhatian
 2 anticipation    : setiap gerak besar = ancang-ancang -> lepas -> mengendap (ARC)
 3 where the eye goes: satu fokus per saat; elemen lain diredupkan; mata Uncle Yons ikut melihat fokus
 4 what to avoid   : AVOID (dicek di check_rules)
 5 the one moment  : MOMENT — satu momen puncak per video (punch-in, redup total, hero masuk)
 6 smear frame     : bentuk melar + garis laju + bayangan lengan pada 1–2 gambar pertama gerak cepat; animasi on twos (15 gambar/detik)
 7 a perfect loop  : frame terakhir kembali tepat ke frame pertama; semua gerak idle berperiode kelipatan durasi
Pemakaian:
  python3 directed.py still <detik> out.png
  python3 directed.py part <i> <n> <folder>
  python3 directed.py loopcheck
"""
import math, os, re, subprocess, sys, types
import numpy as np
import render as R

HERE = os.path.dirname(os.path.abspath(__file__))
AUDIO = os.environ.get('WHATIF_AUDIO', os.path.join(HERE, '..', '..', 'audio', '2026-12-04_siang.mp3'))
W, H, FPS, DRAW_FPS = 1080, 1920, 30, 15     # on twos: 15 gambar unik per detik, tiap gambar tampil 2 frame
T_END = 782 / 15                                  # = round((durasi audio + 0.47) * 15) / 15 ; 0.47 dtk untuk kembali ke frame pertama
TL = T_END - 0.6                              # mulai fase loop
EPISODE = 11                                  # nomor episode seri: (Hari ke- kolom A) * 3 + slot (pagi 1, siang 2, malam 3)

# ---------- 1. THE LOOK ----------
LOOK = dict(ink=R.OUT, cream=R.BG, paper=R.PAPER, muted=R.MUTED,
            red='#C8202A',          # aksen tunggal: kata kunci, progress, fokus
            sun='#F3B33D', sun_sh='#D9902A', sun_lt='#F7E7BF',
            sea='#1F3A5C', sea_sh='#152A44', sea_lt='#DCEFF5', sea_mid='#3E6A9E',
            sage='#6E9F6A', sage_sh='#4E7A4C', earth='#A8643A', skin='#C98456')
OUT, BG, PAPER, MUTED, RED = LOOK['ink'], LOOK['cream'], LOOK['paper'], LOOK['muted'], LOOK['red']

# ---------- 4. WHAT TO AVOID ----------
AVOID = [
    'warna di luar LOOK', 'dua elemen muncul bersamaan (beri jeda >= 0,2 dtk)',
    'gerak linear / tanpa easing', 'teks menutupi wajah Uncle Yons',
    'semua elemen bergerak terus-menerus (idle kecil saja)', 'merah dipakai untuk hiasan',
    'elemen baru masuk saat THE ONE MOMENT', 'potongan keras tanpa ancang-ancang',
    'frame awal kosong / frame akhir berbeda dari frame awal',
]

def per(p):
    """periode idle yang pas di durasi loop"""
    return T_END / max(1, round(T_END / p))

# ---------- timeline ----------
TM = 37.6                       # 5. THE ONE MOMENT: "masih terkubur" (ancang-ancang di "sisa-sisa Theia")
CUP0 = 3.5                      # momen kopi di bagian tenang "Teori paling terkenal bilang begini"
WINK0 = 49.3
LEFT = [('wave', 0.25, 0.95, 2.0, 2.5), ('point', 10.0, 10.7, 12.4, 12.9),
        ('point', 16.6, 17.3, 18.4, 18.9), ('point', 29.4, 30.1, 31.2, 31.7),
        ('point', TM - 0.05, TM + 0.45, 38.7, 39.2),
        ('point', 47.1, 47.8, T_END - 1.0, T_END - 0.5)]
RIGHT = [('cup', CUP0, CUP0 + 0.75, CUP0 + 3.0, CUP0 + 3.5), ('thumb', 19.4, 20.1, 21.6, 22.1),
         ('thumb', 40.6, 41.3, 42.8, 43.3), ('thumb', 49.9, 50.6, T_END - 0.95, T_END - 0.45)]
BLINKS = [1.6, 7.9, 9.4, 13.6, 15.9, 20.4, 23.2, 26.2, 28.9, 32.9, 35.1, 40.0, 44.1, 46.9]
ANT = 0.16                      # durasi ancang-ancang lengan

# ---------- karakter: kode render2 yang sama, hanya waktu & periode yang diparameterkan ----------
src = open(os.path.join(HERE, 'render2.py')).read()
subs = [('(t - 9.75) / 0.2', '(t - (CUP0 + 2.7)) / 0.2'), ('(t - 10.25) / 0.2', '(t - (CUP0 + 3.2)) / 0.2'),
        ('(t - 8.0) / 0.3', '(t - (CUP0 + 0.95)) / 0.3'), ('(t - 9.6) / 0.3', '(t - (CUP0 + 2.55)) / 0.3'),
        ('(t - 11.45) / 0.14', '(t - WINK0) / 0.14'), ('(t - 12.35) / 0.16', '(t - (WINK0 + 0.9)) / 0.16'),
        ('(t - 8.15) / 0.5', '(t - (CUP0 + 1.1)) / 0.5'), ('(t - 9.45) / 0.5', '(t - (CUP0 + 2.4)) / 0.5'),
        ('smooth((t - 11.3) / 0.3)', '1.0'),
        # 7. loop: periode idle kepala & mata pas dengan durasi
        ('math.sin(2 * math.pi * t / 3.3)', 'math.sin(2 * math.pi * t / P_TILT)'),
        ('(t - 0.18) / 1.7)', '(t - 0.18) / P_HY)'),
        ('1.5 * math.sin(t * 0.9)', '1.5 * math.sin(t * W_GX) + GAZE(t)[0]'),
        ('1.0 * math.sin(t * 0.7)', '1.0 * math.sin(t * W_GY) + GAZE(t)[1]'),
        # 3/5: alis naik saat fokus besar
        ('brow = 0.15 + 0.9 * wv', 'brow = 0.15 + 0.9 * MOMENT_W(t) + 0.9 * wv')]
for a, b in subs:
    assert src.count(a) == 1, a
    src = src.replace(a, b)
src = src.split("if __name__ == '__main__':")[0]
C = types.ModuleType('ch'); C.__dict__['__file__'] = os.path.join(HERE, 'render2.py')
sys.path.insert(0, HERE)
exec(compile(src, 'render2_directed', 'exec'), C.__dict__)
clamp, smooth, ease_io, eob = C.clamp, C.smooth, C.ease_io, C.ease_out_back
C.CUP0, C.WINK0, C.LEFT, C.RIGHT = CUP0, WINK0, LEFT, RIGHT
C.P_TILT, C.P_HY = per(3.3), per(1.7)
C.W_GX, C.W_GY = 2 * math.pi / per(7.0), 2 * math.pi / per(9.0)

# ---------- 2. ANTICIPATION -> RELEASE -> SETTLE ----------
def arc_in(u, rel=0.2, over=0.12):
    """muncul: lepas cepat dengan overshoot lalu mengendap (osilasi teredam). u = detik sejak mulai."""
    if u <= 0: return 0.0
    if u < rel: return (1 + over) * (1 - (1 - u / rel) ** 3)
    v = u - rel
    return 1 + over * math.exp(-v * 7) * math.cos(v * 16)

def smear_k(u):
    """6. smear: dua gambar pertama gerak cepat dimelarkan (on twos -> 0–0.066, 0.066–0.133)"""
    if 0 <= u < 1 / DRAW_FPS: return 1.22
    if 1 / DRAW_FPS <= u < 2 / DRAW_FPS: return 1.08
    return 1.0

def arm_state(t, tl):
    for pose, a, b, c, d in tl:
        if a - ANT <= t < d:
            if t < a:   # ancang-ancang: lengan turun/mundur sedikit dulu
                return -0.14 * math.sin(math.pi / 2 * (t - (a - ANT)) / ANT), pose
            if t < b:
                return eob((t - a) / (b - a), 1.4), pose
            if t < c:
                return 1.0, pose
            return 1 - ease_io((t - c) / (d - c)), pose
    return 0.0, None
C.arm_state = arm_state

def arm_release(t):
    for tl in (LEFT, RIGHT):
        for pose, a, b, c, d in tl:
            if a <= t < a + 0.2: return True
    return False

def blink_amount(t):
    v = 0.0
    for c in BLINKS:
        d = abs(t - c)
        if d < 0.09: v = max(v, math.cos(d / 0.09 * math.pi / 2))
    return v
C.blink_amount = blink_amount

def _env():
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', AUDIO, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    hop = 16000 // FPS; n = len(x) // hop
    rms = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1))
    rms = rms / (np.percentile(rms, 95) + 1e-6)
    return np.clip((rms - 0.12) / 0.75, 0, 1)
ENV = _env()
DUR = len(ENV) / FPS

def talk_amount(t):
    if CUP0 + 0.7 < t < CUP0 + 3.4: return 0.0
    i = int(t * FPS)
    v = float(ENV[i]) if 0 <= i < len(ENV) else 0.0
    return clamp(v * (0.75 + 0.25 * math.sin(t * 23.0)))
C.talk_amount = talk_amount

def MOMENT_W(t):
    """0..1 kekuatan THE ONE MOMENT (naik di ancang-ancang, puncak saat lepas, turun di akhir bagian)"""
    return smooth((t - (TM - 0.35)) / 0.35) * (1 - smooth((t - (TM + 2.2)) / 0.4))
C.MOMENT_W = MOMENT_W

def GAZE(t):
    """3. mata Uncle Yons melihat ke fokus (kolase di kiri atas); saat MOMENT lebih tajam"""
    base = (-3.0, -3.5)
    m = MOMENT_W(t)
    return (base[0] - 3 * m, base[1] - 3 * m)
C.GAZE = GAZE

# ---------- naskah & waktu ----------
CHUNKS = [
    (0, 'Bagaimana jika bulan [tidak lahir] dari tabrakan?'),
    (1, 'Teori paling terkenal bilang begini.'),
    (1, 'Sekitar [4,5 miliar tahun] lalu,'),
    (1, 'planet seukuran Mars bernama [Theia] menabrak [Bumi muda].'),
    (1, 'Puing-puingnya berkumpul jadi [bulan].'),
    (2, 'Tapi ini [bagian anehnya].'),
    (2, 'Batuan bulan dari misi [Apollo] hampir [identik] dengan batuan Bumi.'),
    (2, 'Padahal kalau sebagian bulan berasal dari Theia, seharusnya [ada bedanya].'),
    (3, 'Ilmuwan pun mengajukan [versi baru].'),
    (3, 'Mungkin tabrakannya jauh [lebih dahsyat],'),
    (3, 'sampai Bumi dan Theia [melebur] jadi [awan batuan panas].'),
    (4, 'Dan yang paling mengejutkan,'),
    (4, 'sebuah studi tahun [2023] menduga'),
    (4, 'sisa-sisa Theia [masih terkubur] jauh di dalam Bumi.'),
    (5, 'Jadi, kamu [tim tabrakan raksasa], atau [tim teori lain]?'),
    (5, 'Kalau kamu suka misteri seperti ini, [like] dan [share] ke temanmu,'),
    (5, 'tulis jawabanmu di [komentar], lalu [follow WHAT IF!]'),
    (5, 'supaya nggak ketinggalan misteri berikutnya.'),
]
def align(texts):
    """waktu tiap potongan teks; batas ditempel ke jeda audio terdekat (cek & koreksi manual bila perlu)"""
    log = subprocess.run(['ffmpeg', '-v', 'info', '-i', AUDIO, '-af', 'silencedetect=n=-35dB:d=0.1', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]
    en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
    sil = list(zip(st, en + [DUR] * (len(st) - len(en))))
    head = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    tail = sil[-1][0] if sil and sil[-1][1] >= DUR - 0.05 else DUR
    gaps = [g for g in sil if g[0] > head + 0.05 and g[1] < tail - 0.05]
    segs, t = [], head
    for g in gaps:
        segs.append((t, g[0])); t = g[1]
    segs.append((t, tail))
    L = [max(1, len(re.sub(r'\W', '', x))) for x in texts]
    speech = sum(b - a for a, b in segs)
    def at(frac):
        need = frac * speech
        for a, b in segs:
            if need <= b - a: return a + need
            need -= b - a
        return tail
    cum, bounds, tot = 0, [], sum(L)
    for l in L[:-1]:
        cum += l; x = at(cum / tot)
        near = min(gaps, key=lambda g: abs((g[0] + g[1]) / 2 - x)) if gaps else None
        bounds.append(near if near and abs((near[0] + near[1]) / 2 - x) < 0.9 else (x, x))
    out, start = [], head
    for g in bounds:
        out.append((start, g[0])); start = g[1]
    out.append((start, tail))
    return out

# Contoh 3 Des malam memakai waktu hasil align() yang sudah dikoreksi manual. Untuk video baru:
#   TIMES = align([re.sub(r'[\[\]]', '', c[1]) for c in CHUNKS])  lalu `python3 directed.py times` dan koreksi bila perlu.
TIMES = [(0.27, 2.71), (3.29, 4.99), (5.55, 7.82), (8.16, 11.24), (11.86, 13.67), (14.35, 15.80),
         (16.35, 19.77), (20.28, 24.13), (24.92, 26.54), (26.96, 28.81), (29.17, 31.97), (32.50, 33.71),
         (34.03, 36.33), (36.64, 38.98), (39.79, 43.27), (44.03, 46.98), (47.27, 49.66), (49.78, 51.50)]   # dari jeda audio (silencedetect)
SECTIONS = [
    dict(label='01 — asal bulan', l1='Bulan bukan dari', l2='tabrakan?'),
    dict(label='02 — teori theia', l1='Planet Theia', l2='menabrak!'),
    dict(label='03 — batuan apollo', l1='Batuan bulan', l2='identik?'),
    dict(label='04 — versi baru', l1='Bumi dan Theia', l2='melebur.'),
    dict(label='05 — masih di sini', l1='Theia masih', l2='terkubur!'),
    dict(label='06 — giliranmu', l1='Tim tabrakan', l2='atau lain?'),
]
SEC_START = [0.0]
for k in range(1, len(SECTIONS)):
    i = next(j for j, c in enumerate(CHUNKS) if c[0] == k)
    SEC_START.append(TIMES[i][0] - 0.25)
SEC_END = SEC_START[1:] + [TL]
def chunk_t(i): return TIMES[i][0]

# ---------- drawing helpers ----------
def pop(t, start):
    return arc_in(t - start)

def pill(x, y, text, size=30, bg=OUT, fg=PAPER, rot=0, k=1.0, w=None):
    if k <= 0: return ''
    w = w or (len(text) * size * 0.68 + 60)
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({k:.3f})">'
            f'<rect x="{-w/2+8:.0f}" y="-30" width="{w:.0f}" height="70" rx="35" fill="url(#ht)" opacity="0.5"/>'
            f'<rect x="{-w/2:.0f}" y="-38" width="{w:.0f}" height="70" rx="35" fill="{bg}" stroke="{OUT}" stroke-width="5"/>'
            + R.txt(0, 10, text, size, 'Archivo Black', fg, anchor='middle') + '</g>')

def face(x, y, s, mood):
    e = ''
    if mood == 'panic':
        for sx in (-1, 1):
            e += f'<circle cx="{x+sx*s*0.32:.1f}" cy="{y-s*0.1:.1f}" r="{s*0.13:.1f}" fill="#fff" stroke="{OUT}" stroke-width="4"/>'
            e += f'<circle cx="{x+sx*s*0.32:.1f}" cy="{y-s*0.1:.1f}" r="{s*0.05:.1f}" fill="{OUT}"/>'
        e += f'<ellipse cx="{x:.1f}" cy="{y+s*0.3:.1f}" rx="{s*0.13:.1f}" ry="{s*0.17:.1f}" fill="#5a1a14" stroke="{OUT}" stroke-width="4"/>'
    elif mood == 'sad':
        for sx in (-1, 1):
            e += f'<path d="M{x+sx*s*0.42:.1f} {y-s*0.08:.1f} q{-sx*s*0.1:.1f} {s*0.1:.1f} {-sx*s*0.2:.1f} 0" stroke="{OUT}" stroke-width="5" fill="none" stroke-linecap="round"/>'
        e += f'<path d="M{x-s*0.18:.1f} {y+s*0.34:.1f} Q{x:.1f} {y+s*0.18:.1f} {x+s*0.18:.1f} {y+s*0.34:.1f}" stroke="{OUT}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    else:
        for sx in (-1, 1):
            e += f'<circle cx="{x+sx*s*0.3:.1f}" cy="{y-s*0.05:.1f}" r="{s*0.07:.1f}" fill="{OUT}"/>'
        e += f'<path d="M{x-s*0.2:.1f} {y+s*0.18:.1f} Q{x:.1f} {y+s*0.38:.1f} {x+s*0.2:.1f} {y+s*0.18:.1f}" stroke="{OUT}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return e

def plankton(x, y, r, rot, col=None, mood=None):
    col = col or LOOK['sage']
    s = f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f})">'
    s += f'<ellipse cx="0" cy="0" rx="{r:.1f}" ry="{r*0.62:.1f}" fill="{col}" stroke="{OUT}" stroke-width="5"/>'
    for i in range(-2, 3):
        s += f'<path d="M{i*r*0.3:.1f} {-r*0.5:.1f} Q{i*r*0.36:.1f} 0 {i*r*0.3:.1f} {r*0.5:.1f}" stroke="{LOOK["sage_sh"]}" stroke-width="3.5" fill="none"/>'
    s += f'<ellipse cx="{-r*0.4:.1f}" cy="{-r*0.25:.1f}" rx="{r*0.18:.1f}" ry="{r*0.08:.1f}" fill="#fff" opacity="0.5"/>'
    if mood: s += f'<g transform="rotate({-rot:.1f})">' + face(0, 0, r * 1.1, mood) + '</g>'
    return s + '</g>'

def fish(x, y, s, col, mood='happy', flip=1):
    g = f'<g transform="translate({x:.1f},{y:.1f}) scale({flip*s/100:.3f},{s/100:.3f})">'
    g += f'<path d="M60 0 L105 -38 L100 0 L105 38 Z" fill="{col}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    g += f'<ellipse cx="0" cy="0" rx="72" ry="46" fill="{col}" stroke="{OUT}" stroke-width="6"/>'
    g += f'<path d="M-10 -44 Q10 -70 34 -40" fill="{col}" stroke="{OUT}" stroke-width="5"/>'
    g += f'<g transform="scale({flip},1)">' + face(-32 * flip, -2, 52, mood) + '</g>'
    return g + '</g>'

def person(x, y, s, mood):
    g = f'<g transform="translate({x:.1f},{y:.1f}) scale({s/100:.3f})">'
    g += f'<path d="M-70 90 Q-70 30 0 26 Q70 30 70 90 Z" fill="{RED}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    g += f'<circle cx="0" cy="-22" r="48" fill="{LOOK["skin"]}" stroke="{OUT}" stroke-width="6"/>'
    g += f'<path d="M-48 -32 Q-40 -76 0 -74 Q40 -76 48 -32 Q20 -52 -48 -32 Z" fill="{OUT}"/>'
    return g + face(0, -14, 70, mood) + '</g>'

def card(x, y, w, h, rot, k, inner, st=1.0):
    if k <= 0: return ''
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot}) scale({k/math.sqrt(st):.3f},{k*st:.3f})">'
            f'<rect x="{-w/2+12}" y="{-h/2+12}" width="{w}" height="{h}" rx="18" fill="url(#ht)" opacity="0.5"/>'
            f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="18" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
            + inner + '</g>')

def arrow(x1, y1, x2, y2, d):
    if d <= 0: return ''
    xm, ym = x1 + (x2 - x1) * d, y1 + (y2 - y1) * d
    a = math.atan2(y2 - y1, x2 - x1)
    s = f'<path d="M{x1} {y1} L{xm:.1f} {ym:.1f}" stroke="{RED}" stroke-width="12" stroke-linecap="round"/>'
    if d > 0.9:
        p1 = (xm - 30 * math.cos(a - 0.5), ym - 30 * math.sin(a - 0.5)); p2 = (xm - 30 * math.cos(a + 0.5), ym - 30 * math.sin(a + 0.5))
        s += f'<path d="M{p1[0]:.1f} {p1[1]:.1f} L{xm:.1f} {ym:.1f} L{p2[0]:.1f} {p2[1]:.1f}" stroke="{RED}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return s

def speed_lines(cx, cy, ang, n, length, alpha):
    s = ''
    for i in range(n):
        off = (i - (n - 1) / 2) * 34
        ox, oy = -math.sin(ang) * off, math.cos(ang) * off
        L = length * (0.6 + 0.4 * ((i * 37) % 10) / 10)
        x0, y0 = cx + ox - math.cos(ang) * 120, cy + oy - math.sin(ang) * 120
        s += (f'<path d="M{x0:.1f} {y0:.1f} L{x0 - math.cos(ang)*L:.1f} {y0 - math.sin(ang)*L:.1f}" '
              f'stroke="{OUT}" stroke-width="7" stroke-linecap="round" opacity="{alpha:.2f}"/>')
    return s

# ---------- kolase (origin 540,690) ----------
def moon(r, mood=None):
    s = f'<circle r="{r:.1f}" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
    s += f'<path d="M{r*0.35:.1f} {-r*0.93:.1f} A{r:.1f} {r:.1f} 0 0 1 {r*0.35:.1f} {r*0.93:.1f} A{r*1.15:.1f} {r*1.15:.1f} 0 0 0 {r*0.35:.1f} {-r*0.93:.1f} Z" fill="{BG}"/>'
    for cx, cy, rr in [(-0.35, -0.3, 0.18), (0.2, 0.35, 0.14), (-0.1, 0.45, 0.09), (0.35, -0.25, 0.1)]:
        s += f'<circle cx="{cx*r:.1f}" cy="{cy*r:.1f}" r="{rr*r:.1f}" fill="{BG}" stroke="{OUT}" stroke-width="4"/>'
    if mood: s += face(0, r * 0.05, r * 1.25, mood)
    return s

def earth(r, rot=0.0, mood=None):
    s = f'<clipPath id="ec{int(r)}"><circle r="{r-3:.1f}"/></clipPath>'
    s += f'<circle r="{r:.1f}" fill="{LOOK["sea_mid"]}" stroke="{OUT}" stroke-width="6"/>'
    s += f'<g clip-path="url(#ec{int(r)})">'
    for i, (x, y, w, h) in enumerate([(-0.5, -0.3, 0.6, 0.4), (0.3, 0.2, 0.5, 0.55), (-0.2, 0.55, 0.4, 0.25), (0.6, -0.55, 0.35, 0.25)]):
        xx = ((x * r + rot * r) + 1.6 * r) % (3.2 * r) - 1.6 * r
        s += f'<ellipse cx="{xx:.1f}" cy="{y*r:.1f}" rx="{w*r:.1f}" ry="{h*r:.1f}" fill="{LOOK["sage"]}" stroke="{OUT}" stroke-width="4"/>'
    s += f'<path d="M{-r*0.55:.1f} {-r*0.6:.1f} Q{-r*0.3:.1f} {-r*0.85:.1f} 0 {-r*0.85:.1f}" stroke="#fff" stroke-width="7" fill="none" opacity="0.5" stroke-linecap="round"/>'
    s += '</g>'
    if mood: s += face(0, r * 0.1, r * 1.1, mood)
    return s

def burst(x, y, r0, r1, k, n=12, col=None, w=10):
    if k <= 0: return ''
    col = col or RED
    s = ''
    for i in range(n):
        a = math.radians(i * 360 / n + 7)
        s += (f'<path d="M{x+math.cos(a)*r0*k:.1f} {y+math.sin(a)*r0*k:.1f} L{x+math.cos(a)*r1*k:.1f} {y+math.sin(a)*r1*k:.1f}" '
              f'stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
    return s

def qmark(k, col=None, txt='?'):
    col = col or RED
    return (f'<g transform="scale({k:.3f})"><circle cx="7" cy="7" r="58" fill="url(#ht)" opacity="0.5"/>'
            f'<circle r="58" fill="{col}" stroke="{OUT}" stroke-width="6"/>'
            + R.txt(0, 26, txt, 74, 'Archivo Black', PAPER, anchor='middle') + '</g>')

def sticker_heart(k):
    return (f'<g transform="scale({k:.3f})"><path d="M0 46 C-90 -10 -60 -96 0 -52 C60 -96 90 -10 0 46 Z" transform="translate(8,8)" fill="url(#ht)" opacity="0.5"/>'
            f'<path d="M0 46 C-90 -10 -60 -96 0 -52 C60 -96 90 -10 0 46 Z" fill="{RED}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
            + R.txt(0, 108, 'LIKE', 34, 'Archivo Black', OUT, anchor='middle') + '</g>')

def sticker_bubble(k):
    return (f'<g transform="scale({k:.3f})"><path d="M-70 -50 H70 Q86 -50 86 -34 V20 Q86 36 70 36 H-10 L-40 64 L-34 36 H-70 Q-86 36 -86 20 V-34 Q-86 -50 -70 -50 Z" fill="{PAPER}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
            f'<circle cx="-34" cy="-8" r="9" fill="{OUT}"/><circle cx="0" cy="-8" r="9" fill="{OUT}"/><circle cx="34" cy="-8" r="9" fill="{OUT}"/>'
            + R.txt(0, 108, 'KOMEN', 34, 'Archivo Black', OUT, anchor='middle') + '</g>')

def sticker_share(k):
    return (f'<g transform="scale({k:.3f})"><circle r="62" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="6"/>'
            f'<path d="M-30 26 Q-30 -18 18 -18 L18 -38 L46 -8 L18 22 L18 2 Q-14 2 -30 26 Z" fill="{PAPER}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
            + R.txt(0, 108, 'SHARE', 34, 'Archivo Black', OUT, anchor='middle') + '</g>')

def closing(t, A, B, T_A, T_B, T_LIKE, T_SHARE, T_KOMEN, T_FOLLOW):
    """bagian terakhir = hook penutup: pilihan A/B, lalu LIKE, SHARE, KOMEN satu per satu, lalu + FOLLOW WHAT IF!"""
    s = ''
    gone = 1 - smooth((t - (T_LIKE - 0.5)) / 0.3)
    qa = arc_in(t - T_A) * gone
    qb = arc_in(t - T_B) * gone
    s += pill(-20, -150, A, 36, OUT, PAPER, -3, qa)
    if t > T_B - 0.3:
        s += f'<g opacity="{smooth((t - T_B + 0.3) / 0.3) * gone:.2f}">' + R.txt(0, -45, 'atau', 54, 'Crimson Text', RED, weight='600', style='italic', anchor='middle') + '</g>'
    s += pill(20, 60, B, 36, OUT, PAPER, 3, qb)
    for x, y, f, st0 in [(-230, -60, sticker_heart, T_LIKE), (0, -110, sticker_share, T_SHARE), (230, -60, sticker_bubble, T_KOMEN)]:
        u = t - st0
        if u > 0:
            st = smear_k(u)
            s += f'<g transform="translate({x},{y}) rotate({(x/40):.1f}) scale({1/math.sqrt(st):.3f},{st:.3f})">' + f(arc_in(u)) + '</g>'
    u = t - T_FOLLOW
    if u > 0:
        kf = arc_in(u, 0.22, 0.14); st = smear_k(u)
        s += f'<g transform="translate(0,190) rotate(-3) scale({kf/math.sqrt(st):.3f},{kf*st:.3f})">'
        for i in range(12):
            a = math.radians(i * 30 + 8)
            s += f'<path d="M{math.cos(a)*330:.1f} {math.sin(a)*120:.1f} L{math.cos(a)*370:.1f} {math.sin(a)*140:.1f}" stroke="{RED}" stroke-width="9" stroke-linecap="round"/>'
        s += '<rect x="-282" y="-62" width="580" height="140" rx="70" fill="url(#ht)" opacity="0.5"/>'
        s += f'<rect x="-300" y="-78" width="600" height="140" rx="70" fill="{RED}" stroke="{OUT}" stroke-width="7"/>'
        s += R.txt(0, 18, '+ FOLLOW WHAT IF!', 52, 'Archivo Black', PAPER, anchor='middle') + '</g>'
    return s

def theia(r, mood=None):
    s = f'<circle r="{r:.1f}" fill="{LOOK["earth"]}" stroke="{OUT}" stroke-width="6"/>'
    for cx, cy, rr in [(-0.3, -0.25, 0.22), (0.3, 0.3, 0.16), (0.35, -0.35, 0.1)]:
        s += f'<circle cx="{cx*r:.1f}" cy="{cy*r:.1f}" r="{rr*r:.1f}" fill="{LOOK["sun_sh"]}" stroke="{OUT}" stroke-width="4"/>'
    s += f'<path d="M{-r*0.5:.1f} {-r*0.6:.1f} Q{-r*0.2:.1f} {-r*0.85:.1f} {r*0.1:.1f} {-r*0.82:.1f}" stroke="#fff" stroke-width="6" fill="none" opacity="0.45" stroke-linecap="round"/>'
    if mood: s += face(0, r * 0.08, r * 1.15, mood)
    return s

def rock(label, sub=None):
    s = f'<path d="M-95 20 L-70 -55 L-5 -78 L70 -50 L98 10 L60 62 L-40 68 Z" fill="{PAPER}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    s += f'<path d="M-70 -55 L-20 -10 L60 62 M-20 -10 L70 -50" stroke="{OUT}" stroke-width="3.5" fill="none" opacity="0.45"/>'
    for cx, cy, rr in [(-45, 25, 9), (30, -25, 7), (45, 30, 6)]:
        s += f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="{BG}" stroke="{OUT}" stroke-width="3"/>'
    s += R.txt(0, 140, label, 36, 'Archivo Black', OUT, anchor='middle')
    return s

def cutaway(r, open_k, mood='happy'):
    """Bumi dengan potongan seperempat: kerak - mantel - inti"""
    s = earth(r, 0.0, None)
    if open_k > 0:
        a1 = -90 * clamp(open_k)
        x1, y1 = r * math.cos(math.radians(a1)), r * math.sin(math.radians(a1))
        wedge = f'M0 0 L{r:.1f} 0 A{r:.1f} {r:.1f} 0 0 0 {x1:.1f} {y1:.1f} Z'
        s += f'<clipPath id="wedge"><path d="{wedge}"/></clipPath><g clip-path="url(#wedge)">'
        s += f'<circle r="{r:.1f}" fill="{LOOK["earth"]}"/><circle r="{r*0.88:.1f}" fill="{LOOK["sun_sh"]}" stroke="{OUT}" stroke-width="4"/>'
        s += f'<circle r="{r*0.42:.1f}" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="4"/></g>'
        s += f'<path d="{wedge}" fill="none" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    s += face(-r * 0.35, r * 0.25, r * 0.7, mood)
    return s

T_Q0, T_LAHIR, T_STRIKE = 0.45, 0.9, 1.6       # hook: bulan bereaksi, "?" ; "tidak lahir" -> coret "TABRAKAN"
T_AGE = 5.8            # "4,5 miliar tahun"
T_TH = 8.25            # "planet seukuran Mars" -> Theia masuk
T_THL = 9.55           # "bernama Theia"
T_HIT = 10.4           # "menabrak"
T_GATHER, T_MOON = 12.2, 13.05   # "berkumpul jadi bulan"
T_ODD = 14.55          # "bagian anehnya"
T_APO = 16.7           # "misi Apollo" -> batuan bulan
T_ROCK2 = 18.3         # "batuan Bumi" -> batuan bumi
T_ID = 18.75           # "identik"
T_DIFF = 23.3          # "ada bedanya"
T_NEW = 25.8           # "versi baru"
T_BIG = 27.9           # "lebih dahsyat"
T_MELT = 30.0          # "melebur"
T_CLOUD = 31.1         # "awan batuan panas"
T_OPEN = 32.8          # potongan Bumi terbuka
T_STUDY = 34.9         # "2023"
T_A, T_B = 40.55, 42.25
T_LIKE, T_SHARE, T_KOMEN, T_FOLLOW = 46.0, 46.45, 48.0, 49.0

def collage(k, t):
    bt = t - SEC_START[k]
    s = ''
    if k == 0:
        # HOOK: bulan langsung kaget (sebelum 0,6 dtk), lalu "?" dan label TABRAKAN dicoret
        s += '<circle cx="-150" cy="16" r="160" fill="url(#ht)" opacity="0.35"/>'
        s += '<g transform="translate(-170,30)">' + earth(140, 0.0, 'happy') + '</g>'
        u = t - 0.15
        if u > 0:
            j = math.exp(-u * 6) * math.sin(u * 28)
            sq = 1 + 0.16 * j
        else:
            sq = 1.0
        mood = 'panic' if 0.25 < t < 2.6 else 'happy'
        s += f'<g transform="translate(170,-30) scale({1/sq:.3f},{sq:.3f})">' + moon(95, mood) + '</g>'
        if t > T_Q0:
            s += f'<g transform="translate(275,-150) rotate(12)">' + qmark(arc_in(t - T_Q0)) + '</g>'
        kp = pop(t, T_LAHIR)
        s += pill(-10, 235, 'LAHIR DARI TABRAKAN', 30, OUT, PAPER, -3, kp)
        d = smooth((t - T_STRIKE) / 0.25)
        if d > 0 and kp > 0:
            s += f'<path d="M-230 {255:.0f} L{-230 + 440 * d:.1f} {215:.0f}" stroke="{RED}" stroke-width="14" stroke-linecap="round"/>'
        s = f'<g transform="scale(1.3)">{s}</g>'
    elif k == 1:
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        hit = t >= T_HIT
        ex, ey = -150, 70
        s += f'<circle cx="{ex+14}" cy="{ey+16}" r="160" fill="url(#ht)" opacity="0.35"/>'
        sq = 1 + 0.1 * math.exp(-(t - T_HIT) * 6) * math.sin((t - T_HIT) * 26) if hit else 1.0
        s += f'<g transform="translate({ex},{ey}) scale({sq:.3f},{1/sq:.3f})">' + earth(150, 0.0, 'panic' if T_HIT < t < T_MOON + 0.6 else 'happy') + '</g>'
        s += pill(0, 285, '4,5 MILIAR TAHUN LALU', 30, OUT, PAPER, -3, pop(t, T_AGE))
        # Theia masuk (smear), ancang-ancang mundur, lalu menabrak
        u = t - T_TH
        imp = (-40, -40)
        if u > 0 and not hit:
            p0, p1 = (380, -330), (200, -170)
            e = clamp(arc_in(u, 0.25, 0.06))
            px, py = p0[0] + (p1[0] - p0[0]) * e, p0[1] + (p1[1] - p0[1]) * e
            a = smooth((t - (T_HIT - 0.3)) / 0.3)          # ancang-ancang: mundur sedikit
            px, py = px + 30 * a, py - 24 * a
            st = smear_k(u)
            if st > 1: s += speed_lines(px, py, math.atan2(p1[1] - p0[1], p1[0] - p0[0]), 4, 140 + 300 * (st - 1), 0.5)
            s += f'<g transform="translate({px:.1f},{py:.1f}) scale({st:.3f},{1/st:.3f})">' + theia(80, 'happy' if a < 0.5 else 'panic') + '</g>'
            kl = pop(t, T_THL)
            s += pill(px + 20, py + 120, 'THEIA', 30, OUT, PAPER, 6, kl)
        elif hit and t < T_HIT + 0.2:
            v = (t - T_HIT) / 0.2
            px, py = 230 - 270 * v, -194 + 154 * v
            s += speed_lines(px, py, math.atan2(-40 + 194, -40 - 230), 5, 260, 0.55)
            s += f'<g transform="translate({px:.1f},{py:.1f}) scale(1.22,0.82)">' + theia(80, 'panic') + '</g>'
        if t >= T_HIT + 0.2:
            v = t - (T_HIT + 0.2)
            s += burst(imp[0], imp[1], 60, 120, arc_in(v, 0.15, 0.1) * (1 - smooth((v - 0.6) / 0.3)), 12, LOOK['sun'], 12)
            # puing beterbangan lalu berkumpul jadi bulan
            g = smooth((t - T_GATHER) / 0.8)
            mx, my = 200, -190
            for i in range(11):
                a = math.radians(-150 + i * 22)
                dist = (90 + 25 * (i % 3)) * clamp(arc_in(v, 0.3, 0.05)) + 12 * v
                x = imp[0] + math.cos(a) * dist; y = imp[1] + math.sin(a) * dist * 0.8
                x = x + (mx - x) * g; y = y + (my - y) * g
                rr = (10 + 5 * (i % 3)) * (1 - 0.5 * g)
                if t < T_MOON + 0.1:
                    s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr:.1f}" fill="{PAPER if i % 2 else LOOK["earth"]}" stroke="{OUT}" stroke-width="4"/>'
            if t > T_MOON:
                km = arc_in(t - T_MOON, 0.2, 0.15)
                s += f'<g transform="translate({mx},{my}) scale({km:.3f})">' + moon(75, 'happy') + '</g>'
                s += pill(mx, my + 125, 'BULAN', 30, RED, PAPER, 4, pop(t, T_MOON + 0.4))
        s += '</g>'
    elif k == 2:
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        # "bagian anehnya": tanda !? lalu meredup saat batuan masuk
        ko = arc_in(t - T_ODD) * (1 - smooth((t - (T_APO - 0.4)) / 0.3))
        if ko > 0:
            s += f'<g transform="translate(0,-20) rotate(-6)">' + qmark(ko * 1.5, RED, '!?') + '</g>'
        s += pill(-190, -225, 'MISI APOLLO', 26, OUT, PAPER, -5, pop(t, T_APO + 0.35))
        for x, rot, st0, lab in [(-190, -4, T_APO, 'BULAN'), (190, 4, T_ROCK2, 'BUMI')]:
            u = t - st0
            if u > 0:
                stx = smear_k(u)
                s += card(x, -20, 300, 330, rot, arc_in(u), rock(lab), stx)
        u = t - T_ID
        if u > 0:
            s += (f'<g transform="translate(0,-40) scale({arc_in(u):.3f})"><circle r="52" fill="{RED}" stroke="{OUT}" stroke-width="6"/>'
                  f'<path d="M-24 -12 H24 M-24 14 H24" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/></g>')
            s += pill(0, 240, 'HAMPIR IDENTIK', 34, RED, PAPER, -2, pop(t, T_ID + 0.35) * (1 - smooth((t - (T_DIFF - 0.4)) / 0.3)))
        if t > T_DIFF:
            s += pill(0, 240, 'HARUSNYA ADA BEDA?', 32, OUT, PAPER, 2, arc_in(t - T_DIFF))
        s += '</g>'
    elif k == 3:
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        s += pill(0, -225, 'VERSI BARU', 32, OUT, PAPER, -3, pop(t, T_NEW))
        u = t - T_BIG
        melt = smooth((t - T_MELT) / 0.7)
        if u < 0:
            a = smooth((u + 0.35) / 0.35)                      # ancang-ancang: saling menjauh dulu
            e1x, t1x, st = -190 - 25 * a, 200 + 25 * a, 1.0
        else:
            e = clamp(arc_in(u, 0.28, 0.04))
            e1x, t1x = -215 + 165 * e, 225 - 175 * e
            st = smear_k(u)
        if melt < 1:
            op = 1 - melt
            shake = 6 * math.sin(t * 40) * (1 if 0 < u < 2.2 else 0)
            s += f'<g opacity="{op:.2f}" transform="translate({e1x + shake:.1f},20) scale({st:.3f},{1/st:.3f})">' + earth(120, 0.0, 'panic' if u > 0 else 'happy') + '</g>'
            s += f'<g opacity="{op:.2f}" transform="translate({t1x - shake:.1f},-10) scale({st:.3f},{1/st:.3f})">' + theia(95, 'panic' if u > 0 else 'happy') + '</g>'
            if u > 0.25:
                s += burst(0, 5, 150, 210, arc_in(u - 0.25, 0.15, 0.1) * (1 - smooth((u - 1.0) / 0.4)), 14, LOOK['sun'], 12)
        if melt > 0:
            kc = arc_in(t - T_MELT, 0.3, 0.1)
            spin = -14 + 4 * math.sin((t - T_MELT) * 2.2)
            cl = f'<g transform="scale({kc:.3f}) rotate({spin:.1f})">'
            cl += '<ellipse cx="10" cy="14" rx="270" ry="135" fill="url(#ht)" opacity="0.4"/>'
            cl += f'<ellipse rx="270" ry="135" fill="{LOOK["sun_sh"]}" stroke="{OUT}" stroke-width="6"/>'
            for i in range(9):
                a = math.radians(i * 40)
                cl += f'<circle cx="{math.cos(a)*185:.1f}" cy="{math.sin(a)*85:.1f}" r="{38 + 10*(i % 3)}" fill="{LOOK["sun"] if i % 2 else LOOK["earth"]}" stroke="{OUT}" stroke-width="5"/>'
            cl += f'<ellipse rx="110" ry="55" fill="{LOOK["sun_lt"]}" stroke="{OUT}" stroke-width="5"/></g>'
            s += f'<g opacity="{melt:.2f}">{cl}</g>'
            s += pill(0, 250, 'AWAN BATUAN PANAS', 32, RED, PAPER, -3, pop(t, T_CLOUD))
        s += '</g>'
    elif k == 4:
        # THE ONE MOMENT: sisa Theia "masih terkubur" di dalam Bumi
        u = t - TM
        kk = pop(bt, 0.1)
        if -0.35 <= u < 0: kk *= 1 - 0.06 * smooth((u + 0.35) / 0.35)      # ancang-ancang
        elif u >= 0: kk *= 0.94 + 0.06 * clamp(arc_in(u, 0.15, 0.1))
        s += f'<g transform="scale({kk:.3f})">'
        s += '<circle cx="14" cy="34" r="215" fill="url(#ht)" opacity="0.35"/>'
        s += f'<g transform="translate(0,20)">' + cutaway(215, smooth((t - T_OPEN) / 0.5), 'panic' if u > 0.2 else 'happy')
        if u >= 0:
            for i, (bx, by, br) in enumerate([(95, -120, 34), (150, -55, 26)]):
                v = u - 0.12 * i
                if v > 0:
                    st = smear_k(v)
                    s += (f'<g transform="translate({bx},{by}) scale({arc_in(v)/st:.3f},{arc_in(v)*st:.3f})">'
                          f'<path d="M{-br} 0 Q{-br} {-br} 0 {-br} Q{br} {-br*1.1:.1f} {br} 0 Q{br*0.9:.1f} {br} 0 {br} Q{-br} {br*0.9:.1f} {-br} 0 Z" '
                          f'fill="{RED}" stroke="{OUT}" stroke-width="5"/></g>')
            s += burst(120, -90, 95, 140, arc_in(u - 0.05, 0.18, 0.08), 14, RED, 10)
        s += '</g>'
        s += pill(-215, -205, 'STUDI 2023', 30, OUT, PAPER, -6, pop(t, T_STUDY))
        la = smooth((u - 0.6) / 0.3)
        if la > 0:
            s += f'<g opacity="{la:.2f}" transform="translate(40,{292 + (1-la)*20:.1f}) rotate(-3)">' + R.txt(0, 0, 'masih di sini!', 64, 'Crimson Text', RED, weight='600', style='italic', anchor='middle') + '</g>'
        s += '</g>'
    else:
        s += closing(t, 'TIM TABRAKAN RAKSASA', 'TIM TEORI LAIN', T_A, T_B, T_LIKE, T_SHARE, T_KOMEN, T_FOLLOW)
    if k in (1, 2, 3, 4):
        s = f'<g transform="scale(1.22)">{s}</g>'
    return s
# ---------- subtitles ----------
def wrap(text, maxc=30):
    words, lines, cur = text.split(' '), [], ''
    for w in words:
        plain = re.sub(r'[\[\]]', '', cur + ' ' + w).strip()
        if len(plain) > maxc and cur:
            lines.append(cur.strip()); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    lines.append(cur)
    out, open_ = [], False
    for ln in lines:
        if open_: ln = '[' + ln
        open_ = ln.count('[') - ln.count(']') > 0
        if open_: ln = ln + ']'
        out.append(ln)
    return out

def subtitle(t):
    cur = None
    for i, (a, b) in enumerate(TIMES):
        if a - 0.05 <= t < b + 0.3: cur = i
    if cur is None: return ''
    a, b = TIMES[cur]
    ap = smooth((t - a + 0.05) / 0.18)
    lines = wrap(CHUNKS[cur][1])
    y0 = 1125 - (len(lines) - 1) * 62
    s = f'<g opacity="{ap:.2f}" transform="translate(0,{(1-ap)*14:.1f})">'
    for j, ln in enumerate(lines):
        spans = ''
        for part in re.split(r'(\[[^\]]*\])', ln):
            if not part: continue
            spans += f'<tspan fill="{RED}">{part[1:-1]}</tspan>' if part.startswith('[') else part
        s += (f'<text x="540" y="{y0 + j*62}" font-family="DM Sans" font-size="50" font-weight="700" text-anchor="middle" '
              f'fill="{OUT}" stroke="{BG}" stroke-width="12" paint-order="stroke" stroke-linejoin="round" xml:space="preserve">{spans}</text>')
    return s + '</g>'

# ---------- frame ----------
def defs():
    return (f'<defs><pattern id="ht" width="13" height="13" patternUnits="userSpaceOnUse">'
            f'<circle cx="6.5" cy="6.5" r="2.7" fill="{OUT}"/></pattern></defs>')

def titles(k, bt, alpha_scale, enter=True, ex=0.0, dim=1.0):
    sec = SECTIONS[k]
    if enter:
        e1, e2 = smooth(bt / 0.45), smooth((bt - 0.25) / 0.5)
    else:
        e1 = e2 = 1.0
    a1 = e1 * (1 - ex) * alpha_scale; a2 = e2 * (1 - ex) * alpha_scale
    s = f'<g opacity="{a1*dim:.3f}" transform="translate(0,{(1-e1)*28 - ex*24:.1f})">' + R.txt(70, 310, sec['l1'], 92, 'DM Sans', OUT) + '</g>'
    s += f'<g opacity="{a2*dim:.3f}" transform="translate(0,{(1-e2)*28 - ex*24:.1f})">' + R.txt(66, 428, sec['l2'], 120, 'Crimson Text', RED, weight='600', style='italic') + '</g>'
    return s

def idle(t):
    fl = 6 * math.sin(2 * math.pi * t / per(2.6)); rot = 0.8 * math.sin(2 * math.pi * t / per(3.4))
    return fl, rot

def character_layer(t):
    scl = 1.15
    bob = 5 * math.sin(2 * math.pi * t / per(1.7))
    breath = 1 + 0.006 * math.sin(2 * math.pi * t / per(1.7))
    tx = W - 600 * scl - 10; ty = H - 760 * scl + 30 + bob
    return f'<g transform="translate({tx:.1f},{ty:.1f}) scale({scl*breath:.4f},{scl/breath:.4f})">' + C.character(t) + '</g>'

def frame(t):
    t = math.floor(t * DRAW_FPS + 1e-6) / DRAW_FPS          # 6. on twos
    t = t % T_END
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + defs()
    s += f'<rect width="{W}" height="{H}" fill="{BG}"/>'
    looping = t >= TL
    k = 0 if t >= T_END - 0.3 else max(i for i in range(len(SECTIONS)) if SEC_START[i] <= min(t, TL - 1e-6))
    sec = SECTIONS[k]
    # camera: punch-in pada THE ONE MOMENT (ancang-ancang mundur sedikit dulu)
    u = t - TM
    if -0.35 <= u < 0: cam = 1 - 0.02 * smooth((u + 0.35) / 0.35)
    elif 0 <= u < 1.2: cam = 0.98 + 0.07 * arc_in(u, 0.12, 0.25) * (1 - smooth((u - 0.7) / 0.5)) + 0.02 * smooth(u / 0.12)
    else: cam = 1.0
    if 0 <= u < 1.2: cam = max(cam, 1.0)
    s += f'<g transform="translate(540,800) scale({cam:.4f}) translate(-540,-800)">'
    # header (tenang, tidak bersaing)
    s += R.txt(70, 110, f'// {sec["label"]}', 28, 'Anonymous Pro', MUTED, weight='700')
    s += R.txt(1010, 110, f'0{k+1}/0{len(SECTIONS)}', 28, 'Anonymous Pro', RED, weight='700', anchor='end')
    s += f'<rect x="70" y="132" width="940" height="4" fill="{OUT}" opacity="0.12"/>'
    prog = t / TL if not looping else 1 - smooth((t - TL) / (T_END - TL))   # 7. progress kembali ke 0 di frame terakhir
    s += f'<rect x="70" y="132" width="{940*prog:.1f}" height="4" fill="{RED}"/>'
    brand = f'WHAT IF! #{EPISODE}' if EPISODE else 'WHAT IF!'
    s += R.txt(70, 190, brand, 30, 'Archivo Black', OUT, extra='opacity="0.85"') + R.txt(78 + len(brand) * 18.5, 190, '· bagaimana jika', 28, 'Crimson Text', MUTED, weight='600', style='italic')
    fl, rot = idle(t)
    mom = MOMENT_W(t)
    if not looping:
        bt = t - SEC_START[k]; slen = SEC_END[k] - SEC_START[k]
        last = k == len(SECTIONS) - 1
        ex = 0.0 if last else smooth((bt - (slen - 0.3)) / 0.3)
        antx = 0.0 if last else smooth((bt - (slen - 0.45)) / 0.15) * (1 - ex)      # ancang-ancang sebelum keluar
        # 3. mata: judul dibaca dulu, lalu meredup supaya mata pindah ke kolase; saat MOMENT hampir hilang
        dim = 1 - 0.45 * smooth((bt - 1.8) / 0.5) - 0.35 * mom
        s += titles(k, bt, 1.0, enter=(k != 0), ex=ex, dim=dim)
        st = smear_k(bt - 0.15) if k else 1.0
        sc = 0.74 * (1 + 0.035 * antx) * (1 - 0.15 * ex)
        s += (f'<g opacity="{1-ex:.3f}" transform="translate(540,{690+fl-ex*30:.1f}) rotate({rot:.2f}) scale({sc/math.sqrt(st):.4f},{sc*st:.4f})">'
              + collage(k, t) + '</g>')
    else:
        # 7. PERFECT LOOP: CTA ancang-ancang -> keluar, frame pembuka masuk dan mengendap tepat di T_END
        v = t - TL
        out_k = (1 + 0.05 * smooth(v / 0.1)) * (1 - smooth((v - 0.1) / 0.16))
        if out_k > 0.001:
            s += titles(5, 99, 1.0, enter=False, ex=smooth(v / 0.26))
            s += (f'<g transform="translate(540,{690+fl:.1f}) rotate({rot:.2f}) scale({0.74*out_k:.4f})">' + collage(5, TL - 0.001) + '</g>')
        w_in = (t - (T_END - 0.32)) / 0.32
        if w_in > 0:
            a = smooth(w_in)
            s += titles(0, 99, a, enter=False)
            kin = eob(w_in, 1.3)
            s += (f'<g transform="translate(540,{690+fl:.1f}) rotate({rot:.2f}) scale({0.74*kin:.4f})">' + collage(0, 0.0) + '</g>')
    s += subtitle(t)
    # 6. smear lengan: bayangan pose sebelumnya di belakang karakter saat lengan dilepas
    if arm_release(t):
        for back, op in ((2, 0.18), (1, 0.32)):
            s += f'<g opacity="{op}">' + character_layer(t - back / DRAW_FPS) + '</g>'
    s += character_layer(t)
    s += '</g>'
    return s + '</svg>'

def render_part(i, n, outdir):
    total = int(round(T_END * DRAW_FPS))
    a, b = total * i // n, total * (i + 1) // n
    tmp = os.path.join(outdir, f'part{i:02d}.tmp.mp4'); final = os.path.join(outdir, f'part{i:02d}.mp4')
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(DRAW_FPS), '-c:v', 'png', '-i', '-',
                           '-vf', f'fps={FPS}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp],
                          stdin=subprocess.PIPE)
    for f in range(a, b):
        png = subprocess.run(['rsvg-convert', '-f', 'png'], input=frame(f / DRAW_FPS).encode(), capture_output=True, check=True).stdout
        ff.stdin.write(png)
    ff.stdin.close()
    if ff.wait() == 0: os.replace(tmp, final)

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        t, path = float(sys.argv[2]), sys.argv[3]
        open(path + '.svg', 'w').write(frame(t))
        subprocess.run(['rsvg-convert', '-o', path, path + '.svg'], check=True)
    elif sys.argv[1] == 'times':
        for c, tt in zip(CHUNKS, TIMES): print(f'{tt[0]:6.2f}-{tt[1]:6.2f} s{c[0]} {c[1]}')
        print('SEC_START', [round(x, 2) for x in SEC_START], 'DUR', round(DUR, 2), 'T_END', T_END)
    elif sys.argv[1] == 'loopcheck':
        a, b = frame(0.0), frame(T_END - 1e-9 + 1 / DRAW_FPS)
        print('frame awal == frame setelah terakhir:', a == b)
    else:
        render_part(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
