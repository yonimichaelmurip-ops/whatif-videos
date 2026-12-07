import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import COMMON
from scene import SCENE
from slotgen import chunks_str, times_str, sections_str, word_t, HELP

AUDIO = '2026-12-06_pagi.mp3'
T_END = os.environ.get('T_END', '39.8')
EPISODE = int(os.environ.get('EPISODE', '16'))   # Hari ke-5 x 3 + 1 (pagi)

CH = [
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
TIMES_L = eval(os.environ['TIMES_L']) if os.environ.get('TIMES_L') else None

CHUNKS = chunks_str(CH)
TIMES = times_str(TIMES_L)
SECTIONS = sections_str([
    ('01 — kamarmu', 'Lubang hitam', '2 cm!'),
    ('02 — kelereng', 'Sekecil kelereng,', 'seberat Bumi.'),
    ('03 — tarikan', 'Tarikannya', '40 triliun×'),
    ('04 — tersedot', 'Semua', 'tersedot.'),
    ('05 — versi 2', 'Seberat mobil,', 'lebih kecil.'),
    ('06 — hawking', 'Lalu…', 'meledak!'),
    ('07 — giliranmu', 'Mana lebih', 'ngeri?'),
])

TT = TIMES_L or [(i * 2.7 + 0.3, i * 2.7 + 2.6) for i in range(len(CH))]
te = float(eval(T_END))
TM = word_t(CH, TT, 11, 'menguap')
sec_start = lambda k: TT[next(i for i, c in enumerate(CH) if c[0] == k)][0]
s1, s2, s3, s4, s5, s6 = (sec_start(k) for k in range(1, 7))
CUP0 = s4 + 0.3
TIMELINE = f'''TM = {TM:.2f}                       # 5. THE ONE MOMENT: "menguap habis" -> ledakan
CUP0 = {CUP0:.2f}                      # momen kopi di bagian tenang "Tapi ada versi yang lebih aneh"
WINK0 = {te - 3.2:.2f}
LEFT = [('wave', 0.25, 0.95, 2.0, 2.5), ('point', {s1 + 0.3:.2f}, {s1 + 1.0:.2f}, {s1 + 2.4:.2f}, {s1 + 2.9:.2f}),
        ('point', {s3 + 0.2:.2f}, {s3 + 0.9:.2f}, {s3 + 2.4:.2f}, {s3 + 2.9:.2f}),
        ('point', TM - 0.05, TM + 0.45, {TM + 1.6:.2f}, {TM + 2.1:.2f}),
        ('point', {s6 + 0.2:.2f}, {s6 + 0.9:.2f}, T_END - 1.0, T_END - 0.5)]
RIGHT = [('thumb', {s2 + 0.4:.2f}, {s2 + 1.1:.2f}, {s2 + 2.4:.2f}, {s2 + 2.9:.2f}), ('cup', CUP0, CUP0 + 0.75, CUP0 + 3.0, CUP0 + 3.5),
         ('thumb', {s6 + 0.5:.2f}, {s6 + 1.2:.2f}, T_END - 0.95, T_END - 0.45)]
BLINKS = {[round(x, 2) for x in [1.6, s1 - 0.4, s2 + 1.5, s3 + 2.6, CUP0 + 4.0, s5 + 0.8, TM + 3.0, s6 + 2.5]]}'''

COLLAGE = COMMON + HELP + SCENE + r'''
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

'''
