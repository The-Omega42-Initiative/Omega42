"""bank.py SEED : 8 sets of six ring questions, three arms (R rule in symbols, S rings and a scanning instruction, G rings and a turning instruction)."""
import json,os,random,sys,hashlib,ring
rng=random.Random(sys.argv[1]); out='/srv_trial/g/t'; M=[]; K=[]
for s in range(8):
    w=['OPEN','OPEN','FIXED','FIXED','NONE','OPEN' if s%2 else 'FIXED']; rng.shuffle(w)
    T=[ring.make(rng,*(((7,3) if i%2 else (9,5))),False,x,1,4) for i,x in enumerate(w)]
    K.append([dict(t,starts=[ring.pair(x) for x in t['survivors']]) for t in T])
    for a in 'RSG':
        i=rng.randbytes(4).hex(); d='%s/%s'%(out,i); os.makedirs(d); M.append(dict(session=i,arm=a,set=s))
        json.dump({('rule' if a=='R' else 'rings'):ring.RULE if a=='R' else ring.HEAD,'questions':{'q%d'%(j+1):ring.text2(t,a!='R') for j,t in enumerate(T)}},open(d+'/questions.json','w'),indent=1)
        open(d+'/method.md','w').write(ring.METHOD[a]+'\n')
# order: sets in turn, the three arms of a set next to each other in random order
o=[]
for s in range(8): x=[m['session'] for m in M if m['set']==s]; rng.shuffle(x); o+=x
json.dump(K,open('key.json','w'),indent=1); json.dump(M,open('map.json','w'),indent=1); open('order.txt','w').write('\n'.join(o)+'\n')
for f in('key.json','map.json'): print(hashlib.sha256(open(f,'rb').read()).hexdigest(),f)
