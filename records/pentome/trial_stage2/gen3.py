"""Stage-two task generator (CB-957), structure instead of arithmetic. gen3.py SEED N_PER_CELL OUT LEVELS(json)
Cells: family x ground. Ground 'native' hides the Fibonacci world modulo 3 (its eight moving states under T, with a second linear move);
'foreign' hides a world of the same size, the same first move and the same cycle type of the second move, but not isomorphic to any native one.
Keys by enumeration. No PenTOME code."""
import random,sys,json,itertools as I
import numpy as np
K=8; PERM=np.array(list(I.permutations(range(K))),dtype=np.int8)
# ---- grounds: states are numbered along the 8-cycle of the first move, so move 1 is always s -> s+1
St=[]; s=(0,1)
for _ in range(8): St.append(s); s=(s[1],(s[0]+s[1])%3)
ix={s:i for i,s in enumerate(St)}
GL=[m for m in I.product(range(3),repeat=4) if (m[0]*m[3]-m[1]*m[2])%3]
lin=[tuple(ix[((m[0]*a+m[1]*b)%3,(m[2]*a+m[3]*b)%3)] for a,b in St) for m in GL]
rot=lambda p,r:tuple((p[(i-r)%8]+r)%8 for i in range(8))
POW={tuple((i+r)%8 for i in range(8)) for r in range(8)}; NAT=sorted({p for p in lin if p not in POW}); NATALL={rot(p,r) for p in NAT for r in range(8)}
def ctype(p):
    seen=set();o=[]
    for i in range(8):
        n=0
        while i not in seen: seen.add(i); i=p[i]; n+=1
        if n: o.append(n)
    return tuple(sorted(o))
def world(R,ground):
    p=R.choice(NAT)
    if ground=='foreign':
        c=ctype(p)
        while True:
            q=list(range(8)); R.shuffle(q); q=tuple(q)
            if ctype(q)==c and q not in NATALL and q not in POW: p=q; break
    return (tuple((i+1)%8 for i in range(8)),p)
TH={'weathers':'mist hail thaw gale frost haze sleet calm'.split(),'moods':'awe grief zest dread glee envy pride peace'.split(),'dancers':'Ada Bo Cy Dee Eli Fay Gus Hal'.split(),
'tones':'hum chime buzz clang purr ring thud hiss'.split(),'colours':'amber teal ochre plum jade rust slate pearl'.split(),'rooms':'attic cellar porch loft pantry study hall den'.split(),
'herbs':'sage dill mint basil thyme rue anise clove'.split(),'stones':'opal flint onyx quartz garnet agate beryl topaz'.split()}
MV=[('turns','strikes'),('waxes','leaps'),('drifts','snaps'),('breathes','blinks'),('opens','folds'),('rises','spins'),('sways','nods'),('warms','stirs')]
def dress(R,W,used=(),mvs=()):
    th=R.choice([t for t in TH if t not in used]); nm=TH[th][:]; R.shuffle(nm); mv=R.choice([m for m in MV if m not in mvs]); return dict(th=th,nm=nm,mv=mv,W=W)
def table(R,D,swap=False):
    o=list(range(8)); R.shuffle(o); mv=D['mv']; seq=[0,1]
    if swap and R.random()<.5: seq=[1,0]
    return ' '.join('When the world %s: %s.'%(mv[j],', '.join('%s becomes %s'%(D['nm'][i],D['nm'][D['W'][j][i]]) for i in o)) for j in seq)
def iso(W,V,cross=False):
    """number of bijections f with f(W_j x) = V_j(f x); cross also allows the two moves to be exchanged"""
    n=0
    for V2 in ((V,(V[1],V[0])) if cross else (V,)):
        ok=np.ones(len(PERM),bool)
        for j in(0,1):
            w=np.array(W[j]);v=np.array(V2[j]); ok&=(PERM[:,w]==v[PERM]).all(1)
        n+=int(ok.sum())
    return n
