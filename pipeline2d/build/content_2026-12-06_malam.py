import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import COMMON
from scene import SCENE
from slotgen import chunks_str, times_str, sections_str, word_t, HELP

AUDIO = '2026-12-06_malam.mp3'
T_END = os.environ.get('T_END', '41.27')
EPISODE = int(os.environ.get('EPISODE', '18'))   # Hari ke-5 x 3 + 3 (malam)

CH = [
    (0, 'Ilmuwan Jepang membangunkan relawan'),
    (0, '[dua ratus kali] untuk mengintip mimpinya.'),
    (1, 'Tahun [2013], mereka memindai otak'),
    (1, '[tiga relawan] yang baru tertidur.'),
    (2, 'Dari pola otaknya, komputer [menebak isi mimpi],'),
    (2, 'misalnya [orang] atau [bangunan].'),
    (3, 'Hasilnya masih [kasar],'),
    (3, 'tapi lebih baik dari [tebakan asal].'),
    (4, 'Sekarang bayangin teknologinya [sempurna].'),
    (4, 'Kamu bangun, buka [aplikasi],'),
    (4, 'lalu menonton mimpimu [terbang di atas Monas].'),
    (4, 'Mimpi indah bisa [disimpan selamanya].'),
    (5, 'Tapi ini [bagian gelapnya].'),
    (5, 'Bagaimana jika mimpimu [diretas],'),
    (5, 'lalu tersebar di [grup keluarga]?'),
    (6, 'Kamu tim [rekam mimpi], atau tim [mimpi tetap rahasia]?'),
]
TIMES_L = eval(os.environ['TIMES_L']) if os.environ.get('TIMES_L') else None

CHUNKS = chunks_str(CH)
TIMES = times_str(TIMES_L)
SECTIONS = sections_str([
    ('01 — 200 kali', 'Dibangunkan', '200 kali!'),
    ('02 — 2013', 'Otak dipindai', 'saat tidur.'),
    ('03 — tebakan', 'Komputer', 'menebak.'),
    ('04 — hasil', 'Masih', 'kasar.'),
    ('05 — bayangkan', 'Mimpimu', 'diputar di HP.'),
    ('06 — sisi gelap', 'Kalau', 'diretas?'),
    ('07 — giliranmu', 'Rekam', 'atau rahasia?'),
])

TT = TIMES_L or [(i * 2.5 + 0.3, i * 2.5 + 2.3) for i in range(len(CH))]
te = float(eval(T_END))
TM = word_t(CH, TT, 10, 'terbang')
sec_start = lambda k: TT[next(i for i, c in enumerate(CH) if c[0] == k)][0]
s1, s2, s3, s4, s5, s6 = (sec_start(k) for k in range(1, 7))
CUP0 = s3 + 0.2
TIMELINE = f'''TM = {TM:.2f}                       # 5. THE ONE MOMENT: "terbang di atas Monas"
CUP0 = {CUP0:.2f}                      # momen kopi di bagian tenang "Hasilnya masih kasar"
WINK0 = {te - 3.2:.2f}
LEFT = [('wave', 0.25, 0.95, 2.0, 2.5), ('point', {s1 + 0.3:.2f}, {s1 + 1.0:.2f}, {s1 + 2.4:.2f}, {s1 + 2.9:.2f}),
        ('point', {s2 + 0.3:.2f}, {s2 + 1.0:.2f}, {s2 + 2.4:.2f}, {s2 + 2.9:.2f}),
        ('point', TM - 0.05, TM + 0.45, {TM + 1.6:.2f}, {TM + 2.1:.2f}),
        ('point', {s6 + 0.2:.2f}, {s6 + 0.9:.2f}, T_END - 1.0, T_END - 0.5)]
RIGHT = [('cup', CUP0, CUP0 + 0.75, CUP0 + 3.0, CUP0 + 3.5), ('thumb', {s4 + 0.3:.2f}, {s4 + 1.0:.2f}, {s4 + 2.2:.2f}, {s4 + 2.7:.2f}),
         ('thumb', {s6 + 0.5:.2f}, {s6 + 1.2:.2f}, T_END - 0.95, T_END - 0.45)]
BLINKS = {[round(x, 2) for x in [1.6, s1 + 1.2, s2 + 1.5, CUP0 + 4.0, TM + 3.0, s5 + 1.2, s6 + 2.5]]}'''

