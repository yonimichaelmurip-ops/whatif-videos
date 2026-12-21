# word-level alignment: sentence ends -> pauses (rate-consistency DP), then commas inside, then syllable-proportional speech time
import sys,re,json,subprocess,math
audio,txtf,out=sys.argv[1],sys.argv[2],sys.argv[3]
SPOK={'1969':'seribu sembilan ratus enam puluh sembilan','2023':'dua ribu dua puluh tiga','2017':'dua ribu tujuh belas','Doomsday':'dumsdei','Avengers:':'avenjers','12':'dua belas','NASA':'nasa','WHAT':'wat','IF!':'if','Ant-Man':'enmen','Doomsday:':'dumsdei','Lichtenberg':'lihtenberg','Thor':'tor','Dune':'dyun','Arrakis':'arakis','Part':'part','Three':'tri','Gippsland':'gipslen','Everest':'everes','ShoemakerLevy':'sumeker levi','Your':'yor','Name':'nem','5':'lima','cm':'senti meter','anime':'anime'}
def syl(w):
    w0=re.sub(r'[^\w!]','',w); s=SPOK.get(w0) or SPOK.get(w) or w0
    return max(1,len(re.findall(r'(ai|au|oi|[aiueoé])',s.lower())))
words=open(txtf).read().split();S=[syl(w) for w in words]
log=subprocess.run(['ffmpeg','-hide_banner','-i',audio,'-af','silencedetect=n=-38dB:d=0.11','-f','null','-'],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',log)];en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',log)]
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',audio],capture_output=True,text=True).stdout)
sil=list(zip(st,en+[dur]*(len(st)-len(en))))
head=sil[0][1] if sil and sil[0][0]<0.05 else 0.0
tail=sil[-1][0] if sil and sil[-1][1]>=dur-0.05 else dur
G=[g for g in sil if g[0]>head+0.05 and g[1]<tail-0.05]
# merge gaps separated by <0.12s of sound
M=[]
for g in G:
    if M and g[0]-M[-1][1]<0.12:M[-1]=(M[-1][0],g[1])
    else:M.append(g)
G=M
speech=lambda a,b:(b-a)-sum(max(0,min(g[1],b)-max(g[0],a)) for g in G)
r0=sum(S)/speech(head,tail)
RW=20
def assign(i0,i1,a,b,brks,unused_pen):
    """words i0..i1-1 span [a,b]; brks = word idx after which a break may sit. returns {brk:gap}"""
    cand=[g for g in G if g[0]>a+0.05 and g[1]<b-0.05]
    # DP over segments: state = (k breaks consumed, last boundary gap index or None-> proportional)
    units=[];prev=i0
    for k in brks+[i1-1]:units.append(sum(S[prev:k+1]));prev=k+1
    nb=len(brks);best={};best[(0,-1)]=(0.0,None)
    # positions: boundary k is either a gap index j (monotone) or 'free'
    import functools
    @functools.lru_cache(None)
    def f(k,j,tstart):
        # k = index of unit to start, j = last used gap idx, tstart=time of unit start
        if k==nb:
            used=0;cost=RW*(math.log(max(speech(tstart,b),0.05)/ (units[k]/r0)))**2+sum(unused_pen*(cand[q][1]-cand[q][0])**2 for q in range(j+1,len(cand)))
            return cost,()
        res=(1e9,())
        # option: break k at gap jj>j
        for jj in range(j+1,len(cand)):
            g=cand[jj];dt=speech(tstart,g[0])
            if dt<=0.05:continue
            c=RW*(math.log(dt/(units[k]/r0)))**2
            if c>3*RW:continue
            # gaps skipped between j and jj are unused (inside this unit)
            c+=sum(unused_pen*(cand[q][1]-cand[q][0])**2 for q in range(j+1,jj))
            c2,rest=f(k+1,jj,g[1])
            if c+c2<res[0]:res=(c+c2,((brks[k],g),)+rest)
        # option: break k not at a pause -> merge unit k with k+1 handled by proportional (cost small constant)
        if unused_pen<5:
            # treat as merged: pretend unit k+1 starts now with merged syllables
            units_k=units[k];units[k+1]+=units_k;c2,rest=f(k+1,j,tstart);units[k+1]-=units_k
            if 0.4+c2<res[0]:res=(0.4+c2,rest)
        return res
    c,pairs=f(0,-1,a);return dict(pairs)
sent=[i for i,w in enumerate(words[:-1]) if re.search(r'[.?!]$',w)]
A=assign(0,len(words),head,tail,sent,40.0)
anch=[(-1,(head,head))]+sorted(A.items())+[(len(words)-1,(tail,tail))]
match=dict(A)
for (i0,g0),(i1,g1) in zip(anch,anch[1:]):
    commas=[i for i in range(i0+1,i1) if re.search(r'[,:;.?!]$',words[i])]
    if commas:match.update(assign(i0+1,i1+1,g0[1],g1[0],commas,0.5))
anch=[(-1,(head,head))]+sorted(match.items())+[(len(words)-1,(tail,tail))]
T=[None]*len(words)
def at(a,b,frac):
    gs=[g for g in G if g[0]>a+0.01 and g[1]<b-0.01];segs=[];t=a
    for g in gs:segs.append((t,g[0]));t=g[1]
    segs.append((t,b));need=frac*sum(y-x for x,y in segs)
    for x,y in segs:
        if need<=y-x+1e-9:return x+need
        need-=y-x
    return b
for (i0,g0),(i1,g1) in zip(anch,anch[1:]):
    a,b=g0[1],g1[0];ws=list(range(i0+1,i1+1));tot=sum(S[w] for w in ws);c=0
    for w in ws:
        t0=at(a,b,c/tot);c+=S[w];t1=at(a,b,c/tot);T[w]=(round(t0,3),round(t1,3))
json.dump({'words':words,'wt':T,'dur':dur,'gaps':G,'anchors':sorted(match)},open(out,'w'),ensure_ascii=False)
print('rate',round(r0,2))
for i,(w,t) in enumerate(zip(words,T)):print(f'{t[0]:6.2f}-{t[1]:6.2f} {w}'+('  <A' if i in match else ''))
