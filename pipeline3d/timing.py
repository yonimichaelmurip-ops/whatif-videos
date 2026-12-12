import sys, json, importlib.util
sys.path.insert(0,'/home/user/whatif-videos/pipeline2d')
vp,out=sys.argv[1],sys.argv[2]
spec=importlib.util.spec_from_file_location('v',vp);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
json.dump({'chunks':[c[1] if isinstance(c,(tuple,list)) else c for c in m.CHUNKS],'times':[list(t) for t in m.TIMES],'sec_start':list(m.SEC_START),'T_END':m.T_END,'TM':m.TM},open(out,'w'),ensure_ascii=False)
for c,t in zip(m.CHUNKS,m.TIMES):print(t,c)
print(m.SEC_START,m.TM,m.T_END)
