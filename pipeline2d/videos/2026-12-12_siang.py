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
AUDIO = os.environ.get('WHATIF_AUDIO', os.path.join(HERE, '..', '..', 'audio', '2026-12-12_siang.mp3'))
W, H, FPS, DRAW_FPS = 1080, 1920, 30, 15     # on twos: 15 gambar unik per detik, tiap gambar tampil 2 frame
T_END = 875 / 15                                  # = round((durasi audio + 0.47) * 15) / 15 ; 0.47 dtk untuk kembali ke frame pertama
TL = T_END - 0.6                              # mulai fase loop
EPISODE = 35                                  # nomor episode seri: (Hari ke- kolom A) * 3 + slot (pagi 1, siang 2, malam 3)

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
TM = 32.2                        # 5. THE ONE MOMENT: "tidak pernah kembali" (ancang-ancang di "sinyalnya")
CUP0 = 9.6                       # momen kopi di bagian lega "Agustus 1977, teleskop radio di Amerika"
WINK0 = T_END - 3.4
LEFT = [('wave', 0.25, 0.95, 2.0, 2.5), ('point', 5.4, 6.1, 7.2, 7.7), ('point', 16.6, 17.3, 19.6, 20.1), ('point', 23.4, 24.1, 25.0, 25.5),
        ('point', TM - 0.05, TM + 0.45, TM + 1.6, TM + 2.1), ('point', 40.5, 41.2, 42.4, 42.9), ('point', 48.2, 48.9, 49.6, 50.1),
        ('point', 54.88, 55.58, T_END - 1.0, T_END - 0.5)]
RIGHT = [('cup', CUP0, CUP0 + 0.75, CUP0 + 3.0, CUP0 + 3.5), ('thumb', 21.3, 22.0, 22.6, 23.1), ('thumb', 36.9, 37.6, 38.2, 38.7),
         ('thumb', 52.3, 53.0, T_END - 0.95, T_END - 0.45)]
