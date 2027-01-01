"""Second program for P0120's fourth-observer claims. It shares no code with ChatGPT's replay: partitions are compared as
sets of state pairs, and the class bound is tested by exhaustive search where that is feasible."""
import itertools, math, sys
def fib_rows(n,m):
    r=[(1,0),(0,1)]
    while len(r)<n: r.append(tuple((x+y)%m for x,y in zip(r[-2],r[-1])))
    return r[:n]
def part(row,m):
    d={}; return tuple(d.setdefault((row[0]*a+row[1]*b)%m,len(d)) for a in range(m) for b in range(m))
# 1. the laws that share every partition with A
for m in (3,9):
    ref=[part(r,m) for r in fib_rows(25,m)]; surv=[]; counts=[0,0,0,0]
    cache={(p,q):part((p,q),m) for p in range(m) for q in range(m)}
    for M in itertools.product(range(m),repeat=4):
        if math.gcd(M[0]*M[3]-M[1]*M[2],m)>1: continue
        counts[0]+=1; row=(1,0); ok=True
        for t in range(1,25):
            row=((row[0]*M[0]+row[1]*M[2])%m,(row[0]*M[1]+row[1]*M[3])%m)
            if cache[row]!=ref[t]: ok=False; break
            if t<4: counts[t]+=1
        if ok: surv.append(M)
    print('mod',m,'laws left at start, ticks 1-3:',counts,'sharing all 24 ticks:',surv)
# 2. one same-or-different comparison settles the multiplier
for m in (9,27,81):
    bad=[u for u in range(1,m) if u%3 and (u==1)!=((u-u*u)%m==0)]
    print('mod',m,'from state (0,1), R(1)=R(2) holds for uA only when u=1:',not bad)
# 3. -A is A^-1 in other coordinates, so every partition history reads the same backwards
m=9; g=lambda a,b:(b%m,-a%m); nA=lambda a,b:(-b%m,(-a-b)%m); inv=lambda a,b:((b-a)%m,a)
found=[h for h in itertools.product(range(m),repeat=4) if math.gcd(h[0]*h[3]-h[1]*h[2],3)==1 and all(
   (lambda H:H(*inv(a,b))==nA(*H(a,b)))(lambda p,q:((h[0]*p+h[1]*q)%m,(h[2]*p+h[3]*q)%m)) for a in range(m) for b in range(m))]
print('coordinate changes h with h A^-1 h^-1 = -A mod 9:',len(found),'e.g.',found[:2])
# 4. sizes: a message class of four observers, odd m divisible by 3
def largest(m,cap=None):
    best=[0]
    def go(x,uy,ud,us,n):
        if n>best[0]: best[0]=n
        if x==m or n+m-x<=best[0]: return
        for y in range(m):
            if not(uy>>y&1 or ud>>((y-x)%m)&1 or us>>((y+x)%m)&1): go(x+1,uy|1<<y,ud|1<<((y-x)%m),us|1<<((y+x)%m),n+1)
        go(x+1,uy,ud,us,n)
    go(0,0,0,0,0); return best[0]
for m in (3,5,7,9,11): print('m',m,'largest class by exhaustive search',largest(m),'proved bound',m-2 if m%3==0 else m)
for m in (3,9,15,21,27,81): print('m',m,'messages for four observers at least',-(-m*m//(m-2)))
