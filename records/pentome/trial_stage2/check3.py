"""Second program for the keys of gen3.py: reads only the printed question, parses it and solves it by another route (search over partial renamings, sets of worlds). check3.py TASKS"""
import re,sys,json,itertools as I
def tables(t):
    o=[]
    for mv,body in re.findall(r'When the world (\w+): ([^.]*)\.',t): o.append((mv,dict(x.split(' becomes ') for x in body.split(', '))))
    return o
def embed(A,B,fix=None,limit=None,obs=()):
    """all renamings f: names of A -> names of B with f(a_j(x)) = b_j(f x); grown from one pair at a time"""
    a=list(A[0]); out=[]
    def grow(f,todo):
        while todo:
            x=todo.pop()
            for j in range(len(A)):
                y=A[j][x]; z=B[j].get(f[x])
                if z is None: continue
                if y in f:
                    if f[y]!=z: return None
                else:
                    if z in f.values(): return None
                    f[y]=z; todo.append(y)
        return f
    def rec(f):
        r=[x for x in a if x not in f]
        if not r: out.append(f); return
        for z in names:
            if z not in f.values():
                g=grow({**f,r[0]:z},[r[0]]+list(f))
                if g is not None: rec(g)
    names=sorted({*B[0],*B[0].values(),*B[1],*B[1].values()}|set(fix or ()))
    rec({}); return out
