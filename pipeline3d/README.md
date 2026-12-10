# pipeline3d — prototipe visual penuh layar (3D, sinematik)

Adegan pendukung digambar penuh layar dengan three.js (Bumi 3D, kota, orang/motor/gelas melayang, debu, kilat, bloom),
teks satu-dua kata besar di tengah, Uncle Yons 2D tetap dari `pipeline2d` (hanya `character_layer`, tidak diubah).
Contoh: 11 Des pagi (EP #31). Adegan di `scene.html` masih khusus topik ini.

1. `npm pack three@0.160.0`, ekstrak `build/` dan `examples/` ke folder yang sama dengan `scene.html`; salin `timing_*.json` jadi `timing.json` dan ArchivoBlack.ttf.
2. `python3 charframes.py ../pipeline2d/videos/X.py <char_dir> i n` (frame Uncle Yons transparan, 15 fps).
3. `python3 shoot.py part i n <frames_dir>` (paralel).
4. ffmpeg: frames + char overlay + audio -> induk; lalu `pipeline2d/platforms.py` untuk versi YT/TikTok/IG.
