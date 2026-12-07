import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import COMMON
from scene import SCENE
from slotgen import chunks_str, times_str, sections_str, word_t, HELP

AUDIO = '2026-12-06_siang.mp3'
T_END = os.environ.get('T_END', '41.0')
EPISODE = int(os.environ.get('EPISODE', '17'))   # Hari ke-5 x 3 + 2 (siang)

CH = [
    (0, 'Satu suara dari laut terdengar sampai [5.000 kilometer].'),
    (1, 'Tahun [1997], mikrofon bawah laut Amerika merekamnya.'),
    (1, 'Namanya [Bloop].'),
    (2, '[Internet heboh].'),
    (2, 'Banyak orang mengira itu [makhluk raksasa] laut dalam.'),
    (3, 'Tapi rekaman yang beredar'),
    (3, 'sudah [dipercepat enam belas kali].'),
    (4, 'Sumbernya ternyata [gunung es Antarktika]'),
    (4, 'yang retak dan [pecah].'),
    (4, 'Namanya [gempa es].'),
    (5, 'Misteri selesai? [Belum].'),
    (5, 'Ada suara lain bernama [Upsweep],'),
    (5, 'terdengar di seluruh [Samudra Pasifik].'),
    (6, 'Asalnya [belum terpecahkan].'),
    (6, 'Dugaan terkuat, [gunung api bawah laut].'),
    (7, 'Menurutmu Upsweep itu A [gunung api], atau B [sesuatu yang lain]?'),
]
TIMES_L = eval(os.environ['TIMES_L']) if os.environ.get('TIMES_L') else None

CHUNKS = chunks_str(CH)
TIMES = times_str(TIMES_L)
SECTIONS = sections_str([
    ('01 — suara laut', 'Terdengar', '5.000 km!'),
    ('02 — bloop', 'Namanya', 'Bloop.'),
    ('03 — internet', 'Monster', 'laut?'),
    ('04 — dipercepat', 'Dipercepat', '16 kali.'),
    ('05 — antarktika', 'Ternyata', 'gempa es.'),
    ('06 — upsweep', 'Misteri', 'belum selesai.'),
    ('07 — belum terjawab', 'Asalnya', 'belum jelas.'),
    ('08 — giliranmu', 'Menurutmu', 'apa?'),
])

TT = TIMES_L or [(i * 2.85 + 0.3, i * 2.85 + 2.6) for i in range(len(CH))]
te = float(eval(T_END))
TM = word_t(CH, TT, 8, 'pecah')
sec_start = lambda k: TT[next(i for i, c in enumerate(CH) if c[0] == k)][0]
s1, s2, s3, s4, s5, s6, s7 = (sec_start(k) for k in range(1, 8))
CUP0 = s1 + 0.3
TIMELINE = f'''TM = {TM:.2f}                       # 5. THE ONE MOMENT: gunung es "pecah"
CUP0 = {CUP0:.2f}                      # momen kopi di bagian tenang "Tahun 1997, mikrofon..."
WINK0 = {te - 3.2:.2f}
LEFT = [('wave', 0.25, 0.95, 2.0, 2.5), ('point', {s2 + 0.3:.2f}, {s2 + 1.0:.2f}, {s2 + 2.4:.2f}, {s2 + 2.9:.2f}),
        ('point', TM - 0.05, TM + 0.45, {TM + 1.6:.2f}, {TM + 2.1:.2f}),
        ('point', {s6 + 0.2:.2f}, {s6 + 0.9:.2f}, {s6 + 2.4:.2f}, {s6 + 2.9:.2f}),
        ('point', {s7 + 0.2:.2f}, {s7 + 0.9:.2f}, T_END - 1.0, T_END - 0.5)]
RIGHT = [('cup', CUP0, CUP0 + 0.75, CUP0 + 3.0, CUP0 + 3.5), ('thumb', {s5 + 0.2:.2f}, {s5 + 0.9:.2f}, {s5 + 2.0:.2f}, {s5 + 2.5:.2f}),
         ('thumb', {s7 + 0.5:.2f}, {s7 + 1.2:.2f}, T_END - 0.95, T_END - 0.45)]
BLINKS = {[round(x, 2) for x in [1.6, CUP0 + 4.0, s3 + 0.8, s4 + 1.2, TM + 3.0, s6 + 1.5, s7 + 2.5]]}'''

