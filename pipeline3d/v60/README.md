# v60: video 60 fps, kamera dinamis (EP #52–55, 22–25 Des 2026)

Yoni minta (21 Des): "rendering video fluid motion, cinematic CGI 60fps smooth animation dan dinamik kamera movement".
Gaya baku 16 Des tetap dipakai (explainer, tekstur HD, supersampling 2x, karaoke per kata, Uncle Yons tanpa jeda suara); yang berubah:
- 60 fps untuk adegan 3D (`FPS=60`), Uncle Yons dirender 30 fps (`CF=30`) lalu dinaikkan ke 60 fps saat composite.
- Kamera: `rig()` di `lib.js` = jalur kamera spline Catmull-Rom antar keyframe + guncangan tangan halus; target pandang diinterpolasi linear (stabil). `whip()` = motion blur arah di setiap potongan adegan (uniform `mb` di shader pasca-proses).
- Scene dirakit: `python3 build.py <nama>` = head.html + lib.js + ui.js + body_<nama>.js -> ../scene_<nama>.html.
- Timing per kata: `sync/wordalign.py` lalu `mktiming60.py WT.json OUT.json "Kata1,Kata2,...,KataCTA" "kunci,..."` (T_END dibulatkan ke 1/60 dtk). `kata+1` = mulai di kata setelahnya.
- Render: `SS=2 FPS=60 SCENE="scene_X.html?timing=timing_X.json&ep=N" TEND=<T_END> python3 shoot60.py part i 3 framesX` (3 proses, bisa dilanjutkan; frame yang sudah ada dilewati).
- Gabung: `compose60.sh X TANGGAL NAMA` -> mp4 1080×1920 60 fps, x264 crf 18, maxrate 6M (60 fps butuh bitrate 2x dari 30 fps).
- Kecepatan di container 4 core: ±0,7–0,9 frame/dtk (3 proses) -> ±50–60 menit per video 40 dtk.
- Uji cepat: `python3 still.py "scene_X.html?timing=...&ss=1" 1.5,7,12` -> /tmp/fx/st/.
