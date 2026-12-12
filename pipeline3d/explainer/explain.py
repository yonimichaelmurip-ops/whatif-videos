# explain.py X  -> web/scene_X_ex.html (+ prints P)  ; requires web/scene_X_r.html (realpatch output)
import sys,re,json
X=sys.argv[1];W='/tmp/fx/web/';D=3.5
ACC=json.load(open('/tmp/fx/acc.json'))[X]   # [word, t0, t1, y]
s=open(W+f'scene_{X}_r.html').read();ex=open(W+'ex12p.html').read()
tj=json.load(open(W+f'timing_{X}.json'));S=tj['sec_start'];cta=S[-1]
P=min(a for a,b in tj['times'] if a>=cta-0.05)-0.03
# 1 header
h=ex[:ex.index('const NOISE0')].replace("url(Mono.ttf)","url(Mono.woff2)")
h=h.replace('<svg id="ov" width="1080" height="1920" style="position:absolute;left:0;top:0"></svg>','<svg id="ov" width="1080" height="1920" style="position:absolute;left:0;top:0"></svg><svg id="hov" width="1080" height="1920" style="position:absolute;left:0;top:0"></svg>')
assert 'id="hov"' in h
# locked quality (Yoni 12 Des): 2x supersampling via ?ss=2, grain 0.012
h=h.replace("R.setSize(W,H,false);R.setPixelRatio(1);","const PR=+(new URLSearchParams(location.search).get('ss')||2);R.setPixelRatio(PR);R.setSize(W,H,false);")
h=h.replace("const c=new EffectComposer(R);c.setPixelRatio(1);","const c=new EffectComposer(R);c.setPixelRatio(PR);")
assert 'setPixelRatio(PR)' in h and 'c.setPixelRatio(PR)' in h
h=h.replace("c+=(gn-0.5)*0.035","c+=(gn-0.5)*0.012")
s=h+s[s.index('const NOISE0'):]
# 2 captions+labels
a=ex.index('// ================= captions & labels');b=ex.index("document.getElementById('ov').innerHTML=svg;}",a)+len("document.getElementById('ov').innerHTML=svg;}")
cl=ex[a:b].replace("else toks.push({w:m[0],k:key});","else if(/^[,.?!:;]+$/.test(m[0])&&toks.length)toks[toks.length-1].w+=m[0];else toks.push({w:m[0],k:key});").replace("document.getElementById('ov').innerHTML=svg;}","document.getElementById('hov').innerHTML=svg;}")
legacy="""  if(l.b===undefined&&l.kind===undefined&&l.lx===undefined){const m=/<span[^>]*>([AB])<\\/span>/.exec(l.t);
   if(m)return `<div class="ch" style="top:${l.y-30}px;opacity:${a}"><i>${m[1]}</i>${l.t.replace(m[0],'')}</div>`;
   return `<div class="hud" style="left:${l.x}px;top:${l.y}px;opacity:${a};transform:translate(-50%,-50%);text-align:center"><div class="b" style="margin:0;${l.c?'color:#F2D9A6':''}">${l.t}</div></div>`;}
"""
assert "if(l.kind==='acc')" in cl;cl=cl.replace("if(l.kind==='acc')",legacy+"if(l.kind==='acc')",1)
a2=s.index('// ================= captions & labels');lab=s.index('function labels(list)',a2);b2=s.index('\n',lab)+1
s=s[:a2]+cl+'\n'+s[b2:]
# 3 renderFrame tweaks
s=s.replace("capY=1330","capY=1440")
import re as _re
n0=len(_re.findall(r'(\w+)\.fx\.flash\.value=',s));assert n0>0,'flash'
s=_re.sub(r'(\w+)\.fx\.flash\.value=([^;]*);',lambda m:f'{m[1]}.fx.gt.value=t;{m[1]}.fx.flash.value=({m[2]})*0.45;',s)
# 4 lights: lower ambient/hemi fill (night/space only; day scenes keep daylight)
if X not in ('13siang','14pagi','14siang'):
 s=re.sub(r'new THREE\.AmbientLight\((0x[0-9a-fA-F]+),([\d.]+)\)',lambda m:f'new THREE.AmbientLight({m[1]},{float(m[2])*0.4:.3g})',s)
 s=re.sub(r'new THREE\.HemisphereLight\((0x[0-9a-fA-F]+),(0x[0-9a-fA-F]+),([\d.]+)\)',lambda m:f'new THREE.HemisphereLight({m[1]},{m[2]},{float(m[3])*0.45:.3g})',s)
# 5 pause wrapper + accent word
w,a0,a1,ay=ACC
wrap=f"""{{const RF0=window.renderFrame;const P={P:.3f},DP={D};window.renderFrame=function(t){{const tt=t<P?t:(t<P+DP?P+(t-P)*0.06:t-DP);const r=RF0(tt);
 if(t>=P&&t<P+DP)capEl.innerHTML='';
 if(tt>={a0}&&tt<{a1}){{const al=sm((tt-{a0})/0.35)*(1-sm((tt-{a1}+0.35)/0.35));labEl.innerHTML+=`<div class="acc" style="left:540px;top:{ay}px;opacity:${{al.toFixed(2)}}">{w}</div>`;}}
 return r;}};}}
"""
k=s.rindex("if(location.hash=='#clean')") if "if(location.hash=='#clean')" in s else s.rindex("window.ready=true")
s=s[:k]+wrap+s[k:]
open(W+f'scene_{X}_ex.html','w').write(s)
print(f'{P:.3f}')
