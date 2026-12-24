#!/bin/bash
# compose60.sh X DATE NAME : Uncle Yons 30 fps overlay + 60 fps 3D frames (2x supersampled) + narration -> /tmp/fx/out/<DATE>_<NAME>.mp4
set -e;X=$1;D=$2;N=$3;cd /tmp/fx;A=${AUD:-/home/user/whatif-videos/audio/${D}_siang.mp3}
read TE S1 CTA <<<$(python3 -c "import json;d=json.load(open('web/timing_$X.json'));print(d['T_END'],d['sec_start'][1],d['sec_start'][-1])")
CUP=$(python3 -c "print(round($CTA-3.6,3))");TIN=$(python3 -c "print(round($CTA-3.6-0.35,3))")
NF=$(python3 -c "print(int(round($TE*30)))")
if [ -z "$SKIPC" ]; then rm -rf char_$X char2_$X
 for i in 0 1 2; do CF=30 python3 charframes60.py $A char_$X $i 3 $TE $CUP $S1 & done; wait
 CF=30 python3 charmask60.py char_$X char2_$X $NF $S1 $TIN; fi
mkdir -p out
ffmpeg -y -loglevel error -framerate 60 -i frames$X/s%04d.jpg -framerate 30 -i char2_$X/c%04d.png -i $A -filter_complex "[1:v]fps=60[c];[0:v]scale=1080:1920:flags=lanczos[b];[b][c]overlay=0:0:eof_action=pass,format=yuv420p[v]" -map "[v]" -map 2:a -r 60 -c:v libx264 -crf 18 -maxrate 6M -bufsize 12M -preset slow -tune film -c:a aac -b:a 160k -af apad -t $TE -movflags +faststart out/${D}_${N}.mp4
ls -la out/${D}_${N}.mp4
