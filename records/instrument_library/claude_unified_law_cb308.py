# CB-308 (Claude). Unified law: reversibility, conservation of shared-twin Casoratians, internal observation, curvature switching. python3 claude_unified_law_cb308.py
# One law, all mechanisms: native second-order field + product interaction + reciprocal geometry K33 <-> K33+(3,4)
# (curvature changes), with cells 0, 1, 2 twins in both geometries. Checks: reversibility, conservation of D^2 for
# the shared twin pairs, loss for others, internal observation of the shared environment, curvature switching.
import random, itertools
E=[(a,b) for a in range(3) for b in range(3)]; code={e:i for i,e in enumerate(E)}
def mul(x,y): a,b=E[x];c,d=E[y]; return code[((a*c+b*d)%3,(a*d+b*c+b*d)%3)]
def add(x,y): a,b=E[x];c,d=E[y]; return code[((a+c)%3,(b+d)%3)]
def sub(x,y): a,b=E[x];c,d=E[y]; return code[((a-c)%3,(b-d)%3)]
ONE,ZERO=code[(1,0)],code[(0,0)]
INV={x:y for x in range(9) for y in range(9) if mul(x,y)==ONE}
K33=[[int((i<3)!=(j<3)) for j in range(6)] for i in range(6)]
K33e=[r[:] for r in K33]; K33e[3][4]=K33e[4][3]=1
G=[K33,K33e]
def forman_total(A):
    nb=[{j for j in range(6) if A[i][j]} for i in range(6)]
    return sum(4-len(nb[u])-len(nb[v])+3*len(nb[u]&nb[v]) for u in range(6) for v in range(u+1,6) if A[u][v])
def env(A,x,i):
    s=ZERO
    for j in range(6):
        if A[i][j]: s=add(s,x[j])
    return add(ONE,s)
def step(p,x,g):
    y=[add(p[i],mul(x[i],env(G[g],x,i))) for i in range(6)]
    tot=ZERO
    for v in y: tot=add(tot,v)
    return x,y,(g^1 if tot==ZERO else g)
def inv(x,y,g2):
    tot=ZERO
    for v in y: tot=add(tot,v)
    g=g2^1 if tot==ZERO else g2
    return [sub(y[i],mul(x[i],env(G[g],x,i))) for i in range(6)],x,g
D=lambda p,x,i,j: sub(mul(p[i],x[j]),mul(p[j],x[i]))
print('total augmented Forman curvature: K33 %d, K33+(3,4) %d' % (forman_total(K33),forman_total(K33e)))
random.seed(3); keep={pr:0 for pr in itertools.combinations(range(6),2)}; runs=40; switches=0; obs_ok=obs_n=0; rev_ok=True
for r in range(runs):
    p=[random.randrange(9) for _ in range(6)]; x=[random.randrange(9) for _ in range(6)]; g=0
    d0={pr:mul(D(p,x,*pr),D(p,x,*pr)) for pr in keep}; alive={pr:True for pr in keep}
    for t in range(3000):
        a_true=env(G[g],x,0)                      # the shared environment of cells 0, 1, 2 at this step
        q,y,g2=step(p,x,g)
        if inv(q,y,g2)!=(p,x,g): rev_ok=False
        # internal observation: cells 0 and 1 recover their environment from their own three values
        for c in (0,1):
            if x[c] in INV:
                obs_n+=1; obs_ok+= mul(sub(y[c],p[c]),INV[x[c]])==a_true; break
        switches+=(g2!=g); p,x,g=q,y,g2
        for pr in keep:
            if mul(D(p,x,*pr),D(p,x,*pr))!=d0[pr]: alive[pr]=False
    for pr in keep: keep[pr]+=alive[pr]
print('reversible at every step:',rev_ok,'| geometry switches:',switches,'in',runs*3000,'steps')
print('internal observation of the shared environment: %d / %d steps where cell 0 or 1 is a unit' % (obs_ok,obs_n))
for pr,k in keep.items():
    print(pr,'twins in both' if pr in [(0,1),(0,2),(1,2)] else '', 'D^2 conserved in %d/%d runs' % (k,runs))
