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
AUDIO = os.environ.get('WHATIF_AUDIO', os.path.join(HERE, '..', '..', 'audio', '2026-12-06_pagi.mp3'))
W, H, FPS, DRAW_FPS = 1080, 1920, 30, 15     # on twos: 15 gambar unik per detik, tiap gambar tampil 2 frame
T_END = 39.8                                  # = round((durasi audio + 0.47) * 15) / 15 ; 0.47 dtk untuk kembali ke frame pertama
TL = T_END - 0.6                              # mulai fase loop
EPISODE = 16                                  # nomor episode seri: (Hari ke- kolom A) * 3 + slot (pagi 1, siang 2, malam 3)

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
TM = 28.42                       # 5. THE ONE MOMENT: "menguap habis" -> ledakan
CUP0 = 18.90                      # momen kopi di bagian tenang "Tapi ada versi yang lebih aneh"
WINK0 = 36.60
LEFT = [('wave', 0.25, 0.95, 2.0, 2.5), ('point', 4.06, 4.76, 6.16, 6.66),
        ('point', 13.59, 14.29, 15.79, 16.29),
        ('point', TM - 0.05, TM + 0.45, 30.02, 30.52),
        ('point', 35.67, 36.37, T_END - 1.0, T_END - 0.5)]
RIGHT = [('thumb', 9.26, 9.96, 11.26, 11.76), ('cup', CUP0, CUP0 + 0.75, CUP0 + 3.0, CUP0 + 3.5),
         ('thumb', 35.97, 36.67, T_END - 0.95, T_END - 0.45)]
BLINKS = [1.6, 3.36, 10.36, 15.99, 22.9, 27.31, 31.42, 37.97]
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
    (0, 'Bagaimana jika lubang hitam [dua senti] muncul di [kamarmu]?'),
    (1, 'Ukurannya sebesar [kelereng].'),
    (1, 'Tapi beratnya sama dengan [seluruh planet Bumi].'),
    (2, 'Dari jarak [satu meter],'),
    (2, 'tarikannya [empat puluh triliun kali] gravitasi Bumi.'),
    (3, '[Kasur], [HP], lalu [dinding kamarmu] tersedot.'),
    (3, 'Akhirnya [Bumi ikut hancur].'),
    (4, 'Tapi ada versi yang [lebih aneh].'),
    (4, 'Kalau beratnya cuma [seberat mobil],'),
    (4, 'ukurannya jauh [lebih kecil dari atom].'),
    (5, 'Menurut teori [Stephen Hawking],'),
    (5, 'ia [menguap habis] dalam kurang dari [sepersejuta detik].'),
    (5, 'Itu ledakan setara lebih dari [sejuta bom Hiroshima].'),
    (6, 'Mana lebih ngeri, A [seberat Bumi] atau B [seberat mobil]?'),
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
TIMES = [(0.34, 3.19), (3.76, 5.05), (5.39, 8.14), (8.86, 10.09), (10.36, 13.25), (13.39, 17.02), (17.15, 18.56), (18.60, 21.32), (21.94, 23.60), (24.00, 25.83), (26.51, 27.86), (28.25, 31.17), (31.82, 34.70), (35.47, 38.99)]
SECTIONS = [
    dict(label='01 — kamarmu', l1='Lubang hitam', l2='2 cm!'),
    dict(label='02 — kelereng', l1='Sekecil kelereng,', l2='seberat Bumi.'),
    dict(label='03 — tarikan', l1='Tarikannya', l2='40 triliun×'),
    dict(label='04 — tersedot', l1='Semua', l2='tersedot.'),
    dict(label='05 — versi 2', l1='Seberat mobil,', l2='lebih kecil.'),
    dict(label='06 — hawking', l1='Lalu…', l2='meledak!'),
    dict(label='07 — giliranmu', l1='Mana lebih', l2='ngeri?'),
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

# ---------- adegan besar ----------
PW, PH = 1260, 660          # ukuran panel adegan (koordinat kolase; tampil ±930 x 520 px)

def _rng(n, seed):
    out, x = [], seed
    for _ in range(n):
        x = (x * 1103515245 + 12345) % 2147483648
        out.append(x / 2147483648)
    return out

STAR_R = _rng(240, 7)

def stars(t, n=60, w=PW, h=PH, col=None, tw=True):
    col = col or PAPER
    s = ''
    for i in range(n):
        x = (STAR_R[3*i] - 0.5) * w; y = (STAR_R[3*i+1] - 0.5) * h; r = 1.5 + 3.5 * STAR_R[3*i+2]
        a = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(2 * math.pi * t / per(2.0 + 3 * STAR_R[3*i+2]) + i)) if tw else 0.9
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{col}" opacity="{a:.2f}"/>'
    return s

