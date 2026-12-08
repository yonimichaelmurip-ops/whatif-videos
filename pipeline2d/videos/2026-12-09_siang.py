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
AUDIO = os.environ.get('WHATIF_AUDIO', os.path.join(HERE, '..', '..', 'audio', '2026-12-09_siang.mp3'))
W, H, FPS, DRAW_FPS = 1080, 1920, 30, 15     # on twos: 15 gambar unik per detik, tiap gambar tampil 2 frame
T_END = 796 / 15                                  # = round((durasi audio + 0.47) * 15) / 15 ; 0.47 dtk untuk kembali ke frame pertama
TL = T_END - 0.6                              # mulai fase loop
EPISODE = 26                                  # nomor episode seri: (Hari ke- kolom A) * 3 + slot (pagi 1, siang 2, malam 3)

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
TM = 39.08                       # 5. THE ONE MOMENT: T-rex "mendengkur" (ancang-ancang di "lebih mirip")
CUP0 = 23.6                      # momen kopi di bagian tenang "bunyinya seperti dengungan berat ..."
WINK0 = 49.6
LEFT = [('wave', 0.25, 0.95, 2.0, 2.5), ('point', 7.0, 7.7, 9.0, 9.5), ('point', 31.2, 31.9, 33.6, 34.1),
        ('point', TM - 0.05, TM + 0.45, TM + 1.6, TM + 2.1),
        ('point', 44.91, 45.61, T_END - 1.0, T_END - 0.5)]
RIGHT = [('thumb', 13.74, 14.44, 15.8, 16.3), ('cup', CUP0, CUP0 + 0.75, CUP0 + 3.0, CUP0 + 3.5),
         ('thumb', 46.99, 47.69, T_END - 0.95, T_END - 0.45)]
BLINKS = [1.6, 4.6, 8.0, 11.2, 15.0, 18.6, 21.5, 28.0, 30.2, 33.0, 36.5, 41.6, 43.5, 48.2]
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
    (0, 'Bagaimana jika [T-rex] ternyata [tidak pernah meraung]?'),
    (0, 'Raungan di film yang kamu kenal itu ternyata [buatan].'),
    (1, 'Suara T-rex di [Jurassic Park]'),
    (1, 'dibuat dari campuran suara [anak gajah],'),
    (1, '[harimau], dan [buaya].'),
    (2, 'Suara aslinya?'),
    (2, '[Tidak ada yang tahu] pasti,'),
    (2, 'karena suara [tidak bisa jadi fosil].'),
    (3, 'Sebuah studi tahun [2016]'),
    (3, 'menduga sebagian dinosaurus bersuara dengan [mulut tertutup].'),
    (3, 'Bunyinya seperti [dengungan berat],'),
    (3, 'mirip [burung merpati],'),
    (3, 'tapi jauh [lebih dalam].'),
    (4, 'Nah,'),
    (4, 'ini yang paling bikin [penasaran].'),
    (4, 'Dinosaurus [Parasaurolophus]'),
    (4, 'punya [jambul berongga] yang diduga bisa menggema seperti [terompet].'),
    (4, 'Jadi bisa saja'),
    (4, 'T-rex lebih mirip [mendengkur]'),
    (4, 'daripada [meraung].'),
    (5, 'Kamu tim [T-rex meraung],'),
    (5, 'atau tim [T-rex mendengkur]?'),
    (5, 'Suka misteri seperti ini?'),
    (5, '[Like],'),
    (5, '[share] ke temanmu,'),
    (5, 'tulis jawabanmu di [komentar],'),
    (5, 'dan [follow WHAT IF!]'),
    (5, 'biar nggak ketinggalan misteri berikutnya.'),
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

# Waktu di bawah = hasil silencedetect audio slot ini; contoh 3 Des malam memakai waktu hasil align() yang sudah dikoreksi manual. Untuk video baru:
#   TIMES = align([re.sub(r'[\[\]]', '', c[1]) for c in CHUNKS])  lalu `python3 directed.py times` dan koreksi bila perlu.
TIMES = [(0.27, 2.90), (3.45, 6.32), (6.94, 8.33), (8.50, 10.46), (10.75, 11.93), (12.67, 13.49), (13.74, 14.88),
         (15.45, 17.15), (17.98, 19.72), (19.92, 22.81), (23.56, 24.95), (25.37, 26.46), (26.70, 27.87), (28.64, 28.92),
         (29.22, 30.47), (31.22, 32.80), (32.97, 36.24), (37.04, 37.99), (38.29, 39.59), (39.75, 40.61), (41.33, 42.63),
         (42.93, 44.15), (44.91, 46.10), (46.52, 46.85), (46.99, 47.75), (48.10, 49.33), (49.54, 50.42), (50.63, 52.37)]
