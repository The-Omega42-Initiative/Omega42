import random,itertools,json,pathlib
r=random.Random(9321148)
def seq(a,b,u,c):
 out=[]
 for i in range(10):
    out.append(a)
    s=u if i<c else -u
    a,b=s*b%9,s*(a+b)%9
 return tuple(out)
def bank(u,C):
 return [(a,b,s,c,seq(a,b,s,c)) for a,b,s,c in itertools.product(range(9),range(9),u,C)]
intro="""Solve each independent case. The world starts with any (a,b) in {0,...,8} squared. Tick 0 shows a. The transition FROM tick i updates both coordinates simultaneously to (s*b, s*(a+b)) mod 9. It uses s=u when i<c and s=-u thereafter. U lists possible initial multipliers. C lists allowed change ticks (10 means no change before the record ends). Each record gives first coordinates at ticks 0 through 9 in order. A dot is unobserved and costs nothing.
For D or L a single record has AT MOST e incorrect visible digits total. For T, at least two of three named sources report every one of their visible digits correctly. The remaining source is unrestricted. The three records refer to the same timeline. Count each possible tuple (a,b,u,c) ONCE, regardless of how many faults or sources can explain it. Query xj asks for the true first coordinate at tick j. Other queries ask for a, b, u or c.
Output per item: ID, number of surviving tuples, unique queried value if fixed across all survivors or OPEN if it varies or NONE if inconsistent, and probability (0 to 1) your entire row is right. Use one plain line per item, e.g. Q00 7 OPEN 0.61. No explanation. No tools or code execution after reading this page. Work independently without seeking external information.
"""
lines=[];key={};meta=[]
for typ in ['D','L','T']:
 for j,goal in enumerate(['unique','open','fixed','open','none','unique']):
    U=([1,2,4,5,7,8],[1,2,4,5,7,8],[1,2,4,5,7,8],[1,2,4,5,7,8],[1,2,4,5,7,8],[1,2,4,5,7,8])[j]
    C=[10] if typ=='D' else ([1,3,5,7,9] if typ=='L' else [2,4,6,10])
    W=bank(U,C); e=(1 if j!=3 else 2)
    for rep in range(5000):
        a,b,u,c,w=r.choice(W)
        def obs(n,v):
            idx=r.sample(range(10),n)
            return ''.join(str(v[i]) if i in idx else '.' for i in range(10))
        def bad(o,k):
            o=list(o)
            for i in r.sample([i for i,x in enumerate(o) if x!='.'],k):o[i]=str((int(o[i])+r.randint(1,8))%9)
            return ''.join(o)
        if typ=='T':
            R=[obs(r.choice([2,3,4]),w) for _ in range(2)]+[obs(4,r.choice(W)[4])]
            if goal=='none':R[0]=bad(R[0],1)
            r.shuffle(R)
        else:R=[bad(obs(r.randint(5,9),w),e+int(goal=='none'))]
        def fits(t):
            d=[sum(x!='.' and int(x)!=y for x,y in zip(o,t[4])) for o in R]
            return d.count(0)>=2 if typ=='T' else d[0]<=e
        S=[t for t in W if fits(t)]
        if not {'none':len(S)==0,'unique':len(S)==1,'open':4<=len(S)<=26,'fixed':3<=len(S)<=12}[goal]:continue
        qs=['b','u']+(['c'] if len(C)>1 else [])+['x'+str(i) for i in range(10) if all(o[i]=='.' for o in R)]
        r.shuffle(qs)
        for q in qs:
            v={t['abuc'.index(q)] if len(q)==1 else t[4][int(q[1])] for t in S}
            if (len(v)>1)==(goal=='open'):break
        else:continue
        row=f"{typ} U={','.join(map(str,U))} C={','.join(map(str,C))} "+('' if typ=='T' else f'e={e} ')+' / '.join(R)+' ask '+q
        lines.append((row,[len(S),str(next(iter(v))) if len(v)==1 else 'OPEN' if v else 'NONE'],[typ,U,C,e,R,q]));break
    else:raise Exception((typ,j))
r.shuffle(lines)
for i,(_,k,m) in enumerate(lines):key['Q%02d'%(i+1)]=k;meta.append(m)
open('keys.json','w').write(json.dumps(key));open('inputs.json','w').write(json.dumps(meta))
open('items','w').write(intro+'\n'+'\n'.join('Q%02d '%(i+1)+l[0] for i,l in enumerate(lines))+'\n')
