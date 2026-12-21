#!/bin/bash
# render remaining videos sequentially after 22 is done, then compose each
cd /tmp/fx
render(){ X=$1;EP=$2;TE=$(python3 -c "import json;print(json.load(open('web/timing_$X.json'))['T_END'])");mkdir -p frames$X
 for i in 0 1 2; do SS=2 FPS=60 SCENE="scene_$X.html?timing=timing_$X.json&ep=$EP" TEND=$TE python3 shoot60.py part $i 3 frames$X > log${X}_$i.txt 2>&1 & done; wait; }
while pgrep -f "frames22" >/dev/null; do sleep 20; done
TOT=$(python3 -c "import json;print(int(round(json.load(open('web/timing_22.json'))['T_END']*60)))")
[ $(ls frames22 | wc -l) -lt $TOT ] && render 22 52
bash /home/user/whatif-videos/pipeline3d/v60/compose60.sh 22 2026-12-22 gurun > comp22.txt 2>&1 &
render 23 53; bash /home/user/whatif-videos/pipeline3d/v60/compose60.sh 23 2026-12-23 cacing > comp23.txt 2>&1 &
render 24 54; bash /home/user/whatif-videos/pipeline3d/v60/compose60.sh 24 2026-12-24 mahameru > comp24.txt 2>&1 &
render 25 55; bash /home/user/whatif-videos/pipeline3d/v60/compose60.sh 25 2026-12-25 komet > comp25.txt 2>&1
wait; echo ALLDONE > queue_done.txt
