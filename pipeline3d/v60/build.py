# build.py NAME -> ../scene_<NAME>.html  (head + lib + ui + body_<NAME>.js)
import sys,os
D=os.path.dirname(os.path.abspath(__file__));n=sys.argv[1]
s=open(f'{D}/head.html').read()+open(f'{D}/lib.js').read()+'\n'+open(f'{D}/ui.js').read()+'\n'+open(f'{D}/body_{n}.js').read()+'\n</script></body></html>\n'
out=sys.argv[2] if len(sys.argv)>2 else f'{D}/../scene_{n}.html'
open(out,'w').write(s);print(out,len(s))
