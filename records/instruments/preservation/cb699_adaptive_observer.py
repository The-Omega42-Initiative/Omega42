for m in (3,9,27):
 C=[(a,b,c) for a in range(m) for b in range(m) for c in range(m) if (a+b)%m==(b+c)%m==0]
 W=[(1,1,0),(0,1,1),(1,0,1),(1,1,1),(1,0,0)]
 assert len(C)==m
 assert [len({sum(a*b for a,b in zip(w,x))%m for x in C}) for w in W]==[1,1,m,m,m]
 print(m,len(C))
