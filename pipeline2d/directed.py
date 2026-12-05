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
AUDIO = os.environ.get('WHATIF_AUDIO', os.path.join(HERE, '2026-12-03_malam.mp3'))
W, H, FPS, DRAW_FPS = 1080, 1920, 30, 15     # on twos: 15 gambar unik per detik, tiap gambar tampil 2 frame
T_END = 38.4                                  # = round((durasi audio + 0.47) * 15) / 15 ; 0.47 dtk untuk kembali ke frame pertama
TL = T_END - 0.6                              # mulai fase loop
EPISODE = None                                # nomor episode seri: (Hari ke- kolom A) * 3 + slot (pagi 1, siang 2, malam 3)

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
TM = 8.18                       # 5. THE ONE MOMENT: kata "makhluk paling kecil" (ancang-ancang di "justru")
CUP0 = 31.0
WINK0 = 36.55
LEFT = [('wave', 0.25, 0.95, 2.05, 2.55), ('point', 2.75, 3.45, 4.85, 5.35),
        ('point', TM - 0.05, TM + 0.45, 8.95, 9.4),
        ('point', 9.65, 10.35, 16.85, 17.35), ('point', 18.35, 19.05, 22.65, 23.15),
        ('point', 35.6, 36.3, T_END - 1.0, T_END - 0.5)]
RIGHT = [('thumb', 27.8, 28.5, 30.3, 30.8), ('cup', CUP0, CUP0 + 0.75, CUP0 + 3.0, CUP0 + 3.5),
         ('thumb', 35.95, 36.65, T_END - 0.95, T_END - 0.45)]
BLINKS = [1.6, 4.4, 7.0, 12.0, 15.6, 20.3, 25.6, 29.1, 36.0]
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
    return smooth((t - (TM - 0.35)) / 0.35) * (1 - smooth((t - 9.0) / 0.3))
C.MOMENT_W = MOMENT_W

def GAZE(t):
    """3. mata Uncle Yons melihat ke fokus (kolase di kiri atas); saat MOMENT lebih tajam"""
    base = (-3.0, -3.5)
    m = MOMENT_W(t)
    return (base[0] - 3 * m, base[1] - 3 * m)
C.GAZE = GAZE

