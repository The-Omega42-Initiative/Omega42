"""Lay out a calibration round: mkcal.py ROUND SEED N LEVELS SESSIONS. Ordinary arm only. Every session gets two tasks per family."""
import json,sys,random,subprocess,os
rd,seed,N,lv,ns=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],int(sys.argv[5])
subprocess.check_call([sys.executable,'gen3.py',seed,N,'cal%s.json'%rd,lv],stdout=subprocess.DEVNULL); print(subprocess.check_output([sys.executable,'check3.py','cal%s.json'%rd]).decode())
T=json.load(open('cal%s.json'%rd)); R=random.Random(seed+'x'); fam={}
for t in T: fam.setdefault(t['family'],[]).append(t)
M=[]; S=[[] for _ in range(ns)]
for f,x in fam.items():
    R.shuffle(x); x.sort(key=lambda t:t['level'])
    for i,t in enumerate(x[:int(os.environ.get('PER','2'))*ns]): S[i%ns].append(t)   # spreads the levels
for x in S:
    R.shuffle(x); s='%08x'%R.getrandbits(32); d='/srv_trial/c/'+s; os.makedirs(d+'/material'); json.dump([dict(id='q%02d'%(i+1),question=t['question']) for i,t in enumerate(x)],open(d+'/questions.json','w'),indent=1,ensure_ascii=False)
    M.append(dict(session=s,items={'q%02d'%(i+1):t['id'] for i,t in enumerate(x)})); print(s,os.path.getsize(d+'/questions.json'),''.join(t['level'] for t in x))
json.dump(M,open('calmap%s.json'%rd,'w'),indent=1)
