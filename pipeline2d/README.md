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

## Hook 2 detik + tema per episode (keputusan user, 5 Des 2026)
Sudah otomatis di `directed.py` (bagian `# ---------- HOOK 2 DETIK + TEMA PER EPISODE`), tidak perlu diatur per video:
- **Hook**: selama potongan narasi pertama (maks. 2,6 dtk, `HOOK_END`) kolase pembuka tampil 1,15x lebih besar (`HOOK_BIG`),
  pertanyaan judul baris 2 diberi garis bawah merah dan tidak diredupkan; setelah itu kolase mengendap ke ukuran normal.
  Fase loop membawa kembali keadaan hook, jadi frame terakhir tetap = frame 0.
  Naskah tetap wajib dibuka langsung dengan pertanyaan "Bagaimana jika ...?" (tanpa salam/intro).
- **Tema**: warna latar per slot = identitas seri (pagi `sun_lt`, siang `sea_lt`, malam `cream`), plus pola latar tipis
  yang bergilir per nomor episode (`dots`, `grid`, `rays`, `waves`, `plus`). Hanya warna LOOK, statis (tidak bergerak).
  `thumbnail.py` memakai latar yang sama.
- Karakter Uncle Yons tidak berubah.
- Pola latar menambah ukuran file: saat menggabungkan audio, encode ulang dengan `-crf 31` (57 dtk ≈ 3,6 MB) supaya < 3,8 MB.
