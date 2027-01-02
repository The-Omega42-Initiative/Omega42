"""How much memory does a witness with one yes/no switch need to know its world at every tick? (CB-954)
The memory is a list of the last 9 or 12 answers, restricted to the lists that the world can produce. It has no clock and no reset."""
T={1,2,3,4}
def run(laws,n):
    def bits(u,a,b,N):
        w=[]
        for _ in range(N): w.append(int(a in T)); a,b=u*b%9,u*(a+b)%9
        return tuple(w)
    full={bits(u,a,b,24+n) for u in laws for a in range(9) for b in range(9)}
    V=sorted({w[t:t+n] for w in full for t in range(24)}); S=set(V)
    suf={}                                    # every factor -> one valid list that ends with it
    for v in V:
        for j in range(n+1): suf.setdefault(v[n-j:],v)
    def step(v,b):
        x=v[1:]+(b,)
        for j in range(n+1):
            if x[j:] in suf: return suf[x[j:]]
    worst=0
    for w in full:                            # start with every possible memory content, right or wrong
        cur=set(V); t=0
        while cur!={w[t-n:t]} if t>=n else True:
            cur={step(v,w[t]) if t<len(w) else None for v in cur}; t+=1
            assert t<=n, 'not settled'
        worst=max(worst,t)
        for s in range(t,24): cur={step(v,w[s]) for v in cur}; assert cur=={w[s+1-n:s+1]}
    histories={w[:24] for w in full}
    # on valid memories each answer acts one-to-one, so correct running loses nothing
    for b in (0,1):
        img=[v[1:]+(b,) for v in V if v[1:]+(b,) in S]; 
    succ={}
    for w in full:
        for t in range(24-1): succ.setdefault(w[t:t+n],set()).add(w[t+1:t+1+n])
    assert all(len(x)==1 for x in succ.values()) and len({next(iter(x)) for x in succ.values()})==len(succ)
    print('laws',laws,'memory states',len(V),'histories',len(histories),'settled from any content after',worst,'answers')
run((1,),9); run((1,8),11); run((1,2,4,5,7,8),12)
