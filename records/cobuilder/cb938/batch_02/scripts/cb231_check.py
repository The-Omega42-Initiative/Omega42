# Independent check of CB-231 observation projectors on F3^2.
import math, itertools
pts=[(a,b) for a in range(3) for b in range(3)]
rows=[(1,0),(0,1),(1,1),(1,2)]
def P(r,u):  # conditional expectation onto functions of r.x mod 3
    out=[]
    for x in pts:
        c=(r[0]*x[0]+r[1]*x[1])%3
        fib=[i for i,y in enumerate(pts) if (r[0]*y[0]+r[1]*y[1])%3==c]
        out.append(sum(u[i] for i in fib)/3)
    return out
def J(u): m=sum(u)/9; return [m]*9
def Q(r,u): return [p-j for p,j in zip(P(r,u),J(u))]
basis=[[1.0 if i==k else 0.0 for i in range(9)] for k in range(9)]
def mat(f): return [f(e) for e in basis]  # columns
err=0; ranks=[]
for i,r in enumerate(rows):
    Mi=mat(lambda e:Q(r,e))
    # idempotent and rank = trace
    ranks.append(round(sum(Mi[k][k] for k in range(9)),12))
    for e in basis:
        a=Q(r,Q(r,e)); b=Q(r,e); err=max(err,max(abs(x-y) for x,y in zip(a,b)))
        for j,s in enumerate(rows):
            if j!=i: err=max(err,max(abs(x) for x in Q(s,Q(r,e))))
tot=0
for e in basis:
    s=[sum(Q(r,e)[k] for r in rows) for k in range(9)]
    c=[e[k]-J(e)[k] for k in range(9)]
    tot=max(tot,max(abs(x-y) for x,y in zip(s,c)))
print('ranks',ranks,'idempotent/orthogonal max err',err,'sum Q = I-J err',tot)
# A acts on row lines: pullback u o A maps line r to line r A (projective)
def line(r):
    for t in (1,2):
        v=((r[0]*t)%3,(r[1]*t)%3)
        if v in rows: return rows.index(v)
perm=[line(((r[0]*0+r[1]*1)%3,(r[0]*1+r[1]*1)%3)) for r in rows]
print('row r -> r*A line permutation',perm)
u=[math.sin(i+1)*.08 for i in range(9)]; m=sum(u)/9; u=[x-m for x in u]
E=[sum(x*x for x in Q(r,u)) for r in rows]
print('sector energies (index 3a+b)',E,'H0 = 3/8 |u|^2',3/8*sum(x*x for x in u),'barrier kappa/24',2/24)
