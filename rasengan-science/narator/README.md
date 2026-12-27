# Uncle Yons: kepala 2D yang sama, badan dan tangan 3D

- `head.py` : mengambil kepala dari gambar 2D terkunci (`pipeline2d`), satu PNG per frame, plus `head.json` (bicara, minum).
- `body.js` : badan three.js. Baju satu volume halus (tidak kotak-kotak), tangan lima jari bersendi, siku dihitung dari posisi pergelangan x, y, z. Tabel `RIGHT` / `LEFT` berisi waktu, posisi, arah jari, arah telapak, pose.
- `shoot.py` : render frame badan (`b####` semua, `f####` bagian di depan kepala).
- `blend.py` : gabung kepala dan badan, ukuran 85%, warna mengikuti adegan di belakangnya, cahaya tepi, bayangan pekat yang makin jauh makin buram.

    python3 head.py n27.mp3 /tmp/fx/web/nar 39.8167 26.98 4.47 && ./build.sh
    python3 shoot.py /tmp/fx/nb 2 4 0-312,1580-2389
    python3 blend.py /tmp/fx/web/nar /tmp/fx/nb fr57/s%04d.jpg /tmp/fx/char3 39.8167 4.47 26.63

Semua nomor frame memakai 60 fps. Jalur tangan dihaluskan (`at`): lengan lewat dulu, pergelangan menyusul, lalu jari satu per satu.
