import itertools, math
def seqtask(obs,miss,N=12):
    res=set()
    for p in range(9):
        for q in range(9):
            x=[obs[0],obs[1]]
            for n in range(2,N): x.append((p*x[-1]+q*x[-2])%9)
            if all(x[i]==v for i,v in obs.items()): res.add((tuple(x[i] for i in miss),x[11]))
    return res
print(1,seqtask({0: 2, 1: 7, 2: 0, 4: 4, 5: 2, 7: 5, 8: 8, 9: 7},[3,6]))
print(2,seqtask({0: 5, 1: 8, 2: 0, 3: 5, 4: 1, 7: 4, 8: 2, 9: 2},[5,6]))
def t34(a,b,c):
    s=set()
    for p in range(9):
        for q in range(9):
            x=[a,b]
            for n in range(2,8): x.append((p*x[-1]+q*x[-2])%9)
            if x[2]==c: s.add(x[7])
    return sorted(s)
print(3,t34(5,6,5)); print(4,t34(6,5,8))
def t56(o):
    for p,q,r in itertools.product(range(9),repeat=3):
        bad=[k for k,v in o.items() if (p*k[1]+q*k[0]+r*k[0]*k[1])%9!=v]
        if len(bad)<=1: print((p,q,r),bad)
print(5);t56({(0, 1): 3, (1, 0): 0, (1, 1): 3, (1, 2): 6, (2, 1): 3, (2, 2): 6})
print(6);t56({(0, 1): 1, (1, 0): 2, (1, 1): 0, (1, 2): 7, (2, 1): 2, (2, 2): 6})
pts=[(a,b) for a in range(3) for b in range(3) if (a,b)!=(0,0)]
for k in range(1,9):
    cnt=0
    for S in itertools.combinations(pts,k):
        d=min(sum((p*b+q*a+r*a*b)%3!=0 for a,b in S) for p,q,r in itertools.product(range(3),repeat=3) if (p,q,r)!=(0,0,0))
        if d>=3: cnt+=1
    if cnt: print(7,k,cnt);break
d=min(sum((p*b+q*a+r*a*b+s*a*a)%3!=0 for a,b in pts) for p,q,r,s in itertools.product(range(3),repeat=4) if (p,q,r,s)!=(0,0,0,0))
print(8,d,(d-1)//2)
for P in [[(0.696, -0.68), (-0.32, 0.969), (0.57, 0.846), (-0.875, -0.51), (-0.116, -0.978), (0.962, 0.082), (-0.912, 0.374)],[(-1.017, -0.151), (0.696, 0.686), (0.886, -0.458), (-0.44, 0.875), (-0.157, -0.988), (0.181, 0.977), (0.486, -0.893), (-0.902, 0.446), (-0.71, -0.714), (0.979, 0.13)]]:
    cx=sum(p[0] for p in P)/len(P); cy=sum(p[1] for p in P)/len(P)
    an=sorted(math.degrees(math.atan2(y-cy,x-cx))%360 for x,y in P)
    print(len(P),(cx,cy),[round(b-a,1) for a,b in zip(an,an[1:]+[an[0]+360])],[round(math.hypot(x-cx,y-cy),3) for x,y in P])
