import sys, os, subprocess, importlib.util
audio,out,i,n,T_END=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])
os.environ['WHATIF_AUDIO']=audio;sys.path.insert(0,'/home/user/whatif-videos/pipeline2d');os.makedirs(out,exist_ok=True)
spec=importlib.util.spec_from_file_location('v','/home/user/whatif-videos/pipeline2d/videos/2026-12-11_pagi.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
CUP0=39.45
m.CUP0=CUP0;m.C.CUP0=CUP0;m.C.WINK0=T_END-3.4
m.C.RIGHT=[('cup',CUP0,CUP0+0.75,CUP0+3.0,CUP0+3.5),('thumb',45.0,45.7,47.4,47.9),('thumb',T_END-3.6,T_END-2.9,T_END-0.95,T_END-0.45)]
m.C.LEFT=[('wave',0.25,0.95,2.0,2.5),('point',43.0,43.7,44.6,45.0),('point',49.85,50.55,T_END-1.0,T_END-0.5)]
total=int(round(T_END*15))
for f in range(total*i//n,total*(i+1)//n):
    t=f/15
    if 4.0<t<39.3: continue
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{m.W}" height="{m.H}">'+m.defs()+m.character_layer(t)+'</svg>'
    open(os.path.join(out,f'c{f:04d}.png'),'wb').write(subprocess.run(['rsvg-convert','-f','png'],input=svg.encode(),capture_output=True,check=True).stdout)
