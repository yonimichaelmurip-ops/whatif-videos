import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import COMMON
from slotgen import chunks_str, times_str, sections_str, word_t, HELP

AUDIO = '2026-12-05_malam.mp3'
T_END = os.environ.get('T_END', '50.0')
EPISODE = 15                # Hari ke-4 x 3 + 3 (malam)

CH = [
    (0, 'Bagaimana jika [badai matahari] memutus [sinyal HP-mu] besok?'),
    (0, 'Ini [pernah terjadi],'),
    (0, 'dan waktu itu kabel [telegraf] sampai [memercikkan api].'),
    (1, 'Tahun [1859],'),
    (1, 'badai matahari [terbesar] yang pernah tercatat menghantam Bumi.'),
    (1, 'Namanya [Peristiwa Carrington].'),
    (1, '[Aurora] terlihat sampai daerah tropis seperti [Kuba] dan [Hawaii].'),
    (2, 'Nah, di sinilah masalahnya jadi [besar].'),
    (2, 'Sekarang ada ribuan [satelit], [GPS],'),
    (2, 'dan jaringan [listrik raksasa].'),
    (3, '[Ojek online] bisa salah arah karena [GPS meleset].'),
    (3, '[Trafo] bisa rusak.'),
    (3, 'Tahun [1989], badai yang jauh lebih kecil saja'),
    (3, 'membuat [Quebec] di Kanada [gelap sembilan jam].'),
    (4, 'Tapi ada [kejutan manisnya].'),
    (4, 'Langit [Indonesia] mungkin dihiasi [aurora].'),
    (5, 'Kamu tim [nonton aurora], atau tim [panik cari sinyal]?'),
    (5, 'Suka skenario ini?'),
    (5, '[Like], [share] ke temanmu,'),
    (5, 'tulis jawabanmu di [komentar],'),
    (5, 'dan [follow WHAT IF!] biar nggak ketinggalan bagaimana jika berikutnya.'),
]
TIMES_L = eval(os.environ['TIMES_L']) if os.environ.get('TIMES_L') else None

CHUNKS = chunks_str(CH)
TIMES = times_str(TIMES_L)
SECTIONS = sections_str([
    ('01 — badai matahari', 'Sinyal HP-mu', 'putus!'),
    ('02 — carrington 1859', 'Badai terbesar', '1859.'),
    ('03 — zaman sekarang', 'Satelit, GPS,', 'listrik.'),
    ('04 — kacau', 'GPS meleset,', 'trafo rusak.'),
    ('05 — kejutan manis', 'Aurora di langit', 'Indonesia!'),
    ('06 — giliranmu', 'Nonton aurora', 'atau panik?'),
])

TT = TIMES_L or [(i * 2.3 + 0.3, i * 2.3 + 2.2) for i in range(len(CH))]
te = float(eval(T_END))
TM = word_t(CH, TT, 15, 'aurora')
sec_start = lambda k: TT[next(i for i, c in enumerate(CH) if c[0] == k)][0]
s1, s2, s3, s4, s5 = (sec_start(k) for k in range(1, 6))
CUP0 = s1 + 0.3
tg = word_t(CH, TT, 8, 'satelit'); tq = word_t(CH, TT, 13, 'Quebec')
TIMELINE = f'''TM = {TM:.2f}                       # 5. THE ONE MOMENT: "aurora" di langit Indonesia (ancang-ancang di "dihiasi")
CUP0 = {CUP0:.2f}                      # momen kopi di bagian tenang "Tahun 1859"
WINK0 = {te - 3.2:.2f}
LEFT = [('wave', 0.25, 0.95, 2.0, 2.5), ('point', {tg:.2f}, {tg + 0.7:.2f}, {tg + 2.2:.2f}, {tg + 2.7:.2f}),
        ('point', {tq:.2f}, {tq + 0.7:.2f}, {tq + 1.9:.2f}, {tq + 2.4:.2f}),
        ('point', TM - 0.05, TM + 0.45, {TM + 1.6:.2f}, {TM + 2.1:.2f}),
        ('point', {word_t(CH, TT, 18, 'Like'):.2f}, {word_t(CH, TT, 18, 'Like') + 0.7:.2f}, T_END - 1.0, T_END - 0.5)]
RIGHT = [('cup', CUP0, CUP0 + 0.75, CUP0 + 3.0, CUP0 + 3.5), ('thumb', {TT[6][0]:.2f}, {TT[6][0] + 0.7:.2f}, {TT[6][0] + 1.9:.2f}, {TT[6][0] + 2.4:.2f}),
         ('thumb', {TT[16][0] + 0.2:.2f}, {TT[16][0] + 0.9:.2f}, {TT[16][0] + 2.3:.2f}, {TT[16][0] + 2.8:.2f}),
         ('thumb', {TT[19][0]:.2f}, {TT[19][0] + 0.7:.2f}, T_END - 0.95, T_END - 0.45)]
BLINKS = {[round(x, 2) for x in [1.6, CUP0 + 4.0, s1 + 6.0, s2 + 1.0, s2 + 4.2, s3 + 1.5, s3 + 4.8, s3 + 7.6, s4 + 0.8, TM + 3.0, s5 + 1.5, s5 + 4.5]]}'''

