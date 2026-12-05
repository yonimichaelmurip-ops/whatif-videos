"""Thumbnail / sampul WHAT IF! — memakai desain & karakter yang sama dengan video directed.
Isi: badge WHAT IF! + slot, judul hook besar (2 baris), kolase saat THE ONE MOMENT, Uncle Yons bereaksi.
Zona aman: teks penting di y 220–1600 (grid profil IG/TikTok memotong ke 3:4 di tengah).

Pemakaian:
  python3 thumbnail.py <file_video.py> <slot pagi|siang|malam> "<baris 1>" "<baris 2 italic>" out.jpg [detik_hero]
detik_hero default = TM + 0.8 (hero momen puncak sudah mengendap).
"""
import importlib.util, io, math, os, subprocess, sys
from PIL import Image

SLOT = {'pagi': 'SAINS', 'siang': 'MISTERI', 'malam': 'IMAJINASI'}

def load(path):
    spec = importlib.util.spec_from_file_location('vid', os.path.abspath(path))
    m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.dirname(os.path.abspath(path)))
    spec.loader.exec_module(m)
    return m

def fit(text, size, maxw, k):
    """perkecil font bila baris terlalu lebar (k = lebar rata-rata huruf / size)"""
    return min(size, int(maxw / max(1, len(text) * k)))

def thumb(m, slot, l1, l2, t_hero=None):
    R = m.R
    t = t_hero if t_hero is not None else m.TM + 0.8
    t = math.floor(t * m.DRAW_FPS) / m.DRAW_FPS
    k = max(i for i in range(len(m.SECTIONS)) if m.SEC_START[i] <= t)
    OUT, RED, PAPER, BG = m.OUT, m.RED, m.PAPER, m.BG
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{m.W}" height="{m.H}" viewBox="0 0 {m.W} {m.H}">' + m.defs()
    s += m.background() if hasattr(m, 'background') else f'<rect width="{m.W}" height="{m.H}" fill="{BG}"/>'
    # badges
    brand = f'WHAT IF! #{m.EPISODE}' if getattr(m, 'EPISODE', None) else 'WHAT IF!'
    bw = len(brand) * 28 + 50
    s += (f'<g transform="translate(70,150)"><rect x="6" y="6" width="{bw}" height="74" rx="37" fill="url(#ht)" opacity="0.5"/>'
          f'<rect width="{bw}" height="74" rx="37" fill="{OUT}"/>' + R.txt(bw / 2, 51, brand, 40, 'Archivo Black', PAPER, anchor='middle') + '</g>')
    tag = SLOT.get(slot, slot.upper())
    tw = len(tag) * 26 + 70
    s += (f'<g transform="translate({1010 - tw},150)"><rect width="{tw}" height="74" rx="37" fill="{RED}" stroke="{OUT}" stroke-width="5"/>'
          + R.txt(tw / 2, 50, tag, 34, 'Archivo Black', PAPER, anchor='middle') + '</g>')
    # headline (satu-satunya teks besar: mata ke sini dulu, lalu ke hero)
    f1 = fit(l1, 112, 940, 0.52); f2 = fit(l2, 176, 950, 0.47)
    s += R.txt(70, 330 + f1 * 0.2, l1, f1, 'DM Sans', OUT, weight='700')
    s += R.txt(62, 330 + f1 * 0.2 + f2 * 1.02, l2, f2, 'Crimson Text', RED, weight='600', style='italic')
    # hero kolase (momen puncak), sedikit lebih besar dari di video
    y_hero = 330 + f1 * 0.2 + f2 * 1.02 + 330
    s += f'<g transform="translate(540,{y_hero:.0f}) scale(0.86)">' + m.collage(k, t) + '</g>'
    # Uncle Yons bereaksi (pose saat momen)
    s += m.character_layer(t)
    s += '</svg>'
    png = subprocess.run(['rsvg-convert', '-f', 'png'], input=s.encode(), capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(png)).convert('RGB')

if __name__ == '__main__':
    vid, slot, l1, l2, out = sys.argv[1:6]
    th = float(sys.argv[6]) if len(sys.argv) > 6 else None
    m = load(vid)
    img = thumb(m, slot, l1, l2, th)
    img.save(out, 'JPEG', quality=88, optimize=True)
    print(out, os.path.getsize(out) // 1024, 'KB')
