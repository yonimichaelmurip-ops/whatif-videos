"""Buat audio narasi otomatis (Gemini TTS, suara Arif/Charon) dari narasi/YYYY-MM-DD.json.
Aturan:
- audio/<tgl>_<slot>.mp3 dibuat bila belum ada audio slot itu (nama dengan/ tanpa .mp3 / .mp3.mp3).
- Audio buatan mesin ditandai file pendamping audio/.auto/<tgl>_<slot>.sha (hash narasi). Jika narasi berubah,
  audio buatan mesin dibuat ulang. Audio rekaman user (tanpa penanda) TIDAK PERNAH ditimpa.
- Hanya tanggal >= hari ini (Asia/Jakarta).
"""
import datetime as dt, glob, hashlib, json, os, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUD = os.path.join(ROOT, 'audio'); AUTO = os.path.join(AUD, '.auto')
os.makedirs(AUTO, exist_ok=True)
today = (dt.datetime.utcnow() + dt.timedelta(hours=7)).date().isoformat()

def existing(tgl, slot):
    for ext in ('.mp3', '.mp3.mp3', ''):
        p = os.path.join(AUD, f'{tgl}_{slot}{ext}')
        if os.path.isfile(p): return p
    return None

made = []
for f in sorted(glob.glob(os.path.join(ROOT, 'narasi', '*.json'))):
    tgl = os.path.basename(f)[:10]
    if tgl < today: continue
    data = json.load(open(f, encoding='utf-8'))
    for slot in ('pagi', 'siang', 'malam', 'teaser', 'lengkap'):
        text = (data.get(slot) or '').strip()
        if not text: continue
        h = hashlib.sha256(text.encode()).hexdigest()
        mark = os.path.join(AUTO, f'{tgl}_{slot}.sha')
        cur = existing(tgl, slot)
        if cur and not os.path.exists(mark):
            print(f'{tgl}_{slot}: audio rekaman user ada, dilewati'); continue
        if cur and open(mark).read().strip() == h:
            print(f'{tgl}_{slot}: sudah sesuai narasi'); continue
        src = os.path.join(AUTO, f'{tgl}_{slot}.txt'); open(src, 'w', encoding='utf-8').write(text)
        dst = os.path.join(AUD, f'{tgl}_{slot}.mp3')
        if made: time.sleep(25)          # jaga batas permintaan Gemini
        subprocess.run([sys.executable, os.path.join(ROOT, 'pipeline', 'tts.py'), src, dst], check=True)
        for other in ('.mp3.mp3', ''):
            p = os.path.join(AUD, f'{tgl}_{slot}{other}')
            if os.path.isfile(p) and os.path.exists(mark): os.remove(p)
        open(mark, 'w').write(h); os.remove(src)
        made.append(f'{tgl}_{slot}')
        dur = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', dst],
                             capture_output=True, text=True).stdout.strip()
        print(f'{tgl}_{slot}: dibuat ({dur} dtk, {len(text.split())} kata)')
print('DIBUAT:', ', '.join(made) or '-')