COLLAGE = COMMON + HELP + SCENE + r'''
T_5000 = W_(0, '5.000'); T_1997 = W_(1, '1997'); T_MIC = W_(1, 'mikrofon'); T_BLOOP = W_(2, 'Bloop')
T_NET = W_(3, 'Internet'); T_MON = W_(4, 'makhluk')
T_FAST = W_(6, 'dipercepat'); T_16 = W_(6, 'enam')
T_ICE = W_(7, 'gunung'); T_GEMPA = W_(9, 'gempa')
T_NOT = W_(10, 'Belum'); T_UP = W_(11, 'Upsweep'); T_PAC = W_(12, 'Samudra')
T_UNK = W_(13, 'belum'); T_VOLC = W_(14, 'gunung')
T_A, T_B = W_(15, 'A'), W_(15, 'B')

def sea_bg(t, top=-PH/2 + 90, deep=True):
    s = f'<rect x="{-PW/2}" y="{-PH/2}" width="{PW}" height="{PH}" fill="{LOOK["sea_lt"]}"/>'
    s += f'<rect x="{-PW/2}" y="{top:.1f}" width="{PW}" height="{PH}" fill="{LOOK["sea_mid"]}"/>'
    s += f'<rect x="{-PW/2}" y="{top + 180:.1f}" width="{PW}" height="{PH}" fill="{LOOK["sea"]}"/>'
    if deep: s += f'<rect x="{-PW/2}" y="{top + 380:.1f}" width="{PW}" height="{PH}" fill="{LOOK["sea_sh"]}"/>'
    wv = ''
    for i in range(14):
        x = -PW/2 + i * 100 + 30 * math.sin(2 * math.pi * t / per(2.4))
        wv += f'<path d="M{x:.1f} {top:.1f} q25 -14 50 0 t50 0" stroke="{PAPER}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return s + wv

def rings(x, y, t, period, n=4, rmax=700, col=None, w=10, t0=-99):
    col = col or PAPER
    s = ''
    for j in range(n):
        ph = ((t - t0) / period + j / n) % 1.0
        if t - t0 < j * period / n: continue
        s += f'<circle cx="{x}" cy="{y}" r="{20 + ph*rmax:.1f}" fill="none" stroke="{col}" stroke-width="{w*(1-ph)+2:.1f}" opacity="{(1-ph)*0.9:.2f}"/>'
    return s

def monster(k, t, eye=1.0):
    if k <= 0: return ''
    bob = 10 * math.sin(2 * math.pi * t / per(2.2))
    s = f'<g transform="translate(0,{bob:.1f}) scale({k:.3f})">'
    for j in range(6):
        a = -60 + j * 24
        x0 = -200 + j * 80
        sw = 30 * math.sin(2 * math.pi * t / per(1.8) + j)
        s += f'<path d="M{x0} 60 Q{x0 + sw:.1f} 200 {x0 - 40 + sw:.1f} 330" stroke="{OUT}" stroke-width="46" fill="none" stroke-linecap="round"/>'
    s += f'<path d="M-280 90 Q-300 -260 0 -280 Q300 -260 280 90 Q0 170 -280 90 Z" fill="{OUT}"/>'
    for sx in (-1, 1):
        s += f'<g transform="translate({sx*110},-80)">' + glow(30, LOOK['sun'], 0.5 * eye, 3) + f'<ellipse rx="44" ry="{30*eye:.1f}" fill="{LOOK["sun_lt"]}"/><ellipse rx="10" ry="{26*eye:.1f}" fill="{OUT}"/></g>'
    return s + '</g>'

def iceberg(crack, drop):
    s = f'<path d="M-330 60 L-260 -120 L-170 -150 L-90 -260 L10 -230 L90 -300 L190 -170 L300 -110 L350 60 Z" fill="{PAPER}" stroke="{OUT}" stroke-width="8" stroke-linejoin="round"/>'
    s += f'<path d="M-90 -260 L-60 -120 L-170 -150 M90 -300 L70 -150 L190 -170" stroke="{LOOK["sea_lt"]}" stroke-width="10" fill="none"/>'
    s += f'<path d="M-330 60 L350 60 L300 220 L-280 220 Z" fill="{LOOK["sea_lt"]}" opacity="0.55"/>'
    if crack > 0:
        pts = [(90, -300), (60, -200), (110, -120), (70, -30), (120, 60)]
        n = max(2, int(len(pts) * crack + 0.999))
        d = 'M' + ' L'.join(f'{x} {y}' for x, y in pts[:n])
        s += f'<path d="{d}" stroke="{RED}" stroke-width="16" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
    if drop > 0:   # bongkahan kanan runtuh ke laut
        s += f'<g transform="translate({60*drop:.1f},{160*drop**1.6:.1f}) rotate({18*drop:.1f} 200 0)">'
        s += f'<path d="M110 -300 L190 -170 L300 -110 L350 60 L120 60 L70 -30 L110 -120 L60 -200 Z" fill="{PAPER}" stroke="{OUT}" stroke-width="8" stroke-linejoin="round"/></g>'
    return s

def volcano_sea(t, glow_k=1.0):
    s = f'<path d="M-330 330 L-90 40 L90 40 L330 330 Z" fill="{LOOK["earth"]}" stroke="{OUT}" stroke-width="8" stroke-linejoin="round"/>'
    s += f'<path d="M-90 40 L-50 90 L0 55 L45 95 L90 40 Z" fill="{RED}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    s += f'<g transform="translate(0,30)">' + glow(60, LOOK['sun'], 0.5 * glow_k) + '</g>'
    for j in range(7):
        ph = (t / per(2.0) + j / 7) % 1.0
        x = -40 + 80 * ((j * 37) % 7) / 6 + 20 * math.sin(ph * 6 + j)
        s += f'<circle cx="{x:.1f}" cy="{20 - ph*360:.1f}" r="{8 + 10*ph:.1f}" fill="none" stroke="{LOOK["sea_lt"]}" stroke-width="5" opacity="{1-ph:.2f}"/>'
    return s

def pacific_map(t):
    s = f'<rect x="{-PW/2}" y="{-PH/2}" width="{PW}" height="{PH}" fill="{LOOK["sea"]}"/>'
    # Asia, Australia (kiri) & Amerika (kanan), gaya peta sederhana
    s += f'<path d="M-640 -330 L-380 -330 Q-330 -230 -420 -170 Q-380 -90 -470 -40 L-640 -60 Z" fill="{LOOK["sage"]}" stroke="{OUT}" stroke-width="6"/>'
    s += f'<path d="M-560 60 Q-470 30 -400 80 Q-380 160 -460 190 Q-560 190 -580 120 Z" fill="{LOOK["sage"]}" stroke="{OUT}" stroke-width="6"/>'
    s += f'<path d="M-470 -20 L-430 -10 M-450 10 L-400 20" stroke="{LOOK["sage"]}" stroke-width="16" stroke-linecap="round"/>'
    s += f'<path d="M640 -330 L420 -330 Q380 -230 450 -150 Q470 -60 520 0 Q470 120 520 260 L560 330 L640 330 Z" fill="{LOOK["sage"]}" stroke="{OUT}" stroke-width="6"/>'
    s += R.txt(60, -120, 'SAMUDRA PASIFIK', 40, 'Archivo Black', LOOK['sea_lt'], anchor='middle', extra='opacity="0.75"')
    return s

def collage(k, t):
    bt = t - SEC_START[k]
    s = ''
    if k == 0:
        # HOOK: gelombang suara memancar besar di laut sejak frame pertama
        inner = sea_bg(t)
        inner += rings(-60, 120, t, per(1.6), 5, 760, PAPER, 12)
        inner += f'<circle cx="-60" cy="120" r="26" fill="{RED}" stroke="{OUT}" stroke-width="6"/>'
        d = smooth((t - T_5000 + 0.4) / 0.6)
        inner += f'<path d="M-560 260 L{-560 + 1120*d:.1f} 260" stroke="{PAPER}" stroke-width="10" stroke-dasharray="30 20"/>'
        s += panel(1.0, LOOK['sea'], inner, 'd0')
        s += bigtext(170, -250, '5.000 KM', 84, k=pop(t, T_5000), rot=4)
    elif k == 1:
        kk = pop(bt, 0.05); st = smear_k(bt - 0.05)
        inner = sea_bg(t)
        inner += f'<g transform="translate(-300,-240)"><ellipse rx="60" ry="26" fill="{RED}" stroke="{OUT}" stroke-width="6"/><rect x="-8" y="-70" width="16" height="50" fill="{OUT}"/></g>'
        dc = smooth((t - T_MIC) / 0.7)
        inner += f'<path d="M-300 -215 Q-260 {-215 + 220*dc:.1f} -300 {-215 + 380*dc:.1f}" stroke="{OUT}" stroke-width="7" fill="none"/>'
        if dc > 0.9:
            inner += f'<g transform="translate(-300,170)"><rect x="-38" y="-60" width="76" height="120" rx="38" fill="{MUTED}" stroke="{OUT}" stroke-width="7"/>'
            inner += ''.join(f'<path d="M-38 {y} H38" stroke="{OUT}" stroke-width="4"/>' for y in (-30, -10, 10, 30)) + '</g>'
            inner += rings(500, 120, t, per(1.2), 4, 820, LOOK['sun_lt'], 9, t0=T_MIC + 0.6)
        if t > T_BLOOP:
            u = t - T_BLOOP; kb = arc_in(u, 0.15, 0.2)
            inner += f'<g transform="translate(150,-20) rotate(-6) scale({kb:.3f})">' + rays(170, 260, 14, LOOK['sun'], 1.0, 14)
            inner += R.txt(0, 40, 'BLOOP!', 150, 'Archivo Black', LOOK['sun'], anchor='middle', extra=f'stroke="{OUT}" stroke-width="10" paint-order="stroke"') + '</g>'
        s += panel(kk, LOOK['sea'], inner, 'd1', st)
        s += bigtext(-350, -260, '1997 · NOAA', 46, bg=PAPER, fg=OUT, k=pop(t, T_1997), rot=-5)
    elif k == 2:
        kk = pop(bt, 0.05); st = smear_k(bt - 0.05)
        inner = f'<rect x="{-PW/2}" y="{-PH/2}" width="{PW}" height="{PH}" fill="{LOOK["sea_sh"]}"/>' + stars(t, 40, col=LOOK['sea_lt'])
        km = smooth((t - T_MON + 0.1) / 0.9)
        inner += f'<g transform="translate(0,{140 - 120*km:.1f})">' + monster(0.5 + 0.55 * km, t, km) + '</g>'
        s += panel(kk, LOOK['sea_sh'], inner, 'd2', st)
        s += bigtext(-320, -260, 'INTERNET HEBOH', 44, bg=PAPER, fg=OUT, k=pop(t, T_NET), rot=-5)
        s += bigtext(280, 270, 'MONSTER?', 66, k=pop(t, T_MON + 0.3), rot=4)
    elif k == 3:
        kk = pop(bt, 0.05); st = smear_k(bt - 0.05)
        sq = 1 - 0.75 * smooth((t - T_16) / 0.8)
        inner = f'<rect x="{-PW/2}" y="{-PH/2}" width="{PW}" height="{PH}" fill="{LOOK["sea_sh"]}"/>'
        inner += f'<g opacity="{0.35 * (1 - smooth((t - T_16)/0.6)):.2f}">' + monster(0.9, t, 1.0) + '</g>'
        pts = ' '.join(f'{(-560 + i*8)*sq:.1f},{140*math.sin(i*0.21)*math.exp(-((i-70)/45)**2):.1f}' for i in range(141))
        inner += f'<polyline points="{pts}" fill="none" stroke="{LOOK["sun"]}" stroke-width="10" stroke-linejoin="round"/>'
        if t > T_FAST:
            inner += f'<g transform="translate(380,-10) scale({pop(t, T_FAST):.3f})"><path d="M-90 -70 L0 0 L-90 70 Z M0 -70 L90 0 L0 70 Z" fill="{PAPER}" stroke="{OUT}" stroke-width="7" stroke-linejoin="round"/></g>'
        s += panel(kk, LOOK['sea_sh'], inner, 'd3', st)
        s += bigtext(0, 250, '16× LEBIH CEPAT', 72, k=pop(t, T_16), rot=-3)
    elif k == 4:
        # THE ONE MOMENT: gunung es retak lalu pecah, gelombang suara meledak
        u = t - TM
        kk = pop(bt, 0.05); st = smear_k(bt - 0.05)
        if -0.35 <= u < 0: kk *= 1 - 0.05 * smooth((u + 0.35) / 0.35)
        crack = smooth((t - T_ICE - 0.6) / (max(0.3, TM - T_ICE - 0.6)))
        inner = sea_bg(t, top=40, deep=False)
        shake = 6 * math.sin(u * 60) * math.exp(-u * 4) if u > 0 else 0
        inner += f'<g transform="translate({shake:.1f},0)">' + iceberg(crack, clamp(u / 0.9) if u > 0 else 0) + '</g>'
        if u > 0:
            inner += rings(150, 60, t, per(1.0), 4, 900, RED, 14, t0=TM)
            inner += f'<g transform="translate(180,60)">' + rays(60, 160, 12, PAPER, arc_in(u, 0.15, 0.1), 14, op=1 - smooth((u - 1.2) / 0.4)) + '</g>'
        s += panel(kk, LOOK['sea_lt'], inner, 'd4', st)
        s += bigtext(-330, -260, 'ANTARKTIKA', 48, bg=PAPER, fg=OUT, k=pop(t, T_ICE), rot=-5)
        s += bigtext(250, 270, 'GEMPA ES', 76, k=pop(t, T_GEMPA), rot=3)
    elif k == 5:
        kk = pop(bt, 0.05); st = smear_k(bt - 0.05)
        inner = pacific_map(t)
        if t > T_UP:
            inner += rings(120, 230, t, per(1.4), 4, 620, LOOK['sun'], 10, t0=T_UP)
            inner += f'<circle cx="120" cy="230" r="{22*pop(t, T_UP):.1f}" fill="{RED}" stroke="{OUT}" stroke-width="6"/>'
        if t < T_UP:
            inner += f'<rect x="{-PW/2}" y="{-PH/2}" width="{PW}" height="{PH}" fill="{LOOK["sea_sh"]}" opacity="0.6"/>'
        s += panel(kk, LOOK['sea'], inner, 'd5', st)
        nb = 1 - smooth((t - T_UP + 0.2) / 0.3)
        if nb > 0: s += f'<g opacity="{nb:.2f}">' + bigtext(0, -20, 'BELUM!', 130, k=pop(t, T_NOT), rot=-4) + '</g>'
        s += bigtext(-280, -260, 'UPSWEEP · SEJAK 1991', 44, bg=PAPER, fg=OUT, k=pop(t, T_UP + 0.2), rot=-4)
    elif k == 6:
        kk = pop(bt, 0.05); st = smear_k(bt - 0.05)
        inner = f'<rect x="{-PW/2}" y="{-PH/2}" width="{PW}" height="{PH}" fill="{LOOK["sea"]}"/>'
        inner += f'<rect x="{-PW/2}" y="-60" width="{PW}" height="{PH}" fill="{LOOK["sea_sh"]}"/>'
        if t > T_VOLC - 0.2:
            kv = pop(t, T_VOLC - 0.2)
            inner += f'<g transform="translate(260,0) scale({kv:.3f})">' + volcano_sea(t) + '</g>'
        inner += f'<g transform="translate(-280,-10)">' + qmark(1.5 * pop(bt, 0.1), RED, '?') + '</g>'
        s += panel(kk, LOOK['sea'], inner, 'd6', st)
        if t > T_UNK:
            ks = arc_in(t - T_UNK, 0.12, 0.2)
            s += (f'<g transform="translate(-170,200) rotate(-7) scale({ks:.3f})"><rect x="-360" y="-58" width="720" height="116" rx="12" fill="{PAPER}" stroke="{RED}" stroke-width="12"/>'
                  + R.txt(0, 18, 'BELUM TERPECAHKAN', 50, 'Archivo Black', RED, anchor='middle') + '</g>')
        s += bigtext(300, -260, 'DUGAAN ILMUWAN', 40, bg=PAPER, fg=OUT, k=pop(t, T_VOLC + 0.3), rot=4)
    else:
        iconA = f'<g transform="translate(0,-30) scale(0.55)">' + volcano_sea(t) + '</g>'
        iconB = f'<g transform="translate(0,-10)">' + qmark(1.7, RED, '?') + '</g>'
        s += closing_ab(t, 'GUNUNG API', 'SESUATU LAIN', T_A, T_B, iconA, iconB)
    return f'<g transform="translate(0,45)">{s}</g>'

'''
