from navigator import *
from itertools import product
from collections import Counter
import json
def direct(seed,law):
 a,b=seed
 for s in law:
  a,b=s*b%9,s*(a+b)%9
  yield a
def oracle(law,err=-1,delta=1):
 calls=0
 def read(seed,t):
  nonlocal calls
  calls+=1
  return (list(direct(seed,law[:t]))[-1]+delta*(calls==err))%9
 return read
H=[tuple(u if i<c else 9-u for i in range(9)) for u in U for c in [2,4,6,8,10]]
counts=Counter();costs={k:Counter() for k in ['switch','units','protected']};examples={}
for seed,law in product(product(range(9),repeat=2),H):
 obs=tuple(direct(seed,law))
 fits=[h for h in H if tuple(direct(seed,h))==obs]
 simple=[h for h in fits if len(set(h))==1]
 if len(simple)==1:
  counts['constant correct' if simple[0]==law else 'constant wrong']+=1
  if simple[0]!=law and all(seed):examples.setdefault('false comfort',investigate(seed,obs,oracle(law)))
 else:counts['constant abstain']+=1
 if len(fits)==1:counts['passive unique']+=1
 for k in costs:
  scope='switch' if k=='switch' else 'units'
  r=investigate(seed,obs,oracle(law,1 if k=='protected' else -1),19,scope,int(k=='protected'))
  assert r['law']==law and r['switch_fits']==len(fits)
  costs[k][len(r['queries'])]+=1
  if k=='protected':continue
  p=investigate(seed,obs,scope=scope)
  if p['status']=='identified':
   assert p['law']==law
   counts[k+' identified without action']+=1
  else:
   x,y=p['rivals']
   assert x!=y and tuple(direct(seed,x))==tuple(direct(seed,y))==obs
   assert investigate(seed,obs,oracle(law),len(r['queries'])-1,scope)['status']=='budget exhausted'
print(counts)
for k,d in costs.items():print(k,sorted(d.items()),sum(i*v for i,v in d.items()))
print(examples)
# Every possible single substitution on every clean protected transcript.
tot=0
for seed,law in product(product(range(9),repeat=2),H):
 obs=tuple(direct(seed,law))
 h=sum(v%3==0 for v in obs)
 clean=investigate(seed,obs,oracle(law),19,'units',1)
 assert len(clean['queries'])==2*h and clean['law']==law
 for pos,delta in product(range(1,2*h+1),range(1,9)):
  r=investigate(seed,obs,oracle(law,pos,delta),19,'units',1)
  assert r['law']==law and len(r['queries'])<=2*h+1
  if pos==2*h:assert len(r['queries'])==2*h+1
  tot+=1
print('one substitution trials',tot)
# Every single transition replaced by each other unit in each constant law.
novel=Counter()
for seed,u,j,v in product(product(range(9),repeat=2),U,range(9),U):
 if v==u:continue
 law=tuple(v if i==j else u for i in range(9))
 if law in H:continue
 obs=tuple(direct(seed,law))
 r=investigate(seed,obs,oracle(law))
 assert r['law']==law and r['layers'][-1]=='other'
 narrow=investigate(seed,obs,oracle(law),scope='switch')
 novel[narrow['status']]+=1
 if narrow['status']=='identified':
  assert narrow['law']!=law
  if all(seed):examples.setdefault('outside family',dict(narrow=narrow,broad=r))
print('omitted laws',novel)
# Out-of-scope conditions, guards and non-reproducible experiments
assert investigate((0,0),(1,))['status']=='inconsistent'
assert investigate((0,0),(0,),lambda *_:0)['status']=='inconsistent'
replies=iter([1,2,3]);assert investigate((0,0),(0,),lambda *_:next(replies),3,faults=1)['status']=='inconsistent'
for invalid in [(),(9,),(-1,),('0',),(None,)]:
 try:investigate((0,0),invalid)
 except ValueError:continue
 raise AssertionError
examples['damaged']=investigate((1,6),examples['false comfort']['passive'],oracle(examples['false comfort']['law'],6),7,faults=1)
examples['no access']=investigate((1,6),examples['false comfort']['passive'])
examples['budget']=investigate((1,6),examples['false comfort']['passive'],oracle(examples['false comfort']['law']),2)
open('traces.json','w').write(json.dumps(examples,indent=1)+'\n')
