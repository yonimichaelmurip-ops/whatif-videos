// node build.mjs  -> index.html (one file, three.js inlined). Needs: npm i
import {build} from 'esbuild'; import {readFileSync, writeFileSync} from 'fs';
const r = await build({entryPoints: ['source/main.js'], bundle: true, minify: true, format: 'esm', write: false, target: 'es2022', loader: {'.json': 'json', '.hdr': 'base64', '.jpg': 'dataurl', '.webp': 'dataurl'}});
const js = r.outputFiles[0].text.replace(/<\/script/g, '<\\/script');
writeFileSync('index.html', readFileSync('source/template.html', 'utf8').replace('/*BUNDLE*/', () => js)); console.log('index.html', Math.round(js.length / 1024), 'KB');
