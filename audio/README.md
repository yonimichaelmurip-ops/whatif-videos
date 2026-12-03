# Folder audio

Unggah MP3 narasi Arif di sini, satu file per slot. Format nama:

    tahun-bulan-tanggal_pagi
    tahun-bulan-tanggal_siang
    tahun-bulan-tanggal_malam

Contoh untuk tayang Kamis, 3 Desember 2026:

    2026-12-03_pagi
    2026-12-03_siang
    2026-12-03_malam

- Tanggal = tanggal TAYANG video (bukan tanggal Anda membuat audio).
- Ekstensi .mp3 boleh ada atau tidak (2026-12-03_pagi, 2026-12-03_pagi.mp3, atau 2026-12-03_pagi.mp3.mp3 semuanya terbaca).
- Isi file harus sesuai slotnya: narasi pagi (kolom P di Sheet) -> _pagi, siang (Q) -> _siang, malam (R) -> _malam.

## Audio otomatis (mulai 3 Des 2026)
Narasi tiap tanggal disimpan di `narasi/YYYY-MM-DD.json`. GitHub Actions (`.github/workflows/tts.yml`) membuat
`audio/YYYY-MM-DD_<slot>.mp3` dengan Gemini TTS suara Arif (Charon, Natural) — butuh secret repo `GEMINI_API_KEY`.
Rekaman manual tetap boleh: unggah dengan nama yang sama dan rekamanmu tidak akan ditimpa.
Audio buatan mesin ditandai di `audio/.auto/`; jika narasinya berubah, audionya dibuat ulang otomatis.