def near(R,W,n):
    """exchange the images of n pairs in the second move"""
    p=list(W[1])
    for _ in range(n): a,b=R.sample(range(8),2); p[a],p[b]=p[b],p[a]
    return (W[0],tuple(p))
# 1 twin: which world has the same structure
def twin(R,g,L):
    if L.get('count'): return twincount(R,g,L)
    if L.get('lie'): return twinlie(R,g,L)
    W=world(R,g); D=dress(R,W); n=L['cand']; real=R.random()<.8; at=R.randrange(n) if real else -1; U=[]; key='NONE'
    for i in range(n):
        while True:
            V=W if i==at else near(R,W,1)
            if i==at or iso(W,V,True)==0: break
        q=list(range(8)); R.shuffle(q); V=tuple(tuple(q[V[j][q.index(x)]] for x in range(8)) for j in (0,1)); U.append(dress(R,V,(D['th'],),(D['mv'],)))
        if i==at: key=str(i+1)
    return 'Two worlds have the same structure if the states of one can be renamed into the states of the other, and the moves of one into the moves of the other, so that every change matches. Which move corresponds to which is not told. First world. '+table(R,D,True)+' '+' '.join('Candidate %d. %s'%(i+1,table(R,x,True)) for i,x in enumerate(U))+' Which candidate has the same structure as the first world? At most one does. Answer with its number, or NONE.',key
def twinlie(R,g,L):
    while True:
        W=world(R,g); D=dress(R,W); j0=R.randrange(2); x0=R.randrange(8); y=R.choice([z for z in range(8) if z!=W[j0][x0]]); B=[list(W[0]),list(W[1])]; B[j0][x0]=y
        fix=[]   # all repairs of one entry that give two one-to-one moves
        for j in(0,1):
            for x in range(8):
                for z in range(8):
                    if z!=B[j][x]:
                        C=[B[0][:],B[1][:]]; C[j][x]=z
                        if len(set(C[0]))==8==len(set(C[1])): fix.append((tuple(C[0]),tuple(C[1])))
        n=L['cand']; real=R.random()<.8; at=R.randrange(n) if real else -1; U=[]
        for i in range(n):
            V=W if i==at else near(R,W,R.choice((1,1,2)))
            if i!=at and any(iso(F,V,True) for F in fix): U=None; break
            q=list(range(8)); R.shuffle(q); V=tuple(tuple(q[V[j][q.index(x)]] for x in range(8)) for j in (0,1)); U.append(dress(R,V,(D['th'],),(D['mv'],)))
        if U is None: continue
        D['W']=B
        return 'Two worlds have the same structure if the states of one can be renamed into the states of the other, and the moves of one into the moves of the other, so that every change matches. Which move corresponds to which is not told. In a true table every state is reached exactly once by each move. First world; exactly one of its changes has been written down wrongly. '+table(R,D,True)+' The candidates are written down correctly. '+' '.join('Candidate %d. %s'%(i+1,table(R,x,True)) for i,x in enumerate(U))+' Which candidate has the same structure as the true first world? At most one can. Answer with its number, or NONE.',str(at+1) if real else 'NONE'
def twincount(R,g,L):
    want=R.randrange(0,L['cand']+1)
    while True:
        W=world(R,g); D=dress(R,W); j0=R.randrange(2); x0=R.randrange(8); y=R.choice([z for z in range(8) if z!=W[j0][x0]]); B=[list(W[0]),list(W[1])]; B[j0][x0]=y; F=[]
        for j in(0,1):
            for x in range(8):
                for z in range(8):
                    if z!=B[j][x]:
                        C=[B[0][:],B[1][:]]; C[j][x]=z
                        if len(set(C[0]))==8==len(set(C[1])): F.append((tuple(C[0]),tuple(C[1])))
        U=[];k=0
        for i in range(L['cand']):
            V=W if R.random()<.5 else near(R,W,R.choice((1,1,2))); k+=any(iso(f,V,True) for f in F); q=list(range(8)); R.shuffle(q); V=tuple(tuple(q[V[j][q.index(x)]] for x in range(8)) for j in (0,1)); U.append(dress(R,V,(D['th'],),(D['mv'],)))
        if k!=want: continue
        D['W']=B
        return 'Two worlds have the same structure if the states of one can be renamed into the states of the other, and the moves of one into the moves of the other, so that every change matches. Which move corresponds to which is not told. In a true table every state is reached exactly once by each move. First world; exactly one of its changes has been written down wrongly. '+table(R,D,True)+' The candidates are written down correctly. '+' '.join('Candidate %d. %s'%(i+1,table(R,x,True)) for i,x in enumerate(U))+' More than one correction of the first table may be possible. How many of these candidates could have the same structure as the true first world?',str(k)
