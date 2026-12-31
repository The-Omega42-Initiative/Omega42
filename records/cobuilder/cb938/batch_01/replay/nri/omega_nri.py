import argparse,json,random,secrets

def step(x,m): return x[1],sum(x)%m
def norm(x): a,b=x;return a*a+a*b-b*b
def answer(c):
 m=c['modulus']; x=tuple(c['state']); n=c['steps']; initial=norm(x)%m
 for _ in range(n): x=step(x,m)
 return {'state':list(x),'norm':norm(x)%m,'expected_norm':((-1)**n*initial)%m}
def challenge(seed):
 r=random.Random(seed);m=3**r.randint(2,5);return {'modulus':m,'state':[r.randrange(m),r.randrange(m)],'steps':r.randrange(1,8*m//3+1)}
def verify(c,a):
 expected=answer(c);return {k:a.get(k)==v for k,v in expected.items()}
def selftest():
 for seed in range(1000):
  c=challenge(seed);a=answer(c);m=c['modulus'];x,y=c['state'];u,v=1,0;w,z=0,1
  for _ in range(c['steps']):u,v,w,z=v,(u+v)%m,z,(w+z)%m
  if a['state']!=[(u*x+w*y)%m,(v*x+z*y)%m] or a['norm']!=a['expected_norm'] or not all(verify(c,a).values()):raise RuntimeError(seed)
  bad=dict(a,state=[(a['state'][0]+1)%m,a['state'][1]])
  if verify(c,bad)['state']:raise RuntimeError('false acceptance')
 print('PASS: 1000 challenges, independent matrix calculation, norm and corrupted-answer rejection')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('mode',choices=['challenge','verify','selftest']);p.add_argument('--seed',type=int);p.add_argument('--challenge');p.add_argument('--answer');a=p.parse_args()
 if a.mode=='selftest':selftest()
 elif a.mode=='challenge':print(json.dumps(challenge(a.seed if a.seed is not None else secrets.randbits(64))))
 else:
  result=verify(json.loads(a.challenge),json.loads(a.answer));print(json.dumps(result));raise SystemExit(0 if all(result.values()) else 1)
