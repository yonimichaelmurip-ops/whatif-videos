"""Pengaman: pastikan audio pagi/siang/malam cocok dengan narasi slotnya sendiri (tidak tertukar).

python3 check_day.py 2026-12-02 narasi.json
narasi.json = {"pagi": "...", "siang": "...", "malam": "..."} (teks persis dari Sheet kolom P/Q/R)
Audio dicari di ../audio/<tahun-bulan-tanggal>_<slot> (berekstensi .mp3, .mp3.mp3, atau tanpa ekstensi).

Cara kerja: pola jeda di setiap audio dibandingkan dengan pola tanda baca di setiap narasi
(posisi relatif tiap jeda vs posisi relatif tiap koma/titik). Skor terkecil = paling cocok.
Keluar dengan kode 1 jika ada audio yang lebih cocok dengan narasi slot lain, atau jika durasinya
jauh dari perkiraan; video slot itu JANGAN dibuat, laporkan ke user.
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SLOTS = ["pagi", "siang", "malam"]
WPS = 2.5  # tempo suara Arif (kata/detik), diukur dari audio 2 Des


def audio_path(date, slot):
    for ext in (".mp3", ".mp3.mp3", ""):
        p = os.path.join(HERE, "..", "audio", f"{date}_{slot}{ext}")
        if os.path.exists(p):
            return os.path.abspath(p)
    return None


def speech_segments(audio):
    log = subprocess.run(["ffmpeg", "-v", "info", "-i", audio, "-af", "silencedetect=n=-35dB:d=0.1", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", log).groups()
    total = int(h) * 3600 + int(m) * 60 + float(s)
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    sil = list(zip(st, en + [total] * (len(st) - len(en))))
    head = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    tail = sil[-1][0] if sil and sil[-1][1] >= total - 0.05 else total
    gaps = [g for g in sil if g[0] > head + 0.05 and g[1] < tail - 0.05]
    segs, t = [], head
    for g in gaps:
        segs.append(max(0.0, g[0] - t)); t = g[1]
    segs.append(tail - t)
    return segs


def phrases(text):
    parts = [p for p in re.split(r"(?<=[,.?!:])\s+", text.strip()) if p]
    return [len(re.sub(r"\W", "", p)) for p in parts]


def fit(segs, chars, G=3, pen=0.35):
    """Biaya terkecil untuk memasangkan kelompok jeda-audio dengan kelompok frasa secara berurutan."""
    import math
    k = sum(segs) / sum(chars)
    n, m = len(segs), len(chars)
    INF = float("inf")
    D = [[INF] * (m + 1) for _ in range(n + 1)]
    D[0][0] = 0.0
    for i in range(n + 1):
        for j in range(m + 1):
            if D[i][j] == INF:
                continue
            for a in range(1, G + 1):
                for b in range(1, G + 1):
                    if i + a > n or j + b > m:
                        continue
                    sd, sc = sum(segs[i:i + a]), sum(chars[j:j + b]) * k
                    c = abs(math.log(max(sd, 0.05) / max(sc, 0.05))) + pen * (a - 1 + b - 1)
                    if D[i][j] + c < D[i + a][j + b]:
                        D[i + a][j + b] = D[i][j] + c
    return D[n][m] / max(n, m)


def main(date, narr_file):
    narr = json.load(open(narr_file))
    aud = {s: audio_path(date, s) for s in SLOTS}
    have = [s for s in SLOTS if aud[s] and narr.get(s)]
    segs = {s: speech_segments(aud[s]) for s in have}
    chars = {s: phrases(narr[s]) for s in have}
    score = {(a, t): fit(segs[a], chars[t]) for a in have for t in have}
    print("skor (baris=audio, kolom=narasi; kecil = cocok)")
    print("        " + "".join(f"{t:>9}" for t in have))
    for a in have:
        print(f"{a:>7} " + "".join(f"{score[(a, t)]:9.3f}" for t in have))
    ok = True
    for a in have:
        t = min(have, key=lambda x: score[(a, x)])
        if t != a:
            ok = False
            print(f"PERINGATAN: audio {a} lebih cocok dengan narasi {t} -> kemungkinan tertukar.")
        exp = len(narr[a].split()) / WPS
        dur = sum(segs[a])
        if not (0.7 * exp <= dur <= 1.4 * exp):
            ok = False
            print(f"PERINGATAN: durasi bicara audio {a} {dur:.1f} dtk, perkiraan dari narasi {exp:.1f} dtk.")
    for s in SLOTS:
        if s not in have:
            print(f"INFO: slot {s} dilewati (audio atau narasi belum ada).")
    print("HASIL:", "COCOK" if ok else "PERIKSA")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