def panel(k, bg, inner, cid, st=1.0, rot=0.0, w=PW, h=PH):
    """panel adegan: bayangan halftone, latar, isi terpotong rapi, bingkai tebal"""
    if k <= 0: return ''
    return (f'<g transform="rotate({rot:.2f}) scale({k/math.sqrt(st):.4f},{k*st:.4f})">'
            f'<clipPath id="{cid}"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="26"/></clipPath>'
            f'<rect x="{-w/2+16}" y="{-h/2+16}" width="{w}" height="{h}" rx="26" fill="url(#ht)" opacity="0.55"/>'
            f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="26" fill="{bg}"/>'
            f'<g clip-path="url(#{cid})">{inner}</g>'
            f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="26" fill="none" stroke="{OUT}" stroke-width="8"/></g>')

def glow(r, col, op=0.35, n=4):
    s = ''
    for j in range(n, 0, -1):
        s += f'<circle r="{r*(1+0.22*j):.1f}" fill="{col}" opacity="{op/(j+0.6):.3f}"/>'
    return s

def blackhole(r, t, disk=1.0, spin=1.0):
    """lubang hitam: piringan panas miring + cincin cahaya + inti hitam"""
    s = glow(r * 1.6, LOOK['sun'], 0.22 * disk)
    rx, ry = r * 2.9, r * 0.78
    if disk > 0:
        s += f'<g opacity="{disk:.2f}">'
        s += f'<ellipse rx="{rx:.1f}" ry="{ry:.1f}" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="6"/>'
        s += f'<ellipse rx="{rx*0.72:.1f}" ry="{ry*0.62:.1f}" fill="{LOOK["sun_sh"]}"/>'
        s += f'<ellipse rx="{rx*0.5:.1f}" ry="{ry*0.42:.1f}" fill="{LOOK["sun_lt"]}"/>'
        for j in range(10):          # gumpalan panas berputar
            a = 2 * math.pi * (j / 10 + spin * t / per(1.4))
            px, py = math.cos(a) * rx * 0.84, math.sin(a) * ry * 0.84
            if math.sin(a) < 0:
                s += f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{r*0.32:.1f}" ry="{r*0.07:.1f}" fill="{LOOK["sun_lt"]}" opacity="0.85"/>'
        s += '</g>'
    s += f'<circle r="{r*1.12:.1f}" fill="none" stroke="{LOOK["sun_lt"]}" stroke-width="{r*0.16:.1f}" opacity="{0.9*disk:.2f}"/>'
    s += f'<circle r="{r:.1f}" fill="{OUT}" stroke="{OUT}" stroke-width="4"/>'
    if disk > 0:   # sisi depan piringan menutup bagian bawah inti
        s += f'<g opacity="{disk:.2f}"><path d="M{-rx:.1f} 0 A{rx:.1f} {ry:.1f} 0 0 0 {rx:.1f} 0 L{rx*0.5:.1f} 0 A{rx*0.5:.1f} {ry*0.42:.1f} 0 0 1 {-rx*0.5:.1f} 0 Z" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
        for j in range(10):
            a = 2 * math.pi * (j / 10 + spin * t / per(1.4))
            px, py = math.cos(a) * rx * 0.84, math.sin(a) * ry * 0.84
            if math.sin(a) >= 0:
                s += f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{r*0.32:.1f}" ry="{r*0.07:.1f}" fill="{LOOK["sun_lt"]}" opacity="0.9"/>'
        s += '</g>'
    return s

def bigtext(x, y, text, size, fg=None, bg=None, rot=0, k=1.0, pad=34):
    """label besar bergaya stiker (untuk angka & kata kunci)"""
    if k <= 0: return ''
    fg = fg or PAPER; bg = bg or RED
    n = len(text.replace('&lt;', '<').replace('&gt;', '>').replace('&amp;', '&'))
    w = n * size * 0.66 + 2 * pad; h = size * 1.35
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({k:.3f})">'
            f'<rect x="{-w/2+10:.0f}" y="{-h/2+10:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{h/2:.0f}" fill="url(#ht)" opacity="0.6"/>'
            f'<rect x="{-w/2:.0f}" y="{-h/2:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{h/2:.0f}" fill="{bg}" stroke="{OUT}" stroke-width="7"/>'
            + R.txt(0, size * 0.36, text, size, 'Archivo Black', fg, anchor='middle') + '</g>')

