cd /tmp/k; python3 $1.py && python3 asm.py $1 $2 2>&1 | egrep '^(ao|'$1'|Trace|.*Error|  File)'; true
