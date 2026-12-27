cd /tmp/fx; mkdir -p log
for i in 0 1 2 3; do (while :; do python3 shoot57.py $i 4 fr57 1.5 60 >>log/p$i.txt 2>&1 && break; sleep 3; done) & done; wait
for i in 0 1 2 3; do SS=2 FPS=60 RANGE=1287-1834 SCENE="scene_27.html?timing=timing_27.json&ep=57#clean" TEND=39.8167 python3 shoot60.py part $i 4 fr57 >>log/k$i.txt 2>&1 & done; wait; echo DONE > log/done
