import json,os,random,ring
rng=random.Random(20270102)
L={'L1':(6,2,False),'L2':(7,3,True),'L3':(9,5,False)}
key={}
for lv,(n,e,two) in L.items():
    T=[ring.make(rng,n,e,two,w,1,4) for w in('FIXED','OPEN','NONE','OPEN')]; rng.shuffle(T)
    d='/srv_trial/g/cal/%s'%lv; os.makedirs(d,exist_ok=True); key[lv]=T
    json.dump(dict(rings=ring.HEAD,questions={'q%d'%(i+1):ring.text(t) for i,t in enumerate(T)}),open(d+'/questions.json','w'),indent=1)
json.dump(key,open('calkey.json','w'),indent=1)
print(ring.HEAD); print({k:[(t['survivors'],t['verdict']) for t in v] for k,v in key.items()}); print(ring.text(key['L2'][0]))