# ---------- naskah & waktu ----------
CHUNKS = [
    (0, 'Kalau matahari [berubah drastis],'),
    (0, 'kamu mungkin mengira yang paling menderita adalah [manusia].'),
    (0, 'Padahal yang pertama kena justru [makhluk paling kecil].'),
    (1, '[Fitoplankton],'),
    (1, 'tumbuhan [mikroskopis] di laut,'),
    (1, 'menghasilkan sekitar [setengah oksigen] di Bumi dan jadi dasar [rantai makanan] laut.'),
    (2, 'Kalau mereka [terganggu],'),
    (2, '[ikan kecil] kelaparan,'),
    (2, 'lalu [ikan besar], lalu [kita].'),
    (3, 'Di darat, [petani] langsung merasakannya lewat [gagal panen].'),
    (4, 'Sementara itu, hewan di sekitar [celah panas laut dalam] mungkin [paling aman],'),
    (4, 'karena sumber makanannya [tidak bergantung] pada matahari.'),
    (5, '[Tag teman] yang menurutmu bakal [paling panik]!'),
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
TIMES = [(0.36, 2.19), (2.52, 5.29), (5.92, 8.78), (9.51, 10.34), (10.79, 12.43), (12.75, 17.35),
         (18.24, 19.39), (19.76, 20.98), (21.33, 23.15), (23.98, 27.15), (27.64, 31.79), (32.18, 34.77), (35.60, 37.76)]
SECTIONS = [
    dict(label='01 — matahari', l1='Matahari berubah,', l2='siapa kena?'),
    dict(label='02 — fitoplankton', l1='Si kecil penghasil', l2='oksigen.'),
    dict(label='03 — rantai makanan', l1='Lalu terjadi', l2='efek domino.'),
    dict(label='04 — di darat', l1='Di darat,', l2='gagal panen.'),
    dict(label='05 — laut dalam', l1='Yang paling aman?', l2='Laut dalam.'),
    dict(label='06 — giliranmu', l1='Tag teman yang', l2='paling panik!'),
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
def sun_disc(t, drastic, mood):
    s = '<circle cx="18" cy="16" r="240" fill="url(#ht)" opacity="0.45"/>'
    rot = (t * (14 + 40 * drastic)) if t > 0 else 0.0
    for i in range(14):
        a = math.radians(i * 360 / 14 + rot)
        L = 230 + (40 + 30 * math.sin(t * 9 + i * 1.7)) * drastic
        b1, b2 = math.radians(i * 360 / 14 + rot - 7), math.radians(i * 360 / 14 + rot + 7)
        s += (f'<path d="M{170*math.cos(b1):.1f} {170*math.sin(b1):.1f} L{L*math.cos(a):.1f} {L*math.sin(a):.1f} '
              f'L{170*math.cos(b2):.1f} {170*math.sin(b2):.1f} Z" fill="{RED if i % 2 else LOOK["sun"]}" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>')
    wob = 1 + 0.04 * drastic * math.sin(t * 13)
    s += f'<g transform="scale({wob:.3f},{2-wob:.3f})">'
    s += f'<circle r="175" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="7"/>'
    s += f'<path d="M60 -150 A175 175 0 0 1 60 150 A200 200 0 0 0 60 -150 Z" fill="{LOOK["sun_sh"]}"/>'
    s += f'<path d="M-110 -90 Q-90 -120 -50 -130" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" opacity="0.6"/>'
    return s + face(0, 10, 230, mood) + '</g>'

def collage(k, t):
    bt = t - SEC_START[k]
    s = ''
    if k == 0:
        drastic = smooth((t - 0.6) / 1.2)
        mood = 'panic' if drastic > 0.5 else 'happy'
        # ---- 5. THE ONE MOMENT ----
        u = t - TM
        ant = smooth((t - (TM - 0.35)) / 0.35) if u < 0 else 1.0
        if u < 0:
            sun_k = 1 + 0.06 * ant          # ancang-ancang: matahari "menarik napas"
            sx, sy, so = 0, 0, 1.0
        else:
            rel = clamp(u / 0.2)
            sun_k = 1.06 - 0.6 * (1 - (1 - rel) ** 3)
            sx, sy, so = 230 * rel, -230 * rel, 1 - 0.65 * rel
        s += f'<g opacity="{so:.2f}" transform="translate({sx:.1f},{sy:.1f}) scale({sun_k:.3f})">' + sun_disc(t, drastic, mood) + '</g>'
        s += pill(150, -250, 'BERUBAH DRASTIS?', 30, OUT, PAPER, -6, pop(t, 0.9) * (1 - smooth((t - (TM - 0.35)) / 0.2)))
        if u >= 0:
            # hero: plankton menghantam ke tengah dengan smear
            p0, p1 = (-430, 330), (-10, 40)
            rel = clamp(u / 0.2)
            e = 1 - (1 - rel) ** 3
            px, py = p0[0] + (p1[0] - p0[0]) * e, p0[1] + (p1[1] - p0[1]) * e
            kk = 0.55 + 0.55 * e if u < 0.2 else 1.1 * arc_in(u, 0.0001, 0.1)
            st = smear_k(u)
            ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
            # burst merah di belakang (merah = fokus)
            br = arc_in(u - 0.05, 0.18, 0.08)
            for i in range(16):
                a = math.radians(i * 22.5 + 6)
                r1, r2 = 200 * br, (250 + 30 * (i % 2)) * br
                s += f'<path d="M{p1[0]+math.cos(a)*r1:.1f} {p1[1]+math.sin(a)*r1:.1f} L{p1[0]+math.cos(a)*r2:.1f} {p1[1]+math.sin(a)*r2:.1f}" stroke="{RED}" stroke-width="12" stroke-linecap="round"/>'
            if st > 1.0:
                s += speed_lines(px, py, ang, 5, 260 * (st - 1) / 0.22 + 60, 0.55 if st > 1.1 else 0.3)
            inner = plankton(0, 4, 72, 14 * math.sin(t * 2.5), mood='happy')
            inner += f'<circle cx="0" cy="0" r="128" fill="none" stroke="{RED}" stroke-width="9" stroke-dasharray="16 12"/>'
            deg = math.degrees(ang)
            s += (f'<g transform="translate({px:.1f},{py:.1f}) rotate({deg:.1f}) scale({st:.3f},{1/st:.3f}) rotate({-deg:.1f})">'
                  + card(0, 0, 300, 300, -4, kk, inner) + '</g>')
            la = smooth((u - 0.55) / 0.3)
            s += f'<g opacity="{la:.2f}" transform="translate(0,{318 + (1-la)*20:.1f}) rotate(-3)">' + R.txt(0, 0, 'si paling kecil!', 56, 'Crimson Text', RED, weight='600', style='italic', anchor='middle') + '</g>'
    elif k == 1:
        kk = pop(bt, 0.15)
        s += f'<g transform="scale({kk:.3f})">'
        s += '<circle cx="20" cy="16" r="270" fill="url(#ht)" opacity="0.45"/>'
        s += f'<circle r="270" fill="{LOOK["sea_lt"]}" stroke="{OUT}" stroke-width="7"/>'
        s += '<clipPath id="lens"><circle r="264"/></clipPath><g clip-path="url(#lens)">'
        for i in range(5):
            s += f'<path d="M-300 {-200+i*90+8*math.sin(t*2+i):.1f} q75 -18 150 0 t150 0 t150 0 t150 0" stroke="#B5DCE8" stroke-width="6" fill="none"/>'
        cells = [(-120, -110, 70, 0), (110, -60, 58, 1.3), (-40, 60, 82, 2.1), (140, 120, 50, 0.7), (-170, 150, 44, 3.0), (40, -190, 40, 4.2)]
        for i, (x, y, r, ph) in enumerate(cells):
            ki = pop(bt, 0.35 + i * 0.2)
            if ki <= 0: continue
            dx, dy = 10 * math.sin(t * 1.1 + ph), 8 * math.cos(t * 0.9 + ph)
            s += f'<g transform="translate({x+dx:.1f},{y+dy:.1f}) scale({ki:.3f})">' + plankton(0, 0, r, 25 * math.sin(t * 0.8 + ph)) + '</g>'
        for i in range(7):
            ph = (t * 0.35 + i / 7) % 1
            bx = -200 + i * 66 + 14 * math.sin(t * 2 + i)
            s += f'<circle cx="{bx:.1f}" cy="{240 - ph*500:.1f}" r="{8+5*(i%3)}" fill="#fff" fill-opacity="0.6" stroke="{OUT}" stroke-width="3.5" opacity="{math.sin(ph*math.pi):.2f}"/>'
        s += '</g>'
        s += f'<circle r="270" fill="none" stroke="{OUT}" stroke-width="7"/>'
        s += f'<path d="M190 190 L300 300" stroke="{OUT}" stroke-width="54" stroke-linecap="round"/><path d="M190 190 L300 300" stroke="{OUT}" stroke-width="40" stroke-linecap="round" opacity="0.0"/>'
        s += f'<path d="M190 190 L300 300" stroke="{LOOK["earth"]}" stroke-width="40" stroke-linecap="round"/>'
        s += pill(-60, -300, 'FITOPLANKTON', 32, OUT, PAPER, -5, pop(bt, 0.6))
        u = t - (chunk_t(5) + 0.9)
        kb = arc_in(u)
        if kb > 0:
            st = smear_k(u)
            s += (f'<g transform="translate(-235,175) rotate(-10) scale({kb/math.sqrt(st):.3f},{kb*st:.3f})">'
                  f'<circle cx="8" cy="8" r="92" fill="url(#ht)" opacity="0.5"/><circle r="92" fill="{RED}" stroke="{OUT}" stroke-width="6"/>'
                  + R.txt(0, 4, '½', 80, 'Archivo Black', PAPER, anchor='middle')
                  + R.txt(0, 50, 'OKSIGEN', 22, 'Archivo Black', PAPER, anchor='middle') + '</g>')
        s += '</g>'
    elif k == 2:
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        pos = [(-170, -120), (170, -120), (170, 200), (-170, 200)]
        starts = [SEC_START[2] + 0.3, chunk_t(7), chunk_t(8), chunk_t(8) + 1.0]
        for i, ((x, y), st0) in enumerate(zip(pos, starts)):
            u = t - st0
            ki = arc_in(u)
            if ki <= 0: continue
            if i == 0:
                inner = plankton(-30, -10, 42, 20, '#A3B99B', 'sad') + plankton(40, 30, 34, -30, '#A3B99B')
            elif i == 1:
                inner = fish(0, 0, 80, LOOK['sun'], 'sad')
            elif i == 2:
                inner = fish(0, 0, 118, LOOK['sea_mid'], 'panic', -1)
            else:
                inner = person(0, 0, 110, 'panic')
            shake = 5 * math.sin(t * 30) * smooth((u - 0.4) / 0.3) if i >= 2 else 0
            # 3. fokus: kartu terbaru penuh, kartu lama diredupkan
            nxt = starts[i + 1] if i + 1 < len(starts) else 1e9
            dim = 1 - 0.45 * smooth((t - nxt) / 0.25)
            s += f'<g opacity="{dim:.2f}" transform="translate({shake:.1f},0)">' + card(x, y, 260, 260, [-4, 3, -2, 5][i], ki, inner, smear_k(u)) + '</g>'
            if i > 0:
                (x0, y0), (x1, y1) = pos[i - 1], pos[i]
                dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy)
                a0 = (x0 + dx / L * 140, y0 + dy / L * 140); a1 = (x1 - dx / L * 140, y1 - dy / L * 140)
                s += arrow(round(a0[0]), round(a0[1]), round(a1[0]), round(a1[1]), smooth((u + 0.35) / 0.35))
        s += pill(0, -290, 'RANTAI MAKANAN', 30, OUT, PAPER, 4, pop(bt, 0.6))
        s += '</g>'
    elif k == 3:
        kk = pop(bt, 0.1)
        wilt = smooth((bt - 0.8) / 1.8)
        s += f'<g transform="scale({kk:.3f})">'
        inner = f'<rect x="-270" y="-230" width="540" height="300" fill="{LOOK["sun_lt"]}"/>'
        inner += f'<circle cx="170" cy="-140" r="56" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="5"/>'
        inner += f'<rect x="-270" y="60" width="540" height="200" fill="{LOOK["earth"]}"/>'
        for x0 in (-200, -60, 90, 210):
            inner += f'<path d="M{x0} 70 l-20 50 l30 30 l-15 60 M{x0} 120 l40 20" stroke="{OUT}" stroke-width="5" fill="none" stroke-linejoin="round" opacity="{0.3+0.7*wilt:.2f}"/>'
        for i, x0 in enumerate(range(-220, 240, 64)):
            bend = (25 + 50 * wilt) * (1 if i % 2 else 0.8)
            col = LOOK['sage'] if wilt < 0.5 else LOOK['sun_sh']
            inner += (f'<path d="M{x0} 64 Q{x0+4} {-30+wilt*30:.1f} {x0+bend:.1f} {-90+wilt*110:.1f}" stroke="{OUT}" stroke-width="13" fill="none" stroke-linecap="round"/>'
                      f'<path d="M{x0} 64 Q{x0+4} {-30+wilt*30:.1f} {x0+bend:.1f} {-90+wilt*110:.1f}" stroke="{col}" stroke-width="7" fill="none" stroke-linecap="round"/>'
                      f'<ellipse cx="{x0+bend:.1f}" cy="{-96+wilt*116:.1f}" rx="10" ry="20" transform="rotate({30+wilt*80:.0f} {x0+bend:.1f} {-96+wilt*116:.1f})" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="4"/>')
        inner = f'<clipPath id="fld"><rect x="-270" y="-230" width="540" height="460" rx="12"/></clipPath><g clip-path="url(#fld)">{inner}</g>'
        s += card(0, 0, 560, 480, -3, 1, inner)
        u = t - (chunk_t(9) + 2.0)
        if u > -0.15:
            # stempel: ancang-ancang naik, lalu hentak
            if u < 0:
                ks, so = 1.5 + 0.15 * smooth((u + 0.15) / 0.15), 0.25
            else:
                ks, so = 1.0 + 0.65 * (1 - clamp(u / 0.12)) ** 2 + 0.05 * math.exp(-u * 8) * math.cos(u * 30), 1.0
            s += (f'<g transform="translate(110,150) rotate(-12) scale({ks:.3f})" opacity="{so:.2f}">'
                  f'<rect x="-200" y="-56" width="400" height="104" rx="10" fill="none" stroke="{RED}" stroke-width="10"/>'
                  + R.txt(0, 18, 'GAGAL PANEN', 56, 'Archivo Black', RED, anchor='middle') + '</g>')
        s += pill(-120, -300, 'PETANI', 32, OUT, PAPER, -5, pop(bt, 0.6))
        s += '</g>'
    elif k == 4:
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        s += '<circle cx="20" cy="16" r="270" fill="url(#ht)" opacity="0.45"/>'
        s += f'<circle r="270" fill="{LOOK["sea"]}" stroke="{OUT}" stroke-width="7"/>'
        s += '<clipPath id="sea"><circle r="264"/></clipPath><g clip-path="url(#sea)">'
        for i in range(14):
            x = (i * 137) % 500 - 250; y = (i * 89) % 420 - 230
            s += f'<circle cx="{x}" cy="{y + 10*math.sin(t+i):.1f}" r="3" fill="#fff" opacity="0.35"/>'
        s += f'<path d="M-280 170 Q-150 130 0 160 Q150 130 280 170 L280 300 L-280 300 Z" fill="{LOOK["sea_sh"]}" stroke="{OUT}" stroke-width="6"/>'
        for i in range(6):
            ph = (t * 0.45 + i / 6) % 1
            s += f'<circle cx="{-30 + 30*math.sin(ph*5+i):.1f}" cy="{20 - ph*260:.1f}" r="{24+ph*50:.1f}" fill="#4C5566" opacity="{0.85*(1-ph):.2f}" stroke="{OUT}" stroke-width="4"/>'
        s += f'<path d="M-80 180 L-60 40 L0 40 L20 180 Z" fill="#3B3B44" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
        s += f'<path d="M-64 40 L-4 40" stroke="{RED}" stroke-width="10" stroke-linecap="round" opacity="{0.6+0.4*math.sin(t*6):.2f}"/>'
        for i, x in enumerate([60, 100, 140, 180, -150, -190]):
            sw = 10 * math.sin(t * 2 + i); h = 120 + 25 * (i % 3)
            s += (f'<path d="M{x} 170 Q{x+sw:.1f} {170-h/2:.1f} {x+sw*1.6:.1f} {170-h:.1f}" stroke="{OUT}" stroke-width="20" fill="none" stroke-linecap="round"/>'
                  f'<path d="M{x} 170 Q{x+sw:.1f} {170-h/2:.1f} {x+sw*1.6:.1f} {170-h:.1f}" stroke="{PAPER}" stroke-width="11" fill="none" stroke-linecap="round"/>'
                  f'<circle cx="{x+sw*1.6:.1f}" cy="{170-h:.1f}" r="15" fill="{RED}" stroke="{OUT}" stroke-width="5"/>')
        s += '</g>'
        s += f'<circle r="270" fill="none" stroke="{OUT}" stroke-width="7"/>'
        s += f'<g transform="translate(200,-220) rotate(8)">' + R.txt(0, 0, '−2.500 m', 40, 'Anonymous Pro', OUT, weight='700', anchor='middle') + '</g>'
        s += pill(-40, 320, 'TANPA MATAHARI', 32, RED, PAPER, -4, pop(t, chunk_t(11) + 1.5))
        s += '</g>'
    else:
        kk = pop(bt, 0.15)
        s += f'<g transform="rotate(-4) scale({kk:.3f})">'
        for i in range(12):
            a = math.radians(i * 30 + 8)
            r1, r2 = 360, 360 + 40 * R.ease_out_cubic((bt - 0.3) / 0.4)
            s += (f'<path d="M{math.cos(a)*r1*0.95:.1f} {math.sin(a)*r1*0.45:.1f} L{math.cos(a)*r2*0.95:.1f} {math.sin(a)*r2*0.45:.1f}" '
                  f'stroke="{RED}" stroke-width="10" stroke-linecap="round"/>')
        s += '<rect x="-292" y="-74" width="600" height="160" rx="80" fill="url(#ht)" opacity="0.5"/>'
        s += f'<rect x="-310" y="-90" width="600" height="160" rx="80" fill="{RED}" stroke="{OUT}" stroke-width="7"/>'
        s += R.txt(-10, 30, '@temanmu', 86, 'Archivo Black', PAPER, anchor='middle')
        s += '</g>'
        a = arc_in(bt - 0.7)
        if a > 0:
            s += f'<g transform="translate(20,210) rotate(5) scale({a:.3f})">'
            s += f'<rect x="-280" y="-46" width="560" height="84" rx="6" fill="{PAPER}" stroke="{OUT}" stroke-width="5" stroke-dasharray="16 10"/>'
            s += R.txt(0, 10, 'SIAPA YANG PALING PANIK?', 32, 'Anonymous Pro', OUT, weight='700', anchor='middle')
            s += '</g>'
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
              f'fill="{OUT}" stroke="{THEME_BG}" stroke-width="12" paint-order="stroke" stroke-linejoin="round" xml:space="preserve">{spans}</text>')
    return s + '</g>'

