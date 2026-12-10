# Pipeline video WHAT IF! (Uncle Yons)

> **FORMAT TERKUNCI (keputusan user, 3 Des 2026, 13.47 WIB): SEMUA slot (pagi, siang, malam) memakai FORMAT SIANG.**
> Artinya: `// @style direct` + `// @style misteri` -> latar gelap, peta dengan kamera terbang antar simpul (`window.MAP.cams`),
> siluet hitam bertepi cahaya (MI.shadow / ikon siluet), tag mono bergaris, HUD koordinat, bukit siluet + observatorium,
> layar penuh, Uncle Yons setengah badan di kiri bawah, 7 aturan DIRECTED. Contoh naskah:
> `videos/2026-12-03_siang.js` (misteri), `contoh/pagi_format_siang.js` (sains), `contoh/malam_format_siang.js` (imajinasi)
> -- salin helper `icon()`, `line()`, `big()` dari contoh pagi/malam untuk benda non-astronomi.
> **WARNA MENGIKUTI ISI (3 Des 2026, 13.58 WIB):** latar TIDAK hanya hitam. Setiap naskah wajib mengisi
> `window.MAP.themes` = satu tema per potongan narasi, dipilih sesuai isi adegan (warna gelap-dalam, transisi otomatis):
> angkasa (hitam-navy), nebula (ungu), matahari (jingga tua), api (merah tua), malam (gelap total, untuk adegan "gelap"),
> dingin (teal es), laut (teal laut), samudra (biru dalam), hutan (hijau tua), ladang (zaitun-emas), badai (ungu kelabu),
> keruh (hijau kelabu), palung (plum). Potongan terakhir sebaiknya bertema sama dengan potongan pertama (perfect loop).
> Contoh lengkap: `contoh/pagi_format_siang.js`, `contoh/siang_format_siang.js`, `contoh/malam_format_siang.js`.
> Bedanya antar slot hanya ISI/topik, bukan tampilan. styles/imajinasi.js dan styles/sains.js TIDAK dipakai lagi.
> Jangan mengganti, menambah, atau menghapus efek/gaya kecuali user memintanya secara eksplisit.

1. Tulis naskah adegan `videos/YYYY-MM-DD_slot.js` (lihat contoh 2026-12-02_*.js):
   `window.VIDEO_CHUNKS` = potongan narasi persis sesuai kalimat di Sheet (dipotong di koma/titik),
   tiap potongan punya `s` (nomor adegan), `label`, `txt` (kata kunci dalam <b>), `pose`
   (hands: down/point/chin/panic/shrug/hug; eyes: open/wide/closed/sleepy; mouth: talk; sweat, shiver, brow:'worry', cta:1 di potongan terakhir).
   `window.VIDEO_SCENES` = fungsi gambar SVG per adegan (helper tersedia: stars, yellowSun, redStar, earth, mix, clamp, lerp, ease, easeOutBack, rnd).
2. `python3 make_video.py videos/X.js ../audio/<tahun-bulan-tanggal>_<slot>[.mp3] out/X.mp4` -> menyelaraskan subtitle dengan jeda audio, render 1080x1920 30fps, kompres < 3,8 MB.
   Tambahkan `--stills 3,9,15` untuk cek beberapa frame dulu.
3. Karakter Uncle Yons (flat 2D sesuai character bible) ada di engine.html. Jangan diubah tanpa izin user.
   Sejak 3 Des (atas permintaan user) tampil SETENGAH BADAN di kiri bawah (kepala sampai pinggang, terpotong tepi bawah).
Suara standar: Gemini TTS voice "Charon" (Arif, Natural) - lihat tts.py.

## Pengaman agar audio & video tidak tertukar
- Sebelum render, jalankan `python3 check_day.py YYYY-MM-DD narasi.json` (narasi.json = teks P/Q/R dari Sheet untuk tanggal itu).
  Jika HASIL: PERIKSA, slot yang ditandai JANGAN dibuat; laporkan ke user.
- `make_video.py` menolak jalan jika tanggal/slot di nama file naskah, audio, dan output tidak sama.

