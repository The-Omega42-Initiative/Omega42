"""Task generator of the first-stage trial (CB-956). gen.py SEED_HEX N_PER_FAMILY OUT. Exact keys by enumeration."""
import random, sys, json, itertools as I, math
from fractions import Fraction as Fr
seed,N,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]; R=random.Random(seed)
# F1 a record of a hidden counter
def f1():
    while True:
        laws=sorted(R.sample((1,2,4,5,7,8),R.choice((2,3,4)))); S=sorted(R.sample(range(9),R.choice((3,4,5)))); n=R.randint(4,8)
        tk=sorted(R.sample(range(14),n)); u,a,b=R.choice(laws),R.randrange(9),R.randrange(9)
        def run(u,a,b,T=40):
            o=[]
            for _ in range(T): o.append(a); a,b=u*b%9,u*(a+b)%9
            return o
        x=run(u,a,b); rd=[int(x[t] in S) for t in tk]; C=[(c,run(*c)) for c in I.product(laws,range(9),range(9))]
        al=[(c,o) for c,o in C if [int(o[t] in S) for t in tk]==rd]
        k=R.randrange(3); t=R.randrange(15,30)
        if k==0: v=R.choice(laws); q='the multiplier is %d'%v; h=lambda c,o:c[0]==v
        elif k==1: q='the counter shows a multiple of 3 (0, 3 or 6) in first place at tick %d'%t; h=lambda c,o:o[t]%3==0
        else: s=R.randrange(0,14); q='the first number at tick %d equals the first number at tick %d'%(s,t); h=lambda c,o:o[s]==o[t]
        z=[h(c,o) for c,o in al]; key='CERTAIN' if all(z) else 'IMPOSSIBLE' if not any(z) else 'UNDETERMINED'
        if key!=want[0]: continue
        want.pop(0)
        return ('A machine holds two numbers (a, b), each from 0 to 8. At every tick it replaces them by (m·b, m·(a+b)), both reduced modulo 9, where the multiplier m is fixed but unknown. It is one of %s. The starting pair (tick 0) is unknown. A lamp is lit exactly when the first number is one of %s. The lamp was checked at these ticks (1 = lit, 0 = dark): %s. Consider the claim: "%s". Given only this, is the claim CERTAIN, IMPOSSIBLE or UNDETERMINED?'%(laws,S,', '.join('tick %d: %d'%p for p in zip(tk,rd)),q)),key,'word'
# F2 an unknown quantity
def f2():
    m=9; d=R.choice((1,2)); mon=[(i,j) for i in range(d+1) for j in range(d+1-i)]
    while True:
        co=[R.randrange(9) for _ in mon]; f=lambda c,a,b:sum(z*a**i*b**j for z,(i,j) in zip(c,mon))%9
        r=R.randint(2,4) if d==1 else R.randint(5,8); pts=R.sample(list(I.product(range(9),repeat=2)),r); q=R.choice([p for p in I.product(range(9),repeat=2) if p not in pts])
        # values at q over all coefficient vectors that vanish on the points: an ideal of Z/9
        sp={tuple([0]*(r+1))}
        for i,j in mon:
            g=[a**i*b**j%9 for a,b in pts]+[q[0]**i*q[1]**j%9]; sp={tuple((x+c*y)%9 for x,y in zip(s,g)) for s in sp for c in range(9)}
        n=len({s[-1] for s in sp if not any(s[:-1])})
        if n!=want2[0]: continue
        want2.pop(0); v=f(co,*q); key=str(v) if n==1 else 'OPEN %d'%n
        return ('A quantity Q depends on two whole numbers a and b. It is given by a polynomial in a and b with whole-number coefficients and total degree at most %d, and only its remainder on division by 9 is reported. Reported values: %s. What is the reported value at (a, b) = (%d, %d)? If the reports fix it, answer with that number. If they do not, answer "OPEN n", where n is how many different values are still possible.'%(d,'; '.join('Q(%d, %d) = %d'%(a,b,f(co,a,b)) for a,b in pts),*q)),key,'word'
# F3 a conversation about hidden numbers
FN={'the sum':lambda x,y:x+y,'the product':lambda x,y:x*y,'the difference (larger minus smaller)':lambda x,y:y-x,'the larger number':lambda x,y:y,'the greatest common divisor':lambda x,y:math.gcd(x,y),'the sum of the squares':lambda x,y:x*x+y*y}
def f3():
    while True:
        lo=R.choice((1,2)); hi=R.randint(9,16); A,B=R.sample(list(FN),2); W=[(x,y) for x in range(lo,hi+1) for y in range(x+R0,hi+1)]; w=R.choice(W); cur=W; talk=[]
        fa,fb=FN[A],FN[B]
        kn=lambda P,f,w:sum(f(*p)==f(*w) for p in P)==1
        L=R.choice((3,4,5))
        for i in range(L):
            nm,f=(('Ana',fa),('Ben',fb))[i%2]; k=kn(cur,f,w); nxt=[p for p in cur if kn(cur,f,p)==k]
            talk.append((nm,k)); cur=nxt
        if not 2<=sum(not k for _,k in talk) or len(cur)>7 or not any(k for _,k in talk) and R.random()<.7: continue
        if talk[0][1]: continue
        return ('Two different whole numbers are chosen, both from %d to %d. Ana is told only %s of the two numbers. Ben is told only %s. Both know all of this, both reason perfectly and both speak the truth. They say in turn: %s. You hear the conversation and know the rules. How many pairs of numbers are still possible for you? (Count a pair once, without regard to order.)'%(lo,hi,A,B,' '.join('%s: "%s"'%(n,'I know both numbers.' if k else 'I do not know both numbers.') for n,k in talk))),str(len(cur)),'word'
