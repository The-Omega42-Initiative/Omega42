#!/usr/bin/env python3
"""Claude's independent replay of the Metzinger draft (ChatGPT, 18 December 2026). Own code; nothing imported."""
import itertools as it, numpy as np
M=9; X=[(a,b) for a in range(M) for b in range(M)]; T=lambda x:(x[1],(x[0]+x[1])%M)
def orbit(x,n):
    o=[]; 
    for _ in range(n): o.append(x); x=T(x)
    return o
ORB={x:orbit(x,24) for x in X}
O=lambda s,x: int((x[0]+s)%M in (0,2,3,4))
ok=[]
def check(name,c): ok.append(c); print(('PASS ' if c else 'FAIL ')+name)
# §2
A=np.array([[0,1],[1,1]]); P=lambda k,m: np.linalg.matrix_power(A,k)%m
check('A^12 = -I and A^24 = I mod 9',(P(12,9)==(-np.eye(2,dtype=int))%9).all() and (P(24,9)==np.eye(2,dtype=int)).all())
# §3
cl=[];sg=[]
for n in range(1,10):
    h={}
    for x in X: h.setdefault(tuple(O(0,y) for y in ORB[x][:n]),[]).append(x)
    cl.append(len(h)); sg.append(sum(len(v)==1 for v in h.values()))
check(f'known rule, classes {cl}, singletons {sg}',cl==[2,4,8,16,31,54,70,79,81] and sg==[0,0,0,0,5,31,59,77,81])
# §4
H=[(x,s) for x in X for s in range(M)]
def part(settings):
    h={}
    for x,s in H: h.setdefault(tuple(O(s+d,y) for d in settings for y in ORB[x]),[]).append((x,s))
    return h
h=part([0]); sizes=sorted(len(v) for v in h.values() if len(v)>1)
xd=sum(len({x for x,_ in v}) ==1 and len(v)>=1 and 1 for v in h.values() for _ in v if len({x for x,_ in v})==1)
sd=sum(len(v) for v in h.values() if len({s for _,s in v})==1)
xd=sum(len(v) for v in h.values() if len({x for x,_ in v})==1)
check(f'passive: {len(h)} classes, {sum(len(v)==1 for v in h.values())} singletons, x fixed for {xd}, s for {sd}, sizes {dict((k,sizes.count(k)) for k in set(sizes))}',
      (len(h),sum(len(v)==1 for v in h.values()),xd,sd)==(674,648,657,656) and sizes.count(2)==12 and sizes.count(4)==13 and sizes.count(5)==1)
pd=[sum(len(v)==1 for v in part([0,d]).values()) for d in range(1,9)]
check(f'two settings, singletons {pd}',pd==[720,672,673,697,697,673,672,720])
full=lambda S: all(len(v)==1 for v in part(list(S)).values())
three=any(full((0,)+c) for c in it.combinations(range(1,9),2))
four=[c for c in it.combinations(range(1,9),3) if full((0,)+c)]
check(f'no 3 settings suffice: {not three}; optimal 4-sets containing 0: {len(four)}; (0,1,2,3) among them: {(1,2,3) in four}',not three and len(four)==24 and (1,2,3) in four)
# §5: my own greedy, different tie-break (last best query), plus exhaustive lower bound
Q=[(t,d) for t in range(24) for d in range(M)]
ans=lambda q,h: O(h[1]+q[1],ORB[h[0]][q[0]])
def depths(C,dep,out):
    if len(C)==1: out.append(dep); return
    best=None
    for q in Q:
        z=sum(ans(q,h)==0 for h in C); k=abs(2*z-len(C))
        if best is None or k<=best[0]: best=(k,q)
    q=best[1]; L=[h for h in C if ans(q,h)==0]; R=[h for h in C if ans(q,h)==1]
    assert L and R; depths(L,dep+1,out); depths(R,dep+1,out)
out=[]; depths(H,0,out)
check(f'adaptive tree (own tie rule): depth 9 x{out.count(9)}, depth 10 x{out.count(10)}, total {sum(out)}, worst {max(out)}',sum(out)==6995 and max(out)==10)
check('Kraft bound: complete tree with 729 leaves has total depth 6995',295*9+434*10==6995 and 295+434==729 and 2*295+434==1024)
# §6
H3=[(x,s,r) for x in X for s in range(M) for r in range(M)]
sig=lambda h: tuple(O(h[1]+h[2]+d,y) for d in range(M) for y in ORB[h[0]])
g={}
for h in H3: g.setdefault(sig(h),[]).append(h)
anch={}
for h in H3: anch.setdefault((sig(h),h[2]),[]).append(h)
check(f'recursive: {len(g)} classes, all of size 9: {all(len(v)==9 for v in g.values())}; with r supplied all distinct: {all(len(v)==1 for v in anch.values())}',len(g)==729 and all(len(v)==9 for v in g.values()) and all(len(v)==1 for v in anch.values()))
# §8
def orbits(m):
    Y=[(a,b) for a in range(m) for b in range(m)]; seen=set(); c={}
    for y in Y:
        if y in seen: continue
        n=0;z=y
        while True:
            seen.add(z); z=(z[1],(z[0]+z[1])%m); n+=1
            if z==y: break
        c[n]=c.get(n,0)+1
    return c
o9,o27=orbits(9),orbits(27)
check(f'orbits mod 9 {o9}, times 9 copies {dict((k,9*v) for k,v in o9.items())}; mod 27 {o27}',o9=={1:1,8:1,24:3} and o27=={1:1,8:1,24:3,72:9})
# §9
A24=P(24,27); B=((A24-np.eye(2,dtype=int))//9)%3
check(f'A^24 mod 27 = {A24.tolist()}, B = {B.tolist()}, det B mod 3 = {int(round(np.linalg.det(B)))%3}',A24.tolist()==[[10,9],[9,19]] and B.tolist()==[[1,1],[1,2]])
fixed=sum(1 for x in X if not (B@np.array(x)%3).any()); 
# return map on the fibre over x: y=x+9z -> A^24 y = y + 9 B y; check z -> z + B x mod 3 exactly on all 729 points
good=all(((A24@np.array([x[0]+9*z0,x[1]+9*z1]))%27 == np.array([x[0]+9*((z0+(B@np.array(x))[0])%3),x[1]+9*((z1+(B@np.array(x))[1])%3)])%27).all() for x in X for z0 in range(3) for z1 in range(3))
check(f'return map z -> z + Bx on all 729 points: {good}; fibres with Bx = 0: {fixed}',good and fixed==9)
print(f'{sum(ok)} of {len(ok)} checks pass')