def rays(r0, r1, n, col, k, w=14, rot=0.0, op=1.0):
    if k <= 0: return ''
    s = f'<g opacity="{op:.2f}">'
    for i in range(n):
        a = math.radians(i * 360 / n + rot)
        s += (f'<path d="M{math.cos(a)*r0*k:.1f} {math.sin(a)*r0*k:.1f} L{math.cos(a)*r1*k:.1f} {math.sin(a)*r1*k:.1f}" '
              f'stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
    return s + '</g>'

def closing_ab(t, A, B, T_A, T_B, iconA='', iconB=''):
    """CTA satu pertanyaan A/B (aturan 5 Des): dua kartu besar + ajakan jawab di komentar"""
    s = ''
    for x, rot, lab, txt, icon, t0 in [(-315, -3, 'A', A, iconA, T_A), (315, 3, 'B', B, iconB, T_B)]:
        u = t - t0
        if u <= 0: continue
        k = arc_in(u); st = smear_k(u)
        g = f'<g transform="translate({x},-40) rotate({rot}) scale({k/math.sqrt(st):.3f},{k*st:.3f})">'
        g += f'<rect x="-262" y="-262" width="540" height="560" rx="30" fill="url(#ht)" opacity="0.55"/>'
        g += f'<rect x="-280" y="-280" width="560" height="560" rx="30" fill="{LOOK["sea_sh"]}" stroke="{OUT}" stroke-width="8"/>'
        g += f'<g transform="translate(0,-40)">{icon}</g>'
        g += f'<circle cx="-205" cy="-205" r="54" fill="{RED}" stroke="{OUT}" stroke-width="6"/>' + R.txt(-205, -184, lab, 62, 'Archivo Black', PAPER, anchor='middle')
        g += R.txt(0, 220, txt, 46, 'Archivo Black', PAPER, anchor='middle')
        s += g + '</g>'
    if t > T_B + 0.5:
        a = smooth((t - T_B - 0.5) / 0.3)
        s += f'<g opacity="{a:.2f}" transform="translate(0,{330 + (1-a)*16:.1f})">' + R.txt(0, 0, 'Jawab A atau B di komentar', 50, 'Crimson Text', RED, weight='600', style='italic', anchor='middle') + '</g>'
    return s

T_2CM = W_(0, 'dua'); T_ROOM = W_(0, 'kamarmu')
T_MARB = W_(1, 'kelereng'); T_EARTH = W_(2, 'seluruh')
T_1M = W_(3, 'satu'); T_40 = W_(4, 'empat')
T_BED = W_(5, 'Kasur'); T_HP = W_(5, 'HP'); T_WALL = W_(5, 'dinding'); T_CRUSH = W_(6, 'Bumi')
T_ODD = W_(7, 'lebih'); T_CAR = W_(8, 'seberat'); T_ATOM = W_(9, 'lebih kecil')
T_HAWK = W_(10, 'Stephen'); T_MICRO = W_(11, 'sepersejuta'); T_HIRO = W_(12, 'sejuta')
T_A, T_B = W_(13, 'A'), W_(13, 'B')

def bed(x, y, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s:.3f})">'
    g += f'<rect x="-190" y="-20" width="380" height="90" rx="12" fill="{LOOK["earth"]}" stroke="{OUT}" stroke-width="6"/>'
    g += f'<rect x="-190" y="-60" width="380" height="60" rx="16" fill="{LOOK["sage"]}" stroke="{OUT}" stroke-width="6"/>'
    g += f'<rect x="-175" y="-95" width="120" height="50" rx="22" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
    g += f'<rect x="-205" y="-120" width="26" height="210" rx="8" fill="{LOOK["earth"]}" stroke="{OUT}" stroke-width="6"/>'
    return g + '</g>'

