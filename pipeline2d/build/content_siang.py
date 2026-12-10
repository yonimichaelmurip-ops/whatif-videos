import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import COMMON

AUDIO = '2026-12-04_siang.mp3'
T_END = '782 / 15'          # audio 51,672 dtk -> round((51.672 + 0.47) * 15) / 15 = 52,133
EPISODE = 11                # Hari ke-3 x 3 + 2 (siang)

TIMELINE = r'''TM = 37.6                       # 5. THE ONE MOMENT: "masih terkubur" (ancang-ancang di "sisa-sisa Theia")
CUP0 = 3.5                      # momen kopi di bagian tenang "Teori paling terkenal bilang begini"
WINK0 = 49.3
LEFT = [('wave', 0.25, 0.95, 2.0, 2.5), ('point', 10.0, 10.7, 12.4, 12.9),
        ('point', 16.6, 17.3, 18.4, 18.9), ('point', 29.4, 30.1, 31.2, 31.7),
        ('point', TM - 0.05, TM + 0.45, 38.7, 39.2),
        ('point', 47.1, 47.8, T_END - 1.0, T_END - 0.5)]
RIGHT = [('cup', CUP0, CUP0 + 0.75, CUP0 + 3.0, CUP0 + 3.5), ('thumb', 19.4, 20.1, 21.6, 22.1),
         ('thumb', 40.6, 41.3, 42.8, 43.3), ('thumb', 49.9, 50.6, T_END - 0.95, T_END - 0.45)]
BLINKS = [1.6, 7.9, 9.4, 13.6, 15.9, 20.4, 23.2, 26.2, 28.9, 32.9, 35.1, 40.0, 44.1, 46.9]'''

CHUNKS = r'''CHUNKS = [
    (0, 'Bagaimana jika bulan [tidak lahir] dari tabrakan?'),
    (1, 'Teori paling terkenal bilang begini.'),
    (1, 'Sekitar [4,5 miliar tahun] lalu,'),
    (1, 'planet seukuran Mars bernama [Theia] menabrak [Bumi muda].'),
    (1, 'Puing-puingnya berkumpul jadi [bulan].'),
    (2, 'Tapi ini [bagian anehnya].'),
    (2, 'Batuan bulan dari misi [Apollo] hampir [identik] dengan batuan Bumi.'),
    (2, 'Padahal kalau sebagian bulan berasal dari Theia, seharusnya [ada bedanya].'),
    (3, 'Ilmuwan pun mengajukan [versi baru].'),
    (3, 'Mungkin tabrakannya jauh [lebih dahsyat],'),
    (3, 'sampai Bumi dan Theia [melebur] jadi [awan batuan panas].'),
    (4, 'Dan yang paling mengejutkan,'),
    (4, 'sebuah studi tahun [2023] menduga'),
    (4, 'sisa-sisa Theia [masih terkubur] jauh di dalam Bumi.'),
    (5, 'Jadi, kamu [tim tabrakan raksasa], atau [tim teori lain]?'),
    (5, 'Kalau kamu suka misteri seperti ini, [like] dan [share] ke temanmu,'),
    (5, 'tulis jawabanmu di [komentar], lalu [follow WHAT IF!]'),
    (5, 'supaya nggak ketinggalan misteri berikutnya.'),
]'''

TIMES = r'''TIMES = [(0.27, 2.71), (3.29, 4.99), (5.55, 7.82), (8.16, 11.24), (11.86, 13.67), (14.35, 15.80),
         (16.35, 19.77), (20.28, 24.13), (24.92, 26.54), (26.96, 28.81), (29.17, 31.97), (32.50, 33.71),
         (34.03, 36.33), (36.64, 38.98), (39.79, 43.27), (44.03, 46.98), (47.27, 49.66), (49.78, 51.50)]   # dari jeda audio (silencedetect)'''

SECTIONS = r'''SECTIONS = [
    dict(label='01 — asal bulan', l1='Bulan bukan dari', l2='tabrakan?'),
    dict(label='02 — teori theia', l1='Planet Theia', l2='menabrak!'),
    dict(label='03 — batuan apollo', l1='Batuan bulan', l2='identik?'),
    dict(label='04 — versi baru', l1='Bumi dan Theia', l2='melebur.'),
    dict(label='05 — masih di sini', l1='Theia masih', l2='terkubur!'),
    dict(label='06 — giliranmu', l1='Tim tabrakan', l2='atau lain?'),
]'''

