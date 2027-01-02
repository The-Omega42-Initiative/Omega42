import json
K=json.load(open('keys.json'))
for i,(kind,U,C,e,R,q) in enumerate(json.load(open('inputs.json')),1):
 B=[]
 for u in U:
  for c in C:
   s=[u if t<c else -u for t in range(10)]
   for a in range(9):
    for x1 in range(9):
     b=x1*pow(u,-1,9)%9
     x=[a,x1]
     for t in range(1,9):x.append(s[t]*(x[t]+s[t-1]*x[t-1])%9)
     errs=[sum(int(z)!=x[t] for t,z in enumerate(row) if z.isdigit()) for row in R]
     if (sorted(errs)[1]==0 if kind=='T' else errs[0]<=e):
      B.append(dict(a=a,b=b,u=u,c=c)[q] if len(q)==1 else x[int(q[1])])
 assert [len(B),'NONE' if not B else str(B[0]) if len(set(B))==1 else 'OPEN']==K[f'Q{i:02}']
assert i==len(K)==90;print('90 verified')
