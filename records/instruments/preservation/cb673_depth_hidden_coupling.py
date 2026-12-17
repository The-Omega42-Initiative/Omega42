"""CB673 ChatGPT; python3 cb673_depth_hidden_coupling.py"""
for k in (1,2,3):
 m=3**k
 U=[(a,b) for a in range(m) for b in range(m) if (a*a+a*b-b*b)%m==1]
 V=[(a,b) for a,b in U if a%3==1 and b%3==0]
 assert len(V)==3**(k-1)
 assert len(V)**2-len(V)==3**(2*k-2)-3**(k-1)
 if k==2:
  inv=pow(2,-1,m)
  Q={tuple((inv*(a-b))%m for a,b in zip(u,v)) for u in U for v in U if u!=v}
  assert len(U)==12 and len(Q)==52
  W=[(a,b) for a,b in U if (a*a+b*b)%m==1 and (2*a*b+b*b)%m==0]
  assert len(W)==2 and len(set(W)&set(V))==1
  print(len(U)**2,len(U)**2-len(U),len(Q),len(V)**2,len(V)**2-len(V),len(W)**2)
