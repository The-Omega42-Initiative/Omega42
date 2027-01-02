import json
from plan import plan
from itertools import product
from collections import Counter
def get(h,t,reset=False):
 a,b,u,c=h
 if reset:a,b=0,1
 for j in range(t):
  s=u if j<c else -u
  a,b=s*b%9,s*(a+b)%9
 return a
def encode(h,ts,e,target):
 return str(dict(c=h[3]//2,u=h[2],x=get(h,ts[4]))[target])+''.join(str(z%3) for z in ([get(h,t) for t in ts[:4]]+[get(h,e,True)]))
def passes(policy,word):
 f,G=policy
 o=G.get(word[ord(f)-64])
 if isinstance(o,str):return o==word[0]
 if not o:return False
 j=next(iter(o))
 return o[j].get(word[ord(j)-64])==word[0]
worlds=list(product(range(9),range(9),(1,2,4,5,7,8),(2,4,6,8,10)))
if __name__=="__main__":
 stats=Counter()
 for b in 'ab':
  for n,(S,t,e,target,y,*cols) in enumerate(json.load(open(b+'.json')),1):
   k,m=plan(y,*cols)
   if k=='N':continue
   f=next(iter(m)); G=m[f];policy=(f,G)
   assert all(passes(policy,encode(h,t,e,target)) for h in S)
   outside=[encode(h,t,e,target) for h in worlds if list(h) not in S]
   full=[''.join(c) for c in zip(*outside)]
   assert plan(*[a+z for a,z in zip([y]+cols,full)])[0]=='N'
   failures=sum(not passes(policy,w) for w in outside)
   print(b,n,k,f,failures,len(outside))
   stats['policies']+=1
   stats['failures']+=failures;stats['outside']+=len(outside)
 print(stats)
