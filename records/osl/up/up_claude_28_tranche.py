#!/usr/bin/env python3
"""up_claude_28_tranche.py -- CB-103: F-23 narrowed after ChatGPT's reproduction (ΩCAP XX).

  H1  ChatGPT's counterexample reproduced: h(n) = [n = 1]/9 reads the norm of the mismatch, yet no orbit triple
      forces curvature (729 of 729 gaps zero), so "norm-sensitive" is not sufficient; h(n) = n/9 gives 96.
  H2  census of all binary costs h = 1/2 on A, A a nonempty subset of the mismatch norms that occur
      {0,1,2,4,5,7,8} (127 sets): 86 force curvature. Sufficient: A contains exactly two of {1,4,7} or exactly two
      of {2,5,8} (78 sets, all forcing). The other 8 forcing sets contain 0 and a whole class {1,4,7} or {2,5,8}.
      No single norm value forces; the minimal forcing sets are the six pairs inside a class.
Usage: python3 up_claude_28_tranche.py
"""
import itertools
S=[(a,b) for a in range(9) for b in range(9)]
N=lambda v:(v[0]**2+v[0]*v[1]-v[1]**2)%9
act=lambda X,v:((X[0][0]*v[0]+X[0][1]*v[1])%9,(X[1][0]*v[0]+X[1][1]*v[1])%9)
mm=lambda X,Y:tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(2))%9 for j in range(2)) for i in range(2))
GL=[((a,b),(c,d)) for a,b,c,d in itertools.product(range(9),repeat=4) if (a*d-b*c)%3]
G=[X for X in GL if all(N(act(X,v))==N(v) for v in S)]
I=((1,0),(0,1)); inv={X:next(Y for Y in G if mm(X,Y)==I) for X in G}
idx={X:i for i,X in enumerate(G)}
orbits=[];seen=set()
for v in S:
    if v in seen: continue
    o={act(X,v) for X in G}; seen|=o; orbits.append(sorted(o))
reps=[o[0] for o in orbits]
# precompute, for each ordered pair of orbit reps and each U, the (match, normvalue) of mismatch
info={}
for i in range(9):
    for j in range(9):
        info[(i,j)]=[(act(U,reps[i])==reps[j], N(((act(U,reps[i])[0]-reps[j][0])%9,(act(U,reps[i])[1]-reps[j][1])%9))) for U in G]
comp=[[idx[inv[mm(b,a)]] for b in G] for a in G]
def census(h):
    forced=0
    for i,j,k in itertools.product(range(9),repeat=3):
        c=[[0 if m else 1+h[n] for m,n in info[p]] for p in ((i,j),(j,k),(k,i))]
        free=min(c[0])+min(c[1])+min(c[2])
        flat=min(c[0][a]+c[1][b]+c[2][comp[a][b]] for a in range(24) for b in range(24))
        if flat-free>1e-9: forced+=1
    return forced

R = []


def rec(label, cond):
    R.append(bool(cond)); print(f"  [{'PASS' if cond else 'FAIL'}] {label}")


def main():
    print('H1. ChatGPT counterexample')
    a, b = census({n: n / 9 for n in range(9)}), census({n: (1 / 9 if n == 1 else 0) for n in range(9)})
    rec(f'h = n/9 forces in {a} triples; h = [n = 1]/9 forces in {b}', a == 96 and b == 0)
    print('H2. Binary costs h = 1/2 on A')
    vals = sorted(set(n for p in info for m, n in info[p] if not m))
    res = {A: census({n: (0.5 if n in A else 0) for n in range(9)}) for r in range(1, len(vals) + 1) for A in itertools.combinations(vals, r)}
    U1, U2 = {1, 4, 7}, {2, 5, 8}
    split = lambda A: len(set(A) & U1) == 2 or len(set(A) & U2) == 2
    forcing = [A for A, f in res.items() if f]
    extra = sorted(A for A in forcing if not split(A))
    minimal = sorted(A for A in forcing if not any(set(B) < set(A) for B in forcing))
    print(f"    mismatch norms {vals}; forcing {len(forcing)} of {len(res)}; minimal {minimal}; extra {extra}")
    rec('86 of 127 binary costs force curvature', len(forcing) == 86 and len(res) == 127)
    rec('sufficient: splitting a class {1,4,7} or {2,5,8} (exactly two in A) always forces (78 sets)',
        all(res[A] > 0 for A in res if split(A)) and sum(1 for A in res if split(A)) == 78)
    rec('the 8 other forcing sets each contain 0 and a whole class', len(extra) == 8 and all(0 in A and (U1 <= set(A) or U2 <= set(A)) for A in extra))
    rec('no single norm value forces; minimal forcing sets are the six in-class pairs',
        minimal == [(1, 4), (1, 7), (2, 5), (2, 8), (4, 7), (5, 8)])
    print(f"\nRESULT: {sum(R)} of {len(R)} PASS")


if __name__ == '__main__':
    main()
