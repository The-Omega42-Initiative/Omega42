"""Second program for ChatGPT's 'The necessity of the observer' (e92ee80). Records are stored as sets of equal tick pairs (bit masks),
not as first-appearance patterns. Then the memory question: what is the last reading, as a function of the present state?"""
from itertools import combinations
U=(1,2,4,5,7,8); P=list(combinations(range(24),2)); BIT={p:1<<i for i,p in enumerate(P)}
def stream(u,a,b):
    out=[]
    for _ in range(24): out.append(a); a,b=u*b%9,u*(a+b)%9
    return out
C=[(u,a,b) for u in U for a in range(9) for b in range(9)]; X={c:stream(*c) for c in C}
M={c:sum(BIT[p] for p in P if X[c][p[0]]==X[c][p[1]]) for c in C}
def mask(ticks): return sum(BIT[p] for p in combinations(sorted(ticks),2))
def classes(ticks):
    k=mask(ticks); d={}
    for c in C: d.setdefault(M[c]&k,[]).append(c)
    return d
full=classes(range(24)); key=lambda d:{frozenset(v) for v in d.values()}
print('candidates',len(C),'classes',len(full),'sizes',sorted({len(v) for v in full.values()}))
for n in (8,9,10): print('first',n,'ticks keep every class:',key(classes(range(n)))==key(full))
print('ticks 0,2,3,5,6,8,9,11 keep every class:',key(classes((0,2,3,5,6,8,9,11)))==key(full))
recs=sorted(full); diff=[a^b for i,a in enumerate(recs) for b in recs[:i]]
ok=[s for n in range(1,8) for s in combinations(range(1,24),n-1) if all(d&mask((0,)+s) for d in diff)]
print('schedules of 1 to 7 ticks (first tick 0) that separate all 81 classes:',len(ok))
inv={u:next(v for v in U if u*v%9==1) for u in U}
good=all(X[u,a,b][23]==inv[u]*(b-a)%9 for u,a,b in C if u in (1,8))
def prev(u,a,b): return next(p for p in range(9) for q in range(9) if (u*q%9,u*(p+q)%9)==(a,b))
print('last reading under uA equals (b - a)/u for all 486:',all(prev(*c)==inv[c[0]]*(c[2]-c[1])%9 for c in C),good)