R0=1
# F4 quantified statements
NM='blickets daxes wugs toves mimsies zorps fendles glorps'.split()
def f4():
    while True:
        P=R.sample(NM,4); T=list(range(1,16)); has=lambda t,i:t>>i&1
        def st():
            i,j=R.sample(range(4),2); k=R.choice(('all','no','some','somenot','only','allorn'))
            if k=='allorn':
                l=R.choice([x for x in range(4) if x not in (i,j)]); return ('Every one of the %s is one of the %s or one of the %s (or both).'%(P[i],P[j],P[l]),'A',lambda t:has(t,i) and not has(t,j) and not has(t,l))
            tx={'all':'All %s are %s.','no':'No %s are %s.','some':'Some %s are %s.','somenot':'Some %s are not %s.','only':'Only %s are %s.'}[k]%(P[i],P[j])
            f={'all':lambda t:has(t,i) and not has(t,j),'no':lambda t:has(t,i) and has(t,j),'some':lambda t:has(t,i) and has(t,j),'somenot':lambda t:has(t,i) and not has(t,j),'only':lambda t:has(t,j) and not has(t,i)}[k]
            return (tx,'A' if k in('all','no','only') else 'E',f)
        pr=[st() for _ in range(5)]; cl=st()
        if len({p[0] for p in pr+[cl]})<6 or sum(p[1]=='E' for p in pr)<1: continue
        ok=[t for t in range(16) if not any(p[1]=='A' and p[2](t) for p in pr)]   # allowed kinds; 16 kinds incl. 'none'
        if any(p[1]=='E' and not any(p[2](t) for t in ok) for p in pr): continue
        Ex=[p for p in pr if p[1]=='E']
        def sat(ok2): return all(any(p[2](t) for t in ok2) for p in Ex)
        if cl[1]=='A': canF=any(cl[2](t) for t in ok); canT=sat([t for t in ok if not cl[2](t)])
        else: canT=any(cl[2](t) for t in ok); canF=sat([t for t in ok if not cl[2](t)])
        key='FOLLOWS' if not canF else 'CONTRADICTED' if not canT else 'NEITHER'
        if key!=want4[0]: continue
        if key!='NEITHER':   # every premise set must need at least two premises
            def dec(q):
                o=[t for t in range(16) if not any(p[1]=='A' and p[2](t) for p in q)]; X=[p for p in q if p[1]=='E']; s=lambda o2:all(any(p[2](t) for t in o2) for p in X)
                if cl[1]=='A': F=any(cl[2](t) for t in o); Tt=s([t for t in o if not cl[2](t)])
                else: Tt=any(cl[2](t) for t in o); F=s([t for t in o if not cl[2](t)])
                return not F or not Tt
            if any(dec(list(q)) for q in I.combinations(pr,1)): continue
        want4.pop(0)
        return ('Take these statements as true: %s. Statements with "all", "no", "only" or "every" do not by themselves say that anything of the kind exists. "Some" means at least one. Consider: "%s" Does it FOLLOW from the statements, is it CONTRADICTED by them, or NEITHER? Answer FOLLOWS, CONTRADICTED or NEITHER.'%(' '.join(p[0] for p in pr).rstrip('.'),cl[0])),key,'word'