# ---------- frame ----------
# ---------- HOOK 2 DETIK + TEMA PER EPISODE (keputusan user, 5 Des 2026) ----------
# HOOK: selama potongan narasi pertama (maks. 2,6 dtk) kolase pembuka tampil BESAR, pertanyaan judul digaris bawahi merah,
#       judul pertanyaan tidak diredupkan; lalu mengendap ke ukuran normal. Frame 0 = frame terakhir (loop tetap utuh).
# TEMA: warna latar per slot (identitas seri) + pola latar per episode (bergilir), hanya warna LOOK, statis.
_m = re.search(r'(\d{4}-\d{2}-\d{2})_(pagi|siang|malam)', AUDIO)
_EP = globals().get('EPISODE')
SLOT = _m.group(2) if _m else ({1: 'pagi', 2: 'siang', 0: 'malam'}[_EP % 3] if _EP else 'malam')
THEME_BG = {'pagi': LOOK['sun_lt'], 'siang': LOOK['sea_lt'], 'malam': BG}[SLOT]
PATTERNS = ['dots', 'grid', 'rays', 'waves', 'plus']
PATTERN = PATTERNS[(_EP or (sum(map(ord, _m.group(1))) if _m else 0)) % len(PATTERNS)]
HOOK_END = min(TIMES[0][1], 2.6)
HOOK_BIG = 1.15                 # skala kolase saat hook (dikali 0.74 normal)
HOOK_DY = 30                    # kolase sedikit turun saat besar supaya tidak menabrak judul

