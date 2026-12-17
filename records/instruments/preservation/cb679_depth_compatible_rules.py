"""CB679 finite orbit and lift counts."""
for k in range(1,6):
 m=3**k;p=4*3**(k-1)
 S={min(n,m-n) for n in range(m)}
 assert len(S)==(m+1)//2
 if k>1:
  assert all(len([j for j in range(p) if j%(p//3)==i])==3 for i in range(p//3))
  assert all((4*n*n%p)%(p//3)==4*(n%(m//3))**2%(p//3) for n in range(m))
 print(k,len(S))
assert 12**5==248832 and 3**14==4782969
