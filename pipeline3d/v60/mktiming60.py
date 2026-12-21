# mktiming60.py WT.json OUT.json "Sec1Word,Sec2Word,...,CTAWord" "kw1,kw2,..."  (section starts searched in order)
import json,re,sys
A=json.load(open(sys.argv[1]));W=A['words'];T=A['wt'];out=sys.argv[2];SEC=sys.argv[3].split(',');KW=set(sys.argv[4].split(',')) if len(sys.argv)>4 else set()
def first(w,start=0):return next(i for i in range(start,len(W)) if W[i].startswith(w))
secw=[0];
for s in SEC:secw.append(first(s[:-2],secw[-1]+1)+1 if s.endswith('+1') else first(s,secw[-1]+1))
groups=[];cur=[]
for i,w in enumerate(W):
    cur.append(i);n=len(' '.join(W[j] for j in cur));nxt=W[i+1] if i+1<len(W) else ''
    if re.search(r'[,.?!]$',w) or n>=12 or i+1 in secw or (nxt and n+len(nxt)>17):groups.append(cur);cur=[]
if cur:groups.append(cur)
G=[]
for k,g in enumerate(groups):
    t0=T[g[0]][0];t1=T[g[-1]][1];nx=T[groups[k+1][0]][0] if k+1<len(groups) else t1+0.4
    G.append({'t0':round(t0,3),'t1':round(min(nx-0.02,t1+0.45),3),'w':[{'w':W[j],'k':W[j].strip(',.?!:') in KW or W[j] in KW,'t':T[j][0]} for j in g]})
ss=[0.0]+[round(T[i][0]-0.22,2) for i in secw[1:]]
TE=round((A['dur']+0.45)*60)/60
json.dump({'groups':G,'sec_start':ss,'T_END':TE,'TM':0},open(out,'w'),ensure_ascii=False)
print(ss,TE,len(G))
