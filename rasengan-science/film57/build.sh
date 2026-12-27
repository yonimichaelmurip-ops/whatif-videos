#!/bin/bash
# film57/build.sh -> /tmp/fx/web/film57.html (needs /tmp/fx/poses.json from pipeline3d scene_27)
cd "$(dirname "$0")/.."; W=/tmp/fx/web; npx esbuild film57/film57.js --bundle --format=esm --target=es2022 --outfile=$W/film57.js --loader:.hdr=base64 --loader:.jpg=dataurl --loader:.webp=dataurl --log-level=error
cp /tmp/fx/poses_v2.json /tmp/fx/arms.json $W/; python3 - <<'P'
s=open('source/template.html').read();i=s.index('<script type="module">')
open('/tmp/fx/web/film57.html','w').write(s[:i]+'<style>header,footer,#say,#load{display:none!important}</style><script type="module" src="film57.js"></script></body></html>')
P
