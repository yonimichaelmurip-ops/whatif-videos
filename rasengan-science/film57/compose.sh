#!/bin/bash
# 3D frames + text + Uncle Yons + sound -> mp4, 1080x1920, 60 fps
cd /tmp/fx; mkdir -p out; ffmpeg -y -loglevel error -framerate 60 -start_number ${A:-0} -i ${FR:-fr57}/s%04d.jpg -framerate 60 -start_number ${A:-0} -i u57/u%04d.png -framerate 30 -i char2_27/c%04d.png -i mix27.wav \
 -filter_complex "[0:v]scale=1080:1920:flags=lanczos,setsar=1[b];[2:v]fps=60[c];[b][1:v]overlay=0:0:format=gbrp[x];[x][c]overlay=0:0:eof_action=pass:format=gbrp,format=yuv420p[v]" -map "[v]" -map 3:a -r 60 -c:v libx264 -crf 18 -maxrate 8M -bufsize 16M -preset slow -tune film -c:a aac -b:a 192k -t 39.8167 -movflags +faststart ${OUT:-out/2026-12-27_rasengan.mp4}
