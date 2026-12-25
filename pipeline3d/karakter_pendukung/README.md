# Warga: karakter 3D pendukung WHAT IF!
15 karakter: `prof raya kiko` (disukai Yoni 25 Des) dan `sari joko andi maya bagas dewi nenek karto dina ujang rafi nina`.
File .glb ada di `/mnt/project-files/skills/karakter-3d/warga/glb/` (tidak di repo karena besar):
`<nama>.glb` (190-310 ribu segitiga, dekat kamera) dan `<nama>_lite.glb` (sekitar 26 ribu, kerumunan).
Tinggi dalam meter, telapak di y=0, menghadap +z. Klip: `Idle`, `Wave`, `Walk` (di tempat, siklus 1 detik). Nama tulang sama dengan Gi Putih.

## Memakai di adegan
Salin glb ke `/tmp/fx/web/assets/warga/` dan `warga.js` ke folder halaman.
    import {orang, kerumunan} from './warga.js';
    const K = await kerumunan([{x:0,z:0,ry:0,clip:'Walk',lite:false}, {x:1,z:-6,clip:'Idle'}], {seed:4});
    scene.add(K.group);  // tiap frame: K.update(t)
Warna baju dan celana diacak per salinan (deterministik dari seed). Seragam SD, jas dokter dan rompi proyek tetap.
Pejalan kaki berjalan lurus dan tidak saling menghindar: atur posisi awal. Contoh lengkap: `ramai.html`.
Uji 60 orang: sekitar 7 detik per frame 1080x1920 (CPU, 1x). Rambut versi lite kasar, jadi pakai `lite:false` di dekat kamera.

## Membuat ulang atau menambah karakter
Kerja di `/tmp/k`: `pip install bpy playwright scikit-image scipy pillow`; `mkdir -p web out tex`;
`Karakter_Gi_Putih.glb` -> `web/gi.glb`; three@0.160.0 `build/` dan `examples/jsm/` -> `web/`; html dan `warga.js` -> `web/`.
`python3 arms.py; python3 tex.py; bash batch.sh <nama...>` (sekitar 25 detik per karakter; pratinjau: `bash run.sh <nama> --noao --nolite`).
Karakter baru: tambah satu baris di kamus `Y` dalam `warga.py`.
