"""Task generator, second version (CB-956). gen2.py SEED N OUT. Exact keys; written without PenTOME code."""
import random,sys,json,itertools as I,math
import numpy as np
from fractions import Fraction as Fr
from ortools.sat.python import cp_model
seed,N,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]; R=random.Random(seed)
def tie(x): y=abs(x)*10; return abs(y-math.floor(y)-.5)<1e-9
# 1 record: a counter modulo 27 seen through nameless marks, one mark possibly wrong
M=27; U=[u for u in range(M) if u%3]; G=[(u,a,b) for u in U for a in range(M) for b in range(M)]
g=np.array(G); X=np.zeros((60,len(G)),int); a,b=g[:,1].copy(),g[:,2].copy()
for t in range(60): X[t]=a; a,b=g[:,0]*b%M,g[:,0]*(a+b)%M
def fit(tk,rd,e):
    def eq(ix):
        ok=np.ones(len(G),bool)
        for p,q in I.combinations(ix,2): ok&=(X[tk[p]]==X[tk[q]])==(rd[p]==rd[q])
        return ok
    n=range(len(tk)); ok=eq(n)
    if e:
        for d in n: ok=ok|eq([i for i in n if i!=d])
    return ok
def f1():
    while True:
        n=R.randint(7,10); tk=sorted(R.sample(range(40),n)); c=R.randrange(len(G)); v=[int(X[t][c]) for t in tk]; e=R.choice((0,1,1))
        if len(set(v))>n-2: continue
        L=R.sample('ABCDEFGHJKLMNPQRSTUVWXYZ',20); nm={}; 
        for z in v: nm.setdefault(z,L[len(nm)])
        rd=[nm[z] for z in v]
        if e and R.random()<.7: i=R.randrange(n); rd[i]=R.choice([x for x in list(nm.values())+[L[19]] if x!=rd[i]])
        k=int(fit(tk,rd,e).sum())
        if not 1<=k<=4000: continue
        return ('A machine holds two numbers (a, b), each from 0 to 26. At every tick it replaces them by (m·b, m·(a+b)), both reduced modulo 27. The multiplier m is fixed but unknown; it is one of the 18 numbers from 1 to 26 that are not divisible by 3. The starting pair at tick 0 is unknown. A dial shows a symbol for the first number. Different numbers have different symbols and a number always has the same symbol, but nobody knows which symbol belongs to which number. An observer wrote down: %s. %s How many combinations of multiplier and starting pair (m, a, b) are compatible with these notes?'%(', '.join('tick %d: %s'%p for p in zip(tk,rd)),'At most one of these entries may have been written down wrongly (any symbol may have been written instead of the right one).' if e else 'All entries are correct.')),str(k),'word'
# 2 quantity: integer polynomial modulo 27 or 81
def rowspan(rows,m):   # triangular basis of the integer lattice spanned by rows and m*Z^n
    n=len(rows[0]); B=[None]*n
    def add(v):
        v=[x%m for x in v]
        for i in range(n):
            if v[i]%m==0: v[i]=0; continue
            if B[i] is None: B[i]=[0]*i+[m]+[0]*(n-i-1)
            while v[i]:
                q=B[i][i]//v[i]; w=[(x-q*y) for x,y in zip(B[i],v)]; B[i],v=v,w
            if B[i][i]<0: B[i]=[-x for x in B[i]]
            v=[x%m if j>i else 0 for j,x in enumerate(v)]
    for r in rows: add(r)
    for i in range(n):
        if B[i] is None: B[i]=[0]*i+[m]+[0]*(n-i-1)
    return B
def inspan(v,B,m):
    v=[x%m for x in v]
    for i in range(len(v)):
        if v[i]%B[i][i]: return False
        q=v[i]//B[i][i]; v=[x-q*y for x,y in zip(v,B[i])]
    return True
