from pentome_uncertainty import Q,F,root,add,sub,scale,cross,g,Z,O
from collections import Counter

def patch(schedule,k=0,t=root):
    if not schedule:
        yield t; return
    r,*rest=schedule
    a,b,c=t
    def L(a,b): return add(a,scale(sub(b,a),r))
    if k==0:
        p=L(a,b); kids=[(0,(c,p,b)),(1,(p,c,a))]
    else:
        q,s=L(b,a),L(b,c); kids=[(1,(s,c,a)),(1,(q,s,b)),(0,(s,q,a))]
    for j,u in kids: yield from patch(rest,j,u)

def key(x): return (x.a,x.b)
def eq(x,y): return key(x)==key(y)
def area(t):
    a,b,c=t; v=cross(sub(b,a),sub(c,a)); return v if v.sign()>=0 else -v

def profile(schedule): return [area(t) for t in patch(schedule)]
def bag(xs): return Counter(map(key,xs))
def moment(xs): return sum((x*x for x in xs),Z)
def theoretical(r):
    s=O-r
    return [s*s,r*s,r*s,r*r*r,r*r*s]

def infer(p1,p2):
    if len(p1)!=2 or len(p2)!=5: return []
    if any(x.sign()<=0 for x in p1+p2): return []
    if not eq(sum(p1,Z),O) or not eq(sum(p2,Z),O): return []
    candidates={key(x):x for x in p1}
    return [r for r in candidates.values() if eq(moment(theoretical(r)),moment(p2)) and bag(theoretical(r))==bag(p2)]

def run():
    ratios=[Q(F(i,27)) for i in range(1,27)]+[Q(F(1,2)),g,O-g]
    reconstruction=0; controls=0; missed=[]; ambiguous=0; early=0; early_missed=[]; local=0; local_aliases=Counter(); ordered_missed=0
    for r in ratios:
        p1,p2,p3=[profile([r]*d) for d in (1,2,3)]
        assert bag(p2)==bag(theoretical(r))
        result=infer(p1,p2); assert len(result)==1 and eq(result[0],r)
        assert bag(profile([result[0]]*3))==bag(p3)
        ambiguous+=len(set(map(key,p1)))==2
        reconstruction+=1
        # Independent holdout: first two subdivisions stationary, then ratio changes.
        for s in ratios:
            if eq(s,r): continue
            early+=1
            if infer(p1,profile([r,s])): early_missed.append((key(r),key(s)))
            actual=profile([r,r,s]); predicted=profile([r]*3)
            controls+=1
            if bag(actual)==bag(predicted): missed.append((key(r),key(s)))
            # Only one of the five depth-two parents changes its interpolation ratio.
            # Unchanged leaves cancel in the multiset comparison; parent area is positive.
            for kind in (0,1,1,1,0):
                def factors(v):
                    w=O-v
                    return [w,v] if kind==0 else [w,v*v,v*w]
                base,changed=factors(r),factors(s)
                local+=1
                if bag(base)==bag(changed):
                    local_aliases[kind]+=1
                    assert kind==0 and eq(s,O-r)
                if eq(base[0],changed[0]): ordered_missed+=1
    print('ratios',len(ratios),'unique reconstructions',reconstruction,'depth1 ambiguous',ambiguous,'changed-law controls',controls,'missed',missed)
    print('early changed-law controls',early,'missed',early_missed)
    print('single-parent changed-law controls',local,'unordered aliases',dict(local_aliases),'ordered first-child misses',ordered_missed)
    assert early==controls==812 and not early_missed and not missed
    assert local==4060 and local_aliases==Counter({0:56}) and not ordered_missed
    # A fixed topology produces the same leaf counts irrespective of ratio.
    signatures=[]; obtuse=[]; a,b=1,1
    for n in range(1200):
        if n<12: signatures.append(a%9 or 9); obtuse.append(b%9 or 9)
        assert (a%9 or 9)==signatures[n%12] and (b%9 or 9)==obtuse[n%12]
        a,b=a+b,a+2*b
    print('acute digital roots',signatures,'histogram',dict(sorted(Counter(signatures).items())))
    print('obtuse digital roots',obtuse,'histogram',dict(sorted(Counter(obtuse).items())))
    errors=range(-27,28); errors=[e for e in errors if e]
    detected=sum(e%9!=0 for e in errors)
    print('additive count faults',len(errors),'detected by mod9',detected,'undetected',len(errors)-detected)
    print('same population for all ratios depth 3',len(set(len(profile([r]*3)) for r in ratios))==1)
if __name__=='__main__':run()
