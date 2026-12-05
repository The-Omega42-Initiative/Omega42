from itertools import product
from collections import Counter
W=list(product(range(9),repeat=2)); T=lambda x:(x[1],sum(x)%9)
remaining=set(W); cycles=[]
while remaining:
 x=min(remaining); c=[]; y=x
 while y not in c:
  c.append(y);remaining.remove(y);y=T(y)
 cycles.append(c)
assert Counter(map(len,cycles))=={24:3,8:1,1:1}
# Any additive map to exponent-three target kills 3W.
threeW={(3*a%9,3*b%9) for a,b in W}
assert len(threeW)==9
# Uniform 3-to-1 equivariant quotient: fixed target fibers must be unions of source cycles.
lengths=[len(c) for c in cycles]
assert not any(sum(l for l,b in zip(lengths,bits) if b)==3 for bits in product(range(2),repeat=len(lengths)))
# A nonuniform equivariant quotient exists: one 24-cycle, one 2-cycle, one fixed point.
# Source 24 cycles map bijectively to same 24-cycle, 8-cycle maps mod 2.
f={}
for c in cycles:
 for j,x in enumerate(c): f[x]=j if len(c)==24 else 24+j%2 if len(c)==8 else 26
P=lambda j:(j+1)%24 if j<24 else 49-j if j<26 else 26
assert len(set(f.values()))==27
assert all(f[T(x)]==P(f[x]) for x in W)
print('PASS',lengths,'uniform quotient impossible; nonuniform quotient fiber sizes',dict(Counter(Counter(f.values()).values())))
