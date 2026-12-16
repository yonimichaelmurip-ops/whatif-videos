import json,re
A=json.load(open('/tmp/fx/wt16s.json'));W=A['words'];T=A['wt']
KW={'kosong?','NASA','1969,','Apollo','12','hampir','satu','jam.','lonceng.','berongga','jarang','dibahas.','kering','retakan,','gong','gamelan.','2023','inti','padat,','besi.','tidak','kosong,','misteri.','curiga?'}
KW2={('bulan',38),}  # optional
# sections by word index of first word
first=lambda w,start=0:next(i for i in range(start,len(W)) if W[i].startswith(w))
iS1=first('Tahun');iS2=first('Sejak');iS3=first('Batuan');iS4=first('Bukti');iC=first('Kamu',iS4)
secw=[0,iS1,iS2,iS3,iS4,iC]
# caption groups: break at punctuation or when > 14 chars
groups=[];cur=[]
for i,w in enumerate(W):
    cur.append(i);n=len(' '.join(W[j] for j in cur))
    nxt=W[i+1] if i+1<len(W) else ''
    if (re.search(r'[,.?!]$',w) or n>=12 or i+1 in secw or (nxt and n+len(nxt)>17)) and nxt!='IF!':groups.append(cur);cur=[]
if cur:groups.append(cur)
G=[]
for k,g in enumerate(groups):
    t0=T[g[0]][0];t1=T[g[-1]][1]
    nx=T[groups[k+1][0]][0] if k+1<len(groups) else t1+0.4
    G.append({'t0':round(t0,3),'t1':round(min(nx-0.02,t1+0.45),3),'w':[{'w':W[j],'k':W[j] in KW or (W[j]=='bulan' and W[j+1] in('padat,',)) ,'t':T[j][0]} for j in g]})
ss=[0.0]+[round(T[i][0]-0.22,2) for i in secw[1:]]
TE=round((A['dur']+0.45)*30)/30
json.dump({'groups':G,'sec_start':ss,'T_END':TE,'TM':0,'chunks':[' '.join(x['w'] for x in g['w']) for g in G],'times':[[g['t0'],g['t1']] for g in G],'wt':T,'words':W},open('/tmp/fx/web/timing_16siang.json','w'),ensure_ascii=False)
print(ss,TE,len(G))
for g in G:print(g['t0'],g['t1'],' '.join(('*' if x['k'] else '')+x['w'] for x in g['w']))
