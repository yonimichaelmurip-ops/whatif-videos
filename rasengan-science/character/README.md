# Karakter baru (dibuat di three.js dari dua gambar Yoni, 27 Des 2026)

- `head.js`: wajah, mata, bulu mata, telinga, rambut, jepit emas. Semua angka diukur di gambar wajah (piksel), `P()` mengubahnya ke meter.
- `body.js`: kaus hitam ketat (volume halus jadi mesh dengan marching cubes) dan jahitannya.
- `view.js`: tampilan empat arah seperti gambar acuan (`?m=head` / `?m=body`); `full.js`: karakter utuh dari `.glb`.
- `export.js` + `export.py`: memasang kepala, kaus, dan lengan ke rangka lama (klip Idle dan Wave tetap jalan), hasilnya satu `.glb`.
- `bake.py`: mengambil pose memegang bola untuk `source/hero.json`.
- Celana, sabuk, dan sepatu memakai mesh lama karena sudah sama dengan gambar.
- `slim_arm.py`: merampingkan lengan bawah di `.glb` (28 Des 2026, permintaan Yoni); lengan adegan ada di `hand.js`.
- `shoulder.py`: bahu lebih sempit dan melandai di `.glb` (28 Des 2026, permintaan Yoni). Urutan: `slim_arm.py` lalu `shoulder.py IN OUT .015 .012`.
- Lengan baju di adegan: `sleeveAlong()` di `film58/actor58.js` meletakkan kain di sepanjang kurva lengan, jadi lengan selalu keluar dari tengah lubang baju.
