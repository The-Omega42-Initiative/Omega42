from pathlib import Path
import hashlib,json,random,itertools
def hist(a,b,u,c):
 y=[]
 for i in range(10):
    y.append(a)
    s=u if i<c else -u
    a,b=s*b%9,s*(a+b)%9
 return ''.join(map(str,y))
def select(w,inds):return ''.join(x if j in inds else '.' for j,x in enumerate(w))
def survivors(R,W,k):
 def matches(v):
    errs=[sum(x!='.' and x!=y for x,y in zip(z,v)) for z in R]
    return sorted(errs)[1]==0 if k=='T' else errs[0]<=1
 return [x for x,y in W.items() if matches(y)]
def query(x,q): return str(x[2 if q=='u' else 3]) if q in ('u','c') else hist(*x)[int(q[1])]
def value(S,q):
 vals={query(x,q) for x in S}
 return 'NONE' if not vals else next(iter(vals)) if len(vals)==1 else 'OPEN'
P="""Each line describes a separate Fibonacci world. The starting pair (a,b) has digits 0..8. Tick 0 shows a. Update FROM tick i to tick i+1 by (a,b) -> (s*b,s*(a+b)) modulo 9. The unknown multiplier s is u until i reaches c, then -u, with u in {1,2,4,5,7,8}. D has c=10 (unchanged). For L and T, c can be 2,4,6,8 or 10. Report strings give tick 0..9 first coordinates in order. Dots are absent readings. For D and L at most ONE visible digit is incorrect. For T at least TWO of three source strings are completely correct where visible, third unrestricted.
For each line answer twice, first from the reports alone and then also enforcing a separate TRUSTED late reading xj=d. It always refers to this same timeline, without consuming the error allowance. Question asks for u, c or a true coordinate xj. Give the unique value shared by every fitting tuple (a,b,u,c), or OPEN if answers vary, or NONE if no tuple fits.
For EACH verdict supply supporting tuples written as four comma-separated integers. Fixed value requires one fitting tuple. OPEN requires two fitting tuples separated by / with DIFFERENT answers to the question. NONE requires a dash. Also give confidence 0..1 that the verdict and its tuple evidence are correct.
Plain line format: ID verdict evidence confidence | revised_verdict revised_evidence confidence. For instance Z OPEN 1,2,1,4/5,3,2,6 0.61 | NONE - 0.6. No explanation. No tools after reading.\n"""
G="""Use the following internal method. Separate what the world allows from what the reports reveal. Trace the update, keep a rival law or start alive, and seek a counterexample to the first conclusion. Check each witness forwards against the original reports. To reject all possibilities, test every admissible source pair or possible error location. For late evidence filter the earlier survivors, never discard the original constraints. Check confidence against untested alternatives before finalising."""
F="""Use the following formatting conventions. Keep each response on its own line in the order given on the page. Use standard digits, upper case words where requested, ordinary commas without extra spaces within a tuple and the slash between tuples. Put a space before and after the vertical bar. Keep probabilities in decimal form with a leading zero where appropriate. Return the requested lines without a title, footnotes, column headings or a preface."""
for block,seed in enumerate([67053,230572],1):
 r=random.Random(seed);tasks=[]
 for k in 'DLT':
    W={x:hist(*x) for x in itertools.product(range(9),range(9),[1,2,4,5,7,8],[10] if k=='D' else [2,4,6,8,10])}
    for before,after in [('many','one'),('many','many'),('one','none'),('many','none')]:
        for _ in range(8000):
            w=r.choice(list(W.values()))
            if k=='T':
                R=[select(w,r.sample(range(10),3)) for _ in [1,2]]+[select(r.choice(list(W.values())),r.sample(range(10),3))]
                r.shuffle(R)
            else:
                inds=r.sample(range(10),r.choice([5,6,7])); a=r.choice(inds)
                R=[select(w[:a]+str((int(w[a])+r.randrange(1,9))%9)+w[a+1:],inds)]
            S=survivors(R,W,k)
            if len(S)>18:continue
            qs=['u']+(['c'] if k!='D' else [])+['x'+str(j) for j in range(10) if all(z[j]=='.' for z in R)]
            r.shuffle(qs)
            options=[]
            for q in qs:
                if (value(S,q)=='OPEN')!=(before=='many'):continue
                for j in range(10):
                    if q=='x'+str(j) or not all(z[j]=='.' for z in R):continue
                    for d in range(9):
                        A=[x for x in S if W[x][j]==str(d)]
                        if len(A)>=len(S):continue
                        v=value(A,q)
                        if (after=='one' and v.isdigit()) or (after=='many' and v=='OPEN') or (after=='none' and not A):options.append([k,R,q,j,d,S,A,value(S,q),v])
            if options:tasks.append(r.choice(options));break
        else:raise RuntimeError(k)
 r.shuffle(tasks)
 txt=P+'\n'.join(f"{i+1:02d} {k} {' / '.join(R)} ask {q} late x{j}={d}" for i,(k,R,q,j,d,*_) in enumerate(tasks))+'\n'
 Path(f'key{block}.json').write_text(json.dumps(tasks))
 for arm in range(3):
    Path(f'/tmp/r{block}{arm}.txt').write_text([G,F,''][(arm+block)%3]+'\n'+txt)
