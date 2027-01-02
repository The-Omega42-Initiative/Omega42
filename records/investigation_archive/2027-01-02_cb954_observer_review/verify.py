"""Claude's second program for ChatGPT's 'The emergence of self-knowledge' and 'The mathematics of individuality' (2 January 2027).
Written from the papers' statements without reading ChatGPT's code. Streams come from matrix powers, records are integers or frozen sets."""
import itertools, math, sys
from functools import lru_cache
def mat(A,B,m): return tuple((A[2*i]*B[j]+A[2*i+1]*B[2+j])%m for i in (0,1) for j in (0,1))
def stream(u,a,b,m,n):
    P=(1,0,0,1); U=(0,u%m,u%m,u%m); out=[]
    for _ in range(n): out.append((P[0]*a+P[1]*b)%m); P=mat(P,U,m)
    return tuple(out)
U=(1,2,4,5,7,8); S={(u,a,b):stream(u,a,b,9,48) for u in U for a in range(9) for b in range(9)}
assert all(s[:24]==s[24:] for s in S.values())
# 1. numerical histories and yes/no sensors
def need(words,T):
    bits={w:0 for w in words}; last=0
    for n in range(1,25):
        for w in words: bits[w]=bits[w]*2+(w[n-1] in T)
        if len(set(bits.values()))==len(words): return n
    return None
SUB=[T for r in range(0,9) for T in itertools.combinations(range(1,9),r)]
for laws in ((1,),(1,8),U):
    W={S[u,a,b][:24] for u in laws for a in range(9) for b in range(9)}
    r=[(need(W,T),T) for T in SUB]; ok=[x for x in r if x[0]]; lo=min(ok)[0]
    print('laws',laws,'histories',len(W),'fewest yes/no readings',lo,'sensors attaining it',sum(x[0]==lo for x in ok),'(1,2,3,4) needs',need(W,(1,2,3,4)))
from collections import Counter
print('class sizes',dict(Counter(Counter(s[:24] for s in S.values()).values())))
c=S[1,2,5]; T={1,2,3,4}; bt=lambda s,n:tuple(x in T for x in s[:n])
print('canonical record',''.join('01'[x] for x in bt(c,12)),'cases left after 8..12 readings',[sum(bt(s,n)==bt(c,n) for s in S.values()) for n in range(8,13)])
# sign test on nonzero starts
nz=lambda u:{S[u,a,b][:24] for a in range(9) for b in range(9) if (a,b)!=(0,0)}
P,M=nz(1),nz(8)
for n in (10,11):
    print('sign from',n,'bits: sensors that always decide',sum(not({tuple(x in T2 for x in w[:n]) for w in P}&{tuple(x in T2 for x in w[:n]) for w in M}) for T2 in map(set,SUB)))
# 2. the comparator: coarsest autonomous description of 'the mark repeats'
for k in (1,2,3,4):
    m=3**k; st=[(a,b) for a in range(m) for b in range(m)]; cls={s:int((s[1]-2*s[0])%m==0) for s in st}; n=2
    while True:
        new={}; lab={}
        for s in st: key=(cls[s],cls[(s[1],sum(s)%m)]); new[s]=lab.setdefault(key,len(lab))
        if len(lab)==n: break
        cls,n=new,len(lab)
    print('modulus',m,'comparator states',n,'2m-1 =',2*m-1)
# 3. four numerical readings at every depth
for k in (1,2,3,4):
    m=3**k; un=[u for u in range(m) if u%3]; full={}; per=8*3**(k-1)*3
    three=set(); four=set(); long=set()
    for u in un:
        for a in range(m):
            for b in range(m):
                x,y=a,u*b%m; w=[x,y]
                for _ in range(6): x,y=y,(u*y+u*u*x)%m; w.append(y)
                three.add(tuple(w[:3])); four.add(tuple(w[:4])); long.add(tuple(w))
    print('modulus',m,'records of 3, 4 and 8 readings',len(three),len(four),len(long),'formula',1+16*(27**k-1)//26)
# a second-order recurrence with known u is fixed by 2 readings; equal 4-reading records must agree in u modulo m/d, checked by the formula above
# 4. equality patterns: adaptive schedules and one wrong mark
pat={}
for s in S.values():
    f={}; pat.setdefault(tuple(f.setdefault(x,len(f)) for x in s[:24]),s)
L=list(pat); print('equality patterns',len(L))
EQ=[[sum(1<<i for i,p in enumerate(L) if p[s]==p[t]) for t in range(24)] for s in range(24)]; ALL=(1<<81)-1
def branches(alive,seen,t):
    out=[]; rest=alive
    for s in seen:
        x=rest&EQ[s][t]
        if x: out.append(x)
        rest&=~EQ[s][t]
    if rest: out.append(rest)
    return out
def solve(alive,seen,left,last,memo):
    if alive&(alive-1)==0: return True
    if left==0: return False
    key=(alive,seen,left)
    if key in memo: return memo[key]
    if bin(alive).count('1')>math.prod(len(seen)+1+i for i in range(left)): memo[key]=False; return False
    r=False
    for t in range(seen[-1]+1 if seen else 0,last+1):
        B=sorted(branches(alive,seen,t),key=lambda x:-bin(x).count('1'))
        if all(solve(x,seen+(t,),left-1,last,memo) for x in B): r=True; break
    memo[key]=r; return r
for n,last in ((6,23),(7,19),(7,20)): print('adaptive, at most',n,'readings by tick',last,':',solve(ALL,(),n,last,{})); sys.stdout.flush()
def confusable(n):
    for i in range(81):
        for j in range(i):
            D=[(s,t) for s in range(n) for t in range(s) if (L[i][s]==L[i][t])!=(L[j][s]==L[j][t])]
            if not D: return True
            s,t=D[0]
            for x in (s,t):
                R=[d for d in D if x not in d]
                if not R or any(all(y in d for d in R) for y in R[0]): return True
    return False
print('one wrong mark: consecutive lengths that fail',[n for n in range(10,24) if confusable(n)])
