#!/bin/bash
# film59/build.sh -> /tmp/fx/web/film59.html (needs ep58.json from film58/meshes.mjs and assets/karakter58.glb)
cd "$(dirname "$0")/.."; W=/tmp/fx/web; npx esbuild film59/film59.js --bundle --format=esm --target=es2022 --outfile=$W/film59.js --loader:.hdr=base64 --loader:.jpg=dataurl --loader:.webp=dataurl --log-level=error || exit 1
python3 - <<'P'
s=open('source/template.html').read();i=s.index('<script type="module">')
open('/tmp/fx/web/film59.html','w').write(s[:i]+'<style>header,footer,#say,#load{display:none!important}</style><script type="module" src="film59.js"></script></body></html>')
P
