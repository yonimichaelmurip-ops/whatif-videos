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
AUDIO = os.environ.get('WHATIF_AUDIO', os.path.join(HERE, '..', '..', 'audio', '2026-12-11_siang.mp3'))
W, H, FPS, DRAW_FPS = 1080, 1920, 30, 15     # on twos: 15 gambar unik per detik, tiap gambar tampil 2 frame
T_END = 874 / 15                                  # = round((durasi audio + 0.47) * 15) / 15 ; 0.47 dtk untuk kembali ke frame pertama
TL = T_END - 0.6                              # mulai fase loop
EPISODE = 32                                  # nomor episode seri: (Hari ke- kolom A) * 3 + slot (pagi 1, siang 2, malam 3)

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
TM = 41.8                        # 5. THE ONE MOMENT: "sopir kereta kuda" (ancang-ancang di "bekerja sebagai")
CUP0 = 21.4                      # momen kopi di bagian lega "Ia selamat, dan hidup sekitar dua belas tahun lagi"
WINK0 = T_END - 3.4
LEFT = [('wave', 0.25, 0.95, 2.0, 2.5), ('point', 11.8, 12.5, 14.0, 14.5), ('point', 17.6, 18.3, 19.9, 20.4), ('point', 30.0, 30.7, 32.2, 32.7),
        ('point', TM - 0.05, TM + 0.45, TM + 1.6, TM + 2.1),
        ('point', 52.43, 53.13, T_END - 1.0, T_END - 0.5)]
RIGHT = [('thumb', 5.0, 5.7, 7.2, 7.7), ('cup', CUP0, CUP0 + 0.75, CUP0 + 3.0, CUP0 + 3.5),
         ('thumb', 46.6, 47.3, 49.2, 49.7), ('thumb', 54.67, 55.37, T_END - 0.95, T_END - 0.45)]