SECTIONS = [
    dict(label='01 — raungan t-rex', l1='T-rex tidak', l2='meraung?'),
    dict(label='02 — suara film', l1='Raungan film =', l2='3 hewan!'),
    dict(label='03 — tanpa fosil', l1='Suara aslinya?', l2='Tanpa fosil.'),
    dict(label='04 — mulut tertutup', l1='Mulut tertutup,', l2='berdengung.'),
    dict(label='05 — jambul terompet', l1='Jambul jadi', l2='terompet!'),
    dict(label='06 — giliranmu', l1='Meraung atau', l2='mendengkur?'),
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

def W_(i, word, after=False):
    """perkiraan waktu sebuah kata di dalam potongan i (proporsional jumlah huruf)"""
    txt = re.sub(r'[\[\]]', '', CHUNKS[i][1]); p = txt.find(word)
    assert p >= 0, (i, word)
    if after: p += len(word)
    a, b = TIMES[i]
    return a + (b - a) * p / len(txt)

def CI(word):
    """indeks potongan pertama yang memuat kata"""
    return next(i for i, c in enumerate(CHUNKS) if word in re.sub(r'[\[\]]', '', c[1]))

def sun(r, mood='happy', rays=1.0, spots=0.0, t=0.0, sq=1.0):
    s = f'<circle cx="{r*0.08:.1f}" cy="{r*0.08:.1f}" r="{r*1.3:.1f}" fill="url(#ht)" opacity="0.35"/>'
    if rays > 0:
        for i in range(12):
            a = math.radians(i * 30 + 8)
            b1, b2 = math.radians(i * 30 + 1), math.radians(i * 30 + 15)
            L = r * (1.05 + 0.33 * rays)
            s += (f'<path d="M{r*0.95*math.cos(b1):.1f} {r*0.95*math.sin(b1):.1f} L{L*math.cos(a):.1f} {L*math.sin(a):.1f} '
                  f'L{r*0.95*math.cos(b2):.1f} {r*0.95*math.sin(b2):.1f} Z" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>')
    s += f'<g transform="scale({1/sq:.3f},{sq:.3f})">'
    s += f'<circle r="{r:.1f}" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="6"/>'
    s += f'<path d="M{r*0.35:.1f} {-r*0.86:.1f} A{r:.1f} {r:.1f} 0 0 1 {r*0.35:.1f} {r*0.86:.1f} A{r*1.15:.1f} {r*1.15:.1f} 0 0 0 {r*0.35:.1f} {-r*0.86:.1f} Z" fill="{LOOK["sun_sh"]}"/>'
    s += f'<path d="M{-r*0.62:.1f} {-r*0.5:.1f} Q{-r*0.5:.1f} {-r*0.72:.1f} {-r*0.25:.1f} {-r*0.78:.1f}" stroke="#fff" stroke-width="{max(4, r*0.06):.1f}" fill="none" stroke-linecap="round" opacity="0.55"/>'
    if spots > 0:
        for j, (cx, cy, rr) in enumerate([(-0.5, 0.42, 0.11), (0.42, -0.45, 0.09), (0.55, 0.32, 0.12), (-0.62, -0.1, 0.07), (0.05, 0.62, 0.08)]):
            kk = clamp(spots * 5 - j)
            if kk > 0:
                s += f'<circle cx="{cx*r:.1f}" cy="{cy*r:.1f}" r="{rr*r*kk:.1f}" fill="{LOOK["earth"]}" stroke="{OUT}" stroke-width="4"/>'
    s += '</g>'
    if mood == 'sleep':
        for sx in (-1, 1):
            x0 = sx * r * 0.3
            s += f'<path d="M{x0 - r*0.13:.1f} {-r*0.05:.1f} Q{x0:.1f} {r*0.08:.1f} {x0 + r*0.13:.1f} {-r*0.05:.1f}" stroke="{OUT}" stroke-width="{max(4, r*0.04):.1f}" fill="none" stroke-linecap="round"/>'
        s += f'<ellipse cx="0" cy="{r*0.3:.1f}" rx="{r*0.07:.1f}" ry="{r*0.09:.1f}" fill="#5a1a14" stroke="{OUT}" stroke-width="4"/>'
    elif mood:
        s += face(0, r * 0.05, r * 1.15, mood)
    return s

def zzz(x, y, t, t0):
    s = ''
    for j in range(3):
        u = t - (t0 + 0.25 * j)
        if u > 0:
            k = arc_in(u)
            s += (f'<g transform="translate({x + 40*j:.1f},{y - 50*j - 6*min(u, 3):.1f}) rotate(-10) scale({k*(0.8+0.2*j):.3f})">'
                  + R.txt(0, 0, 'Z', 54, 'Archivo Black', OUT, anchor='middle') + '</g>')
    return s

def phone(t, bars, mood='happy', shake=0.0):
    sx = shake * math.sin(t * 60)
    s = f'<g transform="translate({sx:.1f},0) rotate({shake*0.6*math.sin(t*45):.2f})">'
    s += '<rect x="-98" y="-178" width="210" height="370" rx="34" fill="url(#ht)" opacity="0.5"/>'
    s += f'<rect x="-110" y="-190" width="210" height="370" rx="34" fill="{OUT}"/>'
    s += f'<rect x="-94" y="-160" width="178" height="300" rx="16" fill="{LOOK["sea_lt"]}"/>'
    for j in range(4):
        on = bars > j
        h = 14 + 12 * j
        s += f'<rect x="{-70 + 22*j}" y="{-115 - h}" width="15" height="{h}" rx="3" fill="{OUT if on else MUTED}" opacity="{1 if on else 0.35}"/>'
    s += face(-5, 10, 120, mood)
    return s + '</g>'

def pole(t, spark):
    s = f'<rect x="-10" y="-150" width="20" height="300" fill="{LOOK["earth"]}" stroke="{OUT}" stroke-width="5"/>'
    s += f'<rect x="-80" y="-150" width="160" height="18" fill="{LOOK["earth"]}" stroke="{OUT}" stroke-width="5"/>'
    s += f'<path d="M-300 -110 Q-190 -60 -70 -132 M70 -132 Q190 -60 300 -110" stroke="{OUT}" stroke-width="5" fill="none"/>'
    if spark > 0:
        for j, (x, y) in enumerate([(-70, -150), (70, -150), (-190, -88)]):
            kk = clamp(spark * 3 - j)
            if kk > 0:
                fl = 1 + 0.25 * math.sin(t * 30 + j * 2)
                s += burst(x, y, 16, 46 * fl, arc_in(kk * 0.25), 8, RED if j == 0 else LOOK['sun'], 8)
    return s

def aurora(t, k, w=300, y0=-40):
    if k <= 0: return ''
    s = ''
    for j, col in enumerate([LOOK['sage'], LOOK['sea_lt'], LOOK['sun_lt']]):
        pts = []
        for i in range(13):
            x = -w + i * (2 * w / 12)
            y = y0 + j * 34 + 26 * math.sin(i * 0.8 + t * 1.6 + j)
            pts.append((x, y))
        d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)
        d2 = ' L'.join(f'{x:.1f} {y - 70*k:.1f}' for x, y in reversed(pts))
        s += f'<path d="{d} L{d2} Z" fill="{col}" opacity="{0.85*k:.2f}" stroke="{OUT}" stroke-width="3"/>'
    return s

