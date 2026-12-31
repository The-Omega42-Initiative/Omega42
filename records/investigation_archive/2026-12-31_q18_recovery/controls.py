"""Fresh controls. Run with --previews pointing to restored prototype directory."""
import hashlib,zipfile,tempfile,sys,random,argparse
from pathlib import Path
from unittest.mock import patch
p=argparse.ArgumentParser();p.add_argument('--previews',type=Path,required=True);src=p.parse_args().previews
for f in src.glob('PenTOME_05*.zip'):
 with zipfile.ZipFile(f) as z:
  h=hashlib.sha256(z.read('pentome.py')).hexdigest()
  assert h=='8647da5552ca9950826884dfe38b858330bbb49b14fc5d352314a3f91751ae4c'
  print(f.name,hashlib.sha256(f.read_bytes()).hexdigest(),h)
with tempfile.TemporaryDirectory() as tmp:
 with zipfile.ZipFile(next(src.glob('PenTOME_10*.zip'))) as z:
  for n in z.namelist():
   if n.endswith('.py'):Path(tmp,Path(n).name).write_bytes(z.read(n))
 sys.path.insert(0,tmp)
 import selection
 # Test control flow only. The original contracts are disjoint.
 for m in range(4):
  def plan(req):
   if req['task'] not in sorted(selection.OBJECTIVES['evolution'])[:m]:raise ValueError('not a candidate')
  with patch.object(selection,'plan',plan),patch.object(selection,'run',return_value='fixture') as dispatch:
   t=selection.execute_selected({'objective':'evolution','params':{}})
   assert t['status']==['NOT_APPLICABLE','SELECTED','AMBIGUOUS','AMBIGUOUS'][m] and dispatch.call_count==int(m==1)
   print('synthetic matches',m,t['status'],dispatch.call_count)
# Q4 independent finite controls. Unique, multiple and impossible.
def candidates(y,p,q,B,e):
 return [(b,(y-p*b+e)//q) for b in range(B+1) if (y-p*b+e)%q<=2*e]
from collections import Counter
counts=Counter()
for p,q in [(5,8),(8,13),(13,21),(21,34)]:
 for B in (0,3,q-1,q+1):
  for y in range(-q,q):
   for e in range((q+1)//2):
    obtained=candidates(y,p,q,B,e)
    direct=[(b,(y-p*b-j)//q) for b in range(B+1) for j in range(-e,e+1) if (y-p*b-j)%q==0]
    assert direct==obtained
    counts[min(2,len(direct))]+=1
print('Q4 counts zero,one,many', [counts[i] for i in range(3)])
# Q6, fresh explicit conventions. x[n+2]=a*x[n+1]+b*x[n]. Fit adjacent equations.
P=1000000007
def seq(a,b,u,v,n=80):
 x=[u,v]
 while len(x)<n:x.append((a*x[-1]+b*x[-2])%P)
 return x
def predict(x,hybrid):
 pool={(1,1),(3,P-1)} if hybrid else set()
 for u,v,w,z in zip(x,x[1:],x[2:],x[3:]):
  det=(v*v-u*w)%P
  if det:
   inv=pow(det,-1,P)
   pool.add(((v*w-u*z)*inv%P,(v*z-w*w)*inv%P))
 scores={c:sum((c[0]*v+c[1]*u-w)%P==0 for u,v,w in zip(x,x[1:],x[2:])) for c in pool}
 return {c for c in pool if scores[c]==max(scores.values())}
r=random.Random(42)
for rate in [0,1,5,10,20,30,40,50]:
 stats=[[0,0,0],[0,0,0]]
 for j in range(120):
  c=[(1,1),(3,P-1),(r.randrange(P),r.randrange(1,P))][j%3]
  x=seq(*c,r.randrange(P),r.randrange(P))
  for i in r.sample(range(80),round(80*rate/100)):x[i]=(x[i]+r.randrange(1,P))%P
  for h in (0,1):
   pred=predict(x,h)
   stats[h][0 if pred=={c} else 1 if len(pred)!=1 else 2]+=1
 print('Q6',rate,'baseline/hybrid correct,undecided,wrong',stats)
a=seq(1,1,2,5);b=seq(3,P-1,2,5)
x=a[:40]+b[40:]
assert predict(x,True)=={(1,1),(3,P-1)}
print('split witness',predict(x,True))
assert predict([0]*80,True)=={(1,1),(3,P-1)}
# All 80 ones support every a+b=1. Longer constant data cannot fix rank.
assert predict([1]*80,True)=={(1,1),(3,P-1)}
print('constant record: neither native candidate fits. Reject both despite tie.')
