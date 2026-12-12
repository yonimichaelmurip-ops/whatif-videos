"""Versi per platform dari satu video induk (prototipe, lihat dokumen "Konsep WHAT IF! per platform").

python3 platforms.py <video_induk.mp4> <spec.json> <folder_keluar>

Video induk = hasil directed.py (sudah sinkron dengan audio). Skrip ini TIDAK menggambar ulang
Uncle Yons; ia hanya memilih potongan kalimat (pada jeda audio) dan menambah kartu teks:
  yt : naskah utuh tanpa ajakan like/share/follow + kartu "Episode berikutnya" 2,5 dtk
  tt : 18-25 dtk, mulai dengan teks hook besar di detik 0, hanya potongan paling mengejutkan
  ig : 25-30 dtk + kartu ringkasan 3 fakta ("simpan & kirim") + cover untuk grid
spec.json: {"episode": 31, "segments": {"yt": [[a,b],...], ...}, "hook_tt": [...], "next_ep": "...",
            "facts": [...], "share_line": "...", "cover": [...], "character_t": 44.0}
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
INK, CREAM, PAPER, RED = '#2B2320', '#ECE7DF', '#FBF8F2', '#C8202A'
FD = os.path.expanduser('~/.fonts')
def F(name, size):
    p = {'black': 'ArchivoBlack-Regular.ttf', 'sans': 'DMSans%5Bopsz,wght%5D.ttf'}[name]
    f = ImageFont.truetype(os.path.join(FD, p), size)
    if name == 'sans':
        try: f.set_variation_by_axes([14, 700])
        except Exception: pass
    return f

def fit(d, text, name, size, maxw):
    while size > 20 and d.textlength(text, font=F(name, size)) > maxw: size -= 2
    return F(name, size)

def text_c(d, y, text, font, fill):
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill)

STYLE = {'v': 'v1'}   # 'v2' = gaya sinematik 3D: teks putih tanpa kotak, kartu di atas frame video yang diburamkan

def band_v2(lines, path, y0=120, red_idx=(0,)):
    from PIL import ImageFilter
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    g = Image.new('L', (1, 900)); [g.putpixel((0, y), int(190 * (1 - y / 900) ** 1.5)) for y in range(900)]
    sh = Image.new('RGBA', (W, 900), (0, 0, 0, 255)); sh.putalpha(g.resize((W, 900))); im.alpha_composite(sh)
    d = ImageDraw.Draw(im)
    f = min((fit(d, ln, 'black', 112, W - 140) for ln in lines), key=lambda x: x.size); lh = int(f.size * 1.22)
    blur = Image.new('RGBA', (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(blur)
    for i, ln in enumerate(lines): text_c(bd, y0 + 60 + i * lh + 8, ln, f, (0, 0, 0, 210))
    im.alpha_composite(blur.filter(ImageFilter.GaussianBlur(12)))
    for i, ln in enumerate(lines): text_c(d, y0 + 60 + i * lh, ln, f, '#FFD54A' if i in red_idx else '#FFFFFF')
    im.save(path)

def band(lines, path, y0=120, red_idx=(0,)):
    """teks hook besar di atas pita, transparan di luar pita"""
    if STYLE['v'] == 'v2': return band_v2(lines, path, y0, red_idx)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = min((fit(d, ln, 'black', 92, W - 160) for ln in lines), key=lambda x: x.size); lh = int(f.size * 1.28)
    h = lh * len(lines) + 70
    d.rounded_rectangle((40, y0, W - 40, y0 + h), 36, fill=PAPER, outline=INK, width=8)
    for i, ln in enumerate(lines):
        text_c(d, y0 + 38 + i * lh, ln, f, RED if i in red_idx else INK)
    im.save(path)

def character(master, t, path):
    """potong Uncle Yons dari frame induk (gambar terkunci, tidak digambar ulang)"""
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', master, '-frames:v', '1', path + '.full.png'], check=True)
    im = Image.open(path + '.full.png').convert('RGB')
    im = im.crop((240, 1150, 1080, 1920))
    # latar krem polos dibuat transparan (isi dari tepi saja, karakter tidak berubah)
    key = (255, 0, 255); w, h = im.size
    for x in list(range(0, w, 6)):
        for y in (0,):
            if max(abs(a - b) for a, b in zip(im.getpixel((x, y)), (236, 231, 223))) < 18:
                ImageDraw.floodfill(im, (x, y), key, thresh=22)
    for y in range(0, h, 6):
        for x in (0, w - 1):
            if max(abs(a - b) for a, b in zip(im.getpixel((x, y)), (236, 231, 223))) < 18:
                ImageDraw.floodfill(im, (x, y), key, thresh=22)
    rgba = im.convert('RGBA'); px = [(0, 0, 0, 0) if p[:3] == key else p for p in rgba.getdata()]
    rgba.putdata(px); rgba.save(path)

def grad_bg(stops=((0, '#FFD45E'), (0.2, '#FFD45E'), (0.45, '#E89B16'), (0.74, CREAM), (1, CREAM))):
    """latar sinematik seperti cinema.py: warna di atas, krem di bawah (tempat Uncle Yons)"""
    import numpy as np
    hx = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float)
    y = np.linspace(0, 1, H); col = np.zeros((H, 3))
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        m = (y >= a) & (y <= b); u = ((y[m] - a) / max(b - a, 1e-6))[:, None]; u = u * u * (3 - 2 * u)
        col[m] = hx(ca) * (1 - u) + hx(cb) * u
    yy, xx = np.mgrid[0:H, 0:W]
    spot = np.clip(1 - np.hypot((xx - 540) / 600, (yy - 640) / 560), 0, 1)[..., None] ** 1.5 * 0.6
    img = col[:, None, :] * (1 - spot) + 255 * spot
    return Image.fromarray(img.clip(0, 255).astype('uint8'), 'RGB')

def card_v2(path, title, lines, foot, char_png, sub=None):
    from PIL import ImageFilter, ImageEnhance
    im = Image.open(STYLE['bg']).convert('RGB').filter(ImageFilter.GaussianBlur(26))
    im = ImageEnhance.Brightness(im).enhance(0.42).convert('RGBA'); d = ImageDraw.Draw(im)
    d.text((70, 90), 'WHAT IF!', font=F('black', 46), fill='#FFFFFF')
    d.text((70, 160), title, font=fit(d, title, 'black', 64, W - 140), fill='#FFD54A')
    y = 290
    if sub:
        for s_ in sub:
            d.text((70, y), s_, font=F('sans', 52), fill='#FFFFFF'); y += 70
        y += 30
    for i, ln in enumerate(lines):
        box = Image.new('RGBA', (W - 120, 190), (0, 0, 0, 0)); ImageDraw.Draw(box).rounded_rectangle((0, 0, W - 121, 189), 28, fill=(255, 255, 255, 34), outline=(255, 255, 255, 90), width=2)
        im.alpha_composite(box, (60, y))
        d.ellipse((90, y + 55, 170, y + 135), fill='#FFD54A')
        n = F('black', 50); d.text((130 - d.textlength(str(i + 1), font=n) / 2, y + 62), str(i + 1), font=n, fill='#111111')
        tx = ln.split('\n')
        for j, t in enumerate(tx):
            d.text((200, y + 40 + j * 62 if len(tx) > 1 else y + 66), t, font=F('sans', 46), fill='#FFFFFF')
        y += 220
    if foot:
        d.rounded_rectangle((60, y + 10, W - 60, y + 130), 60, fill='#FFD54A')
        text_c(d, y + 42, foot, fit(d, foot, 'black', 46, W - 200), '#111111')
    ch = Image.open(char_png).convert('RGBA'); im.alpha_composite(ch, ((W - ch.width) // 2, H - ch.height))
    im.convert('RGB').save(path)

def card(path, title, lines, foot, char_png, sub=None):
    if STYLE['v'] == 'v2': return card_v2(path, title, lines, foot, char_png, sub)
    im = grad_bg(); d = ImageDraw.Draw(im)
    d.text((70, 90), 'WHAT IF!', font=F('black', 46), fill=INK)
    d.text((70, 160), title, font=fit(d, title, 'black', 64, W - 140), fill=RED)
    y = 290
    if sub:
        for s in sub:
            d.text((70, y), s, font=F('sans', 52), fill=INK); y += 70
        y += 30
    for i, ln in enumerate(lines):
        d.rounded_rectangle((60, y, W - 60, y + 190), 28, fill=PAPER, outline=INK, width=6)
        d.ellipse((90, y + 55, 170, y + 135), fill=RED)
        n = F('black', 50); d.text((130 - d.textlength(str(i + 1), font=n) / 2, y + 62), str(i + 1), font=n, fill=PAPER)
        tx = ln.split('\n')
        for j, t in enumerate(tx):
            d.text((200, y + 40 + j * 62 if len(tx) > 1 else y + 66), t, font=F('sans', 46), fill=INK)
        y += 220
    if foot:
        d.rounded_rectangle((60, y + 10, W - 60, y + 130), 60, fill=INK)
        text_c(d, y + 42, foot, fit(d, foot, 'black', 46, W - 200), PAPER)
    ch = Image.open(char_png).convert('RGBA'); im.paste(ch, ((W - ch.width) // 2, H - ch.height), ch)
    im.save(path)

def cut(master, segs, out, overlays=(), tail_png=None, tail_s=0.0):
    """potongan [a,b] dari induk (video+audio), overlay PNG [(png, t0, t1)], kartu penutup opsional"""
    inputs = ['-i', master]
    fc, parts = [], []
    for i, (a, b) in enumerate(segs):
        fc.append(f'[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];'
                  f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=stereo,afade=t=in:d=0.04,afade=t=out:st={b-a-0.06:.3f}:d=0.06[a{i}];')
        parts.append(f'[v{i}][a{i}]')
    n = len(segs)
    if tail_png:
        inputs += ['-loop', '1', '-t', str(tail_s), '-framerate', '30', '-i', tail_png,
                   '-f', 'lavfi', '-t', str(tail_s), '-i', 'anullsrc=r=44100:cl=stereo']
        fc.append(f'[1:v]format=yuv420p,setsar=1,fade=t=in:d=0.25[vt];[2:a]aformat=sample_rates=44100:channel_layouts=stereo[at];')
        parts.append('[vt][at]'); n += 1
    # samakan format audio sebelum concat
    fc.append(''.join(parts) + f'concat=n={n}:v=1:a=1[vc][ac];')
    last = 'vc'; base = len([x for x in inputs if x == '-i'])
    for j, (png, t0, t1) in enumerate(overlays):
        inputs += ['-i', png]
        fc.append(f'[{last}][{base + j}:v]overlay=0:0:enable=\'between(t,{t0},{t1})\'[o{j}];'); last = f'o{j}'
    fc.append(f'[{last}]format=yuv420p[vo]')
    cmd = ['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', ''.join(fc), '-map', '[vo]', '-map', '[ac]',
           '-c:v', 'libx264', '-crf', os.environ.get('PLATFORM_CRF', '30'), '-maxrate', os.environ.get('PLATFORM_MAXRATE', '50M'), '-bufsize', '16M', '-preset', 'medium', '-r', '30', '-c:a', 'aac', '-b:a', '96k',
           '-ar', '44100', '-movflags', '+faststart', out]
    subprocess.run(cmd, check=True)

def main(master, spec_file, outdir):
    sp = json.load(open(spec_file)); os.makedirs(outdir, exist_ok=True)
    tag = os.path.splitext(os.path.basename(master))[0]
    P = lambda s: os.path.join(outdir, s)
    if sp.get('style') == 'v2':
        STYLE['v'] = 'v2'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(sp.get('card_bg_t', 30)), '-i', master, '-frames:v', '1', P('card_bg.png')], check=True)
        STYLE['bg'] = P('card_bg.png')
    if sp.get('character_png'):   # Uncle Yons sudah transparan (frame dari charframes.py), dipakai apa adanya
        c = Image.open(sp['character_png']).convert('RGBA'); c = c.crop(c.getbbox()); c.save(P('char.png'))
    else:
        character(sp.get('character_src', master), sp['character_t'], P('char.png'))
    # YouTube: serial + teaser episode berikutnya
    card(P('yt_next.png'), f'EPISODE #{sp["episode"] + 1}', [], 'Subscribe biar nggak ketinggalan', P('char.png'),
         sub=['Besok di WHAT IF!:'] + sp['next_ep'])
    cut(master, sp['segments']['yt'], P(f'{tag}_yt.mp4'), tail_png=P('yt_next.png'), tail_s=2.5)
    # TikTok: hook besar di detik 0
    band(sp['hook_tt'], P('tt_hook.png'))
    cut(master, sp['segments']['tt'], P(f'{tag}_tt.mp4'), overlays=[(P('tt_hook.png'), 0, 2.6)])
    # Instagram: hook singkat + kartu ringkasan + cover
    band(sp['hook_ig'], P('ig_hook.png'), y0=215, red_idx=(1,))
    card(P('ig_end.png'), 'Simpan fakta ini', sp['facts'], sp['share_line'], P('char.png'))
    cut(master, sp['segments']['ig'], P(f'{tag}_ig.mp4'), overlays=[(P('ig_hook.png'), 0, 2.2)],
        tail_png=P('ig_end.png'), tail_s=3.5)
    if sp.get('cover_png'):
        Image.open(sp['cover_png']).convert('RGB').save(P(f'{tag}_ig_cover.png'))
    else:
        card(P(f'{tag}_ig_cover.png'), sp['cover'][0], [], None, P('char.png'), sub=sp['cover'][1:])
    for s in ('yt', 'tt', 'ig'):
        d = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size', '-of', 'csv=p=0',
                            P(f'{tag}_{s}.mp4')], capture_output=True, text=True).stdout.strip()
        print(s, d)

if __name__ == '__main__':
    main(*sys.argv[1:4])