# 2 transfer: what is known of one world is carried to another
def transfer(R,g,L):
    if L.get('lie'): return translie(R,g,L)
    while True:
        W=world(R,g); D=dress(R,W); E=dress(R,None,(D['th'],),(D['mv'],)); f=list(range(8)); R.shuffle(f); tr=lambda x:f[x]   # true state -> name index in E
        obs=[]; ob=R.sample(list(I.product((0,1),range(8))),L['obs'])
        ok=np.ones(len(PERM),bool)
        W0,W1=(np.array(w) for w in W)
        for j,x in ob:  # seen in E: name f[x] becomes f[Wj x]
            inv=f[x]; y=f[W[j][x]]; w=(W0,W1)[j]; src=(PERM==inv).argmax(1); ok&=PERM[np.arange(len(PERM)),w[src]]==y
            obs.append('when the world %s, %s becomes %s'%(E['mv'][j],E['nm'][inv],E['nm'][y]))
        C=PERM[ok]; st=R.randrange(8); seq=[R.randrange(2) for _ in range(L['len'])]
        cur=(C==f[st]).argmax(1)
        for j in seq: cur=(W0,W1)[j][cur]
        an=set(C[np.arange(len(C)),cur].tolist()); z=f[st]
        t=(1,2)[R.random()<.35]
        if (t==1)!=(len(an)==1): continue
        if len(an)==1 and len(C)==1 and L['obs']>6 and R.random()<.5: continue
        key=E['nm'][list(an)[0]] if len(an)==1 else 'OPEN %d'%len(an)
        if len(an)==1 and not any(key in o.split() or key+',' in o.split() for o in obs) and an!={z}: continue   # the name must occur in the question
        return 'First world, known completely. '+table(R,D)+' A second world has exactly the same structure: its states are the states of the first world under other names, and "%s" there does what "%s" does here, "%s" what "%s" does. Nobody has told you which state corresponds to which. Seen in the second world: %s. Now the second world is in the state %s. Then it %s. In which state is it at the end? If what was seen fixes it, answer with the name of the state. If not, answer "OPEN n", where n is the number of states that are still possible.'%(E['mv'][0],D['mv'][0],E['mv'][1],D['mv'][1],'; '.join(obs),E['nm'][z],', then '.join(E['mv'][j] for j in seq)),key
