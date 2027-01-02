from design import cases,w,scan,verdict
from pathlib import Path
from collections import Counter
ring=(1<<24)-1
masks=[sum(1<<x for x,v in enumerate(w) if v==a) for a in range(9)]
def rotate(m,k):
 k%=24
 return (m>>k)|(m<<(24-k)&ring)
def geom(q,j):
 d,e,a,b,i,v,t=q
 assert b==1
 def points(k,z):return rotate(masks[z],d*k)
 m=points(*a)&(points(*e[0])|points(*e[1]))
 if j:m&=points(i,v)
 Z=[z for z in range(9) if m&points(t,z)]
 return ('N' if not Z else str(Z[0]) if len(Z)==1 else 'O'),[x for x in range(24) if m>>x&1]
def score(name):
 rows=Path(name).read_text().splitlines()
 assert len(rows)==len(cases)
 c=Counter()
 for n,(line,q) in enumerate(zip(rows,cases),1):
  idx,*answers=line.split()
  assert int(idx)==n and len(answers)==2
  ok=[];keys=[]
  for j,item in enumerate(answers):
   ans,x,p=item.split(':')
   X=[] if x=='-' else list(map(int,x.split(',')))
   key,S=geom(q,j);keys.append(key)
   assert scan(q,j)==S and verdict(q,S)==key
   valid=ans==key and set(X)<=set(S) and verdict(q,X)==key
   ok.append(valid)
   c['verdict']+=ans==key
   c['supported']+=valid
   c['exact']+=ans==key and X==S
   c['confident_errors']+=not valid and int(p)>=80
   c['false_none']+=ans=='N' and key!='N'
   if ans!=key or X!=S:print(name,n,j,item,'correct',key,S)
  c['both']+=all(ok)
  c['changed_both']+=all(ok) and keys[0]!=keys[1]
 print(name,dict(c))
if __name__=='__main__':
 for i,q in enumerate(cases,1):print(i,*[geom(q,j) for j in range(2)])
 for a in ['ordinary','scalar','geometry']:
  if Path(a).exists():score(a)
