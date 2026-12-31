"""Independent point-location census for CB491 using own float Robinson subdivision (tolerance 1e-9).
Queries per depth: every leaf centroid, distinct vertex, distinct edge midpoint, plus exterior point -1."""
import cmath, math, collections
phi=(1+5**.5)/2
def children(t,A,B,C):
    if t==0:
        P=A+(B-A)/phi; return [(0,C,P,B),(1,P,C,A)]
    Q=B+(A-B)/phi; R=B+(C-B)/phi; return [(1,R,C,A),(1,Q,R,B),(0,R,Q,A)]
def inside(p,T,eps=1e-9):
    _,A,B,C=T
    def cr(u,v,w): return ((v-u).conjugate()*(w-u)).imag
    s=[cr(A,B,p),cr(B,C,p),cr(C,A,p)]
    return all(x>=-eps for x in s) or all(x<=eps for x in s)
root=(0,0j,1+0j,cmath.exp(1j*math.pi/5))
key=lambda z:(round(z.real,9),round(z.imag,9))
def locate(p,T,d):
    calls=[1]; found=[]
    if not inside(p,T): return found,1
    def rec(T,dd):
        if dd==d: found.append(T); return
        for c in children(*T):
            calls[0]+=1
            if inside(p,c): rec(c,dd+1)
    rec(T,0); return found,calls[0]
leaves=[root]; tot=0
for d in range(0,6):
    if d: leaves=[c for T in leaves for c in children(*T)]
    pts={}
    for _,A,B,C in leaves:
        pts[key((A+B+C)/3)]=(A+B+C)/3
        for z in (A,B,C): pts[key(z)]=z
        for u,v in ((A,B),(B,C),(C,A)): pts[key((u+v)/2)]=(u+v)/2
    pts[key(-1+0j)]=-1+0j
    hist=collections.Counter(); maxm=0; maxc=0
    for p in pts.values():
        f,c=locate(p,root,d)
        # compare with full leaf scan
        assert len(f)==sum(1 for L in leaves if inside(p,L))
        hist['empty' if not f else ('single' if len(f)==1 else 'multi')]+=1
        maxm=max(maxm,len(f)); maxc=max(maxc,c)
    tot+=len(pts)
    print('depth',d,'queries',len(pts),dict(hist),'max multiplicity',maxm,'max calls',maxc)
print('total queries',tot)
