"""Native mod-3 polar pairing sign connection on projective rays.
Chosen graph, normalization and faces; no physical curvature inference.
"""
from itertools import product, combinations
from collections import Counter


def need(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def B(x,y):
    a,b=x; c,d=y
    return (2*a*c+a*d+b*c-2*b*d)%3


def A(x):
    a,b=x
    return b,(a+b)%3


def rep(x):
    return min(x,tuple(-v%3 for v in x))


def sign(x,y):
    v=B(x,y)
    if not v: raise ValueError('orthogonal pair')
    return 1 if v==1 else -1


def loop(rs):
    p=1
    for a,b in zip(rs,rs[1:]+rs[:1]):p*=sign(a,b)
    return p


def main():
    R=sorted({rep(x) for x in product(range(3),repeat=2) if x!=(0,0)})
    E=[(x,y) for x,y in combinations(R,2) if B(x,y)]
    degree=Counter(v for e in E for v in e)
    need(len(R)==len(E)==4 and set(degree.values())=={2},'not C4')
    C=[R[0]]
    while len(C)<4:
        C.append(next(y for y in R if y not in C and B(C[-1],y)))
    need(B(C[-1],C[0])!=0 and loop(C)==-1,'negative loop')
    for signs in product((1,-1),repeat=4):
        c=[tuple(s*a%3 for a in x) for x,s in zip(C,signs)]
        need(loop(c)==-1,'gauge invariance')
    X=list(product(range(3),repeat=2))
    need(all(B(A(x),A(y))==-B(x,y)%3 for x in X for y in X),'covariance')
    need(loop([A(x) for x in C])==-1,'law covariance')
    # Any vertex-sign-only transport is flat. A graph without an attached face
    # has holonomy, not a local curvature assignment.
    for s in product((1,-1),repeat=4):
        p=1
        for i in range(4): p*=s[i]*s[(i+1)%4]
        need(p==1,'pure gauge')
    print('rays',C,'edge signs',[sign(x,y) for x,y in zip(C,C[1:]+C[:1])],'holonomy',loop(C))
    # The normalized native step traverses the positive-pairing double cover.
    def N(x):
        a,b=x; return (a*a+a*b-b*b)%3
    def T(x):
        return tuple(N(x)*v%3 for v in A(x))
    Y=[x for x in X if x!=(0,0)]
    cover=[(x,y) for x,y in combinations(Y,2) if rep(x)!=rep(y) and B(x,y)==1]
    need(len(cover)==8 and set(Counter(v for e in cover for v in e).values())=={2},'cover degree')
    need(all(B(x,A(x))==N(x) and B(x,T(x))==1 for x in Y),'native step pairing')
    for x in Y:
        walk=[x]
        for _ in range(8):walk.append(T(walk[-1]))
        need(len(set(walk[:8]))==8 and walk[8]==x and walk[4]==tuple(-a%3 for a in x),'cover closure')
        need(all(tuple(sorted((u,v))) in cover for u,v in zip(walk,walk[1:])),'cover traversal')
    print('native normalized step: C8 cover; four steps negate; eight steps close')
    # Primitive antipodal classes grouped by residue ray; edge rule pulled back
    # along reduction. No edge materialization at large depths.
    for k in range(1,6):
        m=3**k
        fibers=Counter(rep((a%3,b%3)) for a,b in product(range(m),repeat=2)
                       if (a%3 or b%3) and (a,b)<((-a)%m,(-b)%m))
        f=9**(k-1)
        need(set(fibers)==set(R) and set(fibers.values())=={f},'fiber census')
        print('depth',k,'vertices',4*f,'edges',4*f*f,'degree',2*f,'negative cross-ray squares',f**4)
    # Positive controls: pullback with backtracking has trivial holonomy;
    # one loop visiting all four rays remains negative; all length-four closed
    # walks on base classified exhaustively.
    h=Counter()
    for c in product(R,repeat=4):
        if all(x!=y and B(x,y) for x,y in zip(c,c[1:]+c[:1])):
            h[loop(list(c))]+=1
    need(h=={1:24,-1:8},'closed walk census')
    print('closed walks',dict(sorted(h.items())))
    print('NATIVE RAY HOLONOMY PASS')


if __name__=='__main__':main()
