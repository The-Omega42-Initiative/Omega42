"""Proposed KG.DISTANCE: projective 3-adic ultrametric."""
from fractions import Fraction
def directions(k):
    m=3**k
    return [(1,t) for t in range(m)]+[(3*t,1) for t in range(m//3)]
def distance(x,y,k):
    a,b=x;c,d=y;z=a*d-b*c;r=0
    while r<k and z%3==0:z//=3;r+=1
    return Fraction(0) if r==k else Fraction(1,3**r)
def verify():
    for k in (1,2,3):
        D=directions(k); M=[[distance(x,y,k) for y in D] for x in D]
        for i in range(len(D)):
            for j in range(len(D)):
                if (M[i][j]==0)!=(i==j) or M[i][j]!=M[j][i]:raise RuntimeError("metric")
                for l in range(len(D)):
                    if M[i][l]>max(M[i][j],M[j][l]):raise RuntimeError("triangle")
    if distance((1,0),(1,3),2)!=Fraction(1,3):raise RuntimeError("nonzero control")
    print("PASS")
if __name__=="__main__":verify()
