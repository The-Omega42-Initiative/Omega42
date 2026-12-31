import sys,itertools as it
sys.path.insert(0,'research/runtime/pentome/instruments')
import omegacompletion_ext as x
b=[lambda i:1]
for m,n in it.product(range(2,5),range(1,6)):
 for r in range(n+2):
  a=z=c=0
  for w in it.product(range(m),repeat=n):
   ok=max(w.count(t) for t in range(m))>=n-r
   for v,s in it.product(range(m),range(1,m)):
    d=sum(t!=(v+i*s)%m for i,t in enumerate(w))
    if d<=r:
     a+=ok;z+=1;c+=ok and not d
  h=x.wrong_acceptance(b,list(range(n)),m,lambda i:i,r)
  assert (a,z-a,c,a/z)==tuple(h[k] for k in ['accepted','rejected','accepted_clean','rate'])
  if (m,n,r)==(3,5,2):print(h)
assert x.plan(b,[0],3,max_size=0)['minimum_observations'] is None
for bad in [-1,True,1.5]:
 for f in [lambda:x.plan(b,[0],3,errors=bad),lambda:x.plan(b,[0],3,max_size=bad),lambda:x.wrong_acceptance(b,[0],3,lambda i:i,bad)]:
  try:f()
  except ValueError:continue
  raise AssertionError
print('pass')
