"""Run with Python 3, path to extracted instruments and original/candidate."""
from itertools import product
import sys
sys.path.insert(0,sys.argv[1])
import omegacompletion_ext as x
mode=sys.argv[2]
assert mode in ('original','candidate')
constant=[lambda i:1]
def reference(r):
 def dist(a,b):return sum(i!=j for i,j in zip(a,b))
 C=[(v,)*5 for v in range(3)]
 # Preserve multiplicity of each law and alternative when counting.
 D=[tuple((v+i*s)%3 for i in range(5)) for v in range(3) for s in (1,2)]
 ok=bad=clean=0
 for y in product(range(3),repeat=5):
  allowed=min(dist(c,y) for c in C)<=r
  for d in D:
   if dist(d,y)<=r:
    ok+=int(allowed);bad+=int(not allowed);clean+=int(allowed and d==y)
 return ok,bad,clean
for r in range(3):
 expected=reference(r)
 try:t=x.wrong_acceptance(constant,list(range(5)),3,lambda i:i,r)
 except ValueError:
  assert r==2 and mode=='candidate'
  print('radius',r,'refused as unsupported, reference',expected);continue
 actual=t['accepted'],t['rejected'],t['accepted_clean']
 print('radius',r,'returned',actual,'reference',expected)
 assert (actual==expected)==(r<2)
 if r==2:assert mode=='original'
zero=x.plan(constant,[0],9,max_size=0)
print('zero budget',zero)
assert zero['minimum_observations']==(1 if mode=='original' else None)
assert x.plan(constant,[0],9,max_size=1)['minimum_observations']==1
if mode=='original':
 print('invalid negative allowance',x.plan([lambda i:0],[0],9,errors=-1))
else:
 for k in ('max_size','errors','radius'):
  for v in [-1,True,0.5]:
   try:
    if k=='radius':x.wrong_acceptance(constant,[0],3,lambda i:i,v)
    else:x.plan(constant,[0],9,**{k:v})
   except ValueError:continue
   raise AssertionError((k,v))
 print('invalid argument checks passed 9/9')
