"""Polar sign transport on CB-202's sparse primitive graph; three connections."""
from collections import Counter
from itertools import product
from math import comb


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def audit(k):
    m, q = 3**k, 3**(k-1)
    h = 4*q
    def mul(c,x): return tuple(c*a%m for a in x)
    def neg(x): return mul(-1,x)
    def rep(x): return min(x,neg(x))
    def A(x): return x[1],sum(x)%m
    def N(x): a,b=x; return (a*a+a*b-b*b)%m
    def B(x,y): a,b=x;c,d=y;return (2*a*c+a*d+b*c-2*b*d)%m
    def T(x): return mul(pow(N(x),-1,m),A(x))
    def S(x): return mul(4,x)
    def chi(a):
        need(a%3!=0,'nonunit pairing')
        return 1 if a%3==1 else -1
    V={}; x=(1,0)
    for j in range(q):
        y=x
        for i in range(h):
            V[i,j]=rep(y);y=T(y)
        need(y==neg(x),'longitudinal seam')
        x=S(x)
    need(len(set(V.values()))==h*q,'normal form collision')
    inv={v:p for p,v in V.items()}
    def horizontal(p): i,j=p;return ((i+1)%h,j)
    def vertical(p): i,j=p;return (i,(j+(-1)**i)%q)
    def action(p): return inv[rep(A(V[p]))]
    def gauge(p): return 1 if A(V[p])==V[action(p)] else -1
    # Signed edges on chosen representatives. Directed T,S labels fix the
    # source of normalization; reverse traversal uses the same +/-1 value.
    connections=[{}, {}, {}]
    for p,x in V.items():
        for typ,dest in [('T',horizontal),('S',vertical)]:
            y=dest(p)
            need(rep((T if typ=='T' else S)(x))==V[y],'edge mismatch')
            b=B(x,V[y]); n=N(x)
            e=frozenset((p,y))
            need(e not in connections[0],'duplicate edge')
            connections[0][e]=chi(b)
            connections[1][e]=chi(b)*chi(n)
            connections[2][e]=connections[1][e]*(-1 if typ=='S' and n*n%m==1 else 1)
            need(action(y)==dest(action(p)),'A directed covariance')
    def edge(c,p,r): return c[frozenset((p,r))]
    def hol(c,walk):
        a=1
        for p,r in zip(walk,walk[1:]+walk[:1]):a*=edge(c,p,r)
        return a
    face_counts=[]; vertical_counts=[]; strips=[]; mismatches=[]
    for idx,c in enumerate(connections):
        faces=Counter(); rows=[]; vertical_loops=[]; bad=0
        for i in range(h):
            row=Counter()
            for j in range(q):
                w=[(i,j),((i+1)%h,j),((i+1)%h,(j+1)%q),(i,(j+1)%q)]
                s=hol(c,w); faces[s]+=1; row[s]+=1
                need(hol(c,[action(p) for p in w])==s,'face covariance')
            rows.append(row[-1]);vertical_loops.append(hol(c,[(i,j) for j in range(q)]))
        for i in range(h):
            need((-1)**rows[i]==vertical_loops[i]*vertical_loops[(i+1)%h],'strip identity')
        for e,s in c.items():
            p,r=tuple(e); actual=edge(c,action(p),action(r))
            if actual!=gauge(p)*s*gauge(r):bad+=1
        expected=({-1:h*q},{1:h*q},{-1:2*h,1:h*(q-2)})[idx]
        need(faces==expected,'face census')
        need(rows==[q if idx==0 else 0 if idx==1 else 2]*h,'strip census')
        need(bad==(2*h*q if idx==0 else 0),'edge covariance')
        # A raw connection has gauge inequivalent vertical Wilson loops.
        need(all(vertical_loops[(i+1)%h]==(-1 if idx==0 else 1)*vertical_loops[i] for i in range(h)),'vertical Wilson covariance')
        need(all(hol(c,[(i,j) for i in range(h)])==-1 for j in range(q)),'longitudinal Wilson loop')
        face_counts.append(dict(sorted(faces.items())))
        vertical_counts.append(dict(sorted(Counter(vertical_loops).items())))
        strips.append(rows[0]);mismatches.append(bad)
    # Full-unit norm selectors: an involution pairs the two transverse sides.
    units=tuple(range(1,m,3))
    def partner(z): return pow(256*z,-1,m)
    need(all(partner(partner(z))==z for z in units),'selector involution')
    need([z for z in units if partner(z)==z]==[pow(16,-1,m)],'fixed selector')
    maximal={z for z in units if z<partner(z)}
    need(sum((z in maximal)!=(partner(z) in maximal) for z in units)==q-1,'maximal selector')
    if q<=9:
        counts=Counter()
        for flags in product((0,1),repeat=q):
            f=dict(zip(units,flags))
            counts[sum(f[z]!=f[partner(z)] for z in units)]+=1
        need(counts=={2*r:2**((q+1)//2)*comb((q-1)//2,r) for r in range((q+1)//2)},'selector census')
        print('selector census',q,dict(sorted(counts.items())))
    print('depth',k,'vertices',h*q,'faces',h*q,'negative per strip',strips,'face histograms',face_counts,'vertical loop histograms',vertical_counts,'A edge mismatches',mismatches)


if __name__=='__main__':
    for k in range(2,6):audit(k)
    print('LOCAL POLAR PASS depths 2-5; 3 connections')