## Gaya per slot + aturan DIRECTED (berlaku mulai 3 Des 2026)
Setiap naskah slot WAJIB memuat dua baris gaya di paling atas, lalu memakai API gayanya:
- **Siang (MISTERI)**: `// @style direct` + `// @style misteri` -> isi `window.MAP = {moment, cams, draw}`; `window.VIDEO_SCENES = MISTERI_SCENES(<jumlah adegan>)`.
  Latar gelap, peta bintang dengan kamera terbang (satu `cams[i]=[x,y,zoom]` per potongan narasi), siluet. Contoh: `videos/2026-12-03_siang.js`.
- **Malam (IMAJINASI)**: `// @style direct` + `// @style imajinasi` -> isi `window.ART = {moment, bg, hero, draw, front}`; `window.VIDEO_SCENES = IMAJINASI_SCENES(<jumlah adegan>)`.
  Warna cerah, satu hero berwajah yang berubah bentuk (`shape`/`to`: circle, sun, wild, diatom, blob, sick, fish, star), skala dilebih-lebihkan. Contoh: `videos/2026-12-03_malam.js`.
- **Pagi (SAINS)**: diagram dan objek yang terbuka memperlihatkan isinya, warna bersih. Gaya `styles/sains.js` belum ada: tetap pakai `// @style direct`
  dan terapkan 7 aturan di bawah dengan helper `DR` (DR.ars, DR.twos, DR.wrap, DR.spotlight) di VIDEO_SCENES biasa.

Tujuh aturan DIRECTED (detail di `styles/direct.js`), wajib di setiap video:
1. **The look**: palet tetap per gaya (tertulis di kepala file gaya). Jangan menambah warna di luar palet.
2. **Anticipation -> release -> settle**: setiap gerakan besar memakai `DR.ars(u)` (tarik mundur, lepas melewati target, tenang).
3. **Where the eye goes**: satu titik fokus per potongan narasi; sorotan mengikuti fokus; ruang kosong dibiarkan kosong.
4. **What to avoid**: tidak ada elemen di zona subtitle (y 860–1100) dan zona karakter (kiri bawah); maks. 2 stiker sekaligus;
   tidak ada kedip cepat selain the one moment; latar tidak boleh berputar/berubah tiap frame (ukuran file membengkak).
5. **The one moment**: tepat satu puncak per video (`moment` = indeks potongan narasi twist/nama misteri): kilat, hentakan zoom, getar singkat.
6. **Smear frame + on twos**: jejak memanjang saat benda/kamera melesat; gambar objek diperbarui 15x/detik (karakter & subtitle tetap 30 fps).
7. **A perfect loop**: setelah kalimat terakhir, semua kembali ke komposisi frame pertama. Elemen potongan pertama harus sudah terlihat di frame 0.

Cek sebelum render penuh: `node --check videos/X.js`, lalu `--stills` termasuk 0, awal potongan `moment`, dan detik terakhir
(frame 0 dan frame terakhir harus terlihat sama). Ukuran akhir < 3,8 MB diatur otomatis oleh make_video.py (CRF 27 -> 30 -> 32 -> 34).

## Tata letak LAYAR PENUH (wajib sejak 3 Des 2026)
Animasi harus memenuhi SELURUH layar 1080x1920, tidak boleh ada setengah layar gelap/kosong.
- Label adegan: atas (y 160–220).
- Animasi: seluruh layar; fokus utama di y 250–1150. Latar (warna/peta/langit) harus sampai ke bawah, di belakang subtitle dan karakter.
- Subtitle: tepi bawahnya di y 1410 (tumbuh ke atas bila lebih dari satu baris).
- Uncle Yons setengah badan: kiri bawah, kepala mulai ±y 1420.
- Misteri: pusat kamera MI.VX/MI.VY (540, 720), bukit siluet di y 1640. Imajinasi: gambar di zona desain y 230–860, otomatis diperbesar 1,3x ke y 290–1110 (IM.stage); objek "tanah/dasar" (sawah, dasar laut) harus diperpanjang sampai bawah.