def translie(R,g,L):
    want=R.choice(('one','one','open','open','none'))
    while True:
        W=world(R,g); D=dress(R,W); E=dress(R,None,(D['th'],),(D['mv'],)); f=list(range(8)); R.shuffle(f); W0,W1=(np.array(w) for w in W); ob=R.sample(list(I.product((0,1),range(8))),L['obs']); rep=[[j,f[x],f[W[j][x]]] for j,x in ob]
        k=2 if want=='none' else R.choice((0,1,1,1))
        for i in R.sample(range(len(rep)),k): rep[i][2]=R.choice([z for z in range(8) if z!=rep[i][2]])
        mis=np.zeros(len(PERM),int)
        for j,a,b in rep: src=(PERM==a).argmax(1); mis+=PERM[np.arange(len(PERM)),(W0,W1)[j][src]]!=b
        C=PERM[mis<=1]; z=R.randrange(8); seq=[R.randrange(2) for _ in range(L['len'])]
        if len(C)==0: kind='none'; key='NONE'
        else:
            cur=(C==z).argmax(1)
            for j in seq: cur=(W0,W1)[j][cur]
            an=set(C[np.arange(len(C)),cur].tolist()); kind='one' if len(an)==1 else 'open'; key=E['nm'][list(an)[0]] if len(an)==1 else 'OPEN %d'%len(an)
        if kind!=want: continue
        men={x for _,a,b in rep for x in(a,b)}|{z}
        if kind=='one' and list(an)[0] not in men: continue
        return 'First world, known completely. '+table(R,D)+' A second world has exactly the same structure: its states are the eight states of the first world under other names, and "%s" there does what "%s" does here, "%s" what "%s" does. Nobody has told you which state corresponds to which. Reports from the second world, of which at most one is false: %s. Now the second world is in the state %s. Then it %s. In which state is it at the end? If the reports fix it, answer with the name of the state. If several states are possible, answer "OPEN n", where n is their number. If no second world fits the reports, answer NONE.'%(E['mv'][0],D['mv'][0],E['mv'][1],D['mv'][1],'; '.join('when the world %s, %s becomes %s'%(E['mv'][j],E['nm'][a],E['nm'][b]) for j,a,b in rep),E['nm'][z],', then '.join(E['mv'][j] for j in seq)),key
# 3 change: the law itself may change once
def change(R,g,L):
    if L.get('lie'): return changelie(R,g,L)
    while True:
        k=L['laws']; W=world(R,g); laws=[]
        # laws: words in the two moves, so native laws stay inside the native structure
        while len(laws)<k:
            w=[R.randrange(2) for _ in range(R.randint(1,4))]; p=tuple(range(8))
            for j in w: p=tuple(W[j][x] for x in p)
            if p not in laws and len(ctype(p))<=3: laws.append(p)
        D=dress(R,W); mk=[R.choice(L['marks']) for _ in range(8)]
        if len(set(mk))<len(L['marks']) : continue
        n=L['ticks']; c=R.randrange(3,n-2); a,b=R.sample(range(k),2); s=R.randrange(8); sq=[s]
        for t in range(1,n): s=laws[a if t<c else b][s]; sq.append(s)
        seen=[mk[x] if R.random()<L['see'] else '?' for x in sq]
        if seen[-1]=='?': continue
        end=set(); cnt=0
        for a,b in I.product(range(k),repeat=2):
            for c in (range(1,n) if a!=b else (n,)):
                for s in range(8):
                    x=s; ok=seen[0] in('?',mk[x])
                    for t in range(1,n):
                        if not ok: break
                        x=laws[a if t<c else b][x]; ok=seen[t] in ('?',mk[x])
                    if ok: end.add(b); cnt+=1
        if len(end)==k or (len(end)==1 and R.random()<.4): continue
        return 'A world has eight states. Each state shows one light: %s. At every tick one law is in force and carries the state to the next. There are %d possible laws. %s The law in force may change once, between any two ticks, to another of these laws, or it may never change. The state at the start is unknown, and nobody tells you whether or when the law changed. The light seen at each tick, in order ("?" means nobody looked): %s. Which laws may be in force at the last step? Answer with their numbers in rising order, separated by commas without spaces.'%(', '.join('%s %s'%z for z in zip(D['nm'],mk)),k,' '.join('Law %d: %s.'%(i+1,', '.join('%s to %s'%(D['nm'][x],D['nm'][p[x]]) for x in R.sample(range(8),8))) for i,p in enumerate(laws)),' '.join(seen)),','.join(str(x+1) for x in sorted(end))
