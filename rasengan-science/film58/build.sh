#!/bin/bash
# film58/build.sh -> /tmp/fx/web/film58.html (needs ep58.json from meshes.mjs and assets/karakter58.glb)
cd "$(dirname "$0")/.."; W=/tmp/fx/web; npx esbuild film58/film58.js --bundle --format=esm --target=es2022 --outfile=$W/film58.js --loader:.hdr=base64 --loader:.jpg=dataurl --loader:.webp=dataurl --log-level=error || exit 1
python3 - <<'P'
s=open('source/template.html').read();i=s.index('<script type="module">')
open('/tmp/fx/web/film58.html','w').write(s[:i]+'<style>header,footer,#say,#load{display:none!important}</style><script type="module" src="film58.js"></script></body></html>')
P