def span_ok(rows,m):
    B=rowspan(rows,m)
    for _ in range(6):      # close under multiples that leave the triangular form
        ex=[[x*(m//B[i][i]) for x in B[i]] for i in range(len(B))]; C=rowspan(rows+B+ex,m)
        if C==B: break
        B=C
    return B
WQ=[]
def f2():
    while True:
        if not WQ: WQ.extend(R.sample([0,0,1,2],4))
        k=R.choice((3,4)); m=3**k; d=R.choice((2,3)); mon=[(i,j) for i in range(d+1) for j in range(d+1-i)]; r=R.randint(len(mon)-2,len(mon)+5)
        pts=R.sample(list(I.product(range(0,m),repeat=2)),r); q=(R.randrange(m),R.randrange(m))
        if q in pts: continue
        row=lambda p:[pow(p[0],i,m)*pow(p[1],j,m)%m for i,j in mon]; B=span_ok([row(p) for p in pts],m); t=next(t for t in range(k+1) if inspan([3**t*x for x in row(q)],B,m))
        if (t if t<2 else 2)!=WQ[0]: continue
        WQ.pop(0); co=[R.randrange(m) for _ in mon]; f=lambda p:sum(c*x for c,x in zip(co,row(p)))%m
        return ('A quantity Q depends on two whole numbers a and b. It is given by a polynomial in a and b with whole-number coefficients and total degree at most %d, and only its remainder on division by %d is reported. Reported values: %s. What is the reported value at (a, b) = (%d, %d)? If the reports fix it, answer with that number. If they do not, answer "OPEN n", where n is how many different values are still possible.'%(d,m,'; '.join('Q(%d, %d) = %d'%(*p,f(p)) for p in pts),*q)),str(f(q)) if t==0 else 'OPEN %d'%3**t,'word'
# 3 conversation: three people, statements about earlier knowledge
FN={'their sum':lambda x,y:x+y,'their product':lambda x,y:x*y,'their difference (larger minus smaller)':lambda x,y:y-x,'the larger number':lambda x,y:y,'their greatest common divisor':lambda x,y:math.gcd(x,y),'the sum of their squares':lambda x,y:x*x+y*y,'the remainder of their sum on division by 7':lambda x,y:(x+y)%7,'the smaller number':lambda x,y:x}
def f3():
    while True:
        lo=R.choice((1,2)); hi=R.randint(18,40); fs=R.sample(list(FN),3); W=[(x,y) for x in range(lo,hi+1) for y in range(x+1,hi+1)]; nm=['Ana','Ben','Cleo']; cur=W; prev=None; talk=[]; nov=0; last=None
        def kn(P,i,w): f=FN[fs[i]]; return sum(f(*p)==f(*w) for p in P)==1
        def cache(P,i):
            from collections import Counter
            f=FN[fs[i]]; c=Counter(f(*p) for p in P); return lambda w:c[f(*w)]==1
        def foresee(P,i,j):   # i knows in P that j does not know
            f=FN[fs[i]]; k=cache(P,j); bad={f(*p) for p in P if k(p)}; return lambda w:f(*w) not in bad
        for s in range(R.randint(4,6)):
            i=R.randrange(3)
            while i==last: i=R.randrange(3)
            k=cache(cur,i); op=[('%s: "I do not know the numbers."'%nm[i],[p for p in cur if not k(p)],0),('%s: "I know the numbers."'%nm[i],[p for p in cur if k(p)],0)]
            if prev is not None:
                fo=foresee(prev,i,last); op+=[('%s: "I knew before you spoke, %s, that you would not know the numbers."'%(nm[i],nm[last]),[p for p in cur if fo(p)],1)]*2 if 'do not know' in talk[-1] else []
            j=R.choice([z for z in range(3) if z!=i]); fo2=foresee(cur,i,j); op.append(('%s: "I can tell that %s does not know the numbers now."'%(nm[i],nm[j]),[p for p in cur if fo2(p)],1))
            op=[o for o in op if 0<len(o[1])<len(cur)]
            if not op: break
            o=R.choice(op); talk.append(o[0]); nov+=o[2]; prev,cur,last=cur,o[1],i
        if len(talk)<4 or nov<2 or not 1<=len(cur)<=25: continue
        return ('Two different whole numbers are chosen, both from %d to %d. Ana is told only %s, Ben only %s, and Cleo only %s. All three know all of this, reason perfectly and speak the truth, and everybody hears everything. They say in turn: %s You hear the conversation and know the rules. How many pairs of numbers are still possible for you? (Count a pair once, without regard to order.)'%(lo,hi,*fs,' '.join(talk))),str(len(cur)),'word'
# 4 statements with numbers: smallest or largest possible count
NM='blickets daxes wugs toves mimsies zorps fendles glorps'.split()
def f4():
    while True:
        P=R.sample(NM,5); tr={p:R.random()*.5+.3 for p in P}; world=[{i for i,p in enumerate(P) if R.random()<tr[p]} for _ in range(R.randint(18,40))]; cs=[]; seen=set()
        for _ in range(R.randint(7,9)):
            i,j=R.sample(range(5),2); l=R.choice([z for z in range(5) if z not in(i,j)]); k=R.choice(('n','n','atl','atm','notatm','both','neither','tri'))
            F={'n':(lambda t,i=i:i in t,'There are exactly %d %s.',(i,),'='),'atl':(lambda t,i=i,j=j:i in t and j in t,'At least %d %s are %s.',(i,j),'>'),'atm':(lambda t,i=i,j=j:i in t and j in t,'At most %d %s are %s.',(i,j),'<'),'notatm':(lambda t,i=i,j=j:i in t and j not in t,'At most %d of the %s are not %s.',(i,j),'<'),'both':(lambda t,i=i,j=j:i in t and j in t,'Exactly %d of the %s are %s.',(i,j),'='),'neither':(lambda t,i=i,j=j:i not in t and j not in t,'Exactly %d things are neither %s nor %s.',(i,j),'='),'tri':(lambda t,i=i,j=j,l=l:i in t and j in t and l in t,'At least %d things are %s, %s and %s at once.',(i,j,l),'>')}[k]
            if (k,frozenset(F[2])) in seen: continue
            seen.add((k,frozenset(F[2]))); n=sum(F[0](t) for t in world); n+=0 if F[3]=='=' else (-R.randint(0,1) if F[3]=='>' else R.randint(0,2)); n=max(n,0); cs.append((F[1]%(n,*[P[z] for z in F[2]]),F[0],F[3],n))
        i,j,l=R.sample(range(5),3); obj,ot=R.choice(((lambda t:i in t and j in t,'%s that are %s'%(P[i],P[j])),(lambda t:i in t and j not in t,'%s that are not %s'%(P[i],P[j])),(lambda t:i in t and (j in t or l in t),'%s that are %s or %s (or both)'%(P[i],P[j],P[l])),(lambda t:i in t and j in t and l not in t,'%s that are %s but not %s'%(P[i],P[j],P[l]))))
        T=[frozenset(z for z in range(5) if x>>z&1) for x in range(32)]; res={}
        for s in (1,-1):
            m=cp_model.CpModel(); v=[m.NewIntVar(0,200,'') for _ in T]; m.Add(sum(v)==len(world))
            for _,f,o,n in cs: e=sum(x for x,t in zip(v,T) if f(t)); m.Add(e==n if o=='=' else e>=n if o=='>' else e<=n)
            e=sum(x for x,t in zip(v,T) if obj(t)); m.Minimize(s*e); S=cp_model.CpSolver(); S.parameters.num_workers=1; r=S.Solve(m); assert r==cp_model.OPTIMAL; res[s]=int(S.Value(e))
        lo,hi=res[1],res[-1]; w=R.choice(('smallest','largest')); k=lo if w=='smallest' else hi
        if hi-lo<2 or (w=='smallest' and lo==0) or len(cs)<6: continue
        return ('A box holds exactly %d things. Each thing may belong to any number of these kinds, or to none: %s. %s What is the %s possible number of %s?'%(len(world),', '.join(P),' '.join(c[0] for c in cs),w,ot)),str(k),'word'
# 5 evidence: who copied whom, and what was never mentioned
def f5():
    while True:
        n=R.choice((3,4)); pr,tp,fp,cp=R.choice((5,10,20,30,40)),R.choice((60,70,80,90)),R.choice((10,20,30)),R.choice((20,30,40,50,60)); p,z,g,c=(Fr(x,100) for x in (pr,tp,fp,cp))
        mode=R.randrange(3); rep=[1]*n
        if mode: rep=[int(R.random()<.7) for _ in range(n)]
        if not 0<sum(rep): continue
        def lik(q):      # probability of the reports in order, given the rate of "yes" in an honest test
            L=Fr(1)
            for i,r in enumerate(rep):
                own=q if r else 1-q; L*=own if i==0 else (1-c)*own+c*Fr(sum(x==r for x in rep[:i]),i)
            return L
        txt='In a region, %d%% of wells are contaminated. An honest test says "contaminated" for %d%% of contaminated wells and for %d%% of clean wells. %d inspectors report on the same well, one after the other. The first tests honestly. Each later inspector, independently, with probability %d%% does not test but repeats the report of one earlier inspector, chosen at random among all earlier ones; otherwise the inspector makes an independent honest test.'%(pr,tp,fp,n,cp)
        if mode<2:
            post=p*lik(z)/(p*lik(z)+(1-p)*lik(g)); txt+=' The reports, in order, are: %s.'%', '.join('"contaminated"' if r else '"clean"' for r in rep)
        else:
            # only the number of "contaminated" reports is told, and only if at least one
            s=sum(rep); tot=[Fr(0),Fr(0)]
            for rr in I.product((0,1),repeat=n):
                if sum(rr)!=s: continue
                keep=rep[:]; rep[:]=rr; tot[0]+=lik(z); tot[1]+=lik(g); rep[:]=keep
            post=p*tot[0]/(p*tot[0]+(1-p)*tot[1]); txt+=' You learn only that exactly %d of the %d reports say "contaminated", not which ones.'%(s,n)
        if tie(float(post*100)): continue
        return txt+' What is the probability that the well is contaminated? Answer in per cent, rounded to one decimal.','%.1f'%float(post*100),'num'
# 6 comparison: what a fair comparison can and cannot show about single patients
def f6():
    while True:
        gs=['mild','moderate','severe'][:R.choice((2,3))]; rows=[]
        for i,nme in enumerate(gs):
            n1,n2=R.choice((20,40,50,80,100,200)),R.choice((20,40,50,80,100,200)); x=max(.08,min(.95,.8-.25*i+R.uniform(-.1,.1))); e=R.uniform(-.2,.25); rows.append((nme,round(n1*max(.05,min(.97,x+e))),n1,round(n2*x),n2))
        kind=R.choice(('all','A','B')); w=[r[2]+r[4] if kind=='all' else r[2] if kind=='A' else r[4] for r in rows]; W=sum(w); pa=[Fr(r[1],r[2]) for r in rows]; pb=[Fr(r[3],r[4]) for r in rows]; side=R.choice(('smallest','largest'))
        v=sum(Fr(x,W)*(max(Fr(0),a-b) if side=='smallest' else min(a,1-b)) for x,a,b in zip(w,pa,pb))*100
        if tie(float(v)) or v==0 or (side=='smallest' and all(a>=b for a,b in zip(pa,pb))): continue
        who={'all':'all patients in the table','A':'the patients who were given A','B':'the patients who were given B'}[kind]
        return ('Doctors chose between treatments A and B after judging how ill each patient was. Within a severity group the choice was as good as random, and nothing else influenced it. Recoveries: %s. Take the observed rates as the true rates. Call a patient "helped by A" if the patient recovers when given A but would not recover when given B. The data do not fix how many patients are of this kind. Among %s, what is the %s possible percentage of patients helped by A? Use all the information given. Answer in per cent, rounded to one decimal.'%('; '.join('%s: A %d of %d, B %d of %d'%r for r in rows),who,side)),'%.1f'%float(v),'num'
T=[]
for name,f in (('record',f1),('quantity',f2),('conversation',f3),('statements',f4),('evidence',f5),('comparison',f6)):
    for i in range(N): q,k,ty=f(); T.append(dict(id='%s-%02d'%(name,i+1),family=name,question=q,key=k,type=ty))
json.dump(T,open(out,'w'),indent=1,ensure_ascii=False)
