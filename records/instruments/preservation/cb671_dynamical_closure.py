"""CB671 ChatGPT; run python3 cb671_dynamical_closure.py."""
q=3
n=q**3
p=[complex(i%5-2,(7*i)%11-5) for i in range(n)]
def ix(x,y,z): return (x%q)*q*q+(y%q)*q+z%q
L=[6*v for v in p]
div=[0]*n
edges=0
for x in range(q):
 for y in range(q):
  for z in range(q):
   a=ix(x,y,z)
   for k in range(3):
    v=[x,y,z];v[k]+=1;b=ix(*v)
    J=int(2*(p[a].conjugate()*p[b]).imag)
    div[a]+=J;div[b]-=J
    L[a]-=p[b];L[b]-=p[a];edges+=1
dr=[int(2*(v.conjugate()*w).imag) for v,w in zip(p,L)]
assert edges==81 and sum(dr)==0 and all(a==-b for a,b in zip(dr,div))
assert sum(v!=0 for v in dr)==26
print(n,edges,26,0,sum(dr))
