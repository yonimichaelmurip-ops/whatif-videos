"""Helper visual 'adegan besar' (Des 2026, permintaan Yoni: visual lebih menonjol & membangkitkan imajinasi).
Setiap bagian digambar sebagai satu panel adegan lebar (hampir selebar layar) dengan latar gelap/berwarna,
bukan ikon kecil di latar krem. Tetap memakai palet LOOK dan karakter Uncle Yons tidak diubah."""

SCENE = r'''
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
'''