def background():
    s = f'<rect width="{W}" height="{H}" fill="{THEME_BG}"/>'
    g = f'<g opacity="0.07" stroke="{OUT}" fill="none" stroke-width="3">'
    if PATTERN == 'dots':
        g = f'<g opacity="0.08" fill="{OUT}">' + ''.join(f'<circle cx="{x}" cy="{y}" r="4"/>' for y in range(40, H, 80) for x in range(40 + (y // 80 % 2) * 40, W, 80))
    elif PATTERN == 'grid':
        g += ''.join(f'<path d="M{x} 0 V{H}"/>' for x in range(0, W + 1, 90)) + ''.join(f'<path d="M0 {y} H{W}"/>' for y in range(0, H + 1, 90))
    elif PATTERN == 'rays':
        g += ''.join(f'<path d="M540 {690+HOOK_DY} L{540+2400*math.cos(math.radians(a)):.0f} {690+HOOK_DY+2400*math.sin(math.radians(a)):.0f}" stroke-width="10"/>' for a in range(0, 360, 15))
    elif PATTERN == 'waves':
        for y in range(60, H, 110):
            g += f'<path d="M0 {y} ' + ' '.join(f'Q{x+45} {y-24} {x+90} {y} T{x+180} {y}' for x in range(0, W, 180)) + '"/>'
    else:
        g += ''.join(f'<path d="M{x-12} {y} H{x+12} M{x} {y-12} V{y+12}"/>' for y in range(60, H, 120) for x in range(60 + (y // 120 % 2) * 60, W, 120))
    return s + g + '</g>'

def hook_k(t):
    """0..1: 1 selama hook, turun (ease) setelahnya; naik lagi di fase loop supaya frame terakhir = frame 0"""
    if t >= T_END - 0.32: return smooth((t - (T_END - 0.32)) / 0.32)
    if t < HOOK_END: return 1.0
    return 1 - ease_io(clamp((t - HOOK_END) / 0.45))

def spotlight(t, hk):
    """hook: garis bawah merah tebal di bawah pertanyaan judul (baris 2) selama hook, lalu memudar"""
    if hk <= 0.001: return ''
    w = min(900, len(SECTIONS[0]['l2']) * 52)
    return (f'<path d="M70 458 Q{70 + w/2:.0f} 446 {70 + w:.0f} 456" stroke="{RED}" stroke-width="12" fill="none" '
            f'stroke-linecap="round" opacity="{hk:.3f}"/>')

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
    s += background()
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
        hk = hook_k(t) if k == 0 else 0.0
        dim = 1 - 0.45 * smooth((bt - (max(1.8, HOOK_END + 0.2) if k == 0 else 1.8)) / 0.5) - 0.35 * mom
        s += titles(k, bt, 1.0, enter=(k != 0), ex=ex, dim=dim)
        st = smear_k(bt - 0.15) if k else 1.0
        sc = 0.74 * (1 + 0.035 * antx) * (1 - 0.15 * ex) * (1 + (HOOK_BIG - 1) * hk)
        s += spotlight(t, hk)
        s += (f'<g opacity="{1-ex:.3f}" transform="translate(540,{690+HOOK_DY*hk+fl-ex*30:.1f}) rotate({rot:.2f}) scale({sc/math.sqrt(st):.4f},{sc*st:.4f})">'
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
            hk = hook_k(t)
            s += spotlight(t, hk)
            s += (f'<g transform="translate(540,{690+HOOK_DY*hk+fl:.1f}) rotate({rot:.2f}) scale({0.74*kin*(1+(HOOK_BIG-1)*hk):.4f})">' + collage(0, 0.0) + '</g>')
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
