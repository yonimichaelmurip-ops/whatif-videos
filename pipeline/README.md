# Pipeline video WHAT IF! (Uncle Yons)

1. Tulis naskah adegan `videos/YYYY-MM-DD_slot.js` (lihat contoh 2026-12-02_*.js):
   `window.VIDEO_CHUNKS` = potongan narasi persis sesuai kalimat di Sheet (dipotong di koma/titik),
   tiap potongan punya `s` (nomor adegan), `label`, `txt` (kata kunci dalam <b>), `pose`
   (hands: down/point/chin/panic/shrug/hug; eyes: open/wide/closed/sleepy; mouth: talk; sweat, shiver, brow:'worry', cta:1 di potongan terakhir).
   `window.VIDEO_SCENES` = fungsi gambar SVG per adegan (helper tersedia: stars, yellowSun, redStar, earth, mix, clamp, lerp, ease, easeOutBack, rnd).
2. `python3 make_video.py videos/X.js ../audio/<tahun-bulan-tanggal>_<slot>[.mp3] out/X.mp4` -> menyelaraskan subtitle dengan jeda audio, render 1080x1920 30fps, kompres < 3,8 MB.
   Tambahkan `--stills 3,9,15` untuk cek beberapa frame dulu.
3. Karakter Uncle Yons (flat 2D sesuai character bible) ada di engine.html. Jangan diubah tanpa izin user.
Suara standar: Gemini TTS voice "Charon" (Arif, Natural) - lihat tts.py.

## Pengaman agar audio & video tidak tertukar
- Sebelum render, jalankan `python3 check_day.py YYYY-MM-DD narasi.json` (narasi.json = teks P/Q/R dari Sheet untuk tanggal itu).
  Jika HASIL: PERIKSA, slot yang ditandai JANGAN dibuat; laporkan ke user.
- `make_video.py` menolak jalan jika tanggal/slot di nama file naskah, audio, dan output tidak sama.
