from itertools import combinations_with_replacement
for m,expected in [(3,(10,10,10)),(9,(165,155,165)),(27,(3654,3051,3654))]:
 t=list(combinations_with_replacement(range(m),3))
 p=[tuple(sum(x**j for x in a) for j in (1,2,3)) for a in t]
 assert (len(t),len(set(x[:2] for x in p)),len(set(p)))==expected
for k in range(1,8):
 m=3**k
 assert all(3*(m//3)**j%m==0 for j in (1,2,3))
print("CB694 passed")
