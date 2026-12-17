"""CB688 exact shear range."""
for n in (9,27,81):
 A=[[int(i==j) for j in range(n)] for i in range(n)]
 for j in range(n-1):
  A[j+1]=[(a+b)%9 for a,b in zip(A[j+1],A[j])]
 assert A[-1][0]==1
 assert max(abs(i-j) for i in range(n) for j in range(n) if A[i][j])==n-1
 print(n,n-1)
