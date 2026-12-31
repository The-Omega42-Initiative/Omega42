# Independent: R=(Z/9)[t]/(t^2-t-1) units; matrix group G=<A,2I,S> mod 9, S=I+3E21.
m=9
def rmul(x,y): # (a+bt)(c+dt), t^2=t+1
    a,b=x; c,d=y
    return ((a*c+b*d)%m,(a*d+b*c+b*d)%m)
els=[(a,b) for a in range(m) for b in range(m)]
units=[x for x in els if any(rmul(x,y)==(1,0) for y in els)]
t=(0,1); p=(1,0); orb=[]
while True:
    p=rmul(p,t); orb.append(p)
    if p==(1,0): break
print("units",len(units),"order of t",len(orb))
def mm(X,Y): return tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(2))%m for j in range(2)) for i in range(2))
I=((1,0),(0,1)); A=((0,1),(1,1)); T=((2,0),(0,2)); S=((1,0),(3,1))
G={I}; frontier=[I]
while frontier:
    nf=[]
    for g in frontier:
        for h in (A,T,S):
            x=mm(g,h)
            if x not in G: G.add(x); nf.append(x)
    frontier=nf
INV={X:next(Y for Y in G if mm(X,Y)==I) for X in G}
def inv(X): return INV[X]
print("|G|",len(G))
c1=mm(mm(A,S),mm(inv(A),inv(S))); c2=mm(mm(inv(A),inv(S)),mm(A,S))
print("[A,S]=ASA^-1S^-1",c1,"A^-1S^-1AS",c2)
def closure(gens):
    H={I}; fr=[I]
    while fr:
        nf=[]
        for g in fr:
            for h in gens:
                x=mm(g,h)
                if x not in H: H.add(x); nf.append(x)
        fr=nf
    return H
target=((7,3),(3,4))
conj={mm(mm(g,target),inv(g)) for g in G}
N=closure(list(conj)); print("normal closure of [[7,3],[3,4]] order",len(N))
Gl=list(G); comms={mm(mm(x,y),mm(inv(x),inv(y))) for x in Gl for y in Gl}
D=closure(list(comms)); print("derived group order",len(D),"abelianization",len(G)//len(D),"normal closure == derived:",N==D)
Z=[z for z in G if all(mm(z,g)==mm(g,z) for g in Gl)]; print("centre",len(Z))
D2=closure(list({mm(mm(x,y),mm(inv(x),inv(y))) for x in D for y in D})); print("second derived order",len(D2))
img={tuple(tuple(v%3 for v in r) for r in g) for g in G}
def mm3(X,Y): return tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(2))%3 for j in range(2)) for i in range(2))
# cyclic test: some element generates all of the image
def order_gen(g):
    s={((1,0),(0,1))}; p=((1,0),(0,1))
    while True:
        p=mm3(p,g)
        if p in s: return s
        s.add(p)
print("mod3 image order",len(img),"cyclic:",any(order_gen(g)==img for g in img))