BLINKS = [1.6, 4.4, 7.9, 10.6, 13.2, 16.2, 19.4, 26.6, 29.0, 31.8, 34.4, 37.2, 39.6, 44.6, 47.0, 50.2, 53.0, 56.4]
ANT = 0.16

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
    (0, 'Bagaimana jika [besi semeter] [menembus kepalamu],'),
    (0, 'tapi kamu [selamat]?'),
    (1, 'Ini [benar-benar terjadi],'),
    (1, 'dan korbannya [masih bisa bicara].'),
    (1, 'Tahun [1848] di Amerika,'),
    (1, 'pekerja rel bernama [Phineas Gage]'),
    (1, 'sedang menyiapkan [peledak].'),
    (2, 'Batang besi sepanjang [gagang sapu] melesat menembus [pipi kirinya]'),
    (2, 'dan keluar dari [ubun-ubun].'),
    (3, 'Ia [selamat],'),
    (3, 'dan hidup sekitar [dua belas tahun] lagi.'),
    (3, 'Tapi [misterinya] justru baru dimulai.'),
    (4, 'Buku pelajaran sering bilang'),
    (4, 'kepribadiannya [berubah total],'),
    (4, 'dari [sopan] jadi [kasar].'),
    (4, 'Masalahnya,'),
    (4, 'catatan aslinya [sangat sedikit].'),
    (5, 'Dan temuan yang [mengejutkan].'),
    (5, 'Sejarawan menemukan,'),
    (5, 'belakangan ia bekerja sebagai'),
    (5, '[sopir kereta kuda] di Chili,'),
    (5, 'pekerjaan yang butuh [fokus dan kesabaran].'),
    (6, 'Kamu tim kepribadiannya [berubah],'),
    (6, 'atau tim cuma [dilebih-lebihkan]?'),
    (6, 'Penasaran?'),
    (6, '[Like],'),
    (6, '[share] ke temanmu,'),
    (6, 'jawab di [komentar],'),
    (6, 'dan [follow WHAT IF!]'),
    (6, 'biar nggak ketinggalan misteri berikutnya.'),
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
TIMES = [(0.20, 2.79), (3.05, 4.09), (4.74, 6.05), (6.42, 8.14), (9.01, 11.39), (11.81, 13.52), (13.78, 14.93), (15.71, 18.88), (19.14, 20.54), (21.33, 21.97), (22.38, 24.31), (25.14, 27.53), (28.35, 29.69), (30.01, 31.44), (31.74, 33.08), (33.82, 34.53), (34.85, 36.29), (37.02, 38.38), (38.79, 39.98), (40.32, 41.78), (41.80, 43.06), (43.47, 45.60), (46.32, 48.00), (48.32, 49.94), (50.74, 51.29), (51.74, 52.15), (52.43, 53.27), (53.50, 54.42), (54.67, 55.58), (55.82, 57.57)]
SECTIONS = [
    dict(label='01 — besi semeter', l1='Besi tembus kepala', l2='tapi selamat?'),
    dict(label='02 — kisah nyata', l1='Kisah nyata', l2='tahun 1848!'),
    dict(label='03 — jalur besi', l1='Dari pipi kiri', l2='ke ubun-ubun!'),
    dict(label='04 — selamat', l1='Ia selamat', l2='12 th lagi!'),
    dict(label='05 — kata buku', l1='Kata buku: ia', l2='berubah total'),
    dict(label='06 — temuan', l1='Temuan baru', l2='mengejutkan!'),
    dict(label='07 — giliranmu', l1='Kamu tim', l2='yang mana?'),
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

def mars(r, mood=None, rot=0.0):
    s = f'<circle cx="{r*0.08:.1f}" cy="{r*0.08:.1f}" r="{r*1.02:.1f}" fill="url(#ht)" opacity="0.4"/>'
    s += f'<circle r="{r:.1f}" fill="{LOOK["earth"]}" stroke="{OUT}" stroke-width="6"/>'
    s += f'<path d="M{r*0.35:.1f} {-r*0.93:.1f} A{r:.1f} {r:.1f} 0 0 1 {r*0.35:.1f} {r*0.93:.1f} A{r*1.15:.1f} {r*1.15:.1f} 0 0 0 {r*0.35:.1f} {-r*0.93:.1f} Z" fill="{OUT}" opacity="0.15"/>'
    for cx, cy, rr in [(-0.45, -0.35, 0.16), (0.3, 0.4, 0.12), (-0.15, 0.5, 0.08), (0.45, -0.3, 0.09)]:
        s += f'<circle cx="{cx*r:.1f}" cy="{cy*r:.1f}" r="{rr*r:.1f}" fill="{LOOK["skin"]}" stroke="{OUT}" stroke-width="4"/>'
    s += f'<path d="M{-r*0.62:.1f} {-r*0.5:.1f} Q{-r*0.5:.1f} {-r*0.72:.1f} {-r*0.25:.1f} {-r*0.78:.1f}" stroke="#fff" stroke-width="{max(4, r*0.05):.1f}" fill="none" stroke-linecap="round" opacity="0.45"/>'
    if mood: s += face(0, r * 0.05, r * 1.1, mood)
    return s

def astronaut(s, mood='happy', sq=1.0):
    g = f'<g transform="scale({s/100/math.sqrt(sq):.3f},{s/100*sq:.3f})">'
    g += f'<rect x="-62" y="-6" width="34" height="74" rx="10" fill="{MUTED}" stroke="{OUT}" stroke-width="6"/>'
    g += f'<path d="M-52 112 Q-56 10 0 4 Q56 10 52 112 Z" fill="{PAPER}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    g += f'<rect x="-20" y="40" width="40" height="26" rx="6" fill="{LOOK["sea_mid"]}" stroke="{OUT}" stroke-width="4"/>'
    g += f'<circle cx="0" cy="-40" r="54" fill="{LOOK["skin"]}" stroke="{OUT}" stroke-width="6"/>'
    g += f'<path d="M-46 -54 Q-36 -94 0 -92 Q36 -94 46 -54 Q16 -72 -46 -54 Z" fill="{OUT}"/>'
    g += face(0, -32, 74, mood)
    g += f'<circle cx="0" cy="-40" r="72" fill="{LOOK["sea_lt"]}" opacity="0.35" stroke="{OUT}" stroke-width="6"/>'
    g += f'<path d="M-44 -82 Q-20 -102 12 -100" stroke="#fff" stroke-width="8" fill="none" opacity="0.8" stroke-linecap="round"/>'
    return g + '</g>'

def mars_ground(y, w=360):
    s = f'<path d="M{-w} {y} Q0 {y-40} {w} {y} L{w} {y+120} L{-w} {y+120} Z" fill="{LOOK["earth"]}" stroke="{OUT}" stroke-width="6"/>'
    for cx, rr in [(-220, 26), (-60, 16), (150, 30), (260, 14)]:
        s += f'<ellipse cx="{cx}" cy="{y+40}" rx="{rr}" ry="{rr*0.4:.1f}" fill="{LOOK["skin"]}" stroke="{OUT}" stroke-width="4"/>'
    return s

def counter(k, num, sub, strike=0.0, col=None):
    if k <= 0: return ''
    col = col or RED
    s = (f'<g transform="scale({k:.3f})"><rect x="-112" y="-102" width="236" height="216" rx="18" fill="url(#ht)" opacity="0.5"/>'
         f'<rect x="-120" y="-110" width="240" height="216" rx="18" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
         f'<rect x="-120" y="-110" width="240" height="56" rx="18" fill="{col}" stroke="{OUT}" stroke-width="6"/>'
         f'<path d="M-70 -124 V-92 M70 -124 V-92" stroke="{OUT}" stroke-width="10" stroke-linecap="round"/>'
         + R.txt(0, 40, num, 92, 'Archivo Black', OUT, anchor='middle') + R.txt(0, 86, sub, 26, 'Archivo Black', col, anchor='middle'))
    if strike > 0:
        s += f'<path d="M-95 10 L{-95 + 190*strike:.1f} 10" stroke="{RED}" stroke-width="12" stroke-linecap="round"/>'
    return s + '</g>'

def cake(k, flame_t=0.0):
    if k <= 0: return ''
    s = f'<g transform="scale({k:.3f})"><rect x="-102" y="-2" width="220" height="110" rx="14" fill="url(#ht)" opacity="0.5"/>'
    s += f'<rect x="-110" y="-10" width="220" height="110" rx="14" fill="{LOOK["sun_lt"]}" stroke="{OUT}" stroke-width="6"/>'
    s += f'<path d="M-110 20 Q-80 50 -55 20 Q-27 50 0 20 Q27 50 55 20 Q80 50 110 20" stroke="{PAPER}" stroke-width="14" fill="none"/>'
    s += f'<rect x="-80" y="-80" width="160" height="72" rx="12" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
    for x in (-40, 0, 40):
        s += f'<rect x="{x-7}" y="-128" width="14" height="48" rx="4" fill="{LOOK["sea_mid"]}" stroke="{OUT}" stroke-width="4"/>'
        fl = 1 + 0.12 * math.sin(flame_t * 12 + x)
        s += f'<path d="M{x} {-130 - 26*fl:.1f} Q{x+12} -140 {x} -130 Q{x-12} -140 {x} {-130 - 26*fl:.1f} Z" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="3"/>'
    return s + '</g>'

def clockface(k, ang):
    if k <= 0: return ''
    s = f'<g transform="scale({k:.3f})"><circle cx="8" cy="8" r="80" fill="url(#ht)" opacity="0.5"/>'
    s += f'<circle cx="-50" cy="-70" r="22" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="5"/><circle cx="50" cy="-70" r="22" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="5"/>'
    s += f'<circle r="80" fill="{PAPER}" stroke="{OUT}" stroke-width="7"/>'
    for i in range(12):
        a = math.radians(i * 30)
        s += f'<path d="M{62*math.cos(a):.1f} {62*math.sin(a):.1f} L{70*math.cos(a):.1f} {70*math.sin(a):.1f}" stroke="{OUT}" stroke-width="4"/>'
    a1 = math.radians(ang - 90); a2 = math.radians(ang * 12 - 90)
    s += f'<path d="M0 0 L{38*math.cos(a1):.1f} {38*math.sin(a1):.1f}" stroke="{OUT}" stroke-width="9" stroke-linecap="round"/>'
    s += f'<path d="M0 0 L{56*math.cos(a2):.1f} {56*math.sin(a2):.1f}" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>'
    return s + f'<circle r="8" fill="{OUT}"/></g>'

def bone(k, rot=0):
    if k <= 0: return ''
    return (f'<g transform="scale({k:.3f}) rotate({rot})">' + thick('M-90 0 H90', PAPER, 26)
            + ''.join(f'<circle cx="{sx*95}" cy="{sy*16}" r="20" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>' for sx in (-1, 1) for sy in (-1, 1))
            + f'<path d="M-90 0 H90" stroke="{PAPER}" stroke-width="26" stroke-linecap="round"/></g>')

def thermo(level, col):
    s = f'<rect x="-22" y="-150" width="44" height="210" rx="22" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
    s += f'<rect x="-10" y="{50 - 190*level:.1f}" width="20" height="{190*level:.1f}" rx="10" fill="{col}"/>'
    s += f'<circle cy="78" r="38" fill="{col}" stroke="{OUT}" stroke-width="6"/>'
    return s

def tardigrade(s, mood='happy', t=0.0):
    col = LOOK['sun_lt']; sh = LOOK['sun']
    g = f'<g transform="scale({s/100:.3f})">'
    g += '<ellipse cx="10" cy="20" rx="150" ry="80" fill="url(#ht)" opacity="0.4"/>'
    for i, x in enumerate((-95, -35, 25, 85)):
        wig = 6 * math.sin(t * 7 + i * 1.3)
        g += thick(f'M{x} 40 L{x - 6 + wig:.1f} 82', col, 26)
        for c in (-10, 0, 10):
            g += f'<path d="M{x - 6 + wig + c:.1f} 96 L{x - 8 + wig + c*1.4:.1f} 108" stroke="{OUT}" stroke-width="4" stroke-linecap="round"/>'
    g += f'<path d="M-150 10 Q-150 -70 -40 -72 Q60 -78 120 -50 Q170 -20 150 30 Q120 70 -30 66 Q-150 66 -150 10 Z" fill="{col}" stroke="{OUT}" stroke-width="7" stroke-linejoin="round"/>'
    for x in (-80, -20, 40):
        g += f'<path d="M{x} -68 Q{x+12} 0 {x} 62" stroke="{sh}" stroke-width="5" fill="none"/>'
    g += f'<circle cx="122" cy="-18" r="9" fill="{OUT}"/><circle cx="88" cy="-22" r="9" fill="{OUT}"/>'
    if mood == 'happy':
        g += f'<path d="M92 6 Q106 20 122 6" stroke="{OUT}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    else:
        g += f'<ellipse cx="106" cy="12" rx="9" ry="12" fill="#5a1a14" stroke="{OUT}" stroke-width="4"/>'
    g += f'<ellipse cx="76" cy="0" rx="12" ry="7" fill="{LOOK["skin"]}" opacity="0.6"/><ellipse cx="138" cy="-2" rx="9" ry="6" fill="{LOOK["skin"]}" opacity="0.6"/>'
    return g + '</g>'

def shield(k):
    if k <= 0: return ''
    return (f'<g transform="scale({k:.3f})"><path d="M0 -70 L60 -46 Q62 30 0 70 Q-62 30 -60 -46 Z" fill="{LOOK["sea_mid"]}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
            + R.txt(0, 14, 'UV', 38, 'Archivo Black', PAPER, anchor='middle') + '</g>')

def human(x, y, s, mood, col=None, hair=False):
    col = col or LOOK['sea_mid']
    g = f'<g transform="translate({x:.1f},{y:.1f}) scale({s/100:.3f})">'
    g += f'<path d="M-70 90 Q-70 30 0 26 Q70 30 70 90 Z" fill="{col}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    if hair:
        g += f'<path d="M40 -50 Q92 -30 70 30 Q60 -10 34 -26 Z" fill="{OUT}"/>'
    g += f'<circle cx="0" cy="-22" r="48" fill="{LOOK["skin"]}" stroke="{OUT}" stroke-width="6"/>'
    g += f'<path d="M-48 -32 Q-40 -76 0 -74 Q40 -76 48 -32 Q20 -52 -48 -32 Z" fill="{OUT}"/>'
    return g + face(0, -14, 70, mood) + '</g>'

# ---------- alat gambar tambahan 11 Des 2026 ----------
def body(x, y, s, mood, col=None, arms=(150, 30), legs=(100, 80), rot=0.0, stretch=1.0, op=1.0, halo=False):
    """orang utuh; titik asal = pinggul. sudut derajat: 0 kanan, 90 bawah, -90 atas. stretch = tarikan sepanjang badan"""
    col = col or LOOK['sun']
    def pt(x0, y0, a, L): return x0 + L * math.cos(math.radians(a)), y0 + L * math.sin(math.radians(a))
    g = f'<g opacity="{op:.2f}" transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s/100:.3f})">'
    neck = -78 * stretch
    for sx, a in ((-1, legs[0]), (1, legs[1])):
        ex, ey = pt(sx * 14, 8, a, 74); ey = 8 + (ey - 8) * stretch
        g += thick(f'M{sx*14} 8 L{ex:.1f} {ey:.1f}', LOOK['sea'], 24)
        g += f'<ellipse cx="{ex+sx*5:.1f}" cy="{ey+8:.1f}" rx="20" ry="12" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
    for sx, a in ((-1, arms[0]), (1, arms[1])):
        ax, ay = pt(sx * 26, neck + 24, a, 70)
        g += thick(f'M{sx*26} {neck+24:.1f} L{ax:.1f} {ay:.1f}', LOOK['skin'], 18)
    g += f'<path d="M-36 {neck+14:.1f} Q0 {neck-4:.1f} 36 {neck+14:.1f} L32 14 Q0 24 -32 14 Z" fill="{col}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    g += f'<g transform="translate(0,{neck-32:.1f})">' + (f'<circle r="57" fill="{PAPER}"/>' if halo else '') + f'<circle r="46" fill="{LOOK["skin"]}" stroke="{OUT}" stroke-width="6"/>'
    g += f'<path d="M-46 -10 Q-38 -54 0 -52 Q38 -54 46 -10 Q20 -30 -46 -10 Z" fill="{OUT}"/>' + face(0, 8, 68, mood) + '</g>'
    return g + '</g>'

def panel(w, h, inner, cid, bg=None, stars=0):
    """kartu adegan berbingkai, isi dipotong rapi di tepinya"""
    bg = bg or LOOK['sea_lt']; hw, hh = w / 2, h / 2
    g = f'<rect x="{-hw}" y="{-hh}" width="{w}" height="{h}" fill="{bg}"/>'
    for j in range(stars):
        g += f'<circle cx="{-hw + 24 + (j*97) % (w-48):.0f}" cy="{-hh + 22 + (j*61) % (h-44):.0f}" r="{2.5 + j % 3}" fill="{PAPER}" opacity="0.8"/>'
    return (f'<rect x="{-hw+12}" y="{-hh+12}" width="{w}" height="{h}" rx="18" fill="url(#ht)" opacity="0.5"/>'
            f'<clipPath id="{cid}"><rect x="{-hw}" y="{-hh}" width="{w}" height="{h}" rx="18"/></clipPath><g clip-path="url(#{cid})">{g}{inner}</g>'
            f'<rect x="{-hw}" y="{-hh}" width="{w}" height="{h}" rx="18" fill="none" stroke="{OUT}" stroke-width="6"/>')

def tr(x, y, inner, rot=0.0, k=1.0, st=1.0):
    if k <= 0: return ''
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({k/math.sqrt(st):.3f},{k*st:.3f})">{inner}</g>'

def fade(inner, op): return f'<g opacity="{clamp(op):.2f}">{inner}</g>' if op > 0.01 else ''

def away(t, t0, d=0.3): return 1 - smooth((t - t0) / d)

# besi menembus kepala: versi stiker, tanpa darah/luka. Titik relatif terhadap human(): pipi C -> ubun-ubun T
CX, CY_, DX, DY, SPAN = 54, 8, -0.515, -0.857, 172.7
def rodseg(a, b):
    """potongan batang besi dari a sampai b sepanjang jalur pipi -> ubun-ubun"""
    if b - a < 4: return ''
    d = f'M{CX+DX*a:.1f} {CY_+DY*a:.1f} L{CX+DX*b:.1f} {CY_+DY*b:.1f}'
    return (f'<path d="{d}" stroke="{OUT}" stroke-width="32" stroke-linecap="butt"/><path d="{d}" stroke="{MUTED}" stroke-width="20" stroke-linecap="butt"/>'
            f'<path d="{d}" stroke="{PAPER}" stroke-width="5" opacity="0.7"/>')

def rodtip(a, sgn=1):
    x, y = CX + DX * a, CY_ + DY * a
    return (f'<path transform="translate({x:.1f},{y:.1f}) rotate({math.degrees(math.atan2(DY*sgn, DX*sgn)):.1f})" d="M-2 -16 L30 -4 Q36 0 30 4 L-2 16 Z" '
            f'fill="{MUTED}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>')

def headrod(tip, mood, L=320):
    tail = tip - L
    g = ''
    if tip > SPAN: g += rodseg(max(tail, SPAN - 20), tip) + rodtip(tip)
    g += human(0, 0, 200, mood, LOOK['sea_mid'])
    if tail < 0:
        if tip <= 0: g += rodseg(tail, tip) + rodtip(tip)
        else: g += f'<circle cx="{CX}" cy="{CY_}" r="21" fill="{OUT}"/>' + rodseg(tail, 4)
    return g

def broom():
    s = thick('M0 -170 L0 90', LOOK['earth'], 14)
    s += f'<path d="M-26 88 H26 L48 170 H-48 Z" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    return s + f'<path d="M-18 110 L-28 164 M0 110 V164 M18 110 L28 164" stroke="{OUT}" stroke-width="4"/>'

def rails(w=560):
    s = ''.join(f'<rect x="{x}" y="140" width="26" height="44" fill="{LOOK["earth"]}" stroke="{OUT}" stroke-width="5"/>' for x in range(-w//2 + 10, w//2 - 20, 62))
    return s + f'<path d="M{-w/2} 150 H{w/2} M{-w/2} 174 H{w/2}" stroke="{OUT}" stroke-width="13"/><path d="M{-w/2} 150 H{w/2} M{-w/2} 174 H{w/2}" stroke="{MUTED}" stroke-width="5"/>'

def dynamite(t):
    s = thick('M0 -50 Q14 -84 44 -82', PAPER, 7)
    for x in (-30, 0, 30): s += f'<rect x="{x-16}" y="-50" width="32" height="104" rx="7" fill="{LOOK["skin"]}" stroke="{OUT}" stroke-width="5"/>'
    s += f'<rect x="-52" y="-14" width="104" height="28" rx="4" fill="{PAPER}" stroke="{OUT}" stroke-width="5"/>' + R.txt(0, 8, 'PELEDAK', 18, 'Archivo Black', OUT, anchor='middle')
    return s + burst(46, -82, 10, 30 * (1 + 0.2 * math.sin(t * 25)), 1, 8, LOOK['sun'], 7)

def book(inner_l='', inner_r=''):
    s = '<path d="M-262 -122 H278 V158 H-262 Z" fill="url(#ht)" opacity="0.5"/>'
    s += f'<path d="M-274 -124 H274 V152 H-274 Z" fill="{LOOK["sea_mid"]}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    for sx in (-1, 1):
        s += f'<path d="M0 -112 Q{sx*120} -158 {sx*254} -128 V132 Q{sx*120} 104 0 140 Z" fill="{PAPER}" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    return s + inner_l + inner_r

def grumpy(x, y, s):
    g = human(x, y, s, 'sad', LOOK['earth']); q = s / 100
    for sx in (-1, 1): g += f'<path d="M{x+sx*38*q:.1f} {y-38*q:.1f} L{x+sx*10*q:.1f} {y-26*q:.1f}" stroke="{OUT}" stroke-width="{8*q:.1f}" stroke-linecap="round"/>'
    return g

def oldnote(full=False):
    s = f'<rect x="-92" y="-122" width="200" height="264" rx="8" fill="url(#ht)" opacity="0.5"/><path d="M-100 -130 H70 L100 -100 V130 H-100 Z" fill="{LOOK["sun_lt"]}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/><path d="M70 -130 V-100 H100" fill="none" stroke="{OUT}" stroke-width="5"/>'
    for i in range(7 if full else 2): s += f'<path d="M-72 {-82 + i*30} H{(60, 30, 66, 44, 58, 20, 50)[i]}" stroke="{OUT}" stroke-width="7" stroke-linecap="round"/>'
    return s

def lens():
    return (thick('M44 44 L98 98', LOOK['earth'], 20) + f'<circle r="62" fill="{LOOK["sea_lt"]}" fill-opacity="0.55" stroke="{OUT}" stroke-width="22"/><circle r="62" fill="none" stroke="{LOOK["sun"]}" stroke-width="10"/>'
            f'<path d="M-36 -22 Q-26 -42 -4 -44" stroke="{PAPER}" stroke-width="8" fill="none" stroke-linecap="round"/>')

def horse(t, go=1.0):
    """kuda menghadap kanan, titik asal = garis tanah"""
    c = LOOK['earth']; s = ''
    for j, x in enumerate((-70, -44, 34, 58)):
        a = 20 * math.sin(t * 9 + j * 1.7) * go
        s += thick(f'M{x} -74 L{x + a:.1f} -38 L{x + a*0.6 - 4:.1f} -6', c, 15)
    s += thick('M-88 -118 Q-122 -108 -118 -62', OUT, 10)
    s += f'<path d="M-92 -110 Q-90 -146 -30 -138 L22 -140 Q44 -152 58 -206 L84 -232 L92 -214 Q124 -196 132 -172 Q126 -156 104 -166 Q92 -150 88 -116 Q80 -66 20 -70 L-60 -68 Q-92 -74 -92 -110 Z" fill="{c}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    s += f'<path d="M78 -230 Q44 -206 40 -150 Q56 -160 64 -190 Z" fill="{OUT}"/><circle cx="94" cy="-192" r="6" fill="{OUT}"/>'
    return s + f'<path d="M-40 -139 V-69" stroke="{LOOK["sun"]}" stroke-width="9"/>'

def carriage(t, mood='happy', go=1.0):
    s = f'<path d="M-150 -60 H70" stroke="{OUT}" stroke-width="12"/>' + thick('M-30 -70 L150 -100', LOOK['earth'], 9)
    s += human(-34, -190, 78, mood, LOOK['sun']) + f'<path d="M-72 -226 H4 M-56 -228 V-262 H-12 V-228 Z" fill="{OUT}" stroke="{OUT}" stroke-width="10" stroke-linejoin="round"/>'
    s += f'<path d="M-250 -206 H-84 V-120 H10 V-62 H-232 Z" fill="{LOOK["sea_mid"]}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/><rect x="-216" y="-182" width="96" height="58" rx="8" fill="{LOOK["sea_lt"]}" stroke="{OUT}" stroke-width="5"/>'
    s += f'<path d="M-262 -210 H-76" stroke="{OUT}" stroke-width="13" stroke-linecap="round"/>'
    for x, r in ((-184, 50), (-30, 42)):
        s += f'<circle cx="{x}" cy="{-r}" r="{r}" fill="{BG}" stroke="{OUT}" stroke-width="13"/>'
        for i in range(4):
            a = t * 5 * go + i * math.pi / 4
            s += f'<path d="M{x-math.cos(a)*r:.1f} {-r-math.sin(a)*r:.1f} L{x+math.cos(a)*r:.1f} {-r+math.sin(a)*r:.1f}" stroke="{OUT}" stroke-width="5"/>'
        s += f'<circle cx="{x}" cy="{-r}" r="10" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="4"/>'
    return s + thick('M-4 -170 Q60 -190 190 -172', LOOK['earth'], 4) + tr(160, 0, horse(t, go), 0, 0.95)

T_HOOK = 0.12
T_SELAMAT0 = W_(1, 'selamat')
T_NYATA = W_(2, 'benar'); T_BICARA = W_(3, 'masih'); T_1848 = W_(4, '1848'); T_REL = TIMES[5][0]; T_PG = W_(5, 'Phineas'); T_DUAR = W_(6, 'peledak')
T_SAPU = W_(7, 'gagang'); T_LESAT = W_(7, 'melesat'); T_PIPI = W_(7, 'pipi'); T_UBUN = W_(8, 'ubun')
T_IA = TIMES[9][0]; T_12 = W_(10, 'dua'); T_MIST = W_(11, 'misterinya')
T_BUKU = TIMES[12][0]; T_SOPAN = W_(14, 'sopan'); T_KASAR = W_(14, 'kasar'); T_MASALAH = TIMES[15][0]; T_DIKIT = W_(16, 'sangat')
T_KEJUT = TIMES[17][0]; T_SEJ = TIMES[18][0]; T_FOKUS = W_(21, 'fokus')
T_A, T_B = W_(22, 'kepribadiannya'), W_(23, 'cuma')
T_LIKE, T_SHARE, T_KOMEN, T_FOLLOW = TIMES[25][0], TIMES[26][0], W_(27, 'komentar'), W_(28, 'follow')

def collage(k, t):
    bt = t - SEC_START[k]
    s = ''
    sway = math.sin(2 * math.pi * t / per(2.6))
    if k == 0:
        # HOOK: di frame 0 ujung besi sudah menempel di pipi; 0,12 dtk kemudian melesat menembus
        u = t - T_HOOK
        a = arc_in(u, 0.22, 0.08) if u > 0 else 0.0
        tip = -8 + (SPAN + 92) * a
        shk = 7 * math.exp(-u * 4) * math.sin(u * 55) if u > 0 else 0
        mood = 'panic' if t < T_SELAMAT0 else 'happy'
        if u > 0: s += tr(CX, CY_ + 30, speed_lines(48, 70, math.atan2(DY, DX), 3, 60, 0.7 * away(t, T_HOOK + 0.2, 0.4)))
        s += tr(-10 + shk, 30, headrod(tip, mood, 310), shk * 0.4, 1, 1.0)
        if u > 0.1: s += tr(-10, 30, burst(CX + DX * SPAN, CY_ + DY * SPAN, 60, 100, arc_in(u - 0.15, 0.18, 0.1) * away(t, 1.2), 10, RED, 9))
        s += pill(190, -165, '1 METER', 36, OUT, PAPER, 5, arc_in(t - W_(0, 'semeter')))
        s += pill(-150, 205, 'SELAMAT?!', 44, RED, PAPER, -4, arc_in(t - T_SELAMAT0))
    elif k == 1:
        kk = pop(bt, 0.1)
        d0 = away(t, T_1848 - 0.35)
        g = tr(0, 0, rails(), 0, pop(t, T_REL))
        g += human(-110, 40, 150, 'happy', LOOK['sea_mid'])
        g += f'<path d="M-188 -62 Q-190 -112 -110 -114 Q-30 -112 -32 -62 Z" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="6"/><path d="M-206 -60 H-14" stroke="{OUT}" stroke-width="14" stroke-linecap="round"/>'
        s += f'<g transform="scale({kk:.3f})">' + g
        s += pill(-60, -195, 'KISAH NYATA', 36, RED, PAPER, -3, pop(t, T_NYATA) * d0)
        kb = pop(t, T_BICARA) * d0
        if kb > 0:
            s += tr(160, -40, f'<path d="M-120 -56 H120 Q136 -56 136 -40 V30 Q136 46 120 46 H-70 L-116 78 L-104 46 H-120 Q-136 46 -136 30 V-40 Q-136 -56 -120 -56 Z" fill="{PAPER}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>' + R.txt(0, 12, 'Aku masih ada!', 32, 'DM Sans', OUT, weight='700', anchor='middle'), 3, kb)
        s += tr(160, -70, tr(0, 0, counter(1, '', 'AMERIKA') + R.txt(0, 36, '1848', 74, 'Archivo Black', OUT, anchor='middle'), 0, pop(t, T_1848)), 5, 0.95)
        s += pill(-120, 225, 'PHINEAS GAGE', 34, OUT, PAPER, -3, pop(t, T_PG))
        s += tr(180, 140, dynamite(t), 6, 0.78 * pop(t, T_DUAR - 0.1)) + '</g>'
    elif k == 2:
        kk = pop(bt, 0.1)
        u = t - T_LESAT
        cmpk = away(t, T_LESAT - 0.1, 0.25)
        s += f'<g transform="scale({kk:.3f})">'
        if cmpk > 0:
            rod = f'<rect x="-13" y="-170" width="26" height="330" rx="6" fill="{MUTED}" stroke="{OUT}" stroke-width="6"/><path d="M-4 -156 V146" stroke="{PAPER}" stroke-width="5" opacity="0.7"/>'
            s += fade(tr(-70, 0, rod, 0) + tr(90, 0, broom(), 0, pop(t, T_SAPU)) + pill(-70, 215, 'BESI', 28, OUT, PAPER, -2, 1) + pill(100, 215, 'SAPU', 28, OUT, PAPER, 2, pop(t, T_SAPU + 0.2)), cmpk)
        if u > -0.1:
            a = arc_in(u - 0.2, 0.22, 0.08); tip = -60 + (SPAN + 160) * a
            if u > 0.2: s += tr(CX, CY_ + 55, speed_lines(48, 70, math.atan2(DY, DX), 3, 60, 0.6 * away(t, T_LESAT + 0.5, 0.4)))
            s += tr(0, 55, headrod(tip, 'panic', 320), 0, arc_in(u + 0.1))
            if t > T_PIPI:
                s += tr(CX, 55 + CY_, f'<circle r="36" fill="none" stroke="{RED}" stroke-width="9"/>', 0, arc_in(t - T_PIPI))
                s += pill(235, 50, 'PIPI KIRI', 30, RED, PAPER, 3, arc_in(t - T_PIPI - 0.1))
            if t > T_UBUN:
                s += pill(165, -130, 'UBUN-UBUN', 30, RED, PAPER, -4, arc_in(t - T_UBUN))
        s += '</g>'
    elif k == 3:
        kk = pop(bt, 0.1)
        d = 1 - 0.55 * smooth((t - T_MIST) / 0.3)
        g = human(-120, 40, 165, 'happy', LOOK['sea_mid'])
        g += f'<path d="M-198 -24 Q-120 -62 -42 -24 L-44 -50 Q-120 -90 -196 -50 Z" fill="{PAPER}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/><path d="M-92 -72 L-74 -38 M-74 -74 L-92 -40" stroke="{OUT}" stroke-width="5"/>'
        g += tr(150, -10, counter(pop(t, T_12), '+12', 'TAHUN'), 5, 1.15)
        g += pill(-120, 220, 'SELAMAT', 34, LOOK['sage_sh'], PAPER, -3, pop(t, T_IA + 0.2))
        s += tr(0, 0, fade(g, d), 0, kk)
        um = t - T_MIST
        s += tr(20, 0, qmark(arc_in(um) * 2.1, RED), 6, 1, smear_k(um))
    elif k == 4:
        kk = pop(bt, 0.1)
        d = 1 - 0.6 * smooth((t - T_MASALAH) / 0.3)
        l = tr(-130, 0, human(0, 0, 105, 'happy', LOOK['sage']), 0, pop(t, T_SOPAN)); r = tr(130, 0, grumpy(0, 0, 105), 0, pop(t, T_KASAR))
        g = book(l, r) if t > T_SOPAN - 0.1 else book(''.join(f'<path d="M-220 {-80+i*34} Q-120 {-104+i*34} -36 {-72+i*34}" stroke="{MUTED}" stroke-width="7" fill="none" stroke-linecap="round"/>' for i in range(6)), tr(130, 0, human(0, 0, 105, 'happy', LOOK['sea_mid'])))
        g += pill(0, -190, 'BERUBAH TOTAL', 34, OUT, PAPER, -3, pop(t, W_(13, 'berubah')))
        g += pill(-130, 190, 'SOPAN', 30, LOOK['sage_sh'], PAPER, -3, pop(t, T_SOPAN + 0.1)) + pill(130, 190, 'KASAR', 30, LOOK['earth'], PAPER, 3, pop(t, T_KASAR + 0.1))
        s += tr(0, 0, fade(g, d), 0, kk)
        um = t - T_MASALAH
        s += tr(0, -10, oldnote(False), -5, arc_in(um), smear_k(um))
        s += pill(20, 190, 'CATATAN MINIM', 36, RED, PAPER, 3, arc_in(t - T_DIKIT))
    elif k == 5:
        # THE ONE MOMENT: "sopir kereta kuda" -> kereta melesat masuk dari kiri
        u = t - TM
        pre = away(t, TM - 0.35, 0.33)
        if pre > 0:
            g = tr(-40, 0, oldnote(True), -5, pop(bt, 0.1) * 1.15)
            g += tr(70 + 30 * sway, 30 + 14 * math.cos(2 * math.pi * t / per(2.6)), lens(), 0, pop(t, T_KEJUT + 0.35))
            g += pill(30, 215, 'TEMUAN SEJARAWAN', 30, OUT, PAPER, -3, pop(t, T_SEJ))
            s += fade(g, pre)
        if u >= 0:
            a = arc_in(u, 0.22, 0.06); st = smear_k(u)
            x = -700 + 720 * a
            go = 1 - 0.75 * smooth((u - 0.3) / 0.6)
            s += f'<path d="M-380 150 H380" stroke="{OUT}" stroke-width="8" stroke-linecap="round"/>'
            s += burst(10, 20, 320, 385, arc_in(u - 0.15, 0.18, 0.08) * away(u, 1.1), 16, RED, 11)
            s += speed_lines(-170, 40, 0.0, 5, 170, 0.7 * away(u, 0.25, 0.5))
            s += f'<g transform="translate({x + 18:.1f},146) scale({0.98*st:.3f},{0.98/st:.3f})">' + carriage(t, 'happy', go) + '</g>'
            s += pill(0, -180, 'SOPIR KERETA KUDA', 38, RED, PAPER, -3, arc_in(u - 0.35, 0.2, 0.14))
            s += pill(30, 215, 'BUTUH FOKUS + SABAR', 32, OUT, PAPER, 3, arc_in(t - max(T_FOKUS, TM + 2.3)))
    else:
        s += closing(t, 'TIM BERUBAH TOTAL', 'TIM DILEBIH-LEBIHKAN', T_A, T_B, T_LIKE, T_SHARE, T_KOMEN, T_FOLLOW)

    if k != len(SECTIONS) - 1:
        s = f'<g transform="scale({1.2 if k == 0 else 1.3})">{s}</g>'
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
        w_in = (t - (T_END - 0.34)) / 0.28      # mengendap satu gambar lebih awal agar frame terakhir = frame pertama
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
