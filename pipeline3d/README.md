# pipeline3d — prototipe visual penuh layar (3D, sinematik)

Adegan pendukung digambar penuh layar dengan three.js (Bumi 3D, kota, orang/motor/gelas melayang, debu, kilat, bloom),
teks satu-dua kata besar di tengah, Uncle Yons 2D tetap dari `pipeline2d` (hanya `character_layer`, tidak diubah).
Contoh: 11 Des pagi (EP #31). Adegan di `scene.html` masih khusus topik ini.

1. `npm pack three@0.160.0`, ekstrak `build/` dan `examples/` ke folder yang sama dengan `scene.html`; salin `timing_*.json` jadi `timing.json` dan ArchivoBlack.ttf.
2. `python3 charframes.py ../pipeline2d/videos/X.py <char_dir> i n` (frame Uncle Yons transparan, 15 fps).
3. `python3 shoot.py part i n <frames_dir>` (paralel).
4. ffmpeg: frames + char overlay + audio -> induk; lalu `pipeline2d/platforms.py` untuk versi YT/TikTok/IG.

## v2 (11 Des): pencahayaan & transisi profesional
- `scene2.html`: Earth (shader + atmosfer), ponsel 3D "HOAKS", diagram lurus vs melengkung, transisi menyelam ke jalan,
  jalan Indonesia dengan PBR, bayangan lembut, kabut, DOF, slow-mo gelas pecah, CTA A/B. Caption tenang 1–3 kata.
- Render: `SCENE=scene2.html python3 shoot.py part <i> 4 <dir>` (±2,5 dtk/frame per proses).
  Frame bersih untuk thumbnail: `SCENE='scene2.html#clean' python3 shoot.py still 32.6,33.7,10.6`.
- Uncle Yons hanya di hook (0–3,4 dtk) dan CTA; frame karakter dari `charframes.py`, desain tidak diubah.
- `thumbs.py`: thumbnail YouTube / TikTok / Instagram dari frame bersih.
- Versi platform: `python3 ../pipeline2d/platforms.py master.mp4 ../pipeline2d/platform_specs/2026-12-11_pagi_v2.json out/`.

## Gaya explainer (contoh 12 Des pagi, EP #34)
- `scene_2026-12-12_pagi_explainer.html`: caption karaoke per kata (Montserrat 800), label HUD mono dengan garis penunjuk, satu kata aksen serif miring, grain halus, satu cahaya dominan; terang-gelap latar mengikuti suasana naskah (kamar malam gelap, adegan otak studio abu-biru).
- Font di folder web: `Mont800.woff2`, `SerifI.woff2` (@fontsource montserrat / instrument-serif), `Mono.ttf` (JetBrains Mono).
- Jeda kopi Uncle Yons 3,5 dtk di awal CTA: audio diberi jeda di 39,42 dtk, timing di `timing_2026-12-12_pagi_explainer.json`, frame karakter lewat `charframes_explainer.py`.

## Pengaturan kualitas terkunci (Yoni, 12 Des 2026)
Berlaku untuk semua upload berikutnya. Jangan diturunkan tanpa persetujuan Yoni.
- Gaya: explainer (caption karaoke Montserrat 800, label HUD mono, satu kata aksen serif miring, jeda kopi Uncle Yons 3,5 dtk di awal CTA). Uncle Yons tidak berubah.
- Supersampling 2x: scene dibuka dengan `?ss=2` (bawaan 2), Playwright `device_scale_factor=2`, frame 2160×3840 lalu diperkecil ke 1080×1920 (lanczos) saat composite.
- 30 fps untuk adegan 3D (`FPS=30`), karakter 15 fps di-overlay.
- Grain film 0,012 (dulu 0,035), flash dikurangi ke 45%.
- Frame JPEG kualitas 97, tanpa denoise hqdn3d.
- Encode master: x264 crf 19, maxrate 3M, preset slow, tune film. Potongan YT/TT/IG: `PLATFORM_CRF=21 PLATFORM_MAXRATE=3M`. Ukuran file kira-kira 7–20 MB (batas lama 3,8 MB dihapus karena membuat gambar pecah).
- Alur: `pipeline3d/explainer/ex.sh <X> <tanggal> <slot> <EP>` (explain.py mengubah scene v2 ke gaya explainer; kata aksen di acc.json).

## Gaya baku semua video WHAT IF! (Yoni, 16 Des 2026)
Semua video memakai gaya 16 Des siang (EP #47, `scene_2026-12-16_siang.html`): tata letak explainer + adegan 3D khusus per naskah dengan tekstur HD
(tekstur kanvas 4K + bump map, logam PBR dengan pantulan lingkungan, objek realistis), supersampling 2x 30 fps, caption karaoke sinkron per kata,
dan momen kopi Uncle Yons tanpa jeda suara (menyatu dengan adegan, bayangan lembut). Uncle Yons tidak diubah.

## Sinkron audio per kata (16 Des siang, EP #47)
- `sync/wordalign.py <audio> <teks> <out.json>`: waktu tiap kata dari jeda audio asli (akhir kalimat dan koma dicocokkan ke jeda, lalu dibagi per suku kata). Caption karaoke memakai waktu kata ini (`groups` di timing json), jadi kata menyala tepat saat diucapkan.
- `sync/mktiming.py`: membuat `timing_*.json` (groups, sec_start, T_END) dari hasil wordalign.
- Yoni 16 Des: momen kopi Uncle Yons TANPA jeda suara. Narasi jalan terus; Uncle Yons masuk ~3,6 dtk sebelum CTA dan minum kopi sambil narasi (mulut diam = voice-over), lalu bicara di CTA. Ada bayangan lembut di belakang karakter agar menyatu dengan adegan. CUP0 = awal CTA - 3,6; charmask t_in = CUP0 - 0,35.
