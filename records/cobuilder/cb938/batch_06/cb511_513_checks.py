"""Independent checks for CB511 (graph repair) and CB513 (torus conformal action, native invariant)."""
import itertools, math
# CB511: six-node complete graph mod 9, observed labels (u,v,label) as printed by the CB511 test
obs=[(0,1,2),(0,2,5),(0,3,1),(0,4,7),(0,5,4),(1,2,3),(1,3,8),(1,4,5),(1,5,5),(2,3,5),(2,4,2),(2,5,8),(3,4,6),(3,5,3),(4,5,6)]
def gradient(lbl):
    # anchored potential z0=0; consistent iff label = z_v - z_u for some z
    for z in itertools.product(range(9),repeat=5):
        Z=(0,)+z
        if all((Z[v]-Z[u])%9==l for (u,v,_),l in zip(obs,lbl)): return True
    return False
base=[l for *_,l in obs]
print('observed consistent:',gradient(base))
reps=[]
for i in range(len(obs)):
    for r in range(9):
        if r==base[i]: continue
        L=base[:]; L[i]=r
        # fast test: potentials determined by edges from vertex 0 unless edge i is one of them
        if gradient(L): reps.append((i,obs[i][:2],base[i],r))
print('single-edge repairs:',reps)
print('anchored enumeration size 9^5+9^2 =',9**5+9**2)
# CB513: S = -(1/16 pi G) * integral sqrt(g)(R-2Lambda) for g = Omega^2 delta on T^4 (side 2 pi), Omega = 1+sin(n x)/4
# sqrt(g) R = 6 |grad Omega|^2 after integration by parts; compute integrals numerically
def S(n,Lam,G=1.0,M=20000):
    kin=sum((n*math.cos(n*2*math.pi*j/M)/4)**2 for j in range(M))/M*(2*math.pi)**4
    pot=sum((1+math.sin(n*2*math.pi*j/M)/4)**4 for j in range(M))/M*(2*math.pi)**4
    return -(6*kin-2*Lam*pot)/(16*math.pi*G)
for n,L in ((32,0),(3,1),(5,-1)):
    print('n',n,'Lambda',L,'numeric',S(n,L),'formula',math.pi**3*(-3*n*n/16+2435*L/1024))
# periodic Laplacian on N points: nonzero modes N-1
for N in (8,16,32):
    ev=[-4*math.sin(math.pi*k/N)**2 for k in range(N)]
    print('N',N,'nonzero (negative) Laplacian modes',sum(1 for e in ev if e< -1e-12))
# native invariant N(A^2 x)=N(x) mod 9 over 81 states
Nf=lambda a,b:(a*a+a*b-b*b)%9
A2=lambda a,b:((a+b)%9,(a+2*b)%9)
print('Q(A^2x)=Q(x) on 81 states:',all(Nf(*A2(a,b))==Nf(a,b) for a in range(9) for b in range(9)))
