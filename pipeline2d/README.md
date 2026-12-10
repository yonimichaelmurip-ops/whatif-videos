# pipeline2d — reel WHAT IF! versi DIRECTED (Uncle Yons 2D terkunci)

`render.py` + `render2.py` = karakter & kolase terkunci (jangan ubah `character()`).
`directed.py` = timeline video + 7 prinsip directed. Contoh: 3 Des 2026 malam.

7 prinsip (wajib di setiap video):
1. **The look** — palet `LOOK` saja; merah hanya untuk perhatian (kata kunci, progress, fokus).
2. **Anticipation** — setiap gerak besar: ancang-ancang (lengan turun/elemen mengecil) → lepas (overshoot) → mengendap (osilasi teredam) `arc_in()`.
3. **Where the eye goes** — satu fokus per saat: judul dibaca lalu meredup, kartu lama diredupkan saat kartu baru masuk, mata Uncle Yons melihat fokus (`GAZE`), ruang kosong dijaga.
4. **What to avoid** — daftar `AVOID` (warna di luar palet, dua elemen muncul bersamaan, gerak linear, teks di wajah, idle berlebihan, merah sebagai hiasan, elemen baru saat momen puncak, potongan keras, frame awal ≠ akhir).
5. **The one moment** — satu momen puncak per video (`TM`): ancang-ancang di kata sebelum kata kunci, lalu punch-in kamera, semua redup, hero masuk dengan smear + burst merah.
6. **Smear frame** — 1–2 gambar pertama gerak cepat dimelarkan + garis laju; bayangan lengan saat gestur; animasi **on twos** (15 gambar/dtk, keluaran 30 fps).
7. **A perfect loop** — durasi = audio + ±0,5 dtk; CTA keluar, frame pembuka masuk & mengendap tepat di frame pertama; periode idle = pembagi durasi (`per()`); progress kembali ke 0.

Pakai: atur `AUDIO`, `CHUNKS`/`TIMES` (teks narasi persis), `SECTIONS`, `TM`, `CUP0` (momen minum kopi ±3,5 dtk), `LEFT`/`RIGHT`, lalu
`python3 directed.py still <detik> out.png` → cek → `python3 directed.py part <i> <n> <folder>` (paralel) → concat `-c copy` → tambah audio (`apad` sampai `T_END`).
Cek loop: still di 0 dan di `T_END - 1/15`, selisih piksel rata-rata < 3.
