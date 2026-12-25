cd /tmp/k; printf '%s\n' "$@" | xargs -P4 -I{} bash run.sh {}
