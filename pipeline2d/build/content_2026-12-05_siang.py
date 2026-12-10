import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import COMMON
from slotgen import chunks_str, times_str, sections_str, word_t, HELP

AUDIO = '2026-12-05_siang.mp3'
T_END = os.environ.get('T_END', '50.0')
EPISODE = 14                # Hari ke-4 x 3 + 2 (siang)

CH = [
    (0, 'Bagaimana jika matahari [tertidur] selama [tujuh puluh tahun]?'),
    (0, 'Ini [pernah terjadi], dan ilmuwan masih [belum tahu kenapa].'),
    (1, 'Antara tahun [1645] dan [1715],'),
    (1, '[bintik matahari] hampir [lenyap].'),
    (1, 'Periode ini disebut [Minimum Maunder].'),
    (2, 'Tapi ini bagian yang [bikin merinding].'),
    (2, 'Masa itu bertepatan dengan [musim dingin] paling ekstrem di [Eropa].'),
    (2, 'Sungai [Thames] di London [membeku],'),
    (2, 'dan orang [berjualan] di atas esnya.'),
    (3, 'Apakah matahari [penyebabnya]?'),
    (3, '[Belum tentu].'),
    (3, 'Ilmuwan menduga [letusan gunung berapi]'),
    (3, 'juga ikut [mendinginkan Bumi].'),
    (4, 'Dan yang paling [misterius],'),
    (4, 'tidak ada yang bisa memastikan [kapan] matahari akan [tidur lagi].'),
    (4, 'Di Indonesia, mungkin kamu cuma merasa pagi [sedikit lebih sejuk].'),
    (5, 'Kamu tim [matahari penyebabnya], atau tim [gunung berapi]?'),
    (5, 'Suka misteri seperti ini?'),
    (5, '[Like], [share] ke temanmu,'),
    (5, 'tulis jawabanmu di [komentar],'),
    (5, 'dan [follow WHAT IF!] biar nggak ketinggalan misteri berikutnya.'),
]
TIMES_L = eval(os.environ['TIMES_L']) if os.environ.get('TIMES_L') else None

CHUNKS = chunks_str(CH)
TIMES = times_str(TIMES_L)
SECTIONS = sections_str([
    ('01 — matahari tidur', 'Matahari tidur', '70 tahun?'),
    ('02 — minimum maunder', 'Bintik matahari', 'lenyap!'),
    ('03 — eropa membeku', 'Sungai Thames', 'membeku.'),
    ('04 — tersangka lain', 'Atau gunung', 'berapi?'),
    ('05 — kapan lagi', 'Kapan tidur', 'lagi?'),
    ('06 — giliranmu', 'Tim matahari', 'atau gunung?'),
])

TT = TIMES_L or [(i * 2.3 + 0.3, i * 2.3 + 2.2) for i in range(len(CH))]
te = float(eval(T_END))
TM = word_t(CH, TT, 14, 'tidur lagi')
sec_start = lambda k: TT[next(i for i, c in enumerate(CH) if c[0] == k)][0]
s1, s2, s3, s4, s5 = (sec_start(k) for k in range(1, 6))
CUP0 = s1 + 0.4
TIMELINE = f'''TM = {TM:.2f}                       # 5. THE ONE MOMENT: "tidur lagi" (ancang-ancang di "matahari akan")
CUP0 = {CUP0:.2f}                      # momen kopi di bagian tenang "Antara tahun 1645 dan 1715"
WINK0 = {te - 3.2:.2f}
LEFT = [('wave', 0.25, 0.95, 2.0, 2.5), ('point', {s2 + 0.3:.2f}, {s2 + 1.0:.2f}, {s2 + 2.6:.2f}, {s2 + 3.1:.2f}),
        ('point', {word_t(CH, TT, 11, 'letusan'):.2f}, {word_t(CH, TT, 11, 'letusan') + 0.7:.2f}, {word_t(CH, TT, 11, 'letusan') + 2.2:.2f}, {word_t(CH, TT, 11, 'letusan') + 2.7:.2f}),
        ('point', TM - 0.05, TM + 0.45, {TM + 1.6:.2f}, {TM + 2.1:.2f}),
        ('point', {word_t(CH, TT, 18, 'Like'):.2f}, {word_t(CH, TT, 18, 'Like') + 0.7:.2f}, T_END - 1.0, T_END - 0.5)]
RIGHT = [('cup', CUP0, CUP0 + 0.75, CUP0 + 3.0, CUP0 + 3.5), ('thumb', {word_t(CH, TT, 8, 'berjualan'):.2f}, {word_t(CH, TT, 8, 'berjualan') + 0.7:.2f}, {word_t(CH, TT, 8, 'berjualan') + 1.9:.2f}, {word_t(CH, TT, 8, 'berjualan') + 2.4:.2f}),
         ('thumb', {TT[16][0] + 0.2:.2f}, {TT[16][0] + 0.9:.2f}, {TT[16][0] + 2.3:.2f}, {TT[16][0] + 2.8:.2f}),
         ('thumb', {TT[19][0]:.2f}, {TT[19][0] + 0.7:.2f}, T_END - 0.95, T_END - 0.45)]
BLINKS = {[round(x, 2) for x in [1.6, s1 - 0.4, CUP0 + 4.2, s2 + 3.6, s2 + 6.5, s3 + 1.2, s3 + 4.4, s4 + 0.6, TM + 3.0, s5 + 1.5, s5 + 4.5]]}'''

