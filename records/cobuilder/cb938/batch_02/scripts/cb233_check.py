# Independent: CB-233 four-edge Z3 face witness, ground states vs K; A cycle on F3^2.
import itertools
U=[[-2,0,2],[-2,1,1],[-2,2,0],[-1,-1,2]]
def S(u,a,d):
    for _ in range(a%3): u=[u[2],u[0],u[1]] if d==1 else [u[1],u[2],u[0]]
    return u
def c(u,v,a,d): return sum((x-y)**2 for x,y in zip(v,S(u,a,d)))/2
for d in (1,2):
    costs=[[c(U[i],U[(i+1)%4],a,d) for a in range(3)] for i in range(4)]
    print('shift direction',d,'edge cost arrays',costs)
    for K in range(11):
        best=None; arg=[]
        for links in itertools.product(range(3),repeat=4):
            E=sum(costs[i][links[i]] for i in range(4))+K*(sum(links)%3!=0)
            if best is None or E<best: best=E; arg=[links]
            elif E==best: arg.append(links)
        print(' K',K,'min',best,'degeneracy',len(arg),'fluxes',sorted({sum(l)%3 for l in arg}))
# A on F3^2: cycle structure
x=(0,1); L=0; y=x
while True:
    y=(y[1],(y[0]+y[1])%3); L+=1
    if y==x: break
print('A cycle length on nonzero F3^2 states',L)
# mean-zero eigenspaces of permutation A on 9 points: +1 eigvecs = constant on cycles (2 cycles: {0},8-cycle) minus constant -> dim 1; -1: alternating on even cycle -> dim 1
print('mean-zero +1 dim',2-1,'-1 dim',1)
