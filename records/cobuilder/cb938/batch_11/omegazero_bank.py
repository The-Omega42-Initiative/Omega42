"""CB-938 batch 11: Domain Zero navigator, ΩZERO I-II checks on the actual CB602 bank
(records/instruments/preservation/primordial_actual_seed_offsets_cb602.json). Written from the record statements."""
import json, sys
from itertools import product
from fractions import Fraction as Fr
bank = json.load(open(sys.argv[1])); S = list(bank.values())
print('vectors', len(S), 'opposite pairs', sum(1 for s in S if [-x for x in s] in S)//2, 'sum', [sum(c) for c in zip(*S)])
sq = sum(sum(x*x for x in s) for s in S); print('sum squared offsets', sq, 'variance /27', sq/27)
def rank(rows):
    M=[[Fr(x) for x in r] for r in rows]; r=0
    for c in range(len(M[0])):
        p=next((i for i in range(r,len(M)) if M[i][c]),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(len(M)):
            if i!=r and M[i][c]: f=M[i][c]/M[r][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        r+=1
    return r
v=(1,-2,1,1,-2,1); dot=lambda a,b:sum(x*y for x,y in zip(a,b))
print('all offsets orthogonal to v', all(dot(s,v)==0 for s in S), 'rank', rank(S))
P=lambda y:(y[1],y[0])+tuple(y[2:]); Pv=P(v)
print('Pv', Pv, 'v.Pv', dot(v,Pv), 'norms', dot(v,v), dot(Pv,Pv), 'combined rank', rank(S+[P(s) for s in S]))
Y=list(product(range(3),repeat=6))
single={tuple(dot(y,s) for s in S) for y in Y}; dual={tuple(dot(y,s) for s in S)+tuple(dot(P(y),s) for s in S) for y in Y}
print('ternary inputs', len(Y), 'single signatures', len(single), 'dual', len(dual), 'checks', len(Y)*len(S))
# quadratic F=||y||^2: O_s=2y.s, C_s=||s||^2 (exact identities)
F=lambda y:dot(y,y); ok=all((F([a+b for a,b in zip(y,s)])-F([a-b for a,b in zip(y,s)]))==4*dot(y,s) and F([a+b for a,b in zip(y,s)])+F([a-b for a,b in zip(y,s)])-2*F(y)==2*dot(s,s) for y in Y for s in S)
print('central-difference identities on 729x26', ok)
# Domain Zero: fixed points of A on W_k depths 1..5
tot=0; fixed=0
for k in range(1,6):
    m=3**k; tot+=m*m; fixed+=sum(1 for a in range(m) for b in range(m) if (b%m,(a+b)%m)==(a,b))
print('states depths1..5', tot, 'fixed points', fixed)
