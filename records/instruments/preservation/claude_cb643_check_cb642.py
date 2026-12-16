"""Claude independent check of CB-642: all-budget redundancy theorem and square+orientation synergy (own code)."""
import itertools
M=9; S=[(a,b) for a in range(M) for b in range(M)]
U=[u for u in range(M) if u%3]
def direction(x):
    a,b=x
    if a%3 or b%3: return ('p',min(((u*a)%M,(u*b)%M) for u in U))
    if x==(0,0): return 'zero'
    return ('v1',min(((u*a//3)%3,(u*b//3)%3) for u in (1,2)))
def sq(x,h=0):
    a,b=(x[0]+h)%M,x[1]; return ((a*a+b*b)%M,(2*a*b+b*b)%M)
CH=[lambda x:x[0],lambda x:x[1],lambda x:(x[0]+x[1])%M,lambda x:(x[0]+2*x[1])%M,direction,
    lambda x:(x[0]*x[0]+x[0]*x[1]-x[1]*x[1])%M,
    lambda x:(x[0]%3 or x[1]%3), sq, lambda x:sq(x,1)]
pairs=list(itertools.combinations(S,2))
pat={}
for x,y in pairs:
    k=tuple(int(c(x)!=c(y)) for c in CH); pat[k]=pat.get(k,0)+1
P=list(pat)
best={}
for n in range(1,11):
    b=0
    for comb in itertools.combinations_with_replacement(range(9),n):
        cnt=[comb.count(i) for i in range(9)]
        d=min(sum(c*s for c,s in zip(cnt,p)) for p in P)
        if d>b: b=d
    best[n]=b
assert all(best[n]==3*n//4 for n in best), best
# certificate pairs from the record
cert=[((0,3),(0,6)),((2,0),(2,3)),((2,0),(5,0)),((2,0),(5,3)),((2,0),(5,6)),((3,0),(6,0)),((3,3),(6,6)),((3,6),(6,3))]
counts=[sum(int(c(x)!=c(y)) for x,y in cert) for c in CH]
assert counts==[6,6,6,6,3,3,0,4,4], counts
# synergy: primitive states, square + orientation identifies; each alone does not
prim=[x for x in S if x[0]%3 or x[1]%3]
f=lambda x:(sq(x),x[0]%3 or x[1]%3)
assert len({f(x) for x in prim})==72 and len({sq(x) for x in prim})==36 and len({(x[0]%3 or x[1]%3) for x in prim})==2
print('CB-642 confirmed: D*(n)=floor(3n/4) for n=1..10 over all multisets of the nine channels;',
      'certificate counts',counts,'(sum 38 <= 6 per unit -> all-budget bound); square+orientation identifies all 72 primitive states')
