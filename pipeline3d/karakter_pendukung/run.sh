cd /tmp/k; n=$1; shift
(if [ -f $n.py ]; then python3 $n.py; else python3 warga.py $n; fi) 2>&1 | egrep 'Error|line ' | tail -4
timeout 500 python3 asm.py $n $@ 2>&1 | egrep 'Err|line |tris|FLIP'
