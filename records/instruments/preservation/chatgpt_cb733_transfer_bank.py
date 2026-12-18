"""Public development generator; never pass secret seed to a chat. Python 3."""
import argparse, hashlib, random, json, math, itertools
def generate(seed,n):
    rng=random.Random(int(hashlib.sha256(("M267-P2-transfer-v1:"+seed).encode()).hexdigest(),16))
    out=[]
    for family in range(8):
        for i in range(n):
            a,b,c=[rng.randrange(2,20) for _ in range(3)]
            if family==0:
                p=f"For all Boolean x,y,z, (x or y) and z equals (x and z) or (y and z)."
                v=all(((x or y) and z)==((x and z) or (y and z)) for x,y,z in itertools.product([False,True],repeat=3))
                p=f"For all Boolean x,y,z, (x or y) and z equals (x and z) or (y and z), with z replaced on both sides by {'not z' if a%2 else 'z'}."
            elif family==1:
                q=rng.choice([5,7,11,13,17,19]); e=rng.randrange(2,30)
                target=pow(a,e,q)
                p=f"{a}^{e} has remainder {target} modulo {q}.";v=True
            elif family==2:
                edges=[(j,k) for j in range(6) for k in range(j+1,6) if rng.randrange(2)]
                reach={0}
                for _ in range(6):
                    for j,k in edges:
                        if j in reach or k in reach: reach.update([j,k])
                p=f"In the undirected graph on vertices 0 through 5 with edges {edges}, vertex 5 is reachable from 0.";v=5 in reach
            elif family==3:
                m=rng.randrange(3,13); t=rng.randrange(1,m+1)
                hits=[(x,y) for x,y in itertools.product(range(1,m+1),repeat=2) if x==t or y==t]
                p=f"For two independent uniform draws from 1 through {m}, conditional on at least one equaling {t}, the probability both equal {t} is 1/{len(hits)}.";v=True
            elif family==4:
                m=rng.randrange(4,13); k=rng.randrange(1,m)
                count=sum(1 for _ in itertools.combinations(range(m),k))
                p=f"A set of {m} distinct elements has {count} subsets of size {k}.";v=True
            elif family==5:
                q=rng.choice([5,7,11]); d=rng.randrange(q)
                v=any((a*x+b*y)%q==1 and (c*x+d*y)%q==0 for x,y in itertools.product(range(q),repeat=2))
                p=f"Over the field modulo {q}, the system {a}x+{b}y=1, {c}x+{d}y=0 has a solution."
            elif family==6:
                # Explicit deterministic structural equations.
                p=f"Let U be uniform on 0,1; X=U, Y=(X+{a}) mod 2. Under intervention do(X={b%2}), Y is always {(b+a)%2}.";v=True
            else:
                S={j for j in range(8) if rng.randrange(2)};T={j for j in range(8) if rng.randrange(2)}
                p=f"On domain 0 through 7, P holds exactly on {sorted(S)} and Q exactly on {sorted(T)}. Every P is Q.";v=S<=T
            # One proposition per draw, polarity balanced by construction.
            truth=i%2==0
            if v!=truth:p="It is false that the following statement holds: "+p
            out.append(dict(id=f"T{family}-{i}",family=family,statement=p,truth=truth))
    rng.shuffle(out)
    return out
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--seed",default="PUBLIC-DEVELOPMENT");p.add_argument("--n",type=int,default=10);a=p.parse_args()
    assert a.n>0 and a.n%2==0
    print(json.dumps(generate(a.seed,a.n),indent=2))
