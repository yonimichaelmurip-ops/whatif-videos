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

def band(lines, path, y0=120, red_idx=(0,)):
    """teks hook besar di atas pita, transparan di luar pita"""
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
    im.crop((240, 1150, 1080, 1920)).save(path)

def card(path, title, lines, foot, char_png, sub=None):
    im = Image.new('RGB', (W, H), CREAM); d = ImageDraw.Draw(im)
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
    ch = Image.open(char_png); im.paste(ch, ((W - ch.width) // 2, H - ch.height))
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
           '-c:v', 'libx264', '-crf', '26', '-preset', 'medium', '-r', '30', '-c:a', 'aac', '-b:a', '96k',
           '-ar', '44100', '-movflags', '+faststart', out]
    subprocess.run(cmd, check=True)

def main(master, spec_file, outdir):
    sp = json.load(open(spec_file)); os.makedirs(outdir, exist_ok=True)
    tag = os.path.splitext(os.path.basename(master))[0]
    P = lambda s: os.path.join(outdir, s)
    character(master, sp['character_t'], P('char.png'))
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
    card(P(f'{tag}_ig_cover.png'), sp['cover'][0], [], None, P('char.png'), sub=sp['cover'][1:])
    for s in ('yt', 'tt', 'ig'):
        d = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size', '-of', 'csv=p=0',
                            P(f'{tag}_{s}.mp4')], capture_output=True, text=True).stdout.strip()
        print(s, d)

if __name__ == '__main__':
    main(*sys.argv[1:4])
