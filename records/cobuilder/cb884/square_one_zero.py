"""CB-884 S3: squares X0-Y1-W2-Z3 with exactly one zero vertex (Z), b = (1, y, -1 - y, 0) (the sum must vanish),
unit weights mod 9 and every orientation: a real rest state needs a common real root of h_Y - y h_X and h_W - w h_X
with h_X != 0. Prints the number of hits.
"""
import itertools, sympy as sp
y=sp.symbols('y')
W=[1,2,4,5,7,8]
# square vertices X0,Y1,W2,Z3 in cycle order 0-1-2-3-0; b=(1,y,-1-y,0); edges (i,j) oriented by sign s: s=+1 means i->j
cyc=[(0,1),(1,2),(2,3),(3,0)]
hits=[]
for ws in itertools.product(W,repeat=4):
    for ss in itertools.product((1,-1),repeat=4):
        b=[sp.Integer(1),y,-1-y,sp.Integer(0)]
        h=[0]*4
        for (i,j),w,sg in zip(cyc,ws,ss):
            src,tgt=(i,j) if sg==1 else (j,i)
            f=w*(b[src]-b[tgt])**4; h[src]+=f; h[tgt]-=f
        P1=sp.expand(h[1]-y*h[0]); P2=sp.expand(h[2]-(-1-y)*h[0])
        g=sp.gcd(sp.Poly(P1,y),sp.Poly(P2,y))
        if g.degree()>0:
            for rt in sp.Poly(g,y).nroots():
                if abs(sp.im(rt))<1e-12:
                    yv=float(sp.re(rt)); c=float(h[0].subs(y,yv)) if not isinstance(h[0],int) else h[0]
                    if abs(c)>1e-9 and abs(yv)>1e-9 and abs(1+yv)>1e-9:
                        hits.append((ws,ss,round(yv,6),round(c,6)))
print(len(hits)); print(hits[:20])
