"""Lapisan sinematik untuk visual PENDUKUNG (latar, cahaya, partikel, efek momen puncak).
Karakter Uncle Yons tidak disentuh: lapisan ini hanya disisipkan di belakang semua elemen
dan sebagai efek tipis di atas (vinyet, kilat momen puncak).

python3 cinema.py <videos/X.py> still <detik> out.png
python3 cinema.py <videos/X.py> part <i> <n> <folder>
"""
import importlib.util, math, os, random, sys

# warna latar per bagian: atas (berwarna) -> bawah (krem, tempat Uncle Yons)
PAL = [('#7FC4EE', '#3E7CC4'), ('#FFB07A', '#E8643C'), ('#86DDB8', '#2E9A7A'),
       ('#BBA6F5', '#6A4FC9'), ('#FFD45E', '#E89B16'), ('#FF928A', '#D8423E')]
CX, CY = 540, 690          # pusat kolase

def _ease(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)

def defs(nsec):
    s = '<defs>'
    for i, (a, b) in enumerate(PAL[:max(nsec, 1)] if nsec <= len(PAL) else PAL):
        s += (f'<linearGradient id="cg{i}" x1="0" y1="0" x2="0" y2="1">'
              f'<stop offset="0" stop-color="{a}"/><stop offset="0.2" stop-color="{a}"/><stop offset="0.42" stop-color="{b}"/>'
              f'<stop offset="0.74" stop-color="#ECE7DF"/><stop offset="1" stop-color="#ECE7DF"/></linearGradient>'
              f'<radialGradient id="ch{i}" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{a}" stop-opacity="0.9"/>'
              f'<stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>')
    s += ('<linearGradient id="cscrim" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FBF8F2" stop-opacity="0.75"/>'
          '<stop offset="1" stop-color="#FBF8F2" stop-opacity="0"/></linearGradient>'
          '<radialGradient id="cspot" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFFDF5" stop-opacity="0.95"/>'
          '<stop offset="0.55" stop-color="#FFFDF5" stop-opacity="0.35"/><stop offset="1" stop-color="#FFFDF5" stop-opacity="0"/></radialGradient>'
          '<radialGradient id="cray" cx="0.5" cy="0.5" r="0.5"><stop offset="0.15" stop-color="#fff" stop-opacity="0.55"/>'
          '<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
          '<mask id="craym"><rect width="1080" height="1920" fill="url(#cray)"/></mask>'
          '<radialGradient id="cvig" cx="0.5" cy="0.42" r="0.75"><stop offset="0.55" stop-color="#1B1030" stop-opacity="0"/>'
          '<stop offset="1" stop-color="#1B1030" stop-opacity="0.38"/></radialGradient>'
          '<radialGradient id="cbok" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff" stop-opacity="0.9"/>'
          '<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>')
    return s + '</defs>'

def _sec_weights(m, t):
    """bobot tiap bagian (crossfade 0,45 dtk) — kembali ke bagian 0 di frame akhir agar loop mulus"""
    n = len(m.SECTIONS)
    if t >= m.T_END - 0.45:
        k = 0; prev = n - 1; u = _ease((t - (m.T_END - 0.45)) / 0.4)
        return {prev % len(PAL): 1 - u, 0: u} if prev % len(PAL) else {0: 1.0}
    k = max(i for i in range(n) if m.SEC_START[i] <= t)
    u = _ease((t - m.SEC_START[k]) / 0.45) if k else 1.0
    w = {k % len(PAL): u}
    if u < 1: w[(k - 1) % len(PAL)] = w.get((k - 1) % len(PAL), 0) + 1 - u
    return w

def backdrop(m, t):
    W, H = 1080, 1920
    s = ''
    for i, a in _sec_weights(m, t).items():
        if a > 0.001: s += f'<rect width="{W}" height="{H}" fill="url(#cg{i})" opacity="{a:.3f}"/>'
    s += f'<rect width="{W}" height="260" fill="url(#cscrim)"/>'
    # sinar cahaya berputar pelan (periode = pembagi durasi -> loop mulus)
    rot = 360 * t / m.per(24.0)
    rays = ''
    for j in range(16):
        a0 = math.radians(j * 22.5 + rot); a1 = math.radians(j * 22.5 + rot + 9)
        L = 1500
        rays += f'<path d="M{CX} {CY} L{CX+L*math.cos(a0):.0f} {CY+L*math.sin(a0):.0f} L{CX+L*math.cos(a1):.0f} {CY+L*math.sin(a1):.0f} Z" fill="#fff"/>'
    s += f'<g mask="url(#craym)" opacity="0.32">{rays}</g>'
    # halo berwarna di belakang kolase + lampu sorot putih
    for i, a in _sec_weights(m, t).items():
        if a > 0.001: s += f'<circle cx="{CX}" cy="{CY}" r="600" fill="url(#ch{i})" opacity="{0.55*a:.3f}"/>'
    s += f'<ellipse cx="{CX}" cy="{CY}" rx="520" ry="470" fill="url(#cspot)"/>'
    # bokeh besar melayang
    rnd = random.Random(7)
    for j in range(9):
        x0, y0, r = rnd.uniform(40, 1040), rnd.uniform(160, 1250), rnd.uniform(40, 110)
        p = m.per(rnd.uniform(9, 16)); ph = rnd.random()
        y = (y0 - 1300 * ((t / p + ph) % 1.0)) % 1300 + 120
        x = x0 + 30 * math.sin(2 * math.pi * (t / p + ph))
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="url(#cbok)" opacity="0.22"/>'
    return s