COLLAGE = COMMON + HELP + r'''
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

T_FLARE = 0.12
T_SIG = W_(0, 'sinyal'); T_REAL = TIMES[1][0]; T_TEL = W_(2, 'telegraf'); T_FIRE = W_(2, 'memercikkan')
T_1859 = W_(3, '1859'); T_BIG = W_(4, 'terbesar'); T_HIT = W_(4, 'menghantam'); T_CARR = W_(5, 'Peristiwa')
T_AUR = TIMES[6][0]; T_KUBA = W_(6, 'Kuba'); T_HAW = W_(6, 'Hawaii')
T_BESAR = W_(7, 'besar'); T_SAT = W_(8, 'satelit'); T_GPS = W_(8, 'GPS'); T_LIS = W_(9, 'listrik')
T_OJOL = TIMES[10][0]; T_MEL = W_(10, 'meleset'); T_TRAFO = TIMES[11][0]; T_RUSAK = W_(11, 'rusak')
T_1989 = W_(12, '1989'); T_DARK = W_(13, 'gelap')
T_KEJ = W_(14, 'kejutan'); T_INDO = W_(15, 'Indonesia')
T_A, T_B = W_(16, 'nonton'), W_(16, 'panik')
T_LIKE, T_SHARE, T_KOMEN, T_FOLLOW = W_(18, 'Like'), W_(18, 'share'), W_(19, 'komentar'), W_(20, 'follow')

def collage(k, t):
    bt = t - SEC_START[k]
    s = ''
    if k == 0:
        # HOOK: matahari menyembur (0,12 dtk), gelombang menghantam HP, sinyal turun satu per satu sebelum 0,9 dtk
        u = t - T_FLARE
        sq = 1 + (0.18 * math.exp(-u * 5) * math.sin(u * 20) if u > 0 else 0)
        s += f'<g transform="translate(-240,-100)">' + sun(70, 'panic' if u > 0 else 'happy', 1.0, 0, t, sq) + '</g>'
        if u > 0:
            s += burst(-240, -100, 105, 150, arc_in(u, 0.15, 0.1) * (1 - smooth((u - 0.8) / 0.3)), 12, RED, 9)
            for j in range(3):
                v = u - 0.1 * j
                if 0 < v < 1.0:
                    d = 80 + 420 * clamp(v / 0.7)
                    s += (f'<path d="M{-240 + d*math.cos(-0.5):.1f} {-100 + d*math.sin(-0.5):.1f} A{d:.1f} {d:.1f} 0 0 1 {-240 + d*math.cos(0.6):.1f} {-100 + d*math.sin(0.6):.1f}" '
                          f'stroke="{LOOK["sun"]}" stroke-width="{14 - 3*j}" fill="none" stroke-linecap="round" opacity="{1 - clamp(v / 1.0):.2f}"/>')
        bars = 4 - int(clamp((t - 0.4) / 0.5) * 4.999)
        dimP = 1 - 0.5 * smooth((t - T_TEL) / 0.3)
        shake = 6 * math.exp(-(t - 0.4) * 3) if t > 0.4 else 0
        s += f'<g opacity="{dimP:.2f}" transform="translate(140,-10)">' + phone(t, bars, 'panic' if t > 0.5 else 'happy', shake)
        if t > 0.95:
            ka = arc_in(t - 0.95)
            s += f'<g transform="translate(-10,-145) scale({ka:.3f})"><path d="M-30 -30 L30 30 M30 -30 L-30 30" stroke="{RED}" stroke-width="16" stroke-linecap="round"/></g>'
        s += '</g>'
        s += pill(140, 250, 'SINYAL PUTUS', 32, RED, PAPER, -3, pop(t, T_SIG))
        s += pill(-220, -10, 'PERNAH TERJADI', 24, OUT, PAPER, -6, pop(t, T_REAL) * (1 - smooth((t - T_TEL + 0.3) / 0.3)))
        u = t - T_TEL
        if u > 0:
            st = smear_k(u)
            s += f'<g transform="translate(-190,140) scale({arc_in(u)*0.8/math.sqrt(st):.3f},{arc_in(u)*0.8*st:.3f})">' + pole(t, smooth((t - T_FIRE) / 0.5)) + '</g>'
        s = f'<g transform="scale(1.3)">{s}</g>'
    elif k == 1:
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        hit = t >= T_HIT
        s += f'<g transform="translate(-220,-60)">' + sun(100, 'panic' if T_BIG < t else 'happy', 1.0, 0, t) + '</g>'
        sq = 1 + 0.1 * math.exp(-(t - T_HIT) * 6) * math.sin((t - T_HIT) * 26) if hit else 1.0
        s += f'<g transform="translate(210,40) scale({sq:.3f},{1/sq:.3f})">'
        if t > T_AUR:
            s += f'<g transform="translate(0,-60)">' + aurora(t, smooth((t - T_AUR) / 0.5), 140, -60) + '</g>'
        s += earth(110, 0.0, 'panic' if T_HIT < t < T_CARR + 1.5 else 'happy') + '</g>'
        u = t - T_BIG
        if u > 0 and not hit:
            e = clamp(smooth(u / max(0.3, T_HIT - T_BIG)))
            px = -110 + 220 * e
            st = smear_k(u)
            s += speed_lines(px, 0, 0, 3, 120, 0.4)
            s += f'<g transform="translate({px:.1f},-10) scale({st*1.3:.3f},{1/st:.3f})"><ellipse rx="48" ry="34" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="6"/></g>'
        if hit:
            v = t - T_HIT
            s += burst(110, 20, 60, 110, arc_in(v, 0.15, 0.1) * (1 - smooth((v - 0.6) / 0.3)), 12, LOOK['sun'], 11)
        s += pill(-200, -240, '1859', 40, OUT, PAPER, -5, pop(t, T_1859))
        gone = 1 - smooth((t - (T_KUBA - 0.35)) / 0.3)
        s += pill(0, 200, 'PERISTIWA CARRINGTON', 32, RED, PAPER, -3, pop(t, T_CARR) * gone)
        s += pill(-110, 200, 'KUBA', 30, OUT, PAPER, -4, pop(t, T_KUBA))
        s += pill(110, 205, 'HAWAII', 30, OUT, PAPER, 4, pop(t, T_HAW))
        s += '</g>'
    elif k == 2:
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        ko = arc_in(t - T_BESAR) * (1 - smooth((t - (T_SAT - 0.3)) / 0.3))
        if ko > 0:
            s += f'<g transform="translate(0,-20) rotate(-6)">' + qmark(ko * 1.5, RED, '!') + '</g>'
        u = t - T_SAT
        if u > 0:
            st = smear_k(u)
            s += f'<g transform="translate(-170,-170) scale({arc_in(u)/math.sqrt(st):.3f},{arc_in(u)*st:.3f})">' + satellite(1.0) + '</g>'
            for j, (x, y) in enumerate([(-300, -40), (-40, -250), (60, -120)]):
                v = u - 0.25 - 0.2 * j
                if v > 0: s += f'<g transform="translate({x},{y})">' + satellite(0.35 * arc_in(v)) + '</g>'
        u = t - T_GPS
        if u > 0:
            st = smear_k(u)
            s += f'<g transform="translate(220,-130) scale({arc_in(u)/math.sqrt(st):.3f},{arc_in(u)*st:.3f})">' + gpspin(1.0) + '</g>'
        u = t - T_LIS
        if u > 0:
            st = smear_k(u)
            s += f'<g transform="translate(0,140) scale({arc_in(u)*0.9/math.sqrt(st):.3f},{arc_in(u)*0.9*st:.3f})">' + tower() + '</g>'
        s += '</g>'
    elif k == 3:
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        dim = 1 - 0.65 * smooth((t - T_1989) / 0.4)
        u = t - T_OJOL
        if u > 0:
            s += f'<g opacity="{dim:.2f}" transform="translate(-160,-150) scale({arc_in(u)*0.85:.3f})">' + mapcard(t, smooth((t - T_MEL) / 0.5)) + '</g>'
            s += pill(-160, -270, 'OJOL NYASAR', 24, OUT, PAPER, -4, pop(t, T_MEL + 0.2) * dim)
        u = t - T_TRAFO
        if u > 0:
            st = smear_k(u)
            s += f'<g opacity="{dim:.2f}" transform="translate(190,-150) scale({arc_in(u)*0.85/math.sqrt(st):.3f},{arc_in(u)*0.85*st:.3f})">' + trafo(t, smooth((t - T_RUSAK) / 0.4)) + '</g>'
        u = t - T_1989
        if u > 0:
            st = smear_k(u)
            s += f'<g transform="translate(0,140) scale({arc_in(u)*0.85/math.sqrt(st):.3f},{arc_in(u)*0.85*st:.3f})">' + city(t, smooth((t - T_DARK) / 0.8))
            s += pill(-170, -130, 'QUEBEC 1989', 26, OUT, PAPER, -5, pop(t, T_1989 + 0.3))
            s += '</g>'
            s += pill(30, 290, 'GELAP 9 JAM', 34, RED, PAPER, -3, pop(t, T_DARK + 0.4))
        s += '</g>'
    elif k == 4:
        # THE ONE MOMENT: aurora menari di langit Indonesia
        u = t - TM
        kk = pop(bt, 0.1)
        if -0.35 <= u < 0: kk *= 1 - 0.06 * smooth((u + 0.35) / 0.35)
        elif u >= 0: kk *= 0.94 + 0.06 * clamp(arc_in(u, 0.15, 0.1))
        s += f'<g transform="scale({kk:.3f})">'
        au = clamp(arc_in(u, 0.22, 0.15)) if u > 0 else 0.0
        st = smear_k(u) if u >= 0 else 1.0
        s += f'<g transform="scale({1/math.sqrt(st):.3f},{st:.3f})">' + nightsky(t, au) + '</g>'
        s += pill(-170, -228, 'KEJUTAN MANIS', 28, OUT, PAPER, -5, pop(t, T_KEJ))
        s += pill(150, 160, 'INDONESIA', 30, OUT, PAPER, 4, pop(t, T_INDO))
        if u >= 0:
            s += burst(0, -40, 250, 300, arc_in(u - 0.05, 0.18, 0.08) * (1 - smooth((u - 1.6) / 0.4)), 16, RED, 10)
            la = smooth((u - 0.6) / 0.3)
            if la > 0:
                s += f'<g opacity="{la:.2f}" transform="translate(0,{290 + (1-la)*20:.1f}) rotate(-3)">' + R.txt(0, 0, 'aurora!', 70, 'Crimson Text', RED, weight='600', style='italic', anchor='middle') + '</g>'
        s += '</g>'
    else:
        s += closing(t, 'TIM NONTON AURORA', 'TIM PANIK CARI SINYAL', T_A, T_B, T_LIKE, T_SHARE, T_KOMEN, T_FOLLOW)
    if k in (1, 2, 3, 4):
        s = f'<g transform="scale(1.3)">{s}</g>'
    return s

'''