def satellite(sc=1.0):
    s = f'<g transform="scale({sc:.3f}) rotate(-20)">'
    s += f'<rect x="-120" y="-24" width="80" height="48" fill="{LOOK["sea_mid"]}" stroke="{OUT}" stroke-width="5"/>'
    s += f'<rect x="40" y="-24" width="80" height="48" fill="{LOOK["sea_mid"]}" stroke="{OUT}" stroke-width="5"/>'
    s += f'<path d="M-100 -24 V24 M-80 -24 V24 M-60 -24 V24 M60 -24 V24 M80 -24 V24 M100 -24 V24" stroke="{OUT}" stroke-width="2.5"/>'
    s += f'<rect x="-40" y="-36" width="80" height="72" rx="10" fill="{PAPER}" stroke="{OUT}" stroke-width="5"/>'
    s += f'<circle cx="0" cy="0" r="14" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="4"/>'
    return s + '</g>'

def gpspin(sc=1.0, col=None):
    col = col or RED
    return (f'<g transform="scale({sc:.3f})"><path d="M0 70 C-20 30 -60 0 -60 -30 A60 60 0 0 1 60 -30 C60 0 20 30 0 70 Z" fill="{col}" stroke="{OUT}" stroke-width="6"/>'
            f'<circle cx="0" cy="-30" r="22" fill="{PAPER}" stroke="{OUT}" stroke-width="5"/></g>')

def tower():
    s = f'<path d="M-70 150 L-22 -130 L22 -130 L70 150" fill="none" stroke="{OUT}" stroke-width="8" stroke-linejoin="round"/>'
    s += f'<path d="M-60 90 L40 30 M60 90 L-40 30 M-45 20 L30 -40 M45 20 L-30 -40 M-30 -50 L18 -110 M30 -50 L-18 -110" stroke="{OUT}" stroke-width="5"/>'
    s += f'<path d="M-110 -90 H110 M-80 -40 H80" stroke="{OUT}" stroke-width="8" stroke-linecap="round"/>'
    s += f'<path d="M-110 -90 Q-220 -40 -330 -80 M110 -90 Q220 -40 330 -80" stroke="{OUT}" stroke-width="4" fill="none"/>'
    return s

def mapcard(t, off):
    s = f'<rect x="-150" y="-120" width="300" height="240" rx="16" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
    s += f'<path d="M-150 -20 H150 M-40 -120 V120 M60 -120 V120" stroke="{LOOK["sun_lt"]}" stroke-width="22"/>'
    s += f'<path d="M-150 -20 H150 M-40 -120 V120 M60 -120 V120" stroke="{OUT}" stroke-width="2" stroke-dasharray="10 10" opacity="0.4"/>'
    x = -40 + 150 * off; y = -20 - 70 * off + 12 * math.sin(t * 9) * off
    s += f'<g transform="translate({x:.1f},{y - 40:.1f})">' + gpspin(0.55) + '</g>'
    return s

def trafo(t, spark):
    s = f'<rect x="-70" y="-80" width="140" height="160" rx="12" fill="{MUTED}" stroke="{OUT}" stroke-width="6"/>'
    s += f'<path d="M-70 -40 H70 M-70 0 H70 M-70 40 H70" stroke="{OUT}" stroke-width="4"/>'
    s += f'<path d="M-12 -60 L8 -60 L-4 -20 L14 -20 L-16 40 L-6 0 L-22 0 Z" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'
    if spark > 0:
        s += burst(0, -90, 20, 60 * (1 + 0.2 * math.sin(t * 30)), arc_in(spark * 0.3), 9, RED, 8)
    return s