def particles(m, t):
    """debu cahaya kecil yang berkelip di sekitar kolase (di depan latar, di belakang teks)"""
    rnd = random.Random(11); s = ''
    for j in range(46):
        ang, rad = rnd.uniform(0, 2 * math.pi), rnd.uniform(260, 560)
        p = m.per(rnd.uniform(5, 11)); ph = rnd.random()
        u = (t / p + ph) % 1.0
        x = CX + math.cos(ang) * rad * (0.9 + 0.2 * u)
        y = CY + math.sin(ang) * rad * 0.85 - 120 * u
        r = rnd.uniform(2.5, 7.5)
        a = math.sin(math.pi * u) * (0.55 + 0.45 * math.sin(2 * math.pi * (t / m.per(1.3) + ph)))
        col = '#FFFFFF' if j % 3 else '#FFE08A'
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{col}" opacity="{max(0, a)*0.9:.3f}"/>'
    return s

def moment_fx(m, t):
    """momen puncak: kilat, gelombang kejut berwarna, garis laju radial"""
    u = t - m.TM
    if u < 0 or u > 1.1: return ''
    s = ''
    fl = 0.75 * (1 - _ease(u / 0.28))
    if fl > 0.01: s += f'<rect width="1080" height="1920" fill="#FFF6DA" opacity="{fl:.3f}"/>'
    for j, col in enumerate(('#C8202A', '#F3B33D', '#FFFFFF')):
        v = (u - 0.07 * j) / 0.8
        if 0 < v < 1:
            r = 120 + 900 * _ease(v)
            s += f'<circle cx="{CX}" cy="{CY}" r="{r:.0f}" fill="none" stroke="{col}" stroke-width="{26*(1-v)+3:.1f}" opacity="{0.85*(1-v):.3f}"/>'
    v = u / 0.6
    if v < 1:
        rnd = random.Random(3)
        for j in range(28):
            a = rnd.uniform(0, 2 * math.pi); r0 = 300 + 500 * _ease(v); L = 160 * (1 - v)
            s += (f'<line x1="{CX+math.cos(a)*r0:.0f}" y1="{CY+math.sin(a)*r0:.0f}" x2="{CX+math.cos(a)*(r0+L):.0f}" '
                  f'y2="{CY+math.sin(a)*(r0+L):.0f}" stroke="#2B2320" stroke-width="6" stroke-linecap="round" opacity="{0.6*(1-v):.3f}"/>')
    return s

def load(video_py):
    spec = importlib.util.spec_from_file_location('vid', video_py)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    base_frame, nsec = m.frame, len(m.SECTIONS)
    bg_rect = f'<rect width="{m.W}" height="{m.H}" fill="{m.BG}"/>'
    def frame(t):
        tt = math.floor(t * m.DRAW_FPS + 1e-6) / m.DRAW_FPS % m.T_END
        s = base_frame(t)
        assert bg_rect in s
        s = s.replace(bg_rect, bg_rect + defs(nsec) + backdrop(m, tt) + particles(m, tt), 1)
        tail = moment_fx(m, tt) + '<rect width="1080" height="1920" fill="url(#cvig)"/>'
        return s[:-len('</svg>')] + tail + '</svg>'
    m.frame = frame
    return m

if __name__ == '__main__':
    m = load(sys.argv[1])
    if sys.argv[2] == 'still':
        import subprocess
        png = subprocess.run(['rsvg-convert', '-f', 'png'], input=m.frame(float(sys.argv[3])).encode(), capture_output=True, check=True).stdout
        open(sys.argv[4], 'wb').write(png)
    elif sys.argv[2] == 'part':
        m.render_part(int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