COLLAGE = COMMON + HELP + r'''
def card_river(t, ice, stall):
    s = ''
    # langit & tepi sungai
    s += f'<rect x="-290" y="-170" width="580" height="340" rx="14" fill="{LOOK["sea_lt"]}"/>'
    # siluet London: menara jam + jembatan
    s += f'<rect x="-230" y="-150" width="44" height="150" fill="{OUT}"/><path d="M-236 -150 L-208 -190 L-180 -150 Z" fill="{OUT}"/>'
    s += f'<circle cx="-208" cy="-118" r="13" fill="{LOOK["sun_lt"]}"/>'
    s += f'<rect x="90" y="-110" width="34" height="110" fill="{OUT}"/><rect x="200" y="-110" width="34" height="110" fill="{OUT}"/>'
    s += f'<path d="M60 -40 L260 -40" stroke="{OUT}" stroke-width="10"/>'
    s += f'<rect x="-290" y="0" width="580" height="40" fill="{LOOK["sage"]}"/>'
    # sungai -> es
    col = LOOK['sea_mid'] if ice < 0.5 else '#ffffff'
    s += f'<rect x="-290" y="40" width="580" height="130" fill="{LOOK["sea_mid"]}"/>'
    if ice > 0:
        s += f'<rect x="-290" y="40" width="{580*ice:.1f}" height="130" fill="#ffffff"/>'
        s += f'<path d="M-250 80 L-180 110 L-120 90 M30 70 L90 120 L160 100 M-60 140 L10 150" stroke="{LOOK["sea_lt"]}" stroke-width="5" fill="none" opacity="{ice:.2f}"/>'
    if stall > 0:
        g = f'<g transform="translate(60,110) scale({stall:.3f})">'
        g += f'<rect x="-70" y="-60" width="140" height="70" fill="{PAPER}" stroke="{OUT}" stroke-width="5"/>'
        for j in range(4):
            g += f'<path d="M{-80 + j*40} -60 L{-40 + j*40} -60 L{-40 + j*40} -95 L{-80 + j*40} -95 Z" fill="{LOOK["sun"] if j % 2 else PAPER}" stroke="{OUT}" stroke-width="5"/>'
        g += '</g>'
        s += g + person(-120, 70, 70 * stall, 'happy')
    s += f'<rect x="-290" y="-170" width="580" height="340" rx="14" fill="none" stroke="{OUT}" stroke-width="6"/>'
    return s

def snow(t, t0, n=9):
    s = ''
    for j in range(n):
        u = t - (t0 + 0.08 * j)
        if u <= 0: continue
        x = -300 + 600 * ((j * 37) % 9) / 8
        y = -260 + ((u * 70 + j * 53) % 520)
        k = arc_in(u)
        s += f'<g transform="translate({x:.1f},{y:.1f}) scale({k:.3f}) rotate({u*30:.1f})">'
        for a in (0, 60, 120):
            s += f'<path d="M0 -16 L0 16" stroke="{OUT}" stroke-width="5" stroke-linecap="round" transform="rotate({a})"/>'
        s += '</g>'
    return s

def volcano(t, erupt):
    s = f'<path d="M-150 120 L-45 -70 L45 -70 L150 120 Z" transform="translate(8,8)" fill="url(#ht)" opacity="0.5"/>'
    s += f'<path d="M-150 120 L-45 -70 L45 -70 L150 120 Z" fill="{LOOK["earth"]}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    s += f'<path d="M-45 -70 L-25 -40 L0 -62 L22 -38 L45 -70 Z" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    if erupt > 0:
        for j, (cx, cy, rr) in enumerate([(0, -120, 46), (-50, -170, 40), (45, -185, 44), (-10, -235, 50), (60, -255, 36)]):
            kk = clamp(erupt * 5 - j)
            if kk > 0:
                kk = arc_in(kk * 0.3)
                s += f'<circle cx="{cx}" cy="{cy}" r="{rr*kk:.1f}" fill="{MUTED}" stroke="{OUT}" stroke-width="5"/>'
    return s

def calendar(txt):
    s = f'<rect x="-95" y="-80" width="190" height="170" rx="14" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
    s += f'<rect x="-95" y="-80" width="190" height="50" rx="14" fill="{OUT}"/>'
    s += R.txt(0, 60, txt, 64, 'Archivo Black', RED, anchor='middle')
    return s

T_SLEEP = 0.15
T_70 = W_(0, 'tujuh'); T_REAL = W_(1, 'pernah'); T_WHY = W_(1, 'belum')
T_1645 = W_(2, '1645'); T_1715 = W_(2, '1715'); T_LENYAP = W_(3, 'lenyap'); T_MM = W_(4, 'Minimum')
T_CREEP = W_(5, 'bikin'); T_WINTER = W_(6, 'musim'); T_EU = W_(6, 'Eropa'); T_THAMES = W_(7, 'Thames'); T_FREEZE = W_(7, 'membeku')
T_SELL = W_(8, 'berjualan')
T_CAUSE = W_(9, 'penyebabnya'); T_NOT = TIMES[10][0]; T_VOLC = W_(11, 'letusan'); T_ERUPT = W_(11, 'gunung'); T_COOL = W_(12, 'mendinginkan')
T_MYST = W_(13, 'misterius'); T_WHEN = W_(14, 'kapan'); T_ID = W_(15, 'sedikit')
T_A, T_B = W_(16, 'matahari'), W_(16, 'gunung')
T_LIKE, T_SHARE, T_KOMEN, T_FOLLOW = W_(18, 'Like'), W_(18, 'share'), W_(19, 'komentar'), W_(20, 'follow')

def collage(k, t):
    bt = t - SEC_START[k]
    s = ''
    if k == 0:
        # HOOK: matahari menguap & tertidur sebelum 0,6 dtk — sinar menyusut, mata terpejam, Z melayang
        u = t - T_SLEEP
        yawn = 1 + (0.12 * math.exp(-u * 4) * math.sin(u * 14) if u > 0 else 0)
        rays = 1 - 0.55 * smooth(u / 0.4)
        mood = 'happy' if u < 0.2 else 'sleep'
        s += f'<g transform="translate(-20,-10)">' + sun(150, mood, rays, 0, t, yawn) + '</g>'
        s += zzz(150, -150, t, 0.35)
        s += pill(-10, 250, '70 TAHUN', 40, RED, PAPER, -3, pop(t, T_70))
        s += pill(-200, -230, 'PERNAH TERJADI', 28, OUT, PAPER, -6, pop(t, T_REAL))
        if t > T_WHY:
            s += f'<g transform="translate(250,90) rotate(12)">' + qmark(arc_in(t - T_WHY)) + '</g>'
        s = f'<g transform="scale(1.2)">{s}</g>'
    elif k == 1:
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        sp = 1 - smooth((t - T_LENYAP) / 0.6)
        s += f'<g transform="translate(0,10)">' + sun(140, 'sleep', 0.45, sp, t) + '</g>'
        s += pill(-220, -230, '1645', 36, OUT, PAPER, -5, pop(t, T_1645))
        s += arrow(-130, -235, 130, -235, smooth((t - T_1715 + 0.25) / 0.3))
        s += pill(220, -230, '1715', 36, OUT, PAPER, 5, pop(t, T_1715))
        if t > T_LENYAP:
            s += burst(0, 10, 200, 250, arc_in(t - T_LENYAP, 0.15, 0.1) * (1 - smooth((t - T_LENYAP - 0.7) / 0.3)), 12, LOOK['sun'], 9)
        s += pill(0, 260, 'MINIMUM MAUNDER', 36, RED, PAPER, -3, pop(t, T_MM))
        s += '</g>'
    elif k == 2:
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        ko = arc_in(t - T_CREEP) * (1 - smooth((t - (T_WINTER - 0.3)) / 0.3))
        if ko > 0:
            s += f'<g transform="translate(0,-20) rotate(-6)">' + qmark(ko * 1.5, RED, '!?') + '</g>'
        u = t - (T_WINTER + 0.5)
        if u > 0:
            st = smear_k(u)
            s += f'<g transform="translate(0,10) scale({arc_in(u)/math.sqrt(st):.3f},{arc_in(u)*st:.3f})">' + card_river(t, smooth((t - T_FREEZE) / 0.6), arc_in(t - T_SELL)) + '</g>'
        if t > T_WINTER:
            s += snow(t, T_WINTER)
        s += pill(-170, -250, 'EROPA', 30, OUT, PAPER, -5, pop(t, T_EU))
        s += pill(0, 270, 'THAMES MEMBEKU', 34, RED, PAPER, -2, pop(t, T_FREEZE + 0.3))
        s += '</g>'
    elif k == 3:
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        dimS = 1 - 0.55 * smooth((t - T_NOT) / 0.3)
        s += f'<g opacity="{dimS:.2f}" transform="translate(-180,-90)">' + sun(95, 'sleep', 0.45, 0, t) + '</g>'
        if t > T_CAUSE:
            s += f'<g transform="translate(-60,-200) rotate(10)">' + qmark(arc_in(t - T_CAUSE) * 0.8) + '</g>'
        s += pill(-180, 90, 'BELUM TENTU', 30, RED, PAPER, -4, pop(t, T_NOT))
        u = t - T_VOLC
        if u > 0:
            st = smear_k(u)
            s += f'<g transform="translate(170,120) scale({arc_in(u)/math.sqrt(st):.3f},{arc_in(u)*st:.3f})">' + volcano(t, smooth((t - T_ERUPT) / 0.9)) + '</g>'
        if t > T_COOL:
            ke = arc_in(t - T_COOL)
            s += f'<g transform="translate(-150,230) scale({ke:.3f})">' + earth(60, 0.0, 'sad') + '</g>'
            s += pill(30, 260, 'BUMI MENDINGIN', 26, OUT, PAPER, 3, pop(t, T_COOL + 0.3))
        s += '</g>'
    elif k == 4:
        # THE ONE MOMENT: "tidur lagi" — matahari bangun, lalu tiba-tiba terpejam lagi
        u = t - TM
        kk = pop(bt, 0.1)
        if -0.35 <= u < 0: kk *= 1 - 0.06 * smooth((u + 0.35) / 0.35)
        elif u >= 0: kk *= 0.94 + 0.06 * clamp(arc_in(u, 0.15, 0.1))
        s += f'<g transform="scale({kk:.3f})">'
        asleep = u >= 0
        rays = 1.0 if not asleep else 1 - 0.55 * smooth(u / 0.25)
        sq = 1 + (0.14 * math.exp(-u * 5) * math.sin(u * 18) if asleep else 0)
        s += f'<g transform="translate(70,0)">' + sun(140, 'sleep' if asleep else 'happy', rays, 0, t, sq) + '</g>'
        s += f'<g transform="translate(-220,-170) rotate(-6) scale({pop(t, T_WHEN):.3f})">' + calendar('20??') + '</g>'
        if t > T_MYST:
            s += f'<g transform="translate(250,-180) rotate(10) scale({(1 - smooth((t - T_WHEN) / 0.3)) :.3f})">' + qmark(arc_in(t - T_MYST) * 0.8) + '</g>'
        if asleep:
            s += burst(70, 0, 215, 270, arc_in(u - 0.05, 0.18, 0.08) * (1 - smooth((u - 1.6) / 0.4)), 14, RED, 10)
            s += zzz(190, -130, t, TM + 0.2)
            la = smooth((u - 0.6) / 0.3) * (1 - smooth((t - (T_ID - 0.3)) / 0.3))
            if la > 0:
                s += f'<g opacity="{la:.2f}" transform="translate(-170,{235 + (1-la)*20:.1f}) rotate(-5)">' + R.txt(0, 0, 'tidur lagi?', 64, 'Crimson Text', RED, weight='600', style='italic', anchor='middle') + '</g>'
        if t > T_ID:
            s += pill(40, 225, 'PAGI LEBIH SEJUK', 30, OUT, PAPER, 2, pop(t, T_ID))
        s += '</g>'
    else:
        s += closing(t, 'TIM MATAHARI PENYEBABNYA', 'TIM GUNUNG BERAPI', T_A, T_B, T_LIKE, T_SHARE, T_KOMEN, T_FOLLOW)
    if k in (1, 2, 3, 4):
        s = f'<g transform="scale(1.15)">{s}</g>'
    return s

'''