def changelie(R,g,L):
    want=R.choice((0,1,2,3,4,5,6,7,8))
    while True:
        k=L['laws']; W=world(R,g); laws=[]
        while len(laws)<k:
            w=[R.randrange(2) for _ in range(R.randint(1,4))]; p=tuple(range(8))
            for j in w: p=tuple(W[j][x] for x in p)
            if p not in laws and len(ctype(p))<=3: laws.append(p)
        D=dress(R,W); mk=[R.choice(L['marks']) for _ in range(8)]
        if len(set(mk))<len(L['marks']): continue
        n=L['ticks']; c=R.randrange(3,n-2); a,b=R.sample(range(k),2); s=R.randrange(8); sq=[s]
        for t in range(1,n): s=laws[a if t<c else b][s]; sq.append(s)
        seen=[mk[x] if R.random()<L['see'] else '?' for x in sq]; vis=[i for i,x in enumerate(seen) if x!='?']
        for i in R.sample(vis,R.choice((0,1,1,2,3) if want==0 else (0,1,1))): seen[i]=R.choice([m for m in L['marks'] if m!=seen[i]])
        cur={(x,i,0,int(seen[0] not in('?',mk[x]))) for x in range(8) for i in range(k)}
        for t in range(1,n):
            nx=set()
            for x,i,u,e in cur:
                for j in range(k):
                    if j==i or not u:
                        y=laws[j][x]; e2=e+(seen[t] not in('?',mk[y]))
                        if e2<=1: nx.add((y,j,int(u or j!=i),e2))
            cur=nx
        an=len({(x,i) for x,i,_,_ in cur})
        if an!=want: continue
        return 'A world has eight states. Each state shows one light: %s. At every tick one law is in force and carries the state to the next. There are %d possible laws. %s The law in force may change once, between any two ticks, to another of these laws, or it may never change. The state at the start is unknown, and nobody tells you whether or when the law changed. The light noted at each tick, in order ("?" means nobody looked): %s. At most one of these lights was noted wrongly. How many different endings fit the notes? An ending is a pair: the state at the last tick, and the law that made the last step. If nothing fits, answer 0.'%(', '.join('%s %s'%z for z in zip(D['nm'],mk)),k,' '.join('Law %d: %s.'%(i+1,', '.join('%s to %s'%(D['nm'][x],D['nm'][p[x]]) for x in R.sample(range(8),8))) for i,p in enumerate(laws)),' '.join(seen)),str(an)
# 4 faulty: a record with one unnoticed fault
def faulty(R,g,L):
    if L.get('two'): return faulttwo(R,g,L)
    want=R.choice((1,2,2,3,3,4,5))
    while True:
        W=world(R,g); D=dress(R,W); mk=[R.choice(L['marks']) for _ in range(8)]
        if len(set(mk))<len(L['marks']): continue
        n=L['ticks']; mv=[R.randrange(2) for _ in range(n-1)]; s=R.randrange(8); s0=s; sq=[s]
        for j in mv: s=W[j][s]; sq.append(s)
        rec=[mk[x] for x in sq]; kind=R.choice(('none','wrong','lost','double')); i=R.randrange(1,n-1)
        if kind=='wrong': rec[i]=R.choice([m for m in L['marks'] if m!=rec[i]])
        if kind=='lost': del rec[i]
        if kind=='double': rec.insert(i,rec[i])
        fin=set()
        for s in range(8):
            x=s; q=[x]
            for j in mv: x=W[j][x]; q.append(x)
            r=[mk[y] for y in q]; c=r==rec if len(rec)==n else any(r[:z]+r[z+1:]==rec for z in range(n)) if len(rec)==n-1 else any(r[:z]+[r[z]]+r[z:]==rec for z in range(n))
            if len(rec)==n: c=sum(a!=b for a,b in zip(r,rec))<=1
            if c: fin.add(q[-1])
        # the two names of the moves are not told apart by the observer when L['blind']: both assignments are possible
        if L['blind']:
            V=(W[1],W[0])
            for s in range(8):
                x=s; q=[x]
                for j in mv: x=V[j][x]; q.append(x)
                r=[mk[y] for y in q]; c=sum(a!=b for a,b in zip(r,rec))<=1 if len(rec)==n else any(r[:z]+r[z+1:]==rec for z in range(n)) if len(rec)==n-1 else any(r[:z]+[r[z]]+r[z:]==rec for z in range(n))
                if c: fin.add(q[-1])
        if len(fin)!=want: continue
        names=D['mv'] if not L['blind'] else ('left','right')
        return 'A world has eight states. Each shows one light: %s. %s The world was moved %d times, in this order: %s. %sThe light was to be noted at the start and after every move. The notes read: %s. At most one fault occurred in the notes, and nobody noticed it: one light noted wrongly, or one note left out, or one note written twice. How many different states may the world be in at the end?'%(', '.join('%s %s'%z for z in zip(D['nm'],mk)),table(R,D),n-1,', '.join(names[j] for j in mv),'One of these two words means that the world %s, the other that it %s, but it is not known which. '%(D['mv'][0],D['mv'][1]) if L['blind'] else '',' '.join(rec)),str(len(fin))
