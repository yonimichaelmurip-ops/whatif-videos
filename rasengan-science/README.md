# rasengan-science

Animasi 3D interaktif "Sains di balik Rasengan" untuk WHAT IF! (three.js 0.185.1). `index.html` jalan dari satu file.

- Ubah `src/main.js` / `src/template.html`, lalu `npm i && node build.mjs` untuk membuat ulang `index.html`.
- Inti yang tidak boleh berubah kecuali diminta: bola energi, garis aliran chakra, tangan pemancar (lengan karakter Gi Putih), kamera.
- Aturan Yoni untuk 12 prompt (27 Des 2026): tiap langkah = satu baris baru di `WORDS`: `{name, on: true, set(on){...}}` yang benar-benar menyalakan/mematikan efek saat animasi jalan. Langkah lama harus tetap jalan. Efek pasca-proses memakai satu `EffectComposer` bersama. Animasi per langkah masuk lewat `steps.push((t, dt) => ...)`.
- Uji: `python3 test.py /tmp/x [nama sakelar]` = 10 detik simulasi, cek error console, gambar off/on. Bedanya harus terlihat dalam satu detik.
- `?manual` + `RAS.seek(t)` = waktu dikendalikan skrip (untuk render video). `?off=nama` = mulai dengan sakelar mati.
