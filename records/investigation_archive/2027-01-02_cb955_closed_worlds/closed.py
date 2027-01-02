"""Can a finite reversible world learn its law for good? (CB-955). Checks for the theorem and its example. Standard library."""
import itertools, math, random
def step(u,m,s): a,b=s; return (u*b%m, u*(a+b)%m)
def period(u,m):
    st=[(1,0),(0,1)]; cur=st[:]; n=0
    while True:
        cur=[step(u,m,s) for s in cur]; n+=1
        if cur==st: return n
# 1. every law at every depth is back at its start at one common time
for k in (1,2,3,4):
    m=3**k; L=[period(u,m) for u in range(m) if u%3]; print('modulus',m,'laws',len(L),'common return time',math.lcm(*L))
# 2. the same for arbitrary reversible devices: a memory of 2..5 contents coupled to the world mod 3, one permutation per visible number
rng=random.Random(955); bad=0
for _ in range(300):
    M=rng.randint(2,5); pi=[rng.sample(range(M),M) for _ in range(3)]
    S=[(a,b,c) for a in range(3) for b in range(3) for c in range(M)]
    F=lambda u:{(a,b,c):(*step(u,3,(a,b)),pi[a][c]) for a,b,c in S}
    f,g=F(1),F(2); s0=(1,1,0); N=1
    for h in (f,g):
        x,n=h[s0],1
        while x!=s0: x=h[x]; n+=1
        N=math.lcm(N,n)
    def at(h,n):
        x=s0
        for _ in range(n): x=h[x]
        return x
    bad+=at(f,N)!=s0 or at(g,N)!=s0
print('300 random reversible devices: cases that do not return to the common start under both laws:',bad)
# 3. a prepared third digit shows the sign at odd ticks and loses it at even ticks (A against -A, memory = the state modulo 27)
m=27; S={}
for a in range(9):
    for b in range(9):
        for i,j in itertools.product(range(3),repeat=2):
            X=(a+9*i,b+9*j); N=tuple(-c%m for c in X)
            if X!=N and X not in S.values() and N not in S.values(): S[a,b]=X; break
assert len(S)==81
P={(a,b):X for (a,b),X in S.items()}; odd=even=True
plus=list(P.values()); minus=plus[:]
for t in range(1,145):
    plus=[step(1,m,s) for s in plus]; minus=[step(-1%m,m,s) for s in minus]
    if t%2: odd&=not(set(plus)&set(minus))
    else: even&=plus==minus
print('prepared third digit: sign readable from the state at every odd tick:',odd,'| the two laws give the same states at every even tick:',even)