def phone(x, y, s=1.0, rot=0):
    g = f'<g transform="translate({x},{y}) rotate({rot}) scale({s:.3f})">'
    g += f'<rect x="-40" y="-72" width="80" height="144" rx="14" fill="{OUT}"/><rect x="-32" y="-60" width="64" height="112" rx="6" fill="{LOOK["sea_lt"]}"/>'
    return g + '</g>'

def bricks(x, y, s=1.0, rot=0):
    g = f'<g transform="translate({x},{y}) rotate({rot}) scale({s:.3f})">'
    for r_ in range(3):
        for c_ in range(3):
            g += f'<rect x="{-75 + c_*50 + (r_%2)*25}" y="{-45 + r_*30}" width="48" height="28" fill="{LOOK["earth"]}" stroke="{OUT}" stroke-width="4"/>'
    return g + '</g>'

def car(x, y, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s:.3f})">'
    g += f'<path d="M-170 20 L-170 -30 Q-160 -50 -120 -55 L-70 -110 Q-60 -118 -40 -118 L70 -118 Q90 -118 100 -105 L140 -55 Q170 -50 175 -30 L175 20 Z" fill="{LOOK["sea_mid"]}" stroke="{OUT}" stroke-width="7" stroke-linejoin="round"/>'
    g += f'<path d="M-55 -100 L-10 -100 L-10 -58 L-95 -58 Z M10 -100 L65 -100 L100 -58 L10 -58 Z" fill="{LOOK["sea_lt"]}" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    for wx in (-100, 105):
        g += f'<circle cx="{wx}" cy="22" r="40" fill="{OUT}"/><circle cx="{wx}" cy="22" r="16" fill="{MUTED}"/>'
    return g + '</g>'

def atom(r, t):
    s = ''
    for a in (0, 60, 120):
        s += f'<ellipse rx="{r:.1f}" ry="{r*0.36:.1f}" fill="none" stroke="{LOOK["sea_lt"]}" stroke-width="6" transform="rotate({a})"/>'
        e = 2 * math.pi * t / per(1.2) + a
        s += f'<circle cx="{r*math.cos(e):.1f}" cy="{r*0.36*math.sin(e):.1f}" r="10" fill="{LOOK["sun"]}" transform="rotate({a})"/>'
    s += f'<circle r="{r*0.2:.1f}" fill="{RED}" stroke="{OUT}" stroke-width="5"/>'
    return s

def scene_room(t, pull=0.0):
    s = f'<rect x="{-PW/2}" y="{-PH/2}" width="{PW}" height="{PH}" fill="{LOOK["sea"]}"/>'
    s += f'<rect x="{-PW/2}" y="190" width="{PW}" height="200" fill="{LOOK["sea_sh"]}"/>'
    # jendela malam
    s += f'<g transform="translate(-420,-150)"><rect x="-130" y="-110" width="260" height="220" rx="10" fill="{LOOK["sea_sh"]}" stroke="{OUT}" stroke-width="8"/>'
    s += stars(t, 14, 240, 200) + f'<g transform="translate(60,-45)">' + moon(34) + '</g>'
    s += f'<path d="M0 -110 V110 M-130 0 H130" stroke="{OUT}" stroke-width="8"/></g>'
    s += f'<g transform="rotate({-4*pull:.2f})">' + bed(-260, 200) + '</g>'
    s += phone(380, 215, 0.8, 15 + 30 * pull)
    return s