def faulttwo(R,g,L):
    want=R.choice((0,1,2,3,4,5,6,7))
    while True:
        W=world(R,g); D=dress(R,W); mk=[R.choice(L['marks']) for _ in range(8)]
        if len(set(mk))<len(L['marks']): continue
        n=L['ticks']; mv=[R.randrange(2) for _ in range(n-1)]; x=R.randrange(8); rec=[mk[x]]
        for j in mv: x=W[j][x]; rec.append(mk[x])
        for i in R.sample(range(n),R.choice((2,3,4)) if want==0 else R.choice((0,1,2,2))): rec[i]=R.choice([m for m in L['marks'] if m!=rec[i]])
        fit=0
        for V in (W,(W[1],W[0])):
            for s in range(8):
                x=s; e=mk[x]!=rec[0]
                for t,j in enumerate(mv,1): x=V[j][x]; e+=mk[x]!=rec[t]
                fit+=e<=2
        if fit!=want: continue
        return 'A world has eight states. Each shows one light: %s. %s The world was moved %d times, in this order: %s. One of these two words means that the world %s, the other that it %s, but it is not known which. The light was noted at the start and after every move. The notes read: %s. At most two of these lights were noted wrongly. How many combinations of starting state and meaning of the two words fit the notes? If nothing fits, answer 0.'%(', '.join('%s %s'%z for z in zip(D['nm'],mk)),table(R,D),n-1,', '.join(('left','right')[j] for j in mv),D['mv'][0],D['mv'][1],' '.join(rec)),str(fit)
# 5 voices: what others know (no ground)
AT=dict(shape='ring star cross leaf wave'.split(),colour='red blue green white black'.split(),sound='low high soft sharp dull'.split(),weight='light heavy middling feathery leaden'.split())
def voices(R,g,L):
    want=R.choice((2,3,4,5,6,7))
    while True:
        n=L['cards']; v=L['vals']; ks=list(AT); cards=R.sample(list(I.product(*[AT[k][:v] for k in ks])),n); nm=['Ana','Ben','Cleo']; see=R.sample([(0,),(1,),(2,),(3,),(0,1),(1,2),(2,3),(0,3)],3)
        if len({x for s in see for x in s})<4: continue
        f=lambda i,c:tuple(c[z] for z in see[i]); cur=cards; talk=[]; last=None; nov=0
        cnt=lambda P,i:{k:sum(f(i,p)==k for p in P) for k in {f(i,p) for p in P}}
        for _ in range(L['talk']):
            i=R.choice([z for z in range(3) if z!=last]); c=cnt(cur,i); j=R.choice([z for z in range(3) if z!=i]); cj=cnt(cur,j)
            bad={f(i,p) for p in cur if cj[f(j,p)]==1}; good={f(i,p) for p in cur if cj[f(j,p)]>1}
            op=[('%s: "I do not know which card it is."'%nm[i],[p for p in cur if c[f(i,p)]>1],0),('%s: "I know which card it is."'%nm[i],[p for p in cur if c[f(i,p)]==1],0),('%s: "I can tell that %s does not know it now."'%(nm[i],nm[j]),[p for p in cur if f(i,p) not in bad],1),('%s: "For all I know, %s may know it now."'%(nm[i],nm[j]),[p for p in cur if f(i,p) in bad],1),('%s: "I can tell that %s knows it now."'%(nm[i],nm[j]),[p for p in cur if f(i,p) not in good],1)]
            op=[o for o in op if 0<len(o[1])<len(cur)]
            if not op: break
            op=[o for o in op if len(o[1])>=len(cur)*.35] or op; o=R.choice(op); talk.append(o[0]); nov+=o[2]; cur=o[1]; last=i
        if len(talk)<L['talk'] or nov<L['talk']//2 or len(cur)!=want: continue
        w=lambda s:' and '.join(ks[z] for z in s)
        return 'One of these %d cards has been chosen: %s. Ana is told only its %s, Ben only its %s, Cleo only its %s. All three see the whole list, know who was told what, reason perfectly and speak the truth, and everybody hears everything. They say in turn: %s How many cards are still possible for you, who heard the conversation?'%(n,'; '.join('%s'%' '.join(c) for c in cards),*(w(s) for s in see),' '.join(talk)),str(len(cur))
