# Sampel gaya "soft 3D" dengan Uncle Yons

Sama dengan `../bimo` (Bumi 3D, cincin 3D, clay rocks, caption kinetik, bloom+grain), tetapi karakternya Uncle Yons.
Fungsi `character()` Uncle Yons dibaca langsung dari `pipeline/engine.html` saat render (tidak disalin, tidak diubah),
setengah badan di kiri bawah seperti video harian. Ada momen minum kopi (cup asli Uncle Yons + "Ahh~") di jeda
setelah "Sambil ngopi, ayo kita lihat!".

```
python3 tts_piper.py narasi.json <id_ID-news_tts-medium.onnx> out 0.86
python3 render.py narasi.json out out/sample.mp4 [--stills 3,20,40]
```
