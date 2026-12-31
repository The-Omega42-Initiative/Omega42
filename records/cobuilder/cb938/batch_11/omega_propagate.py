"""CB-938 batch 11: ΩPROPAGATE XIII-XIV. Orbit census of A on (Z/3^k)^2 and the normalized signature
(v, N(u,w)^2 mod 3^(k-v)) written from the statement; checks signature classes = orbits."""
def run(k):
    q=3**k; lab={}; orbits=0; sizes=[]
    for a in range(q):
        for b in range(q):
            if (a,b) in lab: continue
            x=(a,b); L=0
            while x not in lab: lab[x]=orbits; x=(x[1],(x[0]+x[1])%q); L+=1
            orbits+=1; sizes.append(L)
    def sig(a,b):
        if a==0 and b==0: return None
        v=0; m=q
        while a%3==0 and b%3==0: a//=3;b//=3;m//=3;v+=1
        return (v, pow(a*a+a*b-b*b,2,m))
    cls={}
    for x,o in lab.items(): cls.setdefault(sig(*x),set()).add(o)
    return q*q, orbits, len(cls), all(len(s)==1 for s in cls.values()), sorted(set(sizes))
for k in range(1,7): print(k, run(k))
print('(3^h+1)/2', [(3**h+1)//2 for h in range(1,7)])
