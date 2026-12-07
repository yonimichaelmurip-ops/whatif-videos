"""rakit file video dari directed.py + konten slot (content_<slot>.py)"""
import sys, os, importlib.util
slot = sys.argv[1]; out = sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('c', os.path.join(HERE, f'content_{slot}.py')); c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
L = open(os.path.join(HERE, '..', 'directed.py')).read().split('\n')
def rep(a, b, text):  # 1-indexed inclusive
    L[a-1:b] = text.rstrip('\n').split('\n')
assert L[305].startswith('# ---------- kolase') and L[499].startswith('# ---------- subtitles')
rep(306, 499, c.COLLAGE)
assert L[206].startswith('TIMES') and L[215] == ']'
rep(207, 216, c.TIMES + '\n' + c.SECTIONS)
assert L[156].startswith('CHUNKS') and L[170] == ']'
rep(157, 171, c.CHUNKS)
i = next(j for j, l in enumerate(L) if 'smooth((t - 9.0) / 0.3)' in l)
L[i] = "    return smooth((t - (TM - 0.35)) / 0.35) * (1 - smooth((t - (TM + 2.2)) / 0.4))"
assert L[46].startswith('TM =') and L[55].startswith('BLINKS')
rep(47, 56, c.TIMELINE)
assert L[18].startswith('AUDIO') and L[20].startswith('T_END') and L[22].startswith('EPISODE')
L[18] = f"AUDIO = os.environ.get('WHATIF_AUDIO', os.path.join(HERE, '..', '..', 'audio', '{c.AUDIO}'))"
L[20] = f"T_END = {c.T_END}                                  # = round((durasi audio + 0.47) * 15) / 15 ; 0.47 dtk untuk kembali ke frame pertama"
L[22] = f"EPISODE = {c.EPISODE}                                  # nomor episode seri: (Hari ke- kolom A) * 3 + slot (pagi 1, siang 2, malam 3)"
src = '\n'.join(L)
# CTA = bagian terakhir, berapa pun jumlah bagiannya (dulu selalu 6 bagian)
src = src.replace('titles(5, 99,', 'titles(len(SECTIONS) - 1, 99,').replace('collage(5, TL - 0.001)', 'collage(len(SECTIONS) - 1, TL - 0.001)')
open(out, 'w').write(src)
print('ok', out)
