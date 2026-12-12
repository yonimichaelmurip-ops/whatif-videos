#!/bin/bash
# ex.sh X DATE SLOT EP
set -e;X=$1;D=$2;SL=$3;EP=$4;cd /tmp/fx;A=/home/user/whatif-videos/audio/${D}_${SL}.mp3
python3 realpatch.py $X; P=$(python3 explain.py $X)
read T0 S1 <<<$(python3 -c "import json;d=json.load(open('web/timing_$X.json'));print(d['T_END'],d['sec_start'][1])")
TE=$(python3 -c "print($T0+3.5)");CUP=$(python3 -c "print(round($P+0.03,3))")
SR=$(ffprobe -v error -select_streams a:0 -show_entries stream=sample_rate -of csv=p=0 $A);CHL=$(ffprobe -v error -select_streams a:0 -show_entries stream=channel_layout -of csv=p=0 $A)
ffmpeg -y -loglevel error -i $A -filter_complex "[0:a]atrim=0:$P,asetpts=PTS-STARTPTS[a];[0:a]atrim=start=$P,asetpts=PTS-STARTPTS[b];anullsrc=r=$SR:cl=${CHL:-mono},atrim=0:3.5[s];[a][s][b]concat=n=3:v=0:a=1[o]" -map "[o]" -b:a 128k aud_${X}_ex.mp3
echo "P=$P TE=$TE"
if [ -z "$SKIPF" ]; then rm -rf frames_${X}_ex; mkdir -p frames_${X}_ex
for i in 0 1 2 3; do SS=2 FPS=30 SCENE="scene_${X}_ex.html?timing=timing_$X.json&ep=$EP" TEND=$TE python3 shoot2.py part $i 4 frames_${X}_ex > xlog_${X}_$i.txt 2>&1 & done; wait; fi
grep -h pageerror xlog_${X}_*.txt | head -3 || true
if [ -z "$SKIPC" ]; then rm -rf char_${X}_ex char2_${X}_ex
for i in 0 1 2 3; do python3 charframes_ex.py aud_${X}_ex.mp3 char_${X}_ex $i 4 $TE $CUP $S1 & done; wait
N=$(python3 -c "print(int(round($TE*15)))"); python3 charmask_ex.py char_${X}_ex char2_${X}_ex $N $S1 $P; fi
ffmpeg -y -loglevel error -framerate 30 -i frames_${X}_ex/s%04d.jpg -framerate 15 -i char2_${X}_ex/c%04d.png -i aud_${X}_ex.mp3 -filter_complex "[0:v]scale=1080:1920:flags=lanczos[b];[b][1:v]overlay=0:0:eof_action=pass,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -crf ${MCRF:-19} -maxrate 3M -bufsize 6M -preset slow -tune film -c:a aac -b:a 128k -shortest ${X}_ex_master.mp4
TH=thumb_${X}_r; [ -d $TH ] || TH=thumb_${X}
python3 - <<PY
import json;p='/home/user/whatif-videos/pipeline2d/platform_specs/${D}_${SL}_v2.json';s=json.load(open(p));P=$P
sh=lambda v:v+3.5 if v>P-0.01 else v
s['segments']={k:[[sh(a),sh(b)] for a,b in v] for k,v in s['segments'].items()}
s['character_t']=round(P+4.0,2);s['card_bg_t']=s.get('card_bg_t',10)
s['cover_png']='/tmp/fx/$TH/thumb_instagram.jpg';s['character_png']='/tmp/fx/char_${X}_ex/c%04d.png'%int(round(s['character_t']*15))
json.dump(s,open('/tmp/fx/spec_${X}_ex.json','w'),ensure_ascii=False,indent=1)
PY
rm -rf out${X}_ex; cd /home/user/whatif-videos && PLATFORM_MAXRATE=3M PLATFORM_CRF=${PCRF:-21} python3 pipeline2d/platforms.py /tmp/fx/${X}_ex_master.mp4 /tmp/fx/spec_${X}_ex.json /tmp/fx/out${X}_ex > /tmp/fx/xplog_$X.txt 2>&1
ls -la /tmp/fx/out${X}_ex/*.mp4 /tmp/fx/${X}_ex_master.mp4 | awk '{print $5,$9}'
rm -rf /tmp/fx/frames_${X}_ex
