#!/bin/bash
# head pictures must be in /tmp/fx/web/nar (head.py)
cd "$(dirname "$0")/.."; npx esbuild narator/body.js --bundle --format=esm --target=es2022 --outfile=/tmp/fx/web/nar.js --log-level=error && echo '<!doctype html><body><script type="module" src="nar.js"></script></body>' > /tmp/fx/web/nar.html
