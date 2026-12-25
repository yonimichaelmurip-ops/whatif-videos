# Karakter 3D pendukung (draf, menunggu evaluasi Yoni)
Tiga karakter prosedural (SDF -> mesh -> Blender `bpy` -> .glb): `prof.py`, `raya.py`, `kiko.py`.

Semua skrip memakai folder kerja `/tmp/k` (salin ke sana). Persiapan:
`pip install bpy playwright scikit-image scipy pillow`, `mkdir -p /tmp/k/{web,out,tex}`,
`Karakter_Gi_Putih.glb` -> `web/gi.glb`, three@0.160.0 `build/` dan `examples/jsm/` -> `web/`, `v.html` -> `web/`.
Urutan: `arms.py`, `tex.py`, lalu `bash go.sh prof` (tambah `--noao` untuk pratinjau cepat), `fin.py`, `shot.py fin.json`.

Belum selesai: bobot rig. Badan mantel ikut tertarik saat lengan diangkat, jadi lengan baju harus dipisah dari badan
sebelum klip Idle/Wave dipasang. Jumlah segitiga 575-755 ribu per karakter, perlu dikecilkan untuk video.