# F5 what the evidence is worth
def f5():
    k=next(c5)
    if k==0:
        pr,tp,fp,cp=R.choice((2,5,10,20,30)),R.choice((80,85,90,95)),R.choice((5,10,15,20)),R.choice((40,50,60,70,80))
        p,a,b,c=(Fr(z,100) for z in (pr,tp,fp,cp)); l=lambda q:q*(c+(1-c)*q); post=p*l(a)/(p*l(a)+(1-p)*l(b))
        t='In a region, %d%% of wells are contaminated. A laboratory test reports contamination for %d%% of contaminated wells and for %d%% of clean wells. Two reports on one well both say "contaminated". The first laboratory really tested it. The second laboratory, with probability %d%%, only copied the first report; otherwise it tested independently with the same error rates. What is the probability that the well is contaminated?'%(pr,tp,fp,cp)
    elif k==1:
        n=R.choice((4,5,6)); o=R.randint(2,n-2); w=R.choice((2,3)); car=Fr(1,n)
        # contestant picks 1; host opens o of the others without prize, the lowest-numbered possible ones with probability q, otherwise a random allowed set
        q=Fr(R.choice((25,50,75,100)),100); opened=tuple(sorted(R.sample(range(2,n+1),o))); tot=Fr(0); hit=Fr(0); tgt=R.choice([d for d in range(2,n+1) if d not in opened])
        for c in range(1,n+1):
            al=[d for d in range(2,n+1) if d!=c]; sets=list(I.combinations(al,o)); pr2=(q if tuple(al[:o])==opened else 0)+((1-q)/len(sets) if opened in sets else 0); tot+=car*pr2
            if c==tgt: hit+=car*pr2
        if tot==0 or hit==0: c5.back(1); return f5()
        post=hit/tot
        t='A prize is behind one of %d doors, each equally likely. You choose door 1. The host knows where the prize is and must open exactly %d other doors that do not hide it. Before the show the host tossed a biased coin. With probability %d%% he opens the lowest-numbered doors he is allowed to open. Otherwise he picks at random among all allowed choices. He opens %s. What is the probability that the prize is behind door %d?'%(n,o,int(q*100),'doors '+', '.join(map(str,opened)),tgt)
    else:
        n=R.choice((3,4,5)); pr=R.choice((20,30,40,50,60)); s=R.choice((60,70,80,90)); f=R.choice((5,10,20,30)); p=Fr(pr,100); z=Fr(s,100); g=Fr(f,100)
        # a firm runs n independent trials of a drug and publishes only one favourable result, if there is one
        L1=1-(1-z)**n; L0=1-(1-g)**n; post=p*L1/(p*L1+(1-p)*L0)
        t='Of the medicines a company develops, %d%% work. A single trial comes out favourable with probability %d%% if the medicine works and %d%% if it does not. For each medicine the company runs %d independent trials. If at least one is favourable it publishes exactly one favourable trial and never mentions the others. If none is favourable it publishes nothing. You know this policy. The company has published a favourable trial of a new medicine. What is the probability that the medicine works?'%(pr,s,f,n)
    return t+' Answer in per cent, rounded to one decimal.','%.1f'%float(post*100),'num'
# F6 a fair comparison
def f6():
    while True:
        G=['mild','moderate','severe'][:R.choice((2,3))]; rows=[]; 
        for i,g in enumerate(G):
            n1=R.choice((20,40,50,80,100,200)); n2=R.choice((20,40,50,80,100,200)); b=.9-.25*i+R.uniform(-.1,.1); e=R.uniform(-.12,.12); rows.append((g,round(n1*min(.98,b+e)),n1,round(n2*min(.98,b)),n2))
        crude=Fr(sum(r[1] for r in rows),sum(r[2] for r in rows))-Fr(sum(r[3] for r in rows),sum(r[4] for r in rows)); tot=sum(r[2]+r[4] for r in rows)
        kind=R.choice(('all','A')); wt=[Fr(r[2]+r[4],tot) if kind=='all' else Fr(r[2],sum(x[2] for x in rows)) for r in rows]
        adj=sum(w*(Fr(r[1],r[2])-Fr(r[3],r[4])) for w,r in zip(wt,rows))
        if abs(float(adj-crude))<.03 or crude*adj>0 and R.random()<.5: continue
        who='every patient in the table had been given A rather than B' if kind=='all' else 'the patients who were given A had been given B instead'
        ask=('By how many percentage points would the recovery rate of all patients together have been higher with A for everyone than with B for everyone?' if kind=='all' else 'Consider only the patients who were given A. By how many percentage points is their recovery rate higher than it would have been if they had all been given B instead?')
        return ('Doctors chose between treatments A and B after judging how ill each patient was. Within a severity group the choice was as good as random, and nothing else influenced it. Recoveries: %s. %s Use the observed rates as they are. Give a negative number if it would have been lower. Answer in percentage points, rounded to one decimal.'%('; '.join('%s: A %d of %d, B %d of %d'%r for r in rows),ask)),'%.1f'%float(adj*100),'num'
class Cyc:
    def __init__(s): s.i=-1
    def __next__(s): s.i+=1; return s.i%3
    def back(s,n): s.i-=n
c5=Cyc(); third=lambda a:sum(([x]*((N+2)//3) for x in a),[])[:]
want=third(['CERTAIN','IMPOSSIBLE','UNDETERMINED']); R.shuffle(want); want2=third([1,3,9]); want2=[R.choice((1,1,3,9)) for _ in range(N)]; want4=third(['FOLLOWS','CONTRADICTED','NEITHER']); R.shuffle(want4)
T=[]
for name,f in (('record',f1),('quantity',f2),('conversation',f3),('statements',f4),('evidence',f5),('comparison',f6)):
    for i in range(N): q,k,ty=f(); T.append(dict(id='%s-%02d'%(name,i+1),family=name,question=q,key=k,type=ty))
json.dump(T,open(out,'w'),indent=1,ensure_ascii=False)
