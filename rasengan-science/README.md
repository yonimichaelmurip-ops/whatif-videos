# rasengan-science

Animasi 3D interaktif "Rasengan nyata?" untuk WHAT IF! Sains di Balik Anime (three.js 0.185.1). `index.html` jalan dari satu file: adegan polos menjadi nyata lewat dua belas kata, masing-masing punya sakelar dan membaur halus.

- `source/`: `plan.js` (12 kata dan waktunya), `world.js` (kolam, batu, bambu, langit; kata 1, 2, 3, 5, 7, 8), `hero.js` (karakter Yoni; dibuat di `character/`), `ball.js` (bola, garis chakra, partikel; kata 1, 9), `fx.js` (satu EffectComposer; kata 4, 10, 11, 12), `main.js` (sakelar, kamera, matahari dan bayangan; kata 6).
- `prompts.md`: dua belas prompt untuk membuatnya lagi langkah demi langkah.
- Bangun ulang: `npm i && node build.mjs`. Uji: `python3 test.py /tmp/x` (error console, simulasi, gambar mati/nyala tiap kata di /tmp/x).
- Pakai: ketuk angka atau tombol 1–9, 0, -, =; "Putar dari awal" atau spasi memutar polos ke nyata. `?off=Nama` mulai dengan kata itu mati.
- Untuk video: `?manual` lalu `RAS.film(t)`; `&clean` tanpa tombol, `&ss=2` resolusi, `&start=1&gap=0.78` tempo.
- Aturan Yoni (27 Des 2026): bola, garis chakra, tangan pemancar, dan kamera tidak berubah kecuali diminta; satu baris `WORDS` per langkah; nilai frame dengan Frame_notmad42.
- Sumber: langit "Venice Sunset" dari Poly Haven (CC0), three.js (MIT). Cara kerja dua belas kata mengikuti paket "Rally: twelve prompts" (boleh dipakai dan diubah); kode dan adegan dibuat sendiri.
