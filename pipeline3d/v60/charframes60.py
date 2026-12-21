import sys, os, subprocess, importlib.util
audio,out,i,n,T_END,CUP0,S1=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]),float(sys.argv[7])
os.environ['WHATIF_AUDIO']=audio;sys.path.insert(0,'/home/user/whatif-videos/pipeline2d');os.makedirs(out,exist_ok=True)
spec=importlib.util.spec_from_file_location('v','/home/user/whatif-videos/pipeline2d/videos/2026-12-11_pagi.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
m.CUP0=CUP0;m.C.CUP0=CUP0;m.C.WINK0=T_END-3.4
R=[('cup',CUP0,CUP0+0.75,CUP0+3.0,CUP0+3.5)];L=[('wave',0.25,0.95,2.0,2.5)]
if CUP0+8.45<T_END-3.8:R.append(('thumb',CUP0+5.55,CUP0+6.25,CUP0+7.95,CUP0+8.45))
if CUP0+5.55<T_END-3.8:L.append(('point',CUP0+3.55,CUP0+4.25,CUP0+5.15,CUP0+5.55))
R.append(('thumb',T_END-3.6,T_END-2.9,T_END-0.95,T_END-0.45))
if CUP0+11.1<T_END-1.6:L.append(('point',CUP0+10.4,CUP0+11.1,T_END-1.0,T_END-0.5))
m.C.RIGHT=R;m.C.LEFT=L
CF=int(os.environ.get('CF','15'));total=int(round(T_END*CF))
for f in range(total*i//n,total*(i+1)//n):
    t=f/CF
    if S1+0.6<t<CUP0-0.25:
        continue
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{m.W}" height="{m.H}">'+m.defs()+m.character_layer(t)+'</svg>'
    open(os.path.join(out,f'c{f:04d}.png'),'wb').write(subprocess.run(['rsvg-convert','-f','png'],input=svg.encode(),capture_output=True,check=True).stdout)