def city(t, dark):
    s = '<rect x="-262" y="-122" width="540" height="260" rx="14" fill="url(#ht)" opacity="0.5"/>'
    s += f'<rect x="-270" y="-130" width="540" height="260" rx="14" fill="{LOOK["sea"]}" stroke="{OUT}" stroke-width="6"/>'
    for j, (x, w, h) in enumerate([(-240, 90, 170), (-140, 70, 120), (-60, 110, 200), (60, 80, 140), (150, 100, 180)]):
        s += f'<rect x="{x}" y="{128 - h}" width="{w}" height="{h}" fill="{LOOK["sea_sh"]}" stroke="{OUT}" stroke-width="4"/>'
        for r in range(int(h // 40)):
            for c in range(int(w // 35)):
                lit = clamp(1 - dark * 6 + ((j * 7 + r * 3 + c * 5) % 6) / 1.0) if dark > 0 else 1
                col = LOOK['sun_lt'] if lit > 0.5 else LOOK['sea_sh']
                s += f'<rect x="{x + 12 + c*35}" y="{128 - h + 14 + r*40}" width="18" height="20" fill="{col}"/>'
    return s

def nightsky(t, au):
    s = '<rect x="-292" y="-202" width="600" height="420" rx="18" fill="url(#ht)" opacity="0.5"/>'
    s += f'<rect x="-300" y="-210" width="600" height="420" rx="18" fill="{LOOK["sea"]}" stroke="{OUT}" stroke-width="6"/>'
    for j in range(14):
        x = -270 + (j * 83) % 540; y = -185 + (j * 47) % 200
        tw = 0.6 + 0.4 * math.sin(t * 3 + j)
        s += f'<circle cx="{x}" cy="{y}" r="{3 + (j % 3)}" fill="{PAPER}" opacity="{tw:.2f}"/>'
    s += f'<clipPath id="sky"><rect x="-297" y="-207" width="594" height="414" rx="16"/></clipPath><g clip-path="url(#sky)">'
    s += aurora(t, au, 330, -60)
    # pulau-pulau Indonesia
    for x, w in [(-240, 110), (-110, 150), (60, 90), (170, 120)]:
        s += f'<ellipse cx="{x + w/2}" cy="200" rx="{w/2}" ry="44" fill="{LOOK["sage"]}" stroke="{OUT}" stroke-width="5"/>'
    s += f'<rect x="-300" y="185" width="600" height="40" fill="{LOOK["sea_mid"]}"/>'
    s += '</g>'
    return s

def ring_ellipse(rx, ry, k, col=None, back=False):
    """cincin puing di sekitar Bumi (setengah belakang / depan)"""
    if k <= 0: return ''
    col = col or LOOK['sun_lt']
    d = (f'M{-rx*k:.1f} 0 A{rx*k:.1f} {ry*k:.1f} 0 0 1 {rx*k:.1f} 0' if back else
         f'M{-rx*k:.1f} 0 A{rx*k:.1f} {ry*k:.1f} 0 0 0 {rx*k:.1f} 0')
    return (f'<path d="{d}" stroke="{OUT}" stroke-width="30" fill="none" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="{col}" stroke-width="20" fill="none" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="{MUTED}" stroke-width="3" fill="none" stroke-dasharray="6 16"/>')

def rock(r, rot=0.0):
    return (f'<g transform="rotate({rot:.1f})"><path d="M{-r:.1f} {-r*0.2:.1f} L{-r*0.4:.1f} {-r:.1f} L{r*0.7:.1f} {-r*0.6:.1f} '
            f'L{r:.1f} {r*0.3:.1f} L{r*0.2:.1f} {r:.1f} L{-r*0.8:.1f} {r*0.6:.1f} Z" fill="{PAPER}" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
            f'<circle cx="{r*0.15:.1f}" cy="{-r*0.1:.1f}" r="{r*0.22:.1f}" fill="{BG}" stroke="{OUT}" stroke-width="3"/></g>')

def calendar(k, txt_big, txt_small, col=None):
    if k <= 0: return ''
    col = col or RED
    return (f'<g transform="scale({k:.3f})"><rect x="-82" y="-82" width="176" height="176" rx="16" fill="url(#ht)" opacity="0.5"/>'
            f'<rect x="-90" y="-90" width="180" height="180" rx="16" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
            f'<rect x="-90" y="-90" width="180" height="52" rx="16" fill="{col}" stroke="{OUT}" stroke-width="6"/>'
            f'<path d="M-50 -104 V-74 M50 -104 V-74" stroke="{OUT}" stroke-width="10" stroke-linecap="round"/>'
            + R.txt(0, 40, txt_big, 86, 'Archivo Black', OUT, anchor='middle') + R.txt(0, 78, txt_small, 24, 'Archivo Black', col, anchor='middle') + '</g>')

def thick(d, col, w=30):
    return (f'<path d="{d}" stroke="{OUT}" stroke-width="{w+12}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')

def trex(jaw=0.0, eyes='open', throat=0.0, col=None):
    """T-rex kartun menghadap kanan; jaw 0..1 = mulut terbuka"""
    col = col or LOOK['sage']; sh = LOOK['sage_sh']
    g = '<ellipse cx="-20" cy="60" rx="170" ry="95" fill="url(#ht)" opacity="0.4"/>'
    g += thick('M-80 100 L-90 175 L-60 178', col, 30) + thick('M0 100 L5 175 L35 178', col, 30)
    g += f'<path d="M-140 10 Q-250 -10 -310 -70 Q-250 60 -130 95 Z" fill="{col}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    g += f'<ellipse cx="-40" cy="45" rx="125" ry="82" fill="{col}" stroke="{OUT}" stroke-width="6"/>'
    g += f'<path d="M-90 60 Q-40 95 20 70" stroke="{sh}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    g += f'<path d="M30 -10 L70 -70 L120 -40 L80 40 Z" fill="{col}"/>'
    if throat > 0:
        g += f'<ellipse cx="95" cy="-5" rx="{46*throat:.1f}" ry="{36*throat:.1f}" fill="{LOOK["sun_lt"]}" stroke="{OUT}" stroke-width="5"/>'
    g += thick('M60 40 L92 58 L100 46', col, 14)
    # rahang bawah (berputar saat membuka)
    a = 28 * jaw
    g += f'<g transform="rotate({a:.1f} 70 -50)">'
    if jaw > 0.05:
        g += f'<path d="M80 -50 L94 -36 L108 -50 L122 -36 L136 -50 L150 -36 L164 -50 L178 -36 L190 -50" fill="{PAPER}" stroke="{OUT}" stroke-width="3" stroke-linejoin="round"/>'
    g += f'<path d="M60 -50 H190 Q205 -50 200 -32 Q190 -12 90 -14 Q60 -16 60 -50 Z" fill="{col}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/></g>'
    if jaw > 0.05:
        g += f'<path d="M70 -50 L215 -50 L205 -30 L80 -36 Z" fill="#5a1a14" opacity="{min(1, jaw*2):.2f}" transform="rotate({a*0.4:.1f} 70 -50)"/>'
    # kepala atas
    g += f'<path d="M50 -60 Q50 -140 140 -138 Q230 -136 232 -80 Q234 -52 210 -50 H60 Q50 -50 50 -60 Z" fill="{col}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    if jaw > 0.05:
        g += f'<path d="M90 -52 L100 -38 L112 -52 L124 -38 L136 -52 L148 -38 L160 -52 L172 -38 L184 -52 L196 -38 L206 -52" fill="{PAPER}" stroke="{OUT}" stroke-width="3" stroke-linejoin="round"/>'
    g += f'<circle cx="215" cy="-100" r="5" fill="{OUT}"/>'
    if eyes == 'sleep':
        g += f'<path d="M118 -100 Q134 -88 150 -100" stroke="{OUT}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    else:
        big = eyes == 'panic'
        g += f'<circle cx="135" cy="-102" r="{20 if big else 16}" fill="#fff" stroke="{OUT}" stroke-width="5"/><circle cx="{139 if not big else 135}" cy="-102" r="{7 if big else 8}" fill="{OUT}"/>'
        g += f'<path d="M112 -130 L156 {-124 if big else -118}" stroke="{OUT}" stroke-width="7" stroke-linecap="round"/>'
    return g

def soundwaves(x, y, k, n=3, col=None, ang=0, r0=40, step=34, wavy=False, t=0.0):
    if k <= 0: return ''
    col = col or OUT
    s = f'<g transform="translate({x},{y}) rotate({ang})">'
    for j in range(n):
        kk = clamp(k * n - j)
        if kk <= 0: continue
        r = r0 + step * j
        if wavy:
            pts = []
            for i in range(9):
                aa = math.radians(-40 + 80 * i / 8)
                rr = r + 6 * math.sin(i * 1.6 + t * 10 + j)
                pts.append((rr * math.cos(aa), rr * math.sin(aa)))
            d = 'M' + ' L'.join(f'{px:.1f} {py:.1f}' for px, py in pts)
        else:
            a1, a2 = math.radians(-40), math.radians(40)
            d = f'M{r*math.cos(a1):.1f} {r*math.sin(a1):.1f} A{r} {r} 0 0 1 {r*math.cos(a2):.1f} {r*math.sin(a2):.1f}'
        s += f'<path d="{d}" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round" opacity="{kk:.2f}"/>'
    return s + '</g>'

def mute_badge(k):
    if k <= 0: return ''
    return (f'<g transform="scale({k:.3f})"><circle cx="7" cy="7" r="62" fill="url(#ht)" opacity="0.5"/>'
            f'<circle r="62" fill="{RED}" stroke="{OUT}" stroke-width="6"/>'
            f'<path d="M-34 -14 H-16 L6 -34 V34 L-16 14 H-34 Z" fill="{PAPER}" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M-44 40 L44 -40" stroke="{PAPER}" stroke-width="10" stroke-linecap="round"/></g>')

def clapper(k):
    if k <= 0: return ''
    s = f'<g transform="scale({k:.3f})"><rect x="-102" y="-32" width="210" height="140" rx="10" fill="url(#ht)" opacity="0.5"/>'
    s += f'<rect x="-110" y="-40" width="210" height="140" rx="10" fill="{OUT}"/>'
    s += f'<g transform="rotate(-12 -110 -40)"><rect x="-110" y="-84" width="210" height="40" rx="6" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
    for i in range(5): s += f'<path d="M{-96 + i*42} -84 L{-74 + i*42} -44" stroke="{OUT}" stroke-width="14"/>'
    s += '</g>' + R.txt(-5, 45, 'FILM', 44, 'Archivo Black', PAPER, anchor='middle') + '</g>'
    return s

def elephant(k):
    if k <= 0: return ''
    return (f'<g transform="scale({k:.3f})"><ellipse cx="-50" cy="-5" rx="45" ry="58" fill="{MUTED}" stroke="{OUT}" stroke-width="6"/>'
            f'<ellipse cx="50" cy="-5" rx="45" ry="58" fill="{MUTED}" stroke="{OUT}" stroke-width="6"/>'
            f'<circle r="58" fill="{MUTED}" stroke="{OUT}" stroke-width="6"/>'
            + thick('M0 20 Q0 70 30 80', MUTED, 22) + face(0, -10, 70, 'happy') + '</g>')

def tiger(k):
    if k <= 0: return ''
    s = f'<g transform="scale({k:.3f})"><circle cx="-42" cy="-46" r="20" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="6"/><circle cx="42" cy="-46" r="20" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="6"/>'
    s += f'<circle r="62" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="6"/>'
    s += f'<path d="M-20 -60 L-12 -38 M0 -62 V-40 M20 -60 L12 -38 M-62 0 H-40 M62 0 H40 M-58 20 H-40 M58 20 H40" stroke="{OUT}" stroke-width="7" stroke-linecap="round"/>'
    s += f'<ellipse cx="0" cy="24" rx="30" ry="22" fill="{PAPER}" stroke="{OUT}" stroke-width="4"/>'
    return s + face(0, 0, 70, 'happy') + '</g>'

def croc(k):
    if k <= 0: return ''
    s = f'<g transform="scale({k:.3f})"><path d="M-70 -30 Q-60 -60 -20 -50 L90 -22 Q104 -10 90 4 L-20 30 Q-70 40 -70 -30 Z" fill="{LOOK["sage"]}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    s += f'<path d="M-10 -12 L4 2 L18 -10 L32 4 L46 -6 L60 6 L74 -2" stroke="{OUT}" stroke-width="4" fill="{PAPER}" stroke-linejoin="round"/>'
    s += f'<circle cx="-35" cy="-50" r="17" fill="{LOOK["sage"]}" stroke="{OUT}" stroke-width="5"/><circle cx="-33" cy="-52" r="6" fill="{OUT}"/>'
    return s + '</g>'

def bone(k, rot=0):
    if k <= 0: return ''
    d = 'M-90 -10 H90'
    return (f'<g transform="scale({k:.3f}) rotate({rot})">' + thick(d, PAPER, 26)
            + ''.join(f'<circle cx="{sx*95}" cy="{sy*14}" r="20" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>' for sx in (-1, 1) for sy in (-1, 1))
            + f'<path d="M-90 -10 H90" stroke="{PAPER}" stroke-width="26" stroke-linecap="round"/></g>')

def mic_x(k):
    if k <= 0: return ''
    return (f'<g transform="scale({k:.3f})"><rect x="-30" y="-80" width="60" height="100" rx="30" fill="{MUTED}" stroke="{OUT}" stroke-width="6"/>'
            f'<path d="M-50 0 Q-50 50 0 50 Q50 50 50 0 M0 50 V80 M-30 80 H30" stroke="{OUT}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<circle r="92" cy="0" fill="none" stroke="{RED}" stroke-width="14"/><path d="M-65 65 L65 -65" stroke="{RED}" stroke-width="14" stroke-linecap="round"/></g>')

def pigeon(k):
    if k <= 0: return ''
    s = f'<g transform="scale({k:.3f})"><path d="M-80 10 Q-40 -50 30 -20 Q60 30 0 50 Q-60 60 -80 10 Z" fill="{MUTED}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    s += f'<path d="M-90 20 L-130 0 L-120 40 Z" fill="{MUTED}" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    s += f'<circle cx="40" cy="-40" r="34" fill="{LOOK["sea_lt"]}" stroke="{OUT}" stroke-width="6"/>'
    s += f'<path d="M70 -44 L92 -36 L70 -30 Z" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'
    s += f'<circle cx="48" cy="-46" r="5" fill="{OUT}"/><path d="M-30 -10 Q0 -20 20 10" stroke="{OUT}" stroke-width="4" fill="none"/>'
    s += thick('M-10 50 L-14 78 M14 48 L12 76', LOOK['sun'], 6)
    return s + '</g>'

def parasaur(k, glow=0.0):
    if k <= 0: return ''
    col = LOOK['sea_mid']
    s = f'<g transform="scale({k:.3f})">'
    s += thick('M-40 120 Q-40 20 10 -20', col, 56)
    s += thick('M10 -40 Q-80 -110 -170 -150', LOOK['sun_lt'] if glow < 0.5 else LOOK['sun'], 26)
    s += f'<path d="M-10 -60 Q40 -90 110 -60 Q130 -40 110 -24 Q60 -10 0 -10 Q-30 -20 -10 -60 Z" fill="{col}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    s += f'<circle cx="30" cy="-52" r="11" fill="#fff" stroke="{OUT}" stroke-width="4"/><circle cx="33" cy="-52" r="5" fill="{OUT}"/>'
    s += f'<path d="M60 -22 Q80 -14 105 -26" stroke="{OUT}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return s + '</g>'

def zzz2(x, y, t, t0, col=None):
    col = col or OUT
    s = ''
    for j in range(3):
        u = t - (t0 + 0.25 * j)
        if u > 0:
            k = arc_in(u)
            s += (f'<g transform="translate({x + 44*j:.1f},{y - 48*j - 6*min(u, 3):.1f}) rotate(-10) scale({k*(0.8+0.25*j):.3f})">'
                  + R.txt(0, 0, 'Z', 58, 'Archivo Black', col, anchor='middle') + '</g>')
    return s

T_HOOK = 0.12
T_BUATAN = W_(1, 'buatan')
T_JP = W_(2, 'Jurassic'); T_GAJAH = W_(3, 'gajah'); T_HARI = TIMES[4][0]; T_BUAYA = W_(4, 'buaya')
T_ASLI = TIMES[5][0]; T_TAHU = TIMES[6][0]; T_FOSIL = W_(7, 'fosil')
T_2016 = W_(8, '2016'); T_TUTUP = W_(9, 'mulut'); T_DENG = W_(10, 'dengungan'); T_MERP = W_(11, 'burung'); T_DALAM = W_(12, 'lebih')
T_PEN = W_(14, 'penasaran'); T_PARA = TIMES[15][0] + 0.3; T_JAMBUL = W_(16, 'jambul'); T_TROM = W_(16, 'terompet')
T_MIRIP = W_(18, 'mirip'); T_MERAUNG = W_(19, 'meraung')
T_A, T_B = W_(20, 'meraung'), W_(21, 'mendengkur')
T_LIKE, T_SHARE, T_KOMEN, T_FOLLOW = TIMES[23][0], TIMES[24][0], W_(25, 'komentar'), W_(26, 'follow')

def collage(k, t):
    bt = t - SEC_START[k]
    s = ''
    if k == 0:
        # HOOK: T-rex meraung di frame 0, lalu (0,12 dtk) rahangnya terkatup, gelombang suara lenyap, badge bisu merah masuk
        u = t - T_HOOK
        if u <= 0:
            jaw, st, eyes = 1.0, 1.0, 'open'
        else:
            jaw = 1 - smooth(clamp(u / 0.18)); st = smear_k(u); eyes = 'panic'
        waves = 1.0 if u <= 0 else 1 - smooth(u / 0.25)
        s += f'<g transform="translate(-40,60) scale({1/math.sqrt(st):.3f},{st:.3f})">' + trex(jaw, eyes) + '</g>'
        s += soundwaves(200, 25, waves, 3, OUT, -8, 40, 34)
        s += f'<g transform="translate(230,-150) rotate(8)">' + mute_badge(arc_in(u - 0.05) if u > 0.05 else 0) + '</g>'
        s += pill(-20, 270, 'RAUNGAN FILM = BUATAN', 28, OUT, PAPER, -3, pop(t, T_BUATAN))
    elif k == 1:
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        dclap = 1 - 0.5 * smooth((t - T_GAJAH) / 0.4)
        s += f'<g transform="translate(-160,-50) rotate(-6)" opacity="{dclap:.2f}">' + clapper(1.0) + '</g>'
        s += f'<g opacity="{dclap:.2f}">' + pill(140, -60, 'JURASSIC PARK', 30, RED, PAPER, 4, pop(t, T_JP)) + '</g>'
        for x, f, tt, lab in [(-240, elephant, T_GAJAH, 'GAJAH'), (0, tiger, T_HARI, 'HARIMAU'), (240, croc, T_BUAYA, 'BUAYA')]:
            u = t - tt
            if u > 0:
                st = smear_k(u)
                s += f'<g transform="translate({x},110) scale({1/math.sqrt(st):.3f},{st:.3f})">' + f(arc_in(u) * 1.05) + '</g>'
                s += pill(x, 225, lab, 26, OUT, PAPER, -3 if x < 0 else 3, arc_in(u - 0.2))
        for x in (-120, 120):
            tt = T_HARI if x < 0 else T_BUAYA
            if t > tt: s += R.txt(x, 130, '+', 70, 'Archivo Black', OUT, anchor='middle', extra=f'opacity="{smooth((t - tt) / 0.2):.2f}"')
        s += '</g>'
    elif k == 2:
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        s += f'<g transform="translate(-60,40) scale(0.8)">' + trex(0.0, 'open', 0.0, PAPER) + '</g>'
        s += f'<g transform="translate(150,-120) rotate(8)">' + qmark(arc_in(t - T_ASLI) * 0.9, RED, '?') + '</g>'
        s += pill(-130, -170, 'TIDAK ADA YANG TAHU', 28, OUT, PAPER, -4, pop(t, T_TAHU))
        kf = arc_in(t - T_FOSIL)
        if kf > 0:
            st = smear_k(t - T_FOSIL)
            s += f'<g transform="translate(220,130) scale({0.75/math.sqrt(st):.3f},{0.75*st:.3f})">' + mic_x(kf) + '</g>'
            s += pill(30, 270, 'SUARA TAK JADI FOSIL', 28, RED, PAPER, -3, arc_in(t - T_FOSIL - 0.25))
        s += '</g>'
    elif k == 3:
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        s += pill(-200, -180, 'STUDI 2016', 30, OUT, PAPER, -5, pop(t, T_2016))
        th = smooth((t - T_DENG) / 0.6) * (1 + 0.08 * math.sin(t * 8))
        deep = smooth((t - T_DALAM) / 0.5)
        s += f'<g transform="translate(-80,60) scale(0.9)">' + trex(0.0, 'open', th) + '</g>'
        s += soundwaves(30, 55, smooth((t - T_DENG) / 0.6), 3 + int(deep), OUT if deep < 0.5 else RED, 10, 50, 32, True, t)
        if t > T_TUTUP:
            s += pill(130, -170, 'MULUT TERTUTUP', 28, OUT, PAPER, 4, arc_in(t - T_TUTUP - 0.3))
        kp = arc_in(t - T_MERP)
        if kp > 0:
            st = smear_k(t - T_MERP)
            s += f'<g transform="translate(240,170) scale({0.85/math.sqrt(st):.3f},{0.85*st:.3f})">' + pigeon(kp) + '</g>'
        s += pill(-40, 285, 'HMMM... JAUH LEBIH DALAM', 26, RED, PAPER, -3, pop(t, T_DALAM))
        s += '</g>'
    elif k == 4:
        u = t - TM
        kk = pop(bt, 0.1)
        mdim = 1 - 0.65 * MOMENT_W(t)
        s += f'<g transform="scale({kk:.3f})">'
        body = f'<g transform="translate(-250,130) rotate(-8)">' + qmark(arc_in(t - T_PEN) * 0.75, RED, '?') + '</g>'
        kpa = arc_in(t - T_PARA)
        if kpa > 0:
            st = smear_k(t - T_PARA)
            body += f'<g transform="translate(40,100) scale({1/math.sqrt(st):.3f},{st:.3f})">' + parasaur(kpa * 1.1, smooth((t - T_TROM) / 0.3)) + '</g>'
        body += pill(-20, -185, 'JAMBUL BERONGGA', 28, OUT, PAPER, -4, pop(t, T_JAMBUL))
        tw = smooth((t - T_TROM) / 0.4)
        body += soundwaves(-150, -68, tw, 3, OUT, 205, 36, 30, False, t)
        body += pill(-150, 30, 'SEPERTI TEROMPET', 26, OUT, PAPER, 4, pop(t, T_TROM))
        ant = smooth((t - (TM - 0.35)) / 0.35) if u < 0 else 1.0     # ancang-ancang: semua mengecil sedikit
        s += f'<g opacity="{mdim:.2f}" transform="scale({1 - 0.05*ant*(1 - smooth(u/0.4)) if u > -0.35 else 1:.3f})">' + body + '</g>'
        if u >= 0:
            # THE ONE MOMENT: T-rex mendengkur masuk dengan smear + burst merah
            st = smear_k(u)
            kt = arc_in(u, 0.2, 0.14)
            s += burst(40, 60, 210, 280, arc_in(u - 0.05, 0.18, 0.08) * (1 - smooth((u - 1.6) / 0.4)), 16, RED, 11)
            sn = 1 + 0.04 * math.sin(u * 5)
            s += f'<g transform="translate(-20,{100 + 50*(1-clamp(u/0.2)):.1f}) scale({0.85*kt/math.sqrt(st):.3f},{0.85*kt*st*sn:.3f})">' + trex(0.0, 'sleep', 0.6) + '</g>'
            s += zzz2(190, -80, t, TM + 0.3, RED)
            s += pill(40, 285, 'BUKAN MERAUNG', 30, RED, PAPER, -3, arc_in(t - T_MERAUNG))
        s += '</g>'
    else:
        s += closing(t, 'TIM MERAUNG', 'TIM MENDENGKUR', T_A, T_B, T_LIKE, T_SHARE, T_KOMEN, T_FOLLOW)
    if k != len(SECTIONS) - 1:
        s = f'<g transform="scale({1.25 if k == 0 else 1.4})">{s}</g>'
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
    big = cur == 0
    fs, lh = (62, 74) if big else (50, 62)
    lines = wrap(CHUNKS[cur][1], 24 if big else 30)
    y0 = 1125 - (len(lines) - 1) * lh
    s = f'<g opacity="{ap:.2f}" transform="translate(0,{(1-ap)*14:.1f})">'
    for j, ln in enumerate(lines):
        spans = ''
        for part in re.split(r'(\[[^\]]*\])', ln):
            if not part: continue
            spans += f'<tspan fill="{RED}">{part[1:-1]}</tspan>' if part.startswith('[') else part
        s += (f'<text x="540" y="{y0 + j*lh}" font-family="DM Sans" font-size="{fs}" font-weight="700" text-anchor="middle" '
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
            s += titles(len(SECTIONS) - 1, 99, 1.0, enter=False, ex=smooth(v / 0.26))
            s += (f'<g transform="translate(540,{690+fl:.1f}) rotate({rot:.2f}) scale({0.74*out_k:.4f})">' + collage(len(SECTIONS) - 1, TL - 0.001) + '</g>')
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
