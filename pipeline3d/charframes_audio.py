import sys, os, subprocess, importlib.util
audio,out,i,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);T_END=float(sys.argv[5])
os.environ['WHATIF_AUDIO']=audio;sys.path.insert(0,'/home/user/whatif-videos/pipeline2d');os.makedirs(out,exist_ok=True)
spec=importlib.util.spec_from_file_location('v','/home/user/whatif-videos/pipeline2d/videos/2026-12-11_pagi.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
total=int(round(T_END*15))
for f in range(total*i//n,total*(i+1)//n):
    t=f/15;svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{m.W}" height="{m.H}">'+m.defs()+m.character_layer(t)+'</svg>'
    open(os.path.join(out,f'c{f:04d}.png'),'wb').write(subprocess.run(['rsvg-convert','-f','png'],input=svg.encode(),capture_output=True,check=True).stdout)