COLLAGE = COMMON + r'''
def theia(r, mood=None):
    s = f'<circle r="{r:.1f}" fill="{LOOK["earth"]}" stroke="{OUT}" stroke-width="6"/>'
    for cx, cy, rr in [(-0.3, -0.25, 0.22), (0.3, 0.3, 0.16), (0.35, -0.35, 0.1)]:
        s += f'<circle cx="{cx*r:.1f}" cy="{cy*r:.1f}" r="{rr*r:.1f}" fill="{LOOK["sun_sh"]}" stroke="{OUT}" stroke-width="4"/>'
    s += f'<path d="M{-r*0.5:.1f} {-r*0.6:.1f} Q{-r*0.2:.1f} {-r*0.85:.1f} {r*0.1:.1f} {-r*0.82:.1f}" stroke="#fff" stroke-width="6" fill="none" opacity="0.45" stroke-linecap="round"/>'
    if mood: s += face(0, r * 0.08, r * 1.15, mood)
    return s

def rock(label, sub=None):
    s = f'<path d="M-95 20 L-70 -55 L-5 -78 L70 -50 L98 10 L60 62 L-40 68 Z" fill="{PAPER}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    s += f'<path d="M-70 -55 L-20 -10 L60 62 M-20 -10 L70 -50" stroke="{OUT}" stroke-width="3.5" fill="none" opacity="0.45"/>'
    for cx, cy, rr in [(-45, 25, 9), (30, -25, 7), (45, 30, 6)]:
        s += f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="{BG}" stroke="{OUT}" stroke-width="3"/>'
    s += R.txt(0, 140, label, 36, 'Archivo Black', OUT, anchor='middle')
    return s

def cutaway(r, open_k, mood='happy'):
    """Bumi dengan potongan seperempat: kerak - mantel - inti"""
    s = earth(r, 0.0, None)
    if open_k > 0:
        a1 = -90 * clamp(open_k)
        x1, y1 = r * math.cos(math.radians(a1)), r * math.sin(math.radians(a1))
        wedge = f'M0 0 L{r:.1f} 0 A{r:.1f} {r:.1f} 0 0 0 {x1:.1f} {y1:.1f} Z'
        s += f'<clipPath id="wedge"><path d="{wedge}"/></clipPath><g clip-path="url(#wedge)">'
        s += f'<circle r="{r:.1f}" fill="{LOOK["earth"]}"/><circle r="{r*0.88:.1f}" fill="{LOOK["sun_sh"]}" stroke="{OUT}" stroke-width="4"/>'
        s += f'<circle r="{r*0.42:.1f}" fill="{LOOK["sun"]}" stroke="{OUT}" stroke-width="4"/></g>'
        s += f'<path d="{wedge}" fill="none" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    s += face(-r * 0.35, r * 0.25, r * 0.7, mood)
    return s

T_Q0, T_LAHIR, T_STRIKE = 0.45, 0.9, 1.6       # hook: bulan bereaksi, "?" ; "tidak lahir" -> coret "TABRAKAN"
T_AGE = 5.8            # "4,5 miliar tahun"
T_TH = 8.25            # "planet seukuran Mars" -> Theia masuk
T_THL = 9.55           # "bernama Theia"
T_HIT = 10.4           # "menabrak"
T_GATHER, T_MOON = 12.2, 13.05   # "berkumpul jadi bulan"
T_ODD = 14.55          # "bagian anehnya"
T_APO = 16.7           # "misi Apollo" -> batuan bulan
T_ROCK2 = 18.3         # "batuan Bumi" -> batuan bumi
T_ID = 18.75           # "identik"
T_DIFF = 23.3          # "ada bedanya"
T_NEW = 25.8           # "versi baru"
T_BIG = 27.9           # "lebih dahsyat"
T_MELT = 30.0          # "melebur"
T_CLOUD = 31.1         # "awan batuan panas"
T_OPEN = 32.8          # potongan Bumi terbuka
T_STUDY = 34.9         # "2023"
T_A, T_B = 40.55, 42.25
T_LIKE, T_SHARE, T_KOMEN, T_FOLLOW = 46.0, 46.45, 48.0, 49.0

def collage(k, t):
    bt = t - SEC_START[k]
    s = ''
    if k == 0:
        # HOOK: bulan langsung kaget (sebelum 0,6 dtk), lalu "?" dan label TABRAKAN dicoret
        s += '<circle cx="-150" cy="16" r="160" fill="url(#ht)" opacity="0.35"/>'
        s += '<g transform="translate(-170,30)">' + earth(140, 0.0, 'happy') + '</g>'
        u = t - 0.15
        if u > 0:
            j = math.exp(-u * 6) * math.sin(u * 28)
            sq = 1 + 0.16 * j
        else:
            sq = 1.0
        mood = 'panic' if 0.25 < t < 2.6 else 'happy'
        s += f'<g transform="translate(170,-30) scale({1/sq:.3f},{sq:.3f})">' + moon(95, mood) + '</g>'
        if t > T_Q0:
            s += f'<g transform="translate(275,-150) rotate(12)">' + qmark(arc_in(t - T_Q0)) + '</g>'
        kp = pop(t, T_LAHIR)
        s += pill(-10, 235, 'LAHIR DARI TABRAKAN', 30, OUT, PAPER, -3, kp)
        d = smooth((t - T_STRIKE) / 0.25)
        if d > 0 and kp > 0:
            s += f'<path d="M-230 {255:.0f} L{-230 + 440 * d:.1f} {215:.0f}" stroke="{RED}" stroke-width="14" stroke-linecap="round"/>'
        s = f'<g transform="scale(1.3)">{s}</g>'
    elif k == 1:
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        hit = t >= T_HIT
        ex, ey = -150, 70
        s += f'<circle cx="{ex+14}" cy="{ey+16}" r="160" fill="url(#ht)" opacity="0.35"/>'
        sq = 1 + 0.1 * math.exp(-(t - T_HIT) * 6) * math.sin((t - T_HIT) * 26) if hit else 1.0
        s += f'<g transform="translate({ex},{ey}) scale({sq:.3f},{1/sq:.3f})">' + earth(150, 0.0, 'panic' if T_HIT < t < T_MOON + 0.6 else 'happy') + '</g>'
        s += pill(0, 285, '4,5 MILIAR TAHUN LALU', 30, OUT, PAPER, -3, pop(t, T_AGE))
        # Theia masuk (smear), ancang-ancang mundur, lalu menabrak
        u = t - T_TH
        imp = (-40, -40)
        if u > 0 and not hit:
            p0, p1 = (380, -330), (200, -170)
            e = clamp(arc_in(u, 0.25, 0.06))
            px, py = p0[0] + (p1[0] - p0[0]) * e, p0[1] + (p1[1] - p0[1]) * e
            a = smooth((t - (T_HIT - 0.3)) / 0.3)          # ancang-ancang: mundur sedikit
            px, py = px + 30 * a, py - 24 * a
            st = smear_k(u)
            if st > 1: s += speed_lines(px, py, math.atan2(p1[1] - p0[1], p1[0] - p0[0]), 4, 140 + 300 * (st - 1), 0.5)
            s += f'<g transform="translate({px:.1f},{py:.1f}) scale({st:.3f},{1/st:.3f})">' + theia(80, 'happy' if a < 0.5 else 'panic') + '</g>'
            kl = pop(t, T_THL)
            s += pill(px + 20, py + 120, 'THEIA', 30, OUT, PAPER, 6, kl)
        elif hit and t < T_HIT + 0.2:
            v = (t - T_HIT) / 0.2
            px, py = 230 - 270 * v, -194 + 154 * v
            s += speed_lines(px, py, math.atan2(-40 + 194, -40 - 230), 5, 260, 0.55)
            s += f'<g transform="translate({px:.1f},{py:.1f}) scale(1.22,0.82)">' + theia(80, 'panic') + '</g>'
        if t >= T_HIT + 0.2:
            v = t - (T_HIT + 0.2)
            s += burst(imp[0], imp[1], 60, 120, arc_in(v, 0.15, 0.1) * (1 - smooth((v - 0.6) / 0.3)), 12, LOOK['sun'], 12)
            # puing beterbangan lalu berkumpul jadi bulan
            g = smooth((t - T_GATHER) / 0.8)
            mx, my = 200, -190
            for i in range(11):
                a = math.radians(-150 + i * 22)
                dist = (90 + 25 * (i % 3)) * clamp(arc_in(v, 0.3, 0.05)) + 12 * v
                x = imp[0] + math.cos(a) * dist; y = imp[1] + math.sin(a) * dist * 0.8
                x = x + (mx - x) * g; y = y + (my - y) * g
                rr = (10 + 5 * (i % 3)) * (1 - 0.5 * g)
                if t < T_MOON + 0.1:
                    s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr:.1f}" fill="{PAPER if i % 2 else LOOK["earth"]}" stroke="{OUT}" stroke-width="4"/>'
            if t > T_MOON:
                km = arc_in(t - T_MOON, 0.2, 0.15)
                s += f'<g transform="translate({mx},{my}) scale({km:.3f})">' + moon(75, 'happy') + '</g>'
                s += pill(mx, my + 125, 'BULAN', 30, RED, PAPER, 4, pop(t, T_MOON + 0.4))
        s += '</g>'
    elif k == 2:
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        # "bagian anehnya": tanda !? lalu meredup saat batuan masuk
        ko = arc_in(t - T_ODD) * (1 - smooth((t - (T_APO - 0.4)) / 0.3))
        if ko > 0:
            s += f'<g transform="translate(0,-20) rotate(-6)">' + qmark(ko * 1.5, RED, '!?') + '</g>'
        s += pill(-190, -225, 'MISI APOLLO', 26, OUT, PAPER, -5, pop(t, T_APO + 0.35))
        for x, rot, st0, lab in [(-190, -4, T_APO, 'BULAN'), (190, 4, T_ROCK2, 'BUMI')]:
            u = t - st0
            if u > 0:
                stx = smear_k(u)
                s += card(x, -20, 300, 330, rot, arc_in(u), rock(lab), stx)
        u = t - T_ID
        if u > 0:
            s += (f'<g transform="translate(0,-40) scale({arc_in(u):.3f})"><circle r="52" fill="{RED}" stroke="{OUT}" stroke-width="6"/>'
                  f'<path d="M-24 -12 H24 M-24 14 H24" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/></g>')
            s += pill(0, 240, 'HAMPIR IDENTIK', 34, RED, PAPER, -2, pop(t, T_ID + 0.35) * (1 - smooth((t - (T_DIFF - 0.4)) / 0.3)))
        if t > T_DIFF:
            s += pill(0, 240, 'HARUSNYA ADA BEDA?', 32, OUT, PAPER, 2, arc_in(t - T_DIFF))
        s += '</g>'
    elif k == 3:
        kk = pop(bt, 0.1)
        s += f'<g transform="scale({kk:.3f})">'
        s += pill(0, -225, 'VERSI BARU', 32, OUT, PAPER, -3, pop(t, T_NEW))
        u = t - T_BIG
        melt = smooth((t - T_MELT) / 0.7)
        if u < 0:
            a = smooth((u + 0.35) / 0.35)                      # ancang-ancang: saling menjauh dulu
            e1x, t1x, st = -190 - 25 * a, 200 + 25 * a, 1.0
        else:
            e = clamp(arc_in(u, 0.28, 0.04))
            e1x, t1x = -215 + 165 * e, 225 - 175 * e
            st = smear_k(u)
        if melt < 1:
            op = 1 - melt
            shake = 6 * math.sin(t * 40) * (1 if 0 < u < 2.2 else 0)
            s += f'<g opacity="{op:.2f}" transform="translate({e1x + shake:.1f},20) scale({st:.3f},{1/st:.3f})">' + earth(120, 0.0, 'panic' if u > 0 else 'happy') + '</g>'
            s += f'<g opacity="{op:.2f}" transform="translate({t1x - shake:.1f},-10) scale({st:.3f},{1/st:.3f})">' + theia(95, 'panic' if u > 0 else 'happy') + '</g>'
            if u > 0.25:
                s += burst(0, 5, 150, 210, arc_in(u - 0.25, 0.15, 0.1) * (1 - smooth((u - 1.0) / 0.4)), 14, LOOK['sun'], 12)
        if melt > 0:
            kc = arc_in(t - T_MELT, 0.3, 0.1)
            spin = -14 + 4 * math.sin((t - T_MELT) * 2.2)
            cl = f'<g transform="scale({kc:.3f}) rotate({spin:.1f})">'
            cl += '<ellipse cx="10" cy="14" rx="270" ry="135" fill="url(#ht)" opacity="0.4"/>'
            cl += f'<ellipse rx="270" ry="135" fill="{LOOK["sun_sh"]}" stroke="{OUT}" stroke-width="6"/>'
            for i in range(9):
                a = math.radians(i * 40)
                cl += f'<circle cx="{math.cos(a)*185:.1f}" cy="{math.sin(a)*85:.1f}" r="{38 + 10*(i % 3)}" fill="{LOOK["sun"] if i % 2 else LOOK["earth"]}" stroke="{OUT}" stroke-width="5"/>'
            cl += f'<ellipse rx="110" ry="55" fill="{LOOK["sun_lt"]}" stroke="{OUT}" stroke-width="5"/></g>'
            s += f'<g opacity="{melt:.2f}">{cl}</g>'
            s += pill(0, 250, 'AWAN BATUAN PANAS', 32, RED, PAPER, -3, pop(t, T_CLOUD))
        s += '</g>'
    elif k == 4:
        # THE ONE MOMENT: sisa Theia "masih terkubur" di dalam Bumi
        u = t - TM
        kk = pop(bt, 0.1)
        if -0.35 <= u < 0: kk *= 1 - 0.06 * smooth((u + 0.35) / 0.35)      # ancang-ancang
        elif u >= 0: kk *= 0.94 + 0.06 * clamp(arc_in(u, 0.15, 0.1))
        s += f'<g transform="scale({kk:.3f})">'
        s += '<circle cx="14" cy="34" r="215" fill="url(#ht)" opacity="0.35"/>'
        s += f'<g transform="translate(0,20)">' + cutaway(215, smooth((t - T_OPEN) / 0.5), 'panic' if u > 0.2 else 'happy')
        if u >= 0:
            for i, (bx, by, br) in enumerate([(95, -120, 34), (150, -55, 26)]):
                v = u - 0.12 * i
                if v > 0:
                    st = smear_k(v)
                    s += (f'<g transform="translate({bx},{by}) scale({arc_in(v)/st:.3f},{arc_in(v)*st:.3f})">'
                          f'<path d="M{-br} 0 Q{-br} {-br} 0 {-br} Q{br} {-br*1.1:.1f} {br} 0 Q{br*0.9:.1f} {br} 0 {br} Q{-br} {br*0.9:.1f} {-br} 0 Z" '
                          f'fill="{RED}" stroke="{OUT}" stroke-width="5"/></g>')
            s += burst(120, -90, 95, 140, arc_in(u - 0.05, 0.18, 0.08), 14, RED, 10)
        s += '</g>'
        s += pill(-215, -205, 'STUDI 2023', 30, OUT, PAPER, -6, pop(t, T_STUDY))
        la = smooth((u - 0.6) / 0.3)
        if la > 0:
            s += f'<g opacity="{la:.2f}" transform="translate(40,{292 + (1-la)*20:.1f}) rotate(-3)">' + R.txt(0, 0, 'masih di sini!', 64, 'Crimson Text', RED, weight='600', style='italic', anchor='middle') + '</g>'
        s += '</g>'
    else:
        s += closing(t, 'TIM TABRAKAN RAKSASA', 'TIM TEORI LAIN', T_A, T_B, T_LIKE, T_SHARE, T_KOMEN, T_FOLLOW)
    if k in (1, 2, 3, 4):
        s = f'<g transform="scale(1.22)">{s}</g>'
    return s

'''