COLLAGE = COMMON + HELP + SCENE + r'''
T_200 = W_(1, 'dua'); T_2013 = W_(2, '2013'); T_SCAN = W_(2, 'memindai'); T_3 = W_(3, 'tiga')
T_GUESS = W_(4, 'menebak'); T_PERSON = W_(5, 'orang'); T_BUILD = W_(5, 'bangunan')
T_ROUGH = W_(6, 'kasar'); T_BETTER = W_(7, 'tebakan')
T_PERF = W_(8, 'sempurna'); T_APP = W_(9, 'aplikasi'); T_MONAS = W_(10, 'Monas'); T_SAVE = W_(11, 'disimpan')
T_DARK = W_(12, 'bagian'); T_HACK = W_(13, 'diretas'); T_FAM = W_(14, 'grup')
T_A, T_B = W_(15, 'rekam'), W_(15, 'mimpi tetap')

def night_bg(t, col=None):
    col = col or LOOK['sea_sh']
    return f'<rect x="{-PW/2}" y="{-PH/2}" width="{PW}" height="{PH}" fill="{col}"/>' + stars(t, 60)

def sleeper(x, y, s, t, awake=0.0):
    g = f'<g transform="translate({x},{y}) scale({s:.3f})">'
    g += f'<rect x="-260" y="30" width="520" height="90" rx="14" fill="{LOOK["earth"]}" stroke="{OUT}" stroke-width="7"/>'
    g += f'<rect x="-230" y="-40" width="140" height="70" rx="30" fill="{PAPER}" stroke="{OUT}" stroke-width="7"/>'
    g += f'<path d="M-120 40 Q-110 -40 60 -30 L250 -20 L250 60 L-120 60 Z" fill="{LOOK["sea_mid"]}" stroke="{OUT}" stroke-width="7" stroke-linejoin="round"/>'
    g += f'<circle cx="-160" cy="-30" r="58" fill="{LOOK["skin"]}" stroke="{OUT}" stroke-width="7"/>'
    g += f'<path d="M-214 -50 Q-200 -98 -150 -92 Q-110 -88 -104 -50 Q-150 -72 -214 -50 Z" fill="{OUT}"/>'
    if awake > 0.5:
        for sx in (-1, 1): g += f'<circle cx="{-160 + sx*20}" cy="-34" r="11" fill="#fff" stroke="{OUT}" stroke-width="4"/><circle cx="{-160 + sx*20}" cy="-34" r="4" fill="{OUT}"/>'
    else:
        for sx in (-1, 1): g += f'<path d="M{-172 + sx*20} -32 q12 10 24 0" stroke="{OUT}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return g + '</g>'

def brain(r, glow_k=0.0):
    s = glow(r * 0.9, LOOK['sun'], 0.4 * glow_k) if glow_k > 0 else ''
    s += f'<path d="M{-r} 0 Q{-r} {-r*0.9} {-r*0.2} {-r*0.85} Q0 {-r*1.05} {r*0.25} {-r*0.85} Q{r} {-r*0.9} {r} 0 Q{r} {r*0.75} 0 {r*0.7} Q{-r} {r*0.75} {-r} 0 Z" fill="{LOOK["sun_lt"]}" stroke="{OUT}" stroke-width="7"/>'
    s += f'<path d="M0 {-r*0.9} Q{-r*0.1} 0 0 {r*0.7} M{-r*0.7} {-r*0.3} Q{-r*0.4} {-r*0.1} {-r*0.6} {r*0.3} M{r*0.7} {-r*0.3} Q{r*0.4} {-r*0.1} {r*0.6} {r*0.3}" stroke="{LOOK["sun_sh"]}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return s

def building_icon(s=1.0):
    g = f'<g transform="scale({s:.3f})"><rect x="-55" y="-90" width="110" height="180" fill="{LOOK["sea_lt"]}" stroke="{OUT}" stroke-width="6"/>'
    for yy in (-65, -30, 5, 40):
        g += f'<rect x="-35" y="{yy}" width="25" height="22" fill="{LOOK["sea_mid"]}"/><rect x="10" y="{yy}" width="25" height="22" fill="{LOOK["sea_mid"]}"/>'
    return g + '</g>'

def monas(s=1.0):
    g = f'<g transform="scale({s:.3f})">'
    g += f'<rect x="-120" y="150" width="240" height="40" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
    g += f'<path d="M-70 150 L-20 -170 L20 -170 L70 150 Z" fill="{PAPER}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    g += f'<rect x="-34" y="-190" width="68" height="22" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
    g += f'<path d="M-26 -190 Q-40 -240 0 -290 Q40 -240 26 -190 Z" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    return g + '</g>'

def flyer(k):
    g = f'<g transform="scale({k:.3f}) rotate(-12)">'
    g += f'<path d="M-90 0 Q-40 -26 60 -10 L90 0 L60 10 Q-40 26 -90 0 Z" fill="{RED}" stroke="{OUT}" stroke-width="6"/>'
    g += f'<path d="M-20 -10 L-60 -60 M-20 10 L-70 50" stroke="{OUT}" stroke-width="12" stroke-linecap="round"/>'
    g += f'<circle cx="104" cy="-6" r="26" fill="{LOOK["skin"]}" stroke="{OUT}" stroke-width="6"/>'
    return g + '</g>'

def phone_frame(w, h, screen, k=1.0, rot=0):
    if k <= 0: return ''
    return (f'<g transform="rotate({rot}) scale({k:.3f})"><rect x="{-w/2+14}" y="{-h/2+14}" width="{w}" height="{h}" rx="46" fill="url(#ht)" opacity="0.55"/>'
            f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="46" fill="{OUT}"/>'
            f'<clipPath id="ph{int(w)}"><rect x="{-w/2+18}" y="{-h/2+18}" width="{w-36}" height="{h-36}" rx="30"/></clipPath>'
            f'<g clip-path="url(#ph{int(w)})">{screen}</g></g>')

def padlock(s=1.0, broken=0.0):
    g = f'<g transform="scale({s:.3f})">'
    g += f'<path d="M-50 -20 V-70 Q-50 -120 0 -120 Q50 -120 50 -70 V{-20 - 60*broken:.1f}" stroke="{MUTED}" stroke-width="24" fill="none" stroke-linecap="round" transform="rotate({-25*broken:.1f} -50 -20)"/>'
    g += f'<rect x="-80" y="-30" width="160" height="130" rx="18" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="7"/>'
    g += f'<circle cx="0" cy="25" r="16" fill="{OUT}"/><rect x="-6" y="25" width="12" height="40" fill="{OUT}"/>'
    return g + '</g>'

def collage(k, t):
    bt = t - SEC_START[k]
    s = ''
    if k == 0:
        # HOOK: orang tidur, gelembung mimpi berdenyut, jam weker berdering; hitungan 200x
        ring = 0.5 + 0.5 * math.sin(2 * math.pi * t / per(0.25))
        cnt = 0 if t < T_200 else min(200, int(1 + 199 * smooth((t - T_200) / 1.2)))
        inner = night_bg(t)
        awake = 1.0 if (t > T_200 and (t * 4) % 1 < 0.35) else 0.0
        inner += sleeper(-120, 170, 1.0, t, awake)
        pul = 1 + 0.04 * math.sin(2 * math.pi * t / per(1.1))
        inner += f'<g transform="translate(260,-110) scale({pul:.3f})">'
        for cx, cy, r_ in ((-260, 150, 18), (-215, 100, 28)):
            inner += f'<circle cx="{cx}" cy="{cy}" r="{r_}" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
        inner += f'<ellipse rx="190" ry="125" fill="{PAPER}" stroke="{OUT}" stroke-width="7"/>'
        inner += f'<g transform="translate(-60,0)">' + building_icon(0.55) + f'</g><g transform="translate(60,10)">' + person(0, 0, 70, 'happy') + '</g></g>'
        inner += f'<g transform="translate(-480,-170) rotate({8*ring - 4:.1f})"><circle r="70" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="7"/><circle r="50" fill="{PAPER}" stroke="{OUT}" stroke-width="5"/>'
        inner += f'<path d="M0 0 V-34 M0 0 L22 10" stroke="{OUT}" stroke-width="6" stroke-linecap="round"/><circle cx="-50" cy="-60" r="20" fill="{RED}" stroke="{OUT}" stroke-width="5"/><circle cx="50" cy="-60" r="20" fill="{RED}" stroke="{OUT}" stroke-width="5"/></g>'
        inner += f'<g transform="translate(-480,-170)">' + rays(90, 125, 8, RED, 1.0, 9, op=ring) + '</g>'
        s += panel(1.0, LOOK['sea_sh'], inner, 'm0')
        if t > T_200: s += bigtext(300, 250, f'{cnt}×', 96, k=pop(t, T_200), rot=4)
    elif k == 1:
        kk = pop(bt, 0.05); st = smear_k(bt - 0.05)
        inner = f'<rect x="{-PW/2}" y="{-PH/2}" width="{PW}" height="{PH}" fill="{LOOK["sea"]}"/>'
        slide = smooth((t - T_SCAN) / 1.0)
        inner += f'<g transform="translate(160,-10)"><circle r="250" fill="{PAPER}" stroke="{OUT}" stroke-width="8"/><circle r="150" fill="{LOOK["sea_sh"]}" stroke="{OUT}" stroke-width="7"/>'
        if slide > 0:
            sw = (t * 1.6) % 1.0
            inner += f'<rect x="-150" y="{-150 + 300*sw:.1f}" width="300" height="10" fill="{LOOK["sun"]}" opacity="0.8"/>'
        inner += '</g>'
        inner += f'<g transform="translate({-620 + 560*slide:.1f},120)"><rect x="-260" y="0" width="420" height="40" rx="12" fill="{MUTED}" stroke="{OUT}" stroke-width="6"/>'
        inner += f'<circle cx="120" cy="-30" r="40" fill="{LOOK["skin"]}" stroke="{OUT}" stroke-width="6"/><path d="M-200 -10 Q-50 -40 80 -20 L80 0 L-200 0 Z" fill="{LOOK["sea_mid"]}" stroke="{OUT}" stroke-width="6"/></g>'
        if slide > 0.8:
            inner += f'<g transform="translate(160,-10)">' + brain(80, 1.0) + '</g>'
        s += panel(kk, LOOK['sea'], inner, 'm1', st)
        s += bigtext(-350, -250, 'JEPANG · 2013', 46, bg=PAPER, fg=OUT, k=pop(t, T_2013), rot=-5)
        s += bigtext(-300, 270, '3 RELAWAN', 66, k=pop(t, T_3), rot=-3)
    elif k == 2:
        kk = pop(bt, 0.05); st = smear_k(bt - 0.05)
        inner = night_bg(t, LOOK['sea'])
        inner += f'<g transform="translate(-360,0)">' + brain(140, 0.6) + '</g>'
        d = smooth((t - T_GUESS) / 0.5)
        for j in range(3):
            y = -60 + 60 * j
            inner += f'<path d="M-200 {y} L{-200 + 260*d:.1f} {y}" stroke="{LOOK["sun"]}" stroke-width="10" stroke-dasharray="20 14" stroke-dashoffset="{-t*120:.1f}"/>'
        inner += f'<g transform="translate(300,-20)"><rect x="-230" y="-170" width="460" height="300" rx="16" fill="{OUT}"/><rect x="-210" y="-150" width="420" height="260" rx="8" fill="{LOOK["sea_lt"]}"/>'
        inner += f'<rect x="-40" y="130" width="80" height="70" fill="{MUTED}" stroke="{OUT}" stroke-width="5"/>'
        if t > T_PERSON:
            inner += f'<g transform="translate(-90,-10) scale({pop(t, T_PERSON):.3f})">' + person(0, 0, 120, 'happy') + '</g>'
        if t > T_BUILD:
            inner += f'<g transform="translate(110,-20) scale({pop(t, T_BUILD):.3f})">' + building_icon(0.9) + '</g>'
        inner += '</g>'
        s += panel(kk, LOOK['sea'], inner, 'm2', st)
        s += bigtext(250, -260, 'MENEBAK MIMPI', 50, k=pop(t, T_GUESS), rot=4)
    elif k == 3:
        kk = pop(bt, 0.05); st = smear_k(bt - 0.05)
        inner = f'<rect x="{-PW/2}" y="{-PH/2}" width="{PW}" height="{PH}" fill="{LOOK["sea"]}"/>'
        # gambar mimpi versi "kasar": piksel besar membentuk orang
        P = ['..XX..', '..XX..', '.XXXX.', 'X.XX.X', '..XX..', '.X..X.', '.X..X.']
        cols = [LOOK['sea_lt'], LOOK['sun_lt'], LOOK['sea_mid']]
        inner += f'<g transform="translate(-200,-10) scale({pop(bt, 0.1):.3f})">'
        for r_, row in enumerate(P):
            for c_, ch in enumerate(row):
                col = RED if ch == 'X' else cols[(r_ + c_) % 3]
                inner += f'<rect x="{-210 + c_*70}" y="{-245 + r_*70}" width="70" height="70" fill="{col}" stroke="{OUT}" stroke-width="3"/>'
        inner += f'<rect x="-210" y="-245" width="420" height="490" fill="none" stroke="{OUT}" stroke-width="8"/></g>'
        s += panel(kk, LOOK['sea'], inner, 'm3', st)
        s += bigtext(330, -120, 'MASIH KASAR', 52, bg=PAPER, fg=OUT, k=pop(t, T_ROUGH), rot=4)
        s += bigtext(330, 160, 'TAPI BUKAN', 46, k=pop(t, T_BETTER - 0.3), rot=-3)
        s += bigtext(330, 250, 'TEBAKAN ASAL', 46, k=pop(t, T_BETTER), rot=-3)
    elif k == 4:
        # THE ONE MOMENT: mimpimu diputar di HP - kamu terbang melintasi Monas
        u = t - TM
        kk = pop(bt, 0.05); st = smear_k(bt - 0.05)
        if -0.35 <= u < 0: kk *= 1 - 0.05 * smooth((u + 0.35) / 0.35)
        inner = night_bg(t, LOOK['sea'])
        if t < T_APP:
            inner += f'<g transform="translate(0,20)">' + rays(120, 300, 16, LOOK['sun'], pop(t, T_PERF), 12, rot=t*20) + f'<circle r="90" fill="{LOOK["sun_lt"]}" stroke="{OUT}" stroke-width="7"/></g>'
            inner += bigtext(0, 230, 'BAYANGKAN…', 80, bg=PAPER, fg=OUT, k=pop(bt, 0.2), rot=-3)
        else:
            scr = f'<rect x="-400" y="-400" width="800" height="800" fill="{LOOK["sea_lt"]}"/>'
            scr += f'<circle cx="140" cy="-150" r="60" fill="{LOOK["sun"]}"/>'
            scr += f'<g transform="translate(-60,110)">' + monas(0.95) + '</g>'
            if u > -0.2:
                fx = -380 + 760 * smooth((u + 0.2) / 2.2)
                scr += speed_lines(fx - 60, -60, 0.2, 3, 160, 0.6) + f'<g transform="translate({fx:.1f},-60)">' + flyer(arc_in(u + 0.2)) + '</g>'
            scr += f'<rect x="-400" y="200" width="800" height="200" fill="{OUT}" opacity="0.35"/><circle cx="0" cy="235" r="34" fill="{PAPER}"/><path d="M-10 218 L16 235 L-10 252 Z" fill="{OUT}"/>'
            inner += phone_frame(560, 640, scr, pop(t, T_APP))
            if u >= 0:
                inner += rays(330, 420, 14, RED, arc_in(u - 0.05, 0.18, 0.08), 12, op=1 - smooth((u - 1.6) / 0.4))
        s += panel(kk, LOOK['sea'], inner, 'm4', st)
        s += bigtext(-380, -250, 'APLIKASI MIMPI', 44, bg=PAPER, fg=OUT, k=pop(t, T_APP), rot=-5)
        s += bigtext(330, 250, 'TERSIMPAN ♥', 60, k=pop(t, T_SAVE), rot=4)
    elif k == 5:
        kk = pop(bt, 0.05); st = smear_k(bt - 0.05)
        hk = smooth((t - T_HACK) / 0.3)
        inner = night_bg(t, OUT)
        glitch = 14 * math.sin(t * 50) if hk > 0 and (t * 7) % 1 < 0.3 else 0
        scr = f'<rect x="-400" y="-400" width="800" height="800" fill="{RED if hk > 0 else LOOK["sea_mid"]}"/>'
        scr += f'<g transform="translate({glitch:.1f},0)">' + padlock(1.1, hk) + '</g>'
        inner += f'<g transform="translate(-330,0)">' + phone_frame(380, 560, scr, pop(bt, 0.1), -4) + '</g>'
        for j, (yy, t0) in enumerate(((-200, T_FAM), (-60, T_FAM + 0.25), (80, T_FAM + 0.5), (220, T_FAM + 0.75))):
            if t > t0:
                kb = arc_in(t - t0)
                inner += f'<g transform="translate({190 + (j%2)*60},{yy}) scale({kb:.3f})"><rect x="-230" y="-58" width="460" height="116" rx="22" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
                inner += f'<circle cx="-150" cy="0" r="30" fill="{[LOOK["sage"], LOOK["sun"], LOOK["sea_mid"], LOOK["earth"]][j]}" stroke="{OUT}" stroke-width="5"/>'
                inner += R.txt(-100, -8, ['Tante', 'Om', 'Mama', 'Kakek'][j], 36, 'Archivo Black', OUT) + R.txt(-100, 30, ['lucu, haha', 'ini beneran?', 'kok mimpi itu?', 'astaga!!!'][j], 34, 'DM Sans', MUTED, weight='700') + '</g>'
        s += panel(kk, OUT, inner, 'm5', st)
        s += bigtext(-330, -250, 'DIRETAS!', 66, k=pop(t, T_HACK), rot=-5)
        s += bigtext(230, 290, 'GRUP KELUARGA', 46, bg=PAPER, fg=OUT, k=pop(t, T_FAM + 1.0), rot=3)
    else:
        iconA = phone_frame(200, 260, f'<rect x="-200" y="-200" width="400" height="400" fill="{LOOK["sea_lt"]}"/><circle r="44" fill="{RED}" stroke="{OUT}" stroke-width="6"/>', 1.0)
        iconB = padlock(1.1, 0.0)
        s += closing_ab(t, 'REKAM MIMPI', 'TETAP RAHASIA', T_A, T_B, iconA, iconB)
    return f'<g transform="translate(0,45)">{s}</g>'

'''