def solve(t):
    q,f=t['question'],t['family']
    if f=='twin' and 'written down wrongly' in q:
        P=re.split(r'Candidate \d+\. ',q); A=[d for _,d in tables(P[0])]; hits=[]
        for i,p in enumerate(P[1:],1):
            B=[d for _,d in tables(p)]
            for X in (B,B[::-1]):       # a renaming that misses exactly one entry of the first table
                def rec(fm,rest,left):
                    c=sum(1 for a,b in zip(A,X) for x in fm if a[x] in fm and b[fm[x]]!=fm[a[x]])
                    if c>1: return False
                    if not rest: return c==1
                    return any(rec({**fm,rest[0]:z},rest[1:],left-{z}) for z in left)
                if rec({},list(A[0]),frozenset(X[0])): hits.append(str(i)); break
        if 'How many of these candidates' in q: return str(len(hits))
        return hits[0] if len(hits)==1 else 'NONE' if not hits else 'AMBIGUOUS'
    if f=='transfer' and 'at most one is false' in q:
        A=tables(q); mv=re.search(r'"(\w+)" there does what "(\w+)" does here, "(\w+)" what "(\w+)" does',q).groups(); A={m:d for m,d in A}; A=[A[mv[1]],A[mv[3]]]; J={mv[0]:0,mv[2]:1}
        ob=[(J[m],x,y) for m,x,y in re.findall(r'when the world (\w+), (\w+) becomes (\w+)',q.split('Reports from')[1])]; st=re.search(r'in the state (\w+)\. Then it (.*?)\. In which',q)
        al=sorted({z for _,x,y in ob for z in (x,y)}|{st[1]}); al+=['?%d'%i for i in range(8-len(al))]; E=set(); S=list(A[0])
        def rec(g,rest,left):    # g: second-world name -> first-world state
            if sum(1 for j,x,y in ob if x in g and y in g and A[j][g[x]]!=g[y])>1: return
            if not rest:
                x=g[st[1]]
                for m in st[2].split(', then '): x=A[J[m]][x]
                E.add(next(k for k,v in g.items() if v==x)); return
            for z in left: rec({**g,rest[0]:z},rest[1:],left-{z})
        rec({},al,frozenset(S)); return 'NONE' if not E else list(E)[0] if len(E)==1 else 'OPEN %d'%len(E)
    if f=='twin':
        P=re.split(r'Candidate \d+\. ',q); A=[d for _,d in tables(P[0])]
        return next((str(i) for i,p in enumerate(P[1:],1) if any(embed(A,[d for _,d in X]) for X in (tables(p),tables(p)[::-1]))),'NONE')
    if f=='transfer':
        A=tables(q); mv=re.search(r'"(\w+)" there does what "(\w+)" does here, "(\w+)" what "(\w+)" does',q).groups(); A={m:d for m,d in A}; A=[A[mv[1]],A[mv[3]]]
        B=[{},{}]
        for m,x,y in re.findall(r'when the world (\w+), (\w+) becomes (\w+)',q.split('Seen in')[1]): B[(mv[0],mv[2]).index(m)][x]=y
        st=re.search(r'in the state (\w+)\. Then it (.*?)\. In which',q); al={*B[0],*B[0].values(),*B[1],*B[1].values(),st[1]}; free=8-len(al); al|={'?%d'%i for i in range(free)}
        E=set()
        for fm in embed(A,B,fix=al):
            inv={v:k for k,v in fm.items()}; x=inv[st[1]]
            for m in st[2].split(', then '): x=A[(mv[0],mv[2]).index(m)][x]
            E.add(fm[x])
        return list(E)[0] if len(E)==1 and not list(E)[0].startswith('?') else ('OPEN %d'%len(E) if len(E)>1 else 'NAME NOT SEEN')
    if f=='change' and 'noted wrongly' in q:
        li=dict(x.split(' ') for x in re.search(r'shows one light: ([^.]*)\.',q)[1].split(', ')); L=[dict(x.split(' to ') for x in b.split(', ')) for b in re.findall(r'Law \d+: ([^.]*)\.',q)]; s=re.search(r'nobody looked\): ([^.]*)\.',q)[1].split(); n=len(s); E=set()
        for a,b in I.product(range(len(L)),repeat=2):
            for c in ([n] if a==b else range(1,n)):
                for x in li:
                    e=s[0]!='?' and li[x]!=s[0]; y=x
                    for t in range(1,n): y=L[a if t<c else b][y]; e+=s[t]!='?' and li[y]!=s[t]
                    if e<=1: E.add((y,b))
        return str(len(E))
    if f=='faulty' and 'At most two' in q:
        li=dict(x.split(' ') for x in re.search(r'shows one light: ([^.]*)\.',q)[1].split(', ')); A=tables(q); w=re.search(r'in this order: ([^.]*)\.',q)[1].split(', '); r=re.search(r'The notes read: ([^.]*)\.',q)[1].split(); k=0
        for m in ({'left':A[0][1],'right':A[1][1]},{'left':A[1][1],'right':A[0][1]}):
            for x in li:
                p=[x]
                for z in w: p.append(m[z][p[-1]])
                k+=sum(li[y]!=c for y,c in zip(p,r))<=2
        return str(k)
    if f=='change':
        li=dict(x.split(' ') for x in re.search(r'shows one light: ([^.]*)\.',q)[1].split(', ')); L=[dict(x.split(' to ') for x in b.split(', ')) for b in re.findall(r'Law \d+: ([^.]*)\.',q)]; s=re.search(r'nobody looked\): ([^.]*)\.',q)[1].split()
        ok=lambda x,c:c=='?' or li[x]==c; cur={(x,i,0) for x in li for i in range(len(L)) if ok(x,s[0])}    # state, law in force, change already used
        for c in s[1:]:
            nx=set()
            for x,i,u in cur:
                for j in range(len(L)):
                    if j==i or not u: y=L[j][x]; ok(y,c) and nx.add((y,j,int(u or j!=i)))
            cur=nx
        # a change at the very first step cannot be told from starting with that law, so nothing is lost by allowing it
        return ','.join(map(str,sorted({i+1 for _,i,_ in cur})))
    if f=='faulty':
        li=dict(x.split(' ') for x in re.search(r'shows one light: ([^.]*)\.',q)[1].split(', ')); A=dict(tables(q)); w=re.search(r'in this order: ([^.]*)\.',q)[1].split(', '); r=re.search(r'The notes read: ([^.]*)\.',q)[1].split(); b=re.search(r'One of these two words means that the world (\w+), the other that it (\w+),',q)
        M=[{'left':b[1],'right':b[2]},{'left':b[2],'right':b[1]}] if b else [{m:m for m in A}]; fin=set()
        for m in M:
            for x in li:
                p=[li[x]]
                for z in w: x=A[m[z]][x]; p.append(li[x])
                V=[p]+[p[:i]+[h]+p[i+1:] for i in range(len(p)) for h in set(li.values())]+[p[:i]+p[i+1:] for i in range(len(p))]+[p[:i+1]+p[i:] for i in range(len(p))]
                if r in V: fin.add(x)
        return str(len(fin))
    if f=='voices':
        C=[tuple(c.split()) for c in re.search(r'has been chosen: ([^.]*)\.',q)[1].split('; ')]; ks=['shape','colour','sound','weight']; see={n:[ks.index(k) for k in a.split(' and ')] for n,a in re.findall(r'(Ana|Ben|Cleo) (?:is told )?only its ([a-z ]+?)[,.]',q)}
        v=lambda n,c:[c[i] for i in see[n]]; cell=lambda P,n,c:[p for p in P if v(n,p)==v(n,c)]; K=lambda P,n,c:len(cell(P,n,c))==1; cur=C
        for n,s in re.findall(r'(Ana|Ben|Cleo): "([^"]*)"',q):
            if s.startswith('I do not'): g=lambda c:not K(cur,n,c)
            elif s.startswith('I know'): g=lambda c:K(cur,n,c)
            else:
                o=re.search(r'Ana|Ben|Cleo',s)[0]
                g=(lambda c:not any(K(cur,o,p) for p in cell(cur,n,c))) if 'does not' in s else (lambda c:all(K(cur,o,p) for p in cell(cur,n,c))) if 'knows it' in s else (lambda c:any(K(cur,o,p) for p in cell(cur,n,c)))
            cur=[c for c in cur if g(c)]
        return str(len(cur))
    if f=='repair' and 'also which move' in q:
        P=q.split('Second world.'); A=[d for _,d in tables(P[0])]; B=[d for _,d in tables(P[1])]; best=99
        for X in (B,B[::-1]):
            def rec(f,rest,left):
                nonlocal best
                c=sum(1 for a,b in zip(A,X) for x in f if a[x] in f and b[f[x]]!=f[a[x]])
                if c>=best: return
                if not rest: best=c; return
                for z in left: rec({**f,rest[0]:z},rest[1:],left-{z})
            rec({},list(A[0]),frozenset(X[0]))
        return str(best)
    if f=='repair':
        P=q.split('Second world.'); A=dict(tables(P[0])); B=dict(tables(P[1])); m=re.search(r'"(\w+)" in the second world is meant to do what "(\w+)" does in the first, and "(\w+)" what "(\w+)"',q).groups(); J=[(A[m[1]],B[m[0]]),(A[m[3]],B[m[2]])]; a=list(A[m[1]]); best=99
        def rec(f,rest,left):   # branch and bound
            nonlocal best
            c=sum(1 for X,Y in J for x in f if X[x] in f and Y[f[x]]!=f[X[x]])
            if c>=best: return
            if not rest: best=c; return
            for z in left: rec({**f,rest[0]:z},rest[1:],left-{z})
        rec({},a,frozenset(B[m[0]])); return str(best)
if __name__=='__main__':
    T=json.load(open(sys.argv[1])); bad=[(t['id'],t['key'],solve(t)) for t in T if solve(t)!=t['key']]; print(len(T),'keys checked,',len(bad),'different',bad[:12])
