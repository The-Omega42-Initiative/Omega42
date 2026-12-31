"""CB-938 batch 11: independent checks for ΩNATIVE V-XI (written from the record statements)."""
from itertools import product
from math import comb, ceil
# V: G(a,b)=(b,a+b+ab) mod 9 vs A
n=9; fails=[(a,b) for a in range(n) for b in range(n) if (a*b)%n]
print('V failures', len(fails), 'first', min(fails, key=lambda t:(t[0]+t[1]*0, t)) if fails else None, 'sorted-first', sorted(fails)[0])
# commuting linear maps mod 9
A=((0,1),(1,1))
def mm(X,Y,m): return tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(2))%m for j in range(2)) for i in range(2))
cnt=sum(1 for e in product(range(9),repeat=4) if mm(((e[0],e[1]),(e[2],e[3])),A,9)==mm(A,((e[0],e[1]),(e[2],e[3])),9))
print('V commuting linear maps mod 9', cnt, '| linear maps mod 9', 9**4, '| affine mod 3', 3**6)
# affine commuting: t=At with A-I invertible -> t=0
print('V t=At solutions mod 27', sum(1 for t in product(range(27),repeat=2) if (t[1]%27,(t[0]+t[1])%27)==t))
# VI: G=(b,a+b+a(a-1)b) mod 9
f2=[(a,b) for a in range(9) for b in range(9) if (a*(a-1)*b)%9]
print('VI failures', len(f2), 'first(row-major by a)', sorted(f2)[0], 'correction vectors', 9+81+729)
# VII: Newton coefficients of x^3-x
def newton(vals,m):
    c=[];v=list(vals)
    while v: c.append(v[0]%m); v=[(v[i+1]-v[i])%m for i in range(len(v)-1)]
    return c
for m in (3,9,27): print('VII x^3-x Newton coeffs mod',m, newton([x**3-x for x in range(m)],m)[:5])
# fixtures q a(a-1)b: Newton degree
def deg(n,q):
    grid=[[ (a+b+q*a*(a-1)*b)%n for b in range(n)] for a in range(n)]
    rows=[newton(r,n) for r in grid]; cols=[newton([rows[a][j] for a in range(n)],n) for j in range(n)]
    return max([i+j for j in range(n) for i in range(n) if cols[j][i]] or [0])
print('VII degrees', {n: sorted(set(deg(n,q) for q in range(1,n))) + ['q0:%d'%deg(n,0)] for n in (3,9,27)}, 'fixtures', 3+9+27)
print('VIII queries', 3*9+9*81+27*729)
print('IX cut positions', sum(n*n+1 for n in (3,9,27)))
print('XI', all(max(len(range(w,9**k,m)) for w in range(m))==ceil(9**k/m) for k in range(1,5) for m in (1,2,3,6,9,27)), 'configs', 4*6)
# X: set-union merge on 16 subsets of four events
S=[frozenset(i for i in range(4) if s>>i&1) for s in range(16)]
print('X ACI on 4096 triples', all((a|b)|c==a|(b|c) and a|b==b|a and a|a==a for a in S for b in S for c in S), len(S)**3)
