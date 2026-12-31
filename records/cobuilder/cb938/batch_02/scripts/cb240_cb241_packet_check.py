# Independent reader of the CB-240 example packet: brute-force optimum, witness, and CB-241 sorted-key SHA-256 fingerprints.
import json, itertools, hashlib, sys
p=json.load(open(sys.argv[1])); m=p['model']
def E(a):
    s=0
    for f in m['factors']:
        sc=f['scope']; s+=f['values'][sum(a[v]*3**i for i,v in enumerate(sc))]
    return s
vals={a:E(a) for a in itertools.product(range(3),repeat=m['n'])}
best=min(vals.values()); arg=[list(a) for a,v in vals.items() if v==best]
print('brute optimum',best,'minimizers',arg,'packet energy',p['energy'],'witness',p['witness'],'witness energy',E(tuple(p['witness'])))
for alt in (lambda a,sc:sum(a[v]*3**(len(sc)-1-i) for i,v in enumerate(sc)),):
    s2=min(sum(f['values'][alt(a,f['scope'])] for f in m['factors']) for a in itertools.product(range(3),repeat=m['n']))
    print('optimum under big-endian index reading',s2)
can=lambda o: json.dumps(o,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()
print('sha256 model',hashlib.sha256(can(m)).hexdigest()); print('sha256 packet',hashlib.sha256(can(p)).hexdigest())
exp=json.load(open(sys.argv[2])); print('expected model equals packet model',exp==m or exp.get('model')==m)
