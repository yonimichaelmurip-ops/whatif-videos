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
