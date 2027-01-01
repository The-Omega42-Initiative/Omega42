from itertools import combinations
U=(1,2,4,5,7,8)
def row(u,i):
 a,b=divmod(i,9)
 s=[]
 for _ in range(24):
  s.append(a);a,b=u*b%9,u*(a+b)%9
 return s
R={(u,i):row(u,i) for u in U for i in range(1,81)}
def runs(u,ts,prim):
 return {tuple(r[a]==r[b] for a,b in combinations(ts,2)) for (v,i),r in R.items() if u==v and (not prim or any(x%3 for x in divmod(i,9)))}
for prim,us in [(False,(1,8)),(True,U)]:
 for n in range(3,9):
  ok=False
  for last in range(n-1,24):
   for mid in combinations(range(1,last),n-2):
    ts=(0,)+mid+(last,)
    allp=set()
    for u in us:
     vals=runs(u,ts,prim)
     if allp & vals:break
     allp.update(vals)
    else:ok=True;break
   if ok:break
  if ok: print(prim,ts,flush=True);break
