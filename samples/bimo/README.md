# Sampel gaya baru: BIMO (eksperimen, terpisah dari pipeline Uncle Yons)

Video contoh 60 detik "WHAT IF! Bagaimana jika Bumi punya cincin seperti Saturnus?".
Tidak memakai/mengubah `pipeline/` maupun karakter Uncle Yons.

- **Gaya**: "soft 3D" prosedural di canvas: Bumi 3D per-piksel (pencahayaan, spekular laut, awan, atmosfer,
  bayangan cincin sungguhan), cincin 3D berlapis (depan/belakang planet), bongkahan es/batu bergaya clay,
  paralaks, transisi iris bercahaya, caption kinetik ala TikTok (kata muncul satu per satu, kata aktif mint,
  kata kunci kuning), lalu bloom + film grain + vinyet. Musik ambient + whoosh dibuat otomatis (numpy).
- **Karakter Bimo**: robot penjelajah kecil berbentuk telur, putih mutiara dengan rim light mint, layar wajah
  gelap dengan mata mint menyala (ekspresi: open/happy/wide/worry/star, kedip), mulut lip-sync dari amplitudo
  audio, antena pegas dengan bola koral, telinga piringan teal, tangan melayang, lencana "!" di perut, jet di bawah.
  Posisi: kanan bawah (Uncle Yons di kiri bawah).
- **Suara sampel**: Piper TTS offline (id_ID news_tts). Bisa diganti Gemini "Charon" lewat `pipeline/tts.py`
  per potongan, lalu buat times.json yang sama formatnya.

Render:
```
python3 tts_piper.py narasi.json <model id_ID-news_tts-medium.onnx> out 0.91   # narasi.wav + times.json
python3 render.py narasi.json out out/sample.mp4 [--stills 3,20,40]
```
Model suara: https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-id_ID-news_tts-medium.tar.bz2 (`pip install piper-tts playwright numpy`).
Font: Baloo 2 & Fredoka (OFL, Google Fonts).