BLINKS = [1.6, 4.4, 7.2, 14.0, 16.8, 19.6, 22.4, 25.2, 28.0, 30.8, 34.6, 37.4, 40.2, 43.0, 45.8, 48.6, 51.4, 54.2, 56.6]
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
    (0, 'Bagaimana jika [sinyal Wow] tahun 1977 adalah [pesan alien]?'),
    (0, 'Sinyal itu cuma muncul [tujuh puluh dua detik],'),
    (0, 'lalu [hilang selamanya].'),
    (1, 'Agustus 1977,'),
    (1, 'teleskop radio di Amerika menangkap [sinyal sangat kuat]'),
    (1, 'dari arah rasi [Sagitarius].'),
    (2, 'Astronom Jerry Ehman [kaget],'),
    (2, 'lalu menulis kata [Wow] di kertas cetakannya.'),
    (2, 'Frekuensinya dekat [frekuensi hidrogen],'),
    (2, 'yang diduga bakal dipakai alien untuk [menyapa].'),
    (3, 'Tapi ini bagian yang bikin [frustrasi].'),
    (3, 'Teleskop diarahkan ke titik yang sama [berkali-kali],'),
    (3, 'dan sinyalnya [tidak pernah kembali].'),
    (3, 'Seperti [notifikasi] yang hilang sebelum sempat kamu buka.'),
    (4, 'Lalu, [penjelasan terbaru].'),
    (4, 'Tahun 2024,'),
    (4, 'peneliti menduga [awan hidrogen] tiba-tiba [menyala],'),
    (4, 'terpicu ledakan [bintang mati] bermagnet super kuat.'),
    (4, 'Ini juga [belum terbukti].'),
    (5, 'Kamu tim [pesan alien],'),
    (5, 'atau tim [fenomena alam]?'),
    (5, 'Penasaran?'),
    (5, '[Like],'),
    (5, '[share] ke temanmu,'),
    (5, 'jawab di [komentar],'),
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
TIMES = [(0.22, 4.67), (5.34, 7.45), (7.75, 8.77), (9.56, 11.24), (11.58, 14.28), (14.39, 15.86), (16.53, 17.97), (18.38, 20.52), (21.22, 23.00), (23.39, 25.71), (26.43, 28.27), (28.95, 31.31), (31.60, 33.02), (33.64, 36.21), (36.93, 38.16), (38.82, 40.13), (40.43, 42.95), (43.41, 45.79), (46.43, 47.49), (48.16, 49.32), (49.54, 50.74), (51.35, 51.85), (52.30, 52.55), (52.84, 53.56), (53.80, 54.61), (54.88, 55.71), (55.99, 57.56)]
SECTIONS = [
    dict(label='01 — sinyal wow', l1='Sinyal WOW!', l2='pesan alien?'),
    dict(label='02 — agustus 1977', l1='Sinyal kuat', l2='dari langit!'),
    dict(label='03 — wow!', l1='Astronom pun', l2='menulis Wow!'),
    dict(label='04 — tak kembali', l1='Dicari lagi,', l2='tak kembali!'),
    dict(label='05 — penjelasan', l1='Penjelasan', l2='terbaru!'),
    dict(label='06 — giliranmu', l1='Kamu tim', l2='yang mana?'),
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

def blackhole(r, t=0.0, inner='', tilt=-8):
    """lubang hitam stiker: cincin belakang, cakram hitam, isi (opsional), cincin depan"""
    def ring(a0, a1, front):
        g = ''
        for rx, w, col in ((1.75, 0.30, LOOK['sun_sh']), (1.62, 0.16, LOOK['sun']), (1.42, 0.07, LOOK['sun_lt'])):
            d = f'M{-rx*r:.1f} 0 A{rx*r:.1f} {rx*r*0.3:.1f} 0 0 {0 if front else 1} {rx*r:.1f} 0'
            if col == LOOK['sun_sh']: g += f'<path d="{d}" stroke="{OUT}" stroke-width="{w*r+12:.1f}" fill="none" stroke-linecap="round"/>'
            g += f'<path d="{d}" stroke="{col}" stroke-width="{w*r:.1f}" fill="none" stroke-linecap="round"/>'
        rx = 1.75
        return g + (f'<path d="M{-rx*r:.1f} 0 A{rx*r:.1f} {rx*r*0.3:.1f} 0 0 {0 if front else 1} {rx*r:.1f} 0" stroke="{PAPER}" stroke-width="{max(3, r*0.035):.1f}" fill="none" '
                    f'stroke-dasharray="{r*0.16:.1f} {r*0.5:.1f}" stroke-dashoffset="{(-1 if front else 1) * r * 0.66 * 2 * round(T_END/2) * t / T_END:.1f}" opacity="0.8"/>')
    s = f'<g transform="rotate({tilt})">' + ring(0, 1, False) + '</g>'
    s += f'<circle r="{r*1.27:.1f}" fill="{LOOK["sun_sh"]}" stroke="{OUT}" stroke-width="5"/><circle r="{r*1.18:.1f}" fill="{LOOK["sun"]}"/><circle r="{r*1.07:.1f}" fill="{LOOK["sun_lt"]}"/><circle r="{r:.1f}" fill="{OUT}"/>' + inner
    return s + f'<g transform="rotate({tilt})">' + ring(0, 1, True) + '</g>'

def noodlebowl(t):
    s = ''
    for i in range(5):
        x = -62 + i * 31
        s += thick(f'M{x} -8 Q{x + 14*math.sin(t*3+i):.1f} -44 {x*0.5:.1f} -74', LOOK['sun_lt'], 11)
    s += tr(0, -118, f'<circle r="46" fill="{LOOK["skin"]}" stroke="{OUT}" stroke-width="6"/><path d="M-46 -10 Q-38 -54 0 -52 Q38 -54 46 -10 Q20 -30 -46 -10 Z" fill="{OUT}"/>' + face(0, 8, 68, 'panic'))
    s += f'<path d="M-112 -14 H112 Q104 84 46 92 H-46 Q-104 84 -112 -14 Z" fill="{PAPER}" stroke="{OUT}" stroke-width="7" stroke-linejoin="round"/>'
    s += f'<path d="M-104 18 H104" stroke="{LOOK["sea_mid"]}" stroke-width="12"/>'
    return s + thick('M66 -16 L138 -128', LOOK['earth'], 8) + thick('M88 -14 L162 -118', LOOK['earth'], 8)

def scope(): # teropong temanmu
    return thick('M0 0 L64 -38', LOOK['sea_mid'], 24) + thick('M64 -38 L84 -50', OUT, 30) + thick('M14 2 L-8 62 M14 2 L40 62', LOOK['earth'], 8)

def spiral(t):
    s = ''
    for j in range(3):
        pts = ' L'.join(f'{(60+i*13)*math.cos(i*0.2 + j*2.094):.1f} {(60+i*13)*0.5*math.sin(i*0.2 + j*2.094):.1f}' for i in range(22))
        s += f'<path d="M{pts}" stroke="{LOOK["sea_mid"]}" stroke-width="26" fill="none" stroke-linecap="round" opacity="0.75"/>'
    return s

# ---------- alat gambar tambahan 12 Des 2026 siang (sinyal Wow) ----------
def star(r, col=None):
    col = col or LOOK['sun']
    p = ' '.join(f'{(r if i % 2 == 0 else r*0.45)*math.cos(math.radians(-90 + i*36)):.1f},{(r if i % 2 == 0 else r*0.45)*math.sin(math.radians(-90 + i*36)):.1f}' for i in range(10))
    return f'<polygon points="{p}" fill="{col}" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'


def bigx(k, s=1.0):
    if k <= 0: return ''
    return (f'<g transform="scale({k*s:.3f})">' + thick('M-70 -70 L70 70', RED, 34) + thick('M70 -70 L-70 70', RED, 34) + '</g>')


def dish(s=1.0, shake=0.0):
    """teleskop radio: titik asal = dasar tiang"""
    g = f'<g transform="scale({s:.3f})">'
    g += f'<path d="M-70 0 L-20 -110 L20 -110 L70 0 Z" fill="{MUTED}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    g += f'<rect x="-90" y="-8" width="180" height="22" rx="8" fill="{LOOK["earth"]}" stroke="{OUT}" stroke-width="6"/>'
    g += f'<g transform="translate(0,-120) rotate({-35 + shake:.1f})">'
    g += f'<path d="M-120 -10 Q0 110 120 -10 Z" fill="{PAPER}" stroke="{OUT}" stroke-width="7" stroke-linejoin="round"/>'
    g += f'<path d="M-80 8 Q0 70 80 8" stroke="{MUTED}" stroke-width="4" fill="none"/>'
    g += f'<path d="M-100 -10 L0 -110 L100 -10" stroke="{OUT}" stroke-width="6" fill="none"/>'
    g += f'<circle cx="0" cy="-112" r="14" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="5"/></g>'
    return g + '</g>'

def waves(t, k, n=3, r0=40, gap=42, col=None, w=9):
    """busur gelombang sinyal yang bergerak ke kiri bawah (ke arah teleskop)"""
    if k <= 0: return ''
    col = col or LOOK['sun']
    g = ''
    for j in range(n):
        ph = ((t * 1.25 + j / n) % 1.0)
        r = r0 + gap * n * (1 - ph)
        g += f'<path d="M{-r*0.7:.1f} {-r*0.7:.1f} A{r:.1f} {r:.1f} 0 0 0 {r*0.7:.1f} {r*0.7:.1f}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" opacity="{k*min(1, ph*3):.2f}"/>'
    return g

def alien(s=1.0, mood='happy', wave_=0.0):
    g = f'<g transform="scale({s/100:.3f})">'
    g += thick(f'M-26 -70 L-40 -112', LOOK['sage_sh'], 8) + thick(f'M26 -70 L40 -112', LOOK['sage_sh'], 8)
    g += f'<circle cx="-40" cy="-116" r="12" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="5"/><circle cx="40" cy="-116" r="12" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="5"/>'
    g += f'<path d="M-62 80 Q-62 40 0 36 Q62 40 62 80 Z" fill="{LOOK["sage_sh"]}" stroke="{OUT}" stroke-width="6"/>'
    if wave_ > 0:
        a = -60 - 40 * wave_
        g += thick(f'M48 52 L{48 + 60*math.cos(math.radians(a)):.1f} {52 + 60*math.sin(math.radians(a)):.1f}', LOOK['sage'], 16)
    g += f'<ellipse cx="0" cy="-20" rx="70" ry="60" fill="{LOOK["sage"]}" stroke="{OUT}" stroke-width="6"/>'
    for sx in (-1, 1):
        g += f'<ellipse cx="{sx*26}" cy="-26" rx="18" ry="24" fill="{OUT}" transform="rotate({sx*-18} {sx*26} -26)"/><circle cx="{sx*26 - 5}" cy="-34" r="6" fill="#fff"/>'
    if mood == 'panic': g += f'<ellipse cx="0" cy="16" rx="10" ry="13" fill="#5a1a14" stroke="{OUT}" stroke-width="4"/>'
    else: g += f'<path d="M-18 10 Q0 26 18 10" stroke="{OUT}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return g + '</g>'

def printout(t, circ=0.0, wow=0.0):
    rows = ['1  1 3  6  1', '  1 2  E 1  ', '1   4  Q  2 ', ' 2  1  U 1 1', '1 1 2  J    ', '  1    5 1 2']
    g = '<rect x="-142" y="-132" width="300" height="276" rx="8" fill="url(#ht)" opacity="0.5"/>'
    g += f'<rect x="-150" y="-140" width="300" height="276" rx="8" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
    for j in range(7): g += f'<circle cx="-132" cy="{-118 + j*38}" r="6" fill="{BG}" stroke="{OUT}" stroke-width="3"/><circle cx="132" cy="{-118 + j*38}" r="6" fill="{BG}" stroke="{OUT}" stroke-width="3"/>'
    for j, r in enumerate(rows):
        g += R.txt(-108, -95 + j * 40, r, 34, 'Anonymous Pro', OUT, weight='700', extra='xml:space="preserve"')
    if circ > 0:
        # lingkaran merah di kolom 6EQUJ5 (digambar bertahap)
        L = 2 * math.pi * 1.0
        g += (f'<ellipse cx="36" cy="-12" rx="34" ry="128" fill="none" stroke="{RED}" stroke-width="8" '
              f'stroke-dasharray="{560*circ:.1f} 900" transform="rotate(-4 36 -12)"/>')
    if wow > 0:
        g += tr(110, -60, R.txt(0, 0, 'Wow!', 64, 'Crimson Text', RED, weight='600', style='italic', anchor='middle'), -14, wow)
    return g

def monitor(t, flat=1.0, spike=0.0):
    g = '<rect x="-142" y="-102" width="300" height="214" rx="16" fill="url(#ht)" opacity="0.5"/>'
    g += f'<rect x="-150" y="-110" width="300" height="214" rx="16" fill="{OUT}"/>'
    g += f'<rect x="-132" y="-92" width="264" height="168" rx="8" fill="{LOOK["sea"]}"/>'
    for j in range(1, 4): g += f'<path d="M-132 {-92 + j*42} H132" stroke="{LOOK["sea_mid"]}" stroke-width="2"/>'
    pts = []
    for i in range(45):
        x = -125 + i * 5.6
        y = 30 + 3 * math.sin(i * 1.7 + t * 9) * flat
        if spike > 0: y -= spike * 95 * math.exp(-((i - 22) / 4.0) ** 2)
        pts.append(f'{x:.1f} {y:.1f}')
    g += f'<path d="M{" L".join(pts)}" stroke="{LOOK["sage"]}" stroke-width="6" fill="none" stroke-linejoin="round"/>'
    g += f'<rect x="-30" y="104" width="60" height="30" fill="{MUTED}" stroke="{OUT}" stroke-width="5"/>'
    return g

def phone_notif(t, t0, gone):
    g = '<rect x="-98" y="-178" width="210" height="370" rx="34" fill="url(#ht)" opacity="0.5"/>'
    g += f'<rect x="-110" y="-190" width="210" height="370" rx="34" fill="{OUT}"/>'
    g += f'<rect x="-94" y="-160" width="178" height="300" rx="16" fill="{LOOK["sea_lt"]}"/>'
    u = t - t0
    if u > 0:
        k = arc_in(u) * (1 - smooth(gone))
        y = -120 + 0 * k
        g += f'<g opacity="{clamp(1 - smooth(gone)):.2f}" transform="translate({-5 + 140*smooth(gone):.1f},{y:.1f}) scale({max(0.01, k):.3f})">'
        g += f'<rect x="-80" y="-30" width="160" height="62" rx="14" fill="{PAPER}" stroke="{OUT}" stroke-width="4"/>'
        g += f'<circle cx="-54" cy="0" r="16" fill="{RED}"/>' + R.txt(-28, -4, 'WOW!', 22, 'Archivo Black', OUT) + f'<path d="M-28 12 H60" stroke="{MUTED}" stroke-width="6" stroke-linecap="round"/></g>'
    return g

def hcloud(t, glow=0.0):
    lobes = [(0, 0, 1.0), (-0.75, 0.15, 0.62), (0.78, 0.12, 0.66), (-0.35, -0.45, 0.6), (0.4, -0.42, 0.58)]
    r = 90
    col = LOOK['sun_lt'] if glow > 0.5 else LOOK['sea_lt']
    g = ''
    if glow > 0: g += f'<circle r="{r*1.9:.1f}" fill="{LOOK["sun"]}" opacity="{0.35*glow:.2f}"/>'
    g += ''.join(f'<circle cx="{x*r:.1f}" cy="{y*r:.1f}" r="{q*r:.1f}" fill="{OUT}" stroke="{OUT}" stroke-width="12"/>' for x, y, q in lobes)
    g += ''.join(f'<circle cx="{x*r:.1f}" cy="{y*r:.1f}" r="{q*r:.1f}" fill="{col}"/>' for x, y, q in lobes)
    g += R.txt(0, 26, 'H', 80, 'Archivo Black', LOOK['sea_mid'] if glow <= 0.5 else LOOK['sun_sh'], anchor='middle')
    return g

def magnetar(t, k):
    if k <= 0: return ''
    g = f'<g transform="scale({k:.3f})">'
    for j, sc in enumerate((1.0, 1.6)):
        g += f'<ellipse cx="0" cy="0" rx="{40*sc:.1f}" ry="{95*sc:.1f}" fill="none" stroke="{LOOK["sea_mid"]}" stroke-width="5" transform="rotate({90*j - 20 + 6*math.sin(t*3):.1f})"/>'
    g += f'<circle r="34" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>' + burst(0, 0, 44, 62, 1, 8, LOOK['sun'], 6)
    return g + '</g>'

T_HOOK = 0.12
T_72 = W_(1, 'tujuh'); T_HILANG = W_(2, 'hilang')
T_1977 = TIMES[3][0]; T_TELE = TIMES[4][0]; T_KUAT = W_(4, 'sinyal'); T_SAGI = W_(5, 'Sagitarius')
T_KAGET = W_(6, 'kaget'); T_WOW = W_(7, 'Wow'); T_FREK = W_(8, 'frekuensi'); T_SAPA = W_(9, 'menyapa')
T_FRUS = W_(10, 'frustrasi'); T_ARAH = TIMES[11][0]; T_KALI = W_(11, 'berkali'); T_PHONE = max(W_(13, 'notifikasi'), TM + 2.3); T_HPGONE = W_(13, 'sebelum')
T_BARU = W_(14, 'penjelasan'); T_2024 = TIMES[15][0]; T_AWAN = W_(16, 'awan'); T_NYALA = W_(16, 'menyala'); T_BINTANG = W_(17, 'bintang'); T_BELUM = W_(18, 'belum')
T_A, T_B = W_(19, 'pesan'), W_(20, 'fenomena')
T_LIKE, T_SHARE, T_KOMEN, T_FOLLOW = TIMES[22][0], TIMES[23][0], W_(24, 'komentar'), W_(25, 'follow')

def collage(k, t):
    bt = t - SEC_START[k]
    s = ''
    sway = math.sin(2 * math.pi * t / per(2.6))
    if k == 0:
        # HOOK: frame 0 = teleskop + gelombang + alien; 0,12 dtk kemudian sinyal menghantam teleskop (layar berkedip)
        u = t - T_HOOK
        hit = arc_in(u, 0.25, 0.15) if u > 0 else 0.0
        gone = smooth((t - T_HILANG) / 0.5)
        g = tr(-175, 150, dish(0.95, -6 * math.sin(u * 30) * away(u, 0.5, 0.3) if u > 0 else 0))
        g += tr(150, -120, waves(t, 1 - gone, 3, 50, 40, LOOK['sun'], 10), 0, 1)
        g += tr(195, -125, alien(70, 'happy', 0.5 + 0.5 * sway), 6 * sway)
        if u > 0: g += burst(-200, 40, 40, 60 + 40 * hit, hit * away(u, 0.9, 0.3), 10, PAPER, 7)
        s += panel(640, 430, g, 's0', LOOK['sea_sh'], 24)
        s += pill(10, -205, 'WOW!', 46, RED, PAPER, -4, hit * away(t, T_72 - 0.2))
        s += tr(-150, -175, counter(pop(t, T_72), '72', 'DETIK', smooth((t - T_HILANG) / 0.4)), -6, 0.75)
        s += pill(40, 205, 'HILANG SELAMANYA', 36, RED, PAPER, 3, pop(t, T_HILANG + 0.15))
    elif k == 1:
        kk = pop(bt, 0.1)
        g = tr(-170, 160, dish(1.05))
        uk = t - T_KUAT
        if uk > 0: g += tr(140, -110, waves(t, 1, 4, 40, 38, RED, 12), 0, 1)
        ug = t - T_SAGI
        if ug > 0:
            pts = [(150, -150), (200, -110), (240, -150), (260, -80), (190, -60)]
            for j, (x, y) in enumerate(pts):
                g += tr(x, y, star(14, LOOK['sun_lt']), 0, arc_in(ug - 0.08 * j))
            d = 'M' + ' L'.join(f'{x} {y}' for x, y in pts[:max(1, int(smooth(ug / 0.6) * len(pts)))])
            g += f'<path d="{d}" stroke="{PAPER}" stroke-width="3" fill="none" stroke-dasharray="8 8" opacity="0.7"/>'
        s += f'<g transform="scale({kk:.3f})">' + panel(640, 430, g, 's1', LOOK['sea_sh'], 24)
        s += tr(-195, -150, calendar(pop(t, T_1977), '1977', 'AGUSTUS').replace('font-size="86"', 'font-size="60"'), -5, 0.85)
        s += pill(110, -205, 'SINYAL SANGAT KUAT', 32, OUT, PAPER, 3, pop(t, T_KUAT + 0.3) * away(t, T_SAGI - 0.2))
        s += pill(80, 205, 'RASI SAGITARIUS', 36, RED, PAPER, -3, pop(t, T_SAGI + 0.2)) + '</g>'
    elif k == 2:
        kk = pop(bt, 0.1)
        pa = away(t, T_FREK - 0.25, 0.35)
        g = fade(tr(80, 0, printout(t, smooth((t - T_WOW) / 0.5), arc_in(t - T_WOW - 0.3)), -3, pop(bt, 0.3)), 0.25 + 0.75 * pa)
        g += fade(tr(-215, 90, human(0, 0, 82, 'panic' if t > T_KAGET else 'happy', LOOK['sea_mid']), 0, pop(bt, 0.5)), pa)
        uf = t - T_FREK
        if uf > 0: g += tr(-150, 0, monitor(t, 1, smooth(uf / 0.5)), 0, arc_in(uf) * 0.85, smear_k(uf))
        us = t - T_SAPA
        if us > 0: g += tr(185, 80, alien(80, 'happy', 0.5 + 0.5 * math.sin(t * 6)), 0, arc_in(us), smear_k(us))
        s += f'<g transform="scale({kk:.3f})">' + panel(640, 430, g, 's2', LOOK['sea_lt'])
        s += pill(-170, -200, 'JERRY EHMAN', 32, OUT, PAPER, -3, pop(t, T_KAGET - 0.4) * away(t, T_FREK - 0.25))
        s += pill(-110, -200, 'FREKUENSI HIDROGEN', 32, OUT, PAPER, -3, pop(t, T_FREK + 0.3))
        s += pill(160, 205, 'MENYAPA?', 38, RED, PAPER, 3, pop(t, T_SAPA + 0.3)) + '</g>'
    elif k == 3:
        s += tr(0, 0, qmark(arc_in(t - T_FRUS) * 2.0 * away(t, T_ARAH - 0.35, 0.25), RED, '!'))
        kp = arc_in(t - T_ARAH + 0.08)
        if kp > 0:
            u = t - TM
            ant = smooth((u + 0.35) / 0.35) if u < 0 else 1.0
            sweep = 10 * math.sin(t * 4) * (1 - smooth(u / 0.2) if u > 0 else 1)
            g = tr(-185, 165, dish(0.9, sweep))
            g += tr(110, -10, monitor(t, 1, 0), 0, 1.0 - 0.03 * ant * (1 if u < 0 else 1 - smooth(u / 0.15)))
            for j in range(5):
                g += tr(-260 + j * 34, -150, f'<rect x="-6" y="-34" width="12" height="68" rx="6" fill="{PAPER}" stroke="{OUT}" stroke-width="4"/>', 8, arc_in(t - T_KALI - 0.18 * j) * away(t, TM - 0.4))
            if u > 0:
                g += burst(110, -10, 150, 200, (0.8 + 0.2 * arc_in(u - 0.1, 0.18, 0.08)) * away(u, 1.1) if u > 0.1 else 0, 14, RED, 10)
                g += tr(110, -10, bigx(arc_in(u - 0.05, 0.22, 0.14), 1.05), -5, 1, smear_k(u - 0.05))
            up = t - T_PHONE
            if up > 0:
                g = fade(g, 1 - 0.7 * smooth(up / 0.3))
                g += tr(0, 10, phone_notif(t, T_PHONE + 0.25, (t - T_HPGONE - 0.6) / 0.4), -4, arc_in(up) * 0.95, smear_k(up))
            s += tr(0, 0, panel(640, 430, g, 's3', LOOK['sea_lt']), 0, kp)
            s += pill(-150, -200, 'BERKALI-KALI', 32, OUT, PAPER, -3, pop(t, T_KALI + 0.2) * away(t, TM - 0.5))
            s += pill(40, 200, 'TIDAK PERNAH KEMBALI', 36, RED, PAPER, -3, (arc_in(u - 0.25, 0.2, 0.14) if u > 0.25 else 0))
    elif k == 4:
        kk = pop(bt, 0.1)
        g = tr(-120, 10, hcloud(t, smooth((t - T_NYALA) / 0.3)), 2 * sway, pop(bt, 0.3))
        ub = t - T_BINTANG
        if ub > 0: g += tr(175, 40, magnetar(t, arc_in(ub)), 0, 1, smear_k(ub)) + arrow(120, 40, 20, 20, smooth((ub - 0.4) / 0.4))
        s += f'<g transform="scale({kk:.3f})">' + panel(640, 430, g, 's4', LOOK['sea_sh'], 22)
        s += pill(-60, -205, 'PENJELASAN TERBARU', 32, OUT, PAPER, -3, pop(t, T_BARU) * away(t, T_2024 - 0.1))
        s += tr(-200, -150, calendar(pop(t, T_2024), '2024', 'STUDI').replace('font-size="86"', 'font-size="60"'), -5, 0.8)
        s += pill(-120, 150, 'AWAN HIDROGEN', 30, PAPER, OUT, -3, pop(t, T_AWAN) * away(t, T_BELUM - 0.2))
        s += pill(150, -195, 'BINTANG MATI', 32, OUT, PAPER, 3, pop(t, T_BINTANG + 0.3))
        s += pill(0, 205, 'BELUM TERBUKTI', 38, RED, PAPER, -2, pop(t, T_BELUM)) + '</g>'
    else:
        s += closing(t, 'PESAN ALIEN', 'FENOMENA ALAM', T_A, T_B, T_LIKE, T_SHARE, T_KOMEN, T_FOLLOW)

    if k != len(SECTIONS) - 1:
        s = f'<g transform="scale({1.26 if k == 0 else 1.34})">{s}</g>'
    return s
def cap2(k):
    if k <= 0: return ''
    return (f'<g transform="rotate(-6) scale({k:.3f})">' + burst(0, 0, 190, 235, 1, 16, RED, 10)
            + f'<rect x="-160" y="-66" width="320" height="130" rx="22" fill="{OUT}"/>' + R.txt(0, 30, 'TWIST', 84, 'Archivo Black', PAPER, anchor='middle') + '</g>')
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
