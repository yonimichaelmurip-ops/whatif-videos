# usage: mk.py <slot_json> <audio> <out_timing.json>   slot_json: {"chunks":[[sec,"text [kw]"],...],"TM":x}
import sys, json, os, re, importlib.util, subprocess
cfg=json.load(open(sys.argv[1]));audio=sys.argv[2]
os.environ['WHATIF_AUDIO']=audio
sys.path.insert(0,'/home/user/whatif-videos/pipeline2d')
spec=importlib.util.spec_from_file_location('v','/home/user/whatif-videos/pipeline2d/videos/2026-12-11_pagi.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
ch=cfg['chunks'];times=m.align([re.sub(r'[\[\]]','',c[1]) for c in ch])
times=[list(x) for x in times]
L=[len(re.sub(r'\W','',c[1])) or 1 for c in ch]
for _ in range(3):
  for i in range(len(times)):
    a,b=times[i]
    if b-a<0.25:
      j=i+1 if i+1<len(times) else i-1;lo,hi=min(i,j),max(i,j)
      A=times[lo][0];B=max(times[hi][1],times[lo][1]);mid=A+(B-A)*L[lo]/(L[lo]+L[hi])
      times[lo]=[A,mid-0.05];times[hi]=[mid+0.05,B]
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',audio],capture_output=True,text=True).stdout)
T_END=round((dur+0.47)*15)/15
secs=sorted(set(c[0] for c in ch));ss=[0.0]+[times[next(j for j,c in enumerate(ch) if c[0]==k)][0]-0.25 for k in secs[1:]]
json.dump({'chunks':[c[1] for c in ch],'times':[[round(a,2),round(b,2)] for a,b in times],'sec_start':[round(x,2) for x in ss],'T_END':T_END,'TM':cfg['TM']},open(sys.argv[3],'w'),ensure_ascii=False)
for c,t in zip(ch,times):print(f'{t[0]:6.2f} {t[1]:6.2f} {c[0]} {c[1]}')
print(ss,T_END)
