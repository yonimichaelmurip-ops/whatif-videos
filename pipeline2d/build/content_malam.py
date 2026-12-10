import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import COMMON

AUDIO = '2026-12-04_malam.mp3'
T_END = '699 / 15'          # audio 46,104 dtk -> round((46.104 + 0.47) * 15) / 15 = 46,6
EPISODE = 12                # Hari ke-3 x 3 + 3 (malam)

TIMELINE = r'''TM = 29.7                       # 5. THE ONE MOMENT: "jauh lebih tinggi" (ancang-ancang jongkok di "melompat")
CUP0 = 21.9                     # momen kopi di bagian tenang "Air diambil dari es"
WINK0 = 43.7
LEFT = [('wave', 0.25, 0.95, 1.9, 2.4), ('point', 4.0, 4.7, 6.6, 7.1),
        ('point', 16.9, 17.6, 18.9, 19.4), ('point', TM - 0.05, TM + 0.45, 30.9, 31.4),
        ('point', 40.9, 41.6, T_END - 1.0, T_END - 0.5)]
RIGHT = [('thumb', 9.0, 9.7, 10.4, 10.9), ('cup', CUP0, CUP0 + 0.75, CUP0 + 3.0, CUP0 + 3.5),
         ('thumb', 35.4, 36.1, 37.4, 37.9), ('thumb', 43.0, 43.7, T_END - 0.95, T_END - 0.45)]
BLINKS = [1.6, 3.9, 7.3, 12.0, 13.4, 15.8, 19.9, 26.9, 28.4, 32.9, 34.9, 38.5, 41.8]'''

CHUNKS = r'''CHUNKS = [
    (0, 'Bagaimana jika kamu harus [tinggal di bulan]?'),
    (1, 'Di sana, siang berlangsung sekitar [dua minggu],'),
    (1, 'lalu malam juga [dua minggu].'),
    (1, 'Siangnya bisa lebih dari [120 derajat] Celsius.'),
    (1, 'Malamnya turun di bawah [minus 130 derajat].'),
    (2, 'Tapi tunggu, ini belum yang [paling berat].'),
    (2, 'Di luar [tidak ada udara],'),
    (2, 'jadi makanan ditanam di dalam ruangan dengan [lampu].'),
    (3, 'Air diambil dari [es] di kawah kutub selatan,'),
    (3, 'yang diduga menyimpan cadangan cukup besar.'),
    (4, 'Gravitasinya cuma [seperenam] Bumi.'),
    (4, 'Kamu bisa melompat [jauh lebih tinggi],'),
    (4, 'tapi otot dan tulangmu pelan-pelan [melemah] kalau malas olahraga.'),
    (5, 'Jadi, kamu pilih sebulan [tinggal di bulan], atau sebulan [di gurun]?'),
    (5, 'Kalau kamu suka skenario ini, [like] dan [share] ke temanmu,'),
    (5, 'tulis jawabanmu di [komentar], lalu [follow WHAT IF!]'),
    (5, 'supaya nggak ketinggalan bagaimana jika berikutnya.'),
]'''

TIMES = r'''TIMES = [(0.24, 2.25), (2.72, 5.37), (5.68, 7.08), (7.64, 10.59), (10.89, 13.72), (14.31, 16.35),
         (16.96, 18.18), (18.57, 21.05), (21.69, 23.87), (24.17, 25.95), (26.60, 28.30), (28.81, 30.32),
         (30.75, 33.85), (34.47, 37.59), (38.32, 41.08), (41.50, 43.80), (44.02, 45.85)]   # dari jeda audio (silencedetect)'''

SECTIONS = r'''SECTIONS = [
    dict(label='01 — rumah baru', l1='Tinggal di', l2='bulan?'),
    dict(label='02 — siang dan malam', l1='Siang 2 minggu,', l2='malam juga.'),
    dict(label='03 — tanpa udara', l1='Tanpa udara,', l2='kebun lampu.'),
    dict(label='04 — air dari es', l1='Air minum dari', l2='es kawah.'),
    dict(label='05 — gravitasi', l1='Gravitasi cuma', l2='seperenam!'),
    dict(label='06 — giliranmu', l1='Bulan atau', l2='gurun?'),
]'''