# 6 repair: how far are two worlds from the same structure
def repair(R,g,L):
    if L.get('free'): return repfree(R,g,L)
    want=R.choice(L['keys'])
    while True:
        W=world(R,g); V=near(R,W,R.randint(1,4)); V=near(R,(V[1],V[0]),1)[::-1] if R.random()<.5 else V; q=list(range(8)); R.shuffle(q); V=tuple(tuple(q[V[j][q.index(x)]] for x in range(8)) for j in(0,1)); D=dress(R,W); E=dress(R,V,(D['th'],),(D['mv'],))
        mis=sum((PERM[:,np.array(W[j])]!=np.array(V[j])[PERM]).sum(1) for j in(0,1)); m=int(mis.min())
        if m!=want: continue
        return 'First world. '+table(R,D)+' Second world. '+table(R,E)+' "%s" in the second world is meant to do what "%s" does in the first, and "%s" what "%s" does. But some changes in the second world do not fit. You may choose freely which state corresponds to which. What is the smallest number of changes ("x becomes y") of the second world that must be given another result, so that both worlds have exactly the same structure?'%(E['mv'][0],D['mv'][0],E['mv'][1],D['mv'][1]),str(m)
def repfree(R,g,L):
    want=R.choice(L['keys'])
    while True:
        W=world(R,g); V=near(R,W,R.randint(1,4)); V=near(R,(V[1],V[0]),R.randint(0,2))[::-1]; q=list(range(8)); R.shuffle(q); V=tuple(tuple(q[V[j][q.index(x)]] for x in range(8)) for j in(0,1)); D=dress(R,W); E=dress(R,V,(D['th'],),(D['mv'],))
        m=min(int(sum((PERM[:,np.array(W[j])]!=np.array(X[j])[PERM]).sum(1) for j in(0,1)).min()) for X in (V,(V[1],V[0])))
        if m!=want: continue
        return 'First world. '+table(R,D)+' Second world. '+table(R,E,True)+' The two worlds are meant to have the same structure, but some changes in the second world do not fit. You may choose freely which state corresponds to which, and also which move of the second world corresponds to which move of the first. What is the smallest number of changes ("x becomes y") of the second world that must be given another result, so that both worlds have exactly the same structure?',str(m)
F=dict(twin=twin,transfer=transfer,change=change,faulty=faulty,voices=voices,repair=repair)
if __name__=='__main__':
    seed,N,out,LV=sys.argv[1],int(sys.argv[2]),sys.argv[3],json.load(open(sys.argv[4])); T=[]; R=random.Random(seed)
    for lv,LL in LV.items():
        for fam,fn in F.items():
            if fam not in LL: continue
            for g in ('native','foreign'):
                for i in range(N): q,k=fn(R,g,LL[fam]); T.append(dict(id='%s-%s-%s-%02d'%(fam,lv,g[0],i+1),family=fam,ground=g if fam!='voices' else 'none',level=lv,question=q,key=k))
    assert len({t['question'] for t in T})==len(T); json.dump(T,open(out,'w'),indent=1,ensure_ascii=False)
    print(len(NAT),'native second moves',len(NATALL)); 
    from collections import Counter
    for f in F: print(f,{lv:[t['key'] for t in T if t['family']==f and t['level']==lv] for lv in LV})