def collage(k, t):
    bt = t - SEC_START[k]
    s = ''
    if k == 0:
        # HOOK: kamar gelap, lubang hitam melayang & berdenyut sejak frame pertama
        pul = 1 + 0.05 * math.sin(2 * math.pi * t / per(0.9))
        inner = scene_room(t, 0.4)
        inner += f'<g transform="translate(130,-70) scale({pul:.3f})">' + blackhole(62, t) + '</g>'
        inner += f'<path d="M-20 -70 Q60 -20 130 -70" stroke="{LOOK["sun_lt"]}" stroke-width="4" fill="none" opacity="0.5"/>'
        s += panel(1.0, LOOK['sea'], inner, 'c0')
        s += bigtext(330, -250, '2 CM', 80, k=pop(t, T_2CM), rot=6)
        s += bigtext(-330, 290, 'DI KAMARMU?', 54, bg=PAPER, fg=OUT, k=pop(t, T_ROOM), rot=-4)
    elif k == 1:
        kk = pop(bt, 0.05); st = smear_k(bt - 0.05)
        lvl = smooth((t - T_EARTH) / 0.8)
        tilt = -14 * smooth((t - T_MARB) / 0.5) * (1 - lvl)
        inner = stars(t, 70)
        inner += f'<g transform="translate(0,40)">'
        inner += f'<path d="M-60 260 L60 260 L20 0 L-20 0 Z" fill="{MUTED}" stroke="{OUT}" stroke-width="7" stroke-linejoin="round"/>'
        inner += f'<g transform="rotate({tilt:.2f})"><rect x="-430" y="-14" width="860" height="28" rx="12" fill="{PAPER}" stroke="{OUT}" stroke-width="7"/>'
        ang = math.radians(tilt)
        inner += '</g>'
        for side, xo in ((-1, -400), (1, 400)):
            py = side * 400 * math.sin(ang)
            inner += f'<g transform="translate({xo},{py:.1f})"><path d="M-110 120 L110 120 L70 160 L-70 160 Z" fill="{PAPER}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
            inner += f'<path d="M-100 120 L0 0 L100 120" stroke="{OUT}" stroke-width="4" fill="none"/>'
            if side < 0:
                inner += f'<g transform="translate(0,95) scale({pop(t, T_MARB - 0.3):.3f})">' + blackhole(16, t) + '</g>'
            elif t > T_EARTH - 0.2:
                inner += f'<g transform="translate(0,20) scale({pop(t, T_EARTH - 0.2):.3f})">' + earth(100, t * 0.05) + '</g>'
            inner += '</g>'
        inner += '</g>'
        s += panel(kk, LOOK['sea_sh'], inner, 'c1', st)
        s += bigtext(-400, -270, '≈ 2 CM', 50, bg=PAPER, fg=OUT, k=pop(t, T_MARB), rot=-5)
        s += bigtext(330, -270, '= 1 BUMI', 62, k=pop(t, T_EARTH), rot=5)
    elif k == 2:
        kk = pop(bt, 0.05); st = smear_k(bt - 0.05)
        inner = stars(t, 70)
        inner += f'<g transform="translate(-380,40)">' + blackhole(54, t) + '</g>'
        d = smooth((t - T_1M) / 0.6)
        inner += f'<path d="M-250 180 L{-250 + 560*d:.1f} 180" stroke="{PAPER}" stroke-width="8" stroke-dasharray="26 18"/>'
        if d > 0.6: inner += R.txt(30, 160, '1 meter', 46, 'Crimson Text', PAPER, weight='600', style='italic', anchor='middle')
        pull = smooth((t - T_40) / 1.0)
        inner += f'<g transform="translate({380 - 40*pull:.1f},90) scale({1 + 0.25*pull:.3f},{1 - 0.15*pull:.3f})">' + person(0, 0, 150, 'panic' if pull > 0.1 else 'happy') + '</g>'
        if pull > 0: inner += speed_lines(330, 60, math.pi, 4, 120, 0.6 * pull)
        s += panel(kk, LOOK['sea_sh'], inner, 'c2', st)
        if t > T_40:
            u = clamp((t - T_40) / 1.3)
            n = int(40 * (u ** 3) * 1e12) if u < 1 else 40_000_000_000_000
            s += bigtext(0, -230, f'{n:,}'.replace(',', '.') + '×', 66, k=pop(t, T_40), rot=-2)
    elif k == 3:
        kk = pop(bt, 0.05); st = smear_k(bt - 0.05)
        crush = smooth((t - T_CRUSH) / 0.5)
        inner = f'<rect x="{-PW/2}" y="{-PH/2}" width="{PW}" height="{PH}" fill="{LOOK["sea_sh"]}"/>' + stars(t, 50)
        if crush < 1:
            inner += f'<g opacity="{1-crush:.2f}">'
            for t0, fn, a0 in ((T_BED, lambda: bed(0, 0, 0.8), 200), (T_HP, lambda: phone(0, 0, 1.5, 0), 320), (T_WALL, lambda: bricks(0, 0, 1.8, 0), 80)):
                u = t - t0
                if u <= 0: continue
                p = clamp(u / 2.3)
                rr = 520 * (1 - p) ** 1.3; a = math.radians(a0 + 300 * p)
                sc = max(0.0, 1 - p ** 1.6); stretch = 1 + 1.2 * p
                inner += f'<g transform="translate({rr*math.cos(a):.1f},{rr*math.sin(a)*0.55:.1f}) rotate({math.degrees(a)+90:.1f}) scale({sc/stretch:.3f},{sc*stretch:.3f})">' + fn() + '</g>'
            inner += f'<g transform="scale({1 + 0.1*smooth((t - T_BED)/2):.3f})">' + blackhole(70, t, spin=2.0) + '</g></g>'
        if crush > 0:
            ke = arc_in(t - T_CRUSH)
            inner += f'<g transform="scale({ke:.3f})">' + earth(230, 0.1)
            for a in range(0, 360, 45):
                L = 230 * crush
                inner += f'<path d="M0 0 L{math.cos(math.radians(a))*L*0.5:.1f} {math.sin(math.radians(a+20))*L*0.5:.1f} L{math.cos(math.radians(a))*L:.1f} {math.sin(math.radians(a))*L:.1f}" stroke="{RED}" stroke-width="12" fill="none" stroke-linejoin="round"/>'
            inner += blackhole(34, t, 0.6) + '</g>'
        s += panel(kk, LOOK['sea_sh'], inner, 'c3', st)
        s += bigtext(0, 280, 'BUMI HANCUR', 58, k=pop(t, T_CRUSH + 0.2), rot=-3)
    elif k == 4:
        kk = pop(bt, 0.05); st = smear_k(bt - 0.05)
        inner = f'<rect x="{-PW/2}" y="{-PH/2}" width="{PW}" height="{PH}" fill="{LOOK["sea"]}"/>'
        inner += f'<rect x="{-PW/2}" y="150" width="{PW}" height="200" fill="{LOOK["sea_sh"]}"/>'
        shrink = 1 - 0.985 * smooth((t - T_ATOM) / 0.9)
        if t > T_CAR - 0.2:
            inner += f'<g transform="translate(-220,120) scale({pop(t, T_CAR - 0.2) * shrink:.3f})">' + car(0, 0, 1.4) + '</g>'
        if t > T_ATOM:
            ka = arc_in(t - T_ATOM - 0.4)
            inner += f'<g transform="translate(270,-20) scale({ka:.3f})"><circle r="210" fill="{LOOK["sea_sh"]}" stroke="{PAPER}" stroke-width="14"/>'
            inner += atom(150, t) + f'<circle cx="60" cy="-80" r="5" fill="{PAPER}"/><path d="M150 150 L250 250" stroke="{PAPER}" stroke-width="30" stroke-linecap="round"/></g>'
            inner += f'<circle cx="-220" cy="110" r="{6*ka:.1f}" fill="{OUT}" stroke="{LOOK["sun_lt"]}" stroke-width="3"/>'
        if t < T_CAR:
            inner += f'<g transform="translate(0,-40)">' + qmark(pop(t, T_ODD) * 1.6, RED, '?!') + '</g>'
            inner += f'<g opacity="{1 - smooth((t - T_CAR + 0.3) / 0.3):.2f}">' + bigtext(0, 180, 'VERSI 2', 90, bg=PAPER, fg=OUT, k=pop(bt, 0.2), rot=-3) + '</g>'
        s += panel(kk, LOOK['sea'], inner, 'c4', st)
        s += bigtext(-300, -260, '1 TON', 62, bg=PAPER, fg=OUT, k=pop(t, T_CAR), rot=-5)
        s += bigtext(250, 280, '&lt; ATOM', 66, k=pop(t, T_ATOM + 0.4), rot=4)
    elif k == 5:
        # THE ONE MOMENT: lubang hitam kecil menguap -> kilat putih memenuhi panel
        u = t - TM
        kk = pop(bt, 0.05); st = smear_k(bt - 0.05)
        if -0.35 <= u < 0: kk *= 1 - 0.05 * smooth((u + 0.35) / 0.35)
        flash = smooth(u / 0.12) * (1 - 0.6 * smooth((u - 0.6) / 0.8)) if u >= 0 else 0
        inner = stars(t, 70)
        if u < 0.1:
            inner += f'<g transform="scale({1 + 0.6*smooth((u + 1.0)/1.0) if u > -1 else 1:.3f})">' + blackhole(36, t, spin=3) + '</g>'
        if u >= 0:
            inner += f'<rect x="{-PW/2}" y="{-PH/2}" width="{PW}" height="{PH}" fill="{LOOK["sun_sh"]}" opacity="{smooth(u/0.15):.2f}"/>'
            inner += f'<circle r="{(900 - 560*smooth((u - 0.3)/0.6))*smooth(u/0.2):.1f}" fill="{LOOK["sun"]}"/>'
            inner += f'<circle r="{(700 - 520*smooth((u - 0.3)/0.6))*smooth(u/0.18):.1f}" fill="{LOOK["sun_lt"]}"/>'
            inner += f'<circle r="{(500 - 400*smooth((u - 0.3)/0.6))*smooth(u/0.15):.1f}" fill="{PAPER}"/>'
            inner += rays(190, 420, 16, PAPER, arc_in(u, 0.15, 0.1), 18, rot=6 * u)
            inner += rays(240, 470, 16, RED, arc_in(u - 0.05, 0.18, 0.08), 12, rot=11 - 4 * u, op=1 - smooth((u - 1.6) / 0.4))
        s += panel(kk, LOOK['sea_sh'], inner, 'c5', st)
        s += bigtext(-300, -270, 'TEORI HAWKING', 40, bg=PAPER, fg=OUT, k=pop(t, T_HAWK), rot=-4)
        s += bigtext(250, -170, '&lt; 0,000001 DETIK', 46, k=pop(t, T_MICRO), rot=3)
        s += bigtext(0, 270, '&gt; 1 JUTA BOM HIROSHIMA', 42, bg=OUT, fg=PAPER, k=pop(t, T_HIRO), rot=-2)
    else:
        iconA = f'<g transform="translate(-100,0)">' + blackhole(34, t) + f'</g><text x="10" y="14" font-family="Archivo Black" font-size="56" fill="{PAPER}">=</text><g transform="translate(140,0)">' + earth(85, 0.1) + '</g>'
        iconB = f'<g transform="translate(0,20) scale(0.95)">' + car(0, 0, 1.0) + '</g>' + rays(120, 180, 12, LOOK['sun'], 1.0, 12)
        s += closing_ab(t, 'SEBERAT BUMI', 'SEBERAT MOBIL', T_A, T_B, iconA, iconB)
    return f'<g transform="translate(0,45)">{s}</g>'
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