COLLAGE = COMMON + r'''
def astronaut(s, mood='happy', sq=1.0):
    g = f'<g transform="scale({s/100/math.sqrt(sq):.3f},{s/100*sq:.3f})">'
    g += f'<rect x="-62" y="-6" width="34" height="74" rx="10" fill="{LOOK["muted"] if "muted" in LOOK else PAPER}" stroke="{OUT}" stroke-width="6"/>'
    g += f'<path d="M-52 112 Q-56 10 0 4 Q56 10 52 112 Z" fill="{PAPER}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    g += f'<rect x="-20" y="40" width="40" height="26" rx="6" fill="{LOOK["sea_mid"]}" stroke="{OUT}" stroke-width="4"/>'
    g += f'<circle cx="0" cy="-40" r="54" fill="{LOOK["skin"]}" stroke="{OUT}" stroke-width="6"/>'
    g += f'<path d="M-46 -54 Q-36 -94 0 -92 Q36 -94 46 -54 Q16 -72 -46 -54 Z" fill="{OUT}"/>'
    g += face(0, -32, 74, mood)
    g += f'<circle cx="0" cy="-40" r="72" fill="{LOOK["sea_lt"]}" opacity="0.35" stroke="{OUT}" stroke-width="6"/>'
    g += f'<path d="M-44 -82 Q-20 -102 12 -100" stroke="#fff" stroke-width="8" fill="none" opacity="0.8" stroke-linecap="round"/>'
    return g + '</g>'

def ground(y, w=360):
    s = f'<path d="M{-w} {y} Q0 {y-40} {w} {y} L{w} {y+120} L{-w} {y+120} Z" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
    for cx, rr in [(-220, 26), (-60, 16), (150, 30), (260, 14)]:
        s += f'<ellipse cx="{cx}" cy="{y+40}" rx="{rr}" ry="{rr*0.4:.1f}" fill="{BG}" stroke="{OUT}" stroke-width="4"/>'
    return s

def dome(x, y, r, inner=''):
    s = f'<g transform="translate({x},{y})">'
    s += f'<path d="M{-r} 0 A{r} {r} 0 0 1 {r} 0 Z" fill="{LOOK["sea_lt"]}" stroke="{OUT}" stroke-width="6"/>' + inner
    s += f'<path d="M{-r*0.7:.1f} {-r*0.45:.1f} Q{-r*0.45:.1f} {-r*0.85:.1f} {-r*0.05:.1f} {-r*0.9:.1f}" stroke="#fff" stroke-width="8" fill="none" opacity="0.7" stroke-linecap="round"/>'
    s += f'<path d="M{-r} 0 A{r} {r} 0 0 1 {r} 0" fill="none" stroke="{OUT}" stroke-width="6"/>'
    return s + '</g>'

def plant(x, y, h):
    if h <= 0: return ''
    s = f'<path d="M{x} {y} L{x} {y-h:.1f}" stroke="{LOOK["sage_sh"]}" stroke-width="7" stroke-linecap="round"/>'
    for i in range(int(h // 30)):
        yy = y - 22 - i * 30; side = 1 if i % 2 else -1
        s += f'<ellipse cx="{x + side*16}" cy="{yy}" rx="18" ry="9" transform="rotate({side*-25} {x + side*16} {yy})" fill="{LOOK["sage"]}" stroke="{OUT}" stroke-width="4"/>'
    s += f'<rect x="{x-24}" y="{y-6}" width="48" height="34" rx="6" fill="{LOOK["earth"]}" stroke="{OUT}" stroke-width="5"/>'
    return s

def thermo(level, col):
    s = f'<rect x="-16" y="-110" width="32" height="160" rx="16" fill="{PAPER}" stroke="{OUT}" stroke-width="5"/>'
    s += f'<rect x="-7" y="{40 - 140*level:.1f}" width="14" height="{140*level:.1f}" rx="7" fill="{col}"/>'
    s += f'<circle cy="62" r="28" fill="{col}" stroke="{OUT}" stroke-width="5"/>'
    return s

T_HOP = 0.12           # HOOK: astronot melompat kecil sebelum 0,6 dtk
T_HOME = 0.85          # pill "RUMAH BARU?"
T_DAY, T_NIGHT = 4.3, 6.35           # "dua minggu" x2
T_HOT, T_COLD = 9.0, 12.2            # "120 derajat", "minus 130 derajat"
T_WAIT = 14.45         # "Tapi tunggu"
T_NOAIR = 17.35        # "tidak ada udara"
T_GROW, T_LAMP = 18.7, 20.3          # "makanan ditanam", "lampu"
T_ICE, T_POLE, T_TANK = 22.45, 23.2, 24.8   # "es", "kutub selatan", "cadangan"
T_SIXTH = 27.45        # "seperenam"
T_WEAK = 32.2          # "melemah"
T_A, T_B = 35.7, 37.0
T_LIKE, T_SHARE, T_KOMEN, T_FOLLOW = 40.0, 40.45, 42.25, 43.2

def collage(k, t):
    bt = t - SEC_START[k]
    s = ''
    if k == 0:
        # langit malam bulan + rumah kubah + astronot; HOOK: astronot melompat sebelum 0,6 dtk
        s += '<circle cx="18" cy="22" r="280" fill="url(#ht)" opacity="0.4"/>'
        s += f'<circle r="280" fill="{LOOK["sea"]}" stroke="{OUT}" stroke-width="7"/>'
        s += '<clipPath id="sky0"><circle r="274"/></clipPath><g clip-path="url(#sky0)">'
        for i in range(14):
            x = (i * 137) % 480 - 240; y = (i * 71) % 220 - 250
            s += f'<circle cx="{x}" cy="{y}" r="4" fill="#fff" opacity="0.7"/>'
        s += '<g transform="translate(-150,-150)">' + earth(48, 0.0) + '</g>'
        s += ground(130, 300)
        s += dome(-120, 132, 110)
        u = t - T_HOP
        hop = 70 * math.sin(math.pi * clamp(u / 0.5)) if 0 < u < 0.5 else 0.0
        sq = 0.86 if -0.12 < u < 0 else (1.12 if 0 <= u < 0.12 else 1.0)
        land = u - 0.5
        if 0 < land < 0.2: sq = 0.9
        s += f'<g transform="translate(130,{40 - hop:.1f})">' + astronaut(95, 'happy', sq) + '</g>'
        s += '</g>'
        s += f'<circle r="280" fill="none" stroke="{OUT}" stroke-width="7"/>'
        s += pill(150, -250, 'RUMAH BARU?', 30, RED, PAPER, 5, pop(t, T_HOME))
    elif k == 1:
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        # kartu SIANG
        u = t - T_DAY
        if u > -0.3:
            inner = f'<rect x="-140" y="-185" width="280" height="370" rx="14" fill="{LOOK["sun_lt"]}"/>'
            inner += f'<circle cx="0" cy="-70" r="62" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="6"/>'
            for i in range(10):
                a = math.radians(i * 36 + t * 20)
                inner += f'<path d="M{math.cos(a)*76:.1f} {-70+math.sin(a)*76:.1f} L{math.cos(a)*96:.1f} {-70+math.sin(a)*96:.1f}" stroke="{OUT}" stroke-width="6" stroke-linecap="round"/>'
            inner += R.txt(0, 50, 'SIANG', 40, 'Archivo Black', OUT, anchor='middle')
            inner += R.txt(0, 100, '14 HARI', 44, 'Archivo Black', RED if u > 0 else OUT, anchor='middle')
            s += card(-170, -20, 290, 380, -4, arc_in(u + 0.3), inner, smear_k(u + 0.3))
        u = t - T_NIGHT
        if u > -0.3:
            inner = f'<rect x="-140" y="-185" width="280" height="370" rx="14" fill="{LOOK["sea"]}"/>'
            for i in range(7):
                inner += f'<circle cx="{(i*83)%220-110}" cy="{(i*47)%120-160}" r="4" fill="#fff" opacity="0.8"/>'
            inner += f'<path d="M20 -128 A62 62 0 1 0 20 -12 A48 48 0 1 1 20 -128 Z" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
            inner += R.txt(0, 50, 'MALAM', 40, 'Archivo Black', PAPER, anchor='middle')
            inner += R.txt(0, 100, '14 HARI', 44, 'Archivo Black', RED if u > 0 else PAPER, anchor='middle')
            s += card(170, 0, 290, 380, 4, arc_in(u + 0.3), inner, smear_k(u + 0.3))
        # suhu
        u = t - T_HOT
        if u > 0:
            s += f'<g transform="translate(-170,250) rotate(-4) scale({arc_in(u):.3f})">' + pill(0, 0, '+120°C', 40, RED, PAPER, 0, 1.0, 230) + '</g>'
        u = t - T_COLD
        if u > 0:
            s += f'<g transform="translate(170,265) rotate(4) scale({arc_in(u):.3f})">' + pill(0, 0, '−130°C', 40, LOOK['sea_mid'], PAPER, 0, 1.0, 230) + '</g>'
        s += '</g>'
        s = f'<g transform="scale(1.12)">{s}</g>'
    elif k == 2:
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        s += ground(170, 340)
        grow = smooth((t - T_GROW) / 1.2)
        lamp = smooth((t - T_LAMP) / 0.3)
        inner = ''
        for x in (-130, 0, 130):
            inner += f'<path d="M{x} -235 V-205" stroke="{OUT}" stroke-width="5"/>'
            if lamp > 0:
                inner += f'<circle cx="{x}" cy="-180" r="{60*lamp:.1f}" fill="{LOOK["sun_lt"]}" opacity="0.8"/>'
            inner += f'<path d="M{x-30} -205 H{x+30} L{x+20} -180 H{x-20} Z" fill="{LOOK["sun"] if lamp > 0.5 else PAPER}" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
        for x in (-150, -50, 50, 150):
            inner += plant(x, -34, 20 + 110 * grow * (0.8 + 0.2 * ((x // 50) % 2)))
        s += dome(0, 172, 270, f'<g transform="translate(0,0)">{inner}</g>')
        if t > T_WAIT:
            kw = arc_in(t - T_WAIT) * (1 - smooth((t - (T_NOAIR - 0.5)) / 0.3))
            if kw > 0: s += f'<g transform="translate(250,-200) rotate(10)">' + qmark(kw * 1.2, RED, '!') + '</g>'
        u = t - T_NOAIR
        if u > 0:
            s += pill(-170, -220, 'TANPA UDARA', 32, RED, PAPER, -5, arc_in(u))
        s += '</g>'
        s = f'<g transform="scale(1.15)">{s}</g>'
    elif k == 3:
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        # kawah kutub selatan dengan es di dasarnya
        s += '<ellipse cx="14" cy="40" rx="330" ry="170" fill="url(#ht)" opacity="0.35"/>'
        s += f'<ellipse cx="0" cy="20" rx="330" ry="170" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
        s += f'<ellipse cx="0" cy="40" rx="250" ry="110" fill="{BG}" stroke="{OUT}" stroke-width="6"/>'
        s += f'<path d="M-250 40 A250 110 0 0 0 250 40 L240 70 A240 90 0 0 1 -240 70 Z" fill="{LOOK["muted"]}" opacity="0.35"/>'
        for i, (x, y, w) in enumerate([(-130, 70, 70), (-40, 90, 84), (60, 72, 74), (150, 88, 60)]):
            u = t - (T_ICE + 0.12 * i)
            if u > 0:
                ka = arc_in(u)
                s += (f'<g transform="translate({x},{y}) rotate({(i*7)-10}) scale({ka:.3f})"><rect x="{-w/2}" y="{-w/2}" width="{w}" height="{w}" rx="10" fill="{LOOK["sea_lt"]}" stroke="{OUT}" stroke-width="5"/>'
                      f'<path d="M{-w/2+12} {-w/2+14} L{-w/2+26} {-w/2+10}" stroke="#fff" stroke-width="6" stroke-linecap="round"/></g>')
        s += pill(-60, -200, 'KUTUB SELATAN', 30, OUT, PAPER, -4, pop(t, T_POLE))
        u = t - T_TANK
        if u > 0:
            ka = arc_in(u); st = smear_k(u)
            s += (f'<g transform="translate(240,-150) scale({ka/math.sqrt(st):.3f},{ka*st:.3f})"><path d="M0 -80 C40 -30 62 0 62 30 A62 62 0 0 1 -62 30 C-62 0 -40 -30 0 -80 Z" fill="{LOOK["sea_mid"]}" stroke="{OUT}" stroke-width="6"/>'
                  f'<path d="M-30 20 Q-30 50 -6 62" stroke="#fff" stroke-width="7" fill="none" opacity="0.6" stroke-linecap="round"/></g>')
            s += pill(240, 0, 'CADANGAN AIR', 26, RED, PAPER, 4, pop(t, T_TANK + 0.3))
        s += '</g>'
        s = f'<g transform="scale(1.12)">{s}</g>'
    elif k == 4:
        # THE ONE MOMENT: lompatan super tinggi di gravitasi 1/6
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        s += ground(150, 360)
        u = t - TM
        if u < 0:
            c = smooth((u + 0.35) / 0.35)                    # ancang-ancang: jongkok
            y, sq, st = 40 + 14 * c, 1 - 0.18 * c, 1.0
        else:
            up = clamp(arc_in(u, 0.25, 0.05))
            fall = smooth((u - 1.6) / 1.0)                  # turun pelan (gravitasi rendah)
            y = 54 - 300 * up * (1 - fall) - 14 * fall
            st = smear_k(u)
            sq = 1.0
            if st > 1:
                s += speed_lines(20, y + 140, -math.pi / 2, 4, 140 + 320 * (st - 1), 0.5)
            if u < 1.4:
                s += burst(20, y + 10, 130, 180, arc_in(u - 0.05, 0.18, 0.08) * (1 - smooth((u - 1.0) / 0.4)), 14, RED, 10)
        mood = 'sad' if t > T_WEAK else ('panic' if 0 < u < 2.2 else 'happy')
        s += f'<g transform="translate(20,{y:.1f}) scale({1/math.sqrt(st):.3f},{st:.3f})">' + astronaut(100, mood, sq) + '</g>'
        # garis tinggi lompatan
        if u > 0.3:
            la = smooth((u - 0.3) / 0.3) * (1 - smooth((t - (T_WEAK - 0.4)) / 0.3))
            s += f'<g opacity="{la:.2f}"><path d="M-230 -250 V130" stroke="{OUT}" stroke-width="5" stroke-dasharray="14 10"/>'
            s += f'<path d="M-250 -250 H-210 M-250 130 H-210" stroke="{OUT}" stroke-width="5"/></g>'
            lb = smooth((u - 0.6) / 0.3) * (1 - smooth((t - (T_WEAK - 0.4)) / 0.3))
            s += f'<g opacity="{lb:.2f}" transform="translate(-240,{-60 + (1-lb)*20:.1f}) rotate(-90)">' + R.txt(0, -18, '6× lebih tinggi', 54, 'Crimson Text', RED, weight='600', style='italic', anchor='middle') + '</g>'
        u6 = t - T_SIXTH
        if u6 > 0:
            k6 = arc_in(u6) * (1 - 0.35 * MOMENT_W(t))
            s += (f'<g transform="translate(230,-170) rotate(8) scale({k6:.3f})"><circle cx="8" cy="8" r="80" fill="url(#ht)" opacity="0.5"/><circle r="80" fill="{RED}" stroke="{OUT}" stroke-width="6"/>'
                  + R.txt(0, 22, '1/6', 62, 'Archivo Black', PAPER, anchor='middle') + R.txt(0, 56, 'GRAVITASI', 17, 'Archivo Black', PAPER, anchor='middle') + '</g>')
        if t > T_WEAK:
            s += pill(20, 255, 'OTOT &amp; TULANG MELEMAH', 28, OUT, PAPER, -3, arc_in(t - T_WEAK))
        s += '</g>'
        s = f'<g transform="scale(1.12)">{s}</g>'
    else:
        s += closing(t, 'SEBULAN DI BULAN', 'SEBULAN DI GURUN', T_A, T_B, T_LIKE, T_SHARE, T_KOMEN, T_FOLLOW)
    return s

'''
