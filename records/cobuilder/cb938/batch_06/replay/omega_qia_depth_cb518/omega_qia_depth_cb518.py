"""CB518 exact quantum Weyl observation census; no numerical matrix rank needed."""
import json
out=[]
for k in range(1,7):
 d=3**k;a,b=0,1; seen=set(); labels=set(); bases=set()
 while (a,b) not in seen:
  seen.add((a,b)); labels.update((i*a%d,i*b%d) for i in range(d)); bases.add(tuple(sorted((i*a%d,i*b%d) for i in range(d))))
  a,b=(2*a-b)%d,(-a+b)%d
 assert len(labels)==(d*d+1)//2
 assert len(bases)==2*3**(k-1)
 assert all((a,0) not in labels for a in range(1,d))
 assert all((0,b) in labels for b in range(d))
 other={(b,(a+b)%d) for a,b in labels}
 assert labels&other=={(0,0)} and len(labels|other)==d*d
 out.append(dict(depth=k,d=d,operator_dimension=d*d,period=len(seen),settings=len(bases),rank=len(labels),kernel=d*d-len(labels),horizontal_nonzero_visible=0))
print(json.dumps(out,indent=2))
