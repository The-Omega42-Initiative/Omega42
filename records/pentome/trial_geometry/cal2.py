import json,os,random,ring
rng=random.Random(777); T=[ring.make(rng,n,e,False,w,1,4) for (n,e),w in zip([(7,3),(9,5),(7,3),(9,5)],['OPEN','FIXED','NONE','OPEN'])]
for a in 'RS':
    d='/srv_trial/g/cal/X%s'%a; os.makedirs(d,exist_ok=True)
    json.dump({('rule' if a=='R' else 'rings'):ring.RULE if a=='R' else ring.HEAD,'questions':{'q%d'%(i+1):ring.text2(t,a!='R') for i,t in enumerate(T)}},open(d+'/questions.json','w'),indent=1)
    open(d+'/method.md','w').write(ring.METHOD[a]+'\n')
json.dump(T,open('cal2key.json','w')); print([(list(map(ring.pair,t['survivors'])),t['verdict']) for t in T]); print(open('/srv_trial/g/cal/XR/questions.json').read()[:1500])
