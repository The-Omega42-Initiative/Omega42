"""CB-938 batch 11: ΩSIGNATURE II, depth-range readings of the 369 counts (second method: exact rationals and
an independent sqrt/series computation at 1200 digits with 50 guard digits)."""
from math import isqrt
from fractions import Fraction as Fr
D=1200; P=10**(D+50)
def arctan_inv(n):
    s=0; t=P//n; k=1; sg=1
    while t: s+=sg*(t//k); t//=n*n; k+=2; sg=-sg
    return s
PI=4*(4*arctan_inv(5)-arctan_inv(239)); E=0; t=P; k=0
while t: E+=t; k+=1; t//=k
C={'phi':(P+isqrt(5*P*P))//2,'pi':PI,'e':E,'sqrt2':isqrt(2*P*P),'sqrt3':isqrt(3*P*P)}
R={'1/7':Fr(1,7),'1/27':Fr(1,27),'1/42':Fr(1,42),'42.21':Fr(4221,100)}
def r(name,d):
    if name in C: return (C[name]*10**d//P)%9
    f=R[name]; return (f.numerator*10**d//f.denominator)%9
for lo,hi in ((1,1000),(0,999),(0,1000),(1,999)):
    print('d=%d..%d'%(lo,hi), [sum(1 for d in range(lo,hi+1) if r(n,d)%3==0) for n in list(C)+list(R)])
print('stated      ', [321,351,325,338,326,333,333,166,999])
print('1/27 residues d=0..10', [r('1/27',d) for d in range(11)], '1/42', [r('1/42',d) for d in range(11)])
# digital-root reading: count d=1..1000 with N_d > 0 and N_d = 0 mod 3 (digital roots 3, 6, 9)
def N(name,d):
    if name in C: return C[name]*10**d//P
    f=R[name]; return f.numerator*10**d//f.denominator
print('digital-root reading d=1..1000', [sum(1 for d in range(1,1001) if N(n,d)>0 and N(n,d)%3==0) for n in list(C)+list(R)])
