# Teaser 20 Des (satu orang kendalikan fisika): sections + karaoke groups from wordalign output
import json,re,sys
A=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/fx/wtT.json'));W=A['words'];T=A['wt']
KW={'kendali','penuh','fisika?','Gravitasi,','waktu,','siang','malam,','tunduk','berhenti','berputar','mendadak,','khatulistiwa','terlempar','seribu','enam','ratus','rusak','duluan?','waktu?','episode','berikutnya.'}
first=lambda w,start=0:next(i for i in range(start,len(W)) if W[i].startswith(w))
i1=first('Gravitasi');i2=first('Satu');iC=first('Jadi')
secw=[0,i1,i2,iC]
groups=[];cur=[]
for i,w in enumerate(W):
    cur.append(i);n=len(' '.join(W[j] for j in cur));nxt=W[i+1] if i+1<len(W) else ''
    if re.search(r'[,.?!]$',w) or n>=12 or i+1 in secw or (nxt and n+len(nxt)>17):groups.append(cur);cur=[]
if cur:groups.append(cur)
G=[]
for k,g in enumerate(groups):
    t0=T[g[0]][0];t1=T[g[-1]][1];nx=T[groups[k+1][0]][0] if k+1<len(groups) else t1+0.4
    G.append({'t0':round(t0,3),'t1':round(min(nx-0.02,t1+0.45),3),'w':[{'w':W[j],'k':W[j] in KW,'t':T[j][0]} for j in g]})
ss=[0.0]+[round(T[i][0]-0.22,2) for i in secw[1:]]
TE=round((A['dur']+0.45)*30)/30
json.dump({'groups':G,'sec_start':ss,'T_END':TE,'TM':0},open('/tmp/fx/web/timing_teaser.json','w'),ensure_ascii=False)
print(ss,TE,len(G))
