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

## CGI (11 Des malam, EP #33)
- `mkcgi_2026-12-11_malam.py` menambal `scene_malam.html` jadi `scene_2026-12-11_malam_cgi.html`: astronot PBR (kain bertekstur + normal map, visor emas reflektif, ransel, lampu helm),
  environment map ruang angkasa (pantulan piringan), cahaya key hangat dari lubang hitam + rim biru + fill, piringan bergejolak dengan Doppler, cincin foton, Bima Sakti, chromatic aberration + grain.
- Uncle Yons juga tampil di momen kopi (10,0–14,0 dtk), selain hook dan CTA. `compose_yons.py i n` menggabung frame 3D + frame karakter dengan fade.
- Render: `SCENE='scene_cgi.html?ep=33' TEND=50.53333333 python3 shoot.py part i 4 /tmp/fx/fr` (±20 menit di 4 core).
