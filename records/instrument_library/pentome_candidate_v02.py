"""PenTOME 0.2 candidate extension; requires pentome_candidate.py (0.1)."""
import json, sys
from functools import cmp_to_key, lru_cache
from collections import deque
import pentome_candidate as P
VERSION = '0.2-candidate'

def menu(depth, multi):
    states=[]
    def walk(d,k,t,r):
        if not d:
            yield P.center(t); return
        for j,u in P.children(k,t,r): yield from walk(d-1,j,u,r)
    models=[('golden',P.G)]
    if multi: models += [('half',P.Q('1/2')),('two_thirds',P.Q('2/3'))]
    for name,r in models:
        for i,(x,y) in enumerate(walk(depth,0,P.ROOT,r)):
            states.append((name,i,(x,y,x+y,x-y)))
    masks={}
    for a in range(4):
        order=sorted(range(len(states)),key=cmp_to_key(lambda i,j:(states[i][2][a]-states[j][2][a]).sign()))
        m=0
        for k,i in enumerate(order[:-1]):
            m |= 1<<i
            if (states[order[k+1]][2][a]-states[i][2][a]).sign():
                masks.setdefault(m,(a,states[i][2][a].key()))
    return states,masks

def transition(A,B,M): return A&M,(B&M)|(A&~M)
def choose(A,B,remaining,masks,full):
    def cost(M):
        X,Y=transition(A,B,M); U,V=transition(A,B,full^M)
        return max(remaining*X.bit_count()+Y.bit_count(),remaining*U.bit_count()+V.bit_count()),max((X|Y).bit_count(),(U|V).bit_count())
    return min(masks,key=cost)

def weighted(p):
    n=P.integer(p['depth'],0,6); multi=p.get('multi',False)
    if type(multi) is not bool or (multi and n>4): raise ValueError('multi must be boolean; multi depth <=4')
    h=P.integer(p['horizon'],1,32); t=p.get('transcript',[])
    if not isinstance(t,list) or len(t)>h or any(type(v) is not bool for v in t): raise ValueError('boolean answers within horizon required')
    states,masks=menu(n,multi); full=(1<<len(states))-1; A,B=full,0
    for k,v in enumerate(t):
        if (A|B).bit_count()<=1: raise ValueError('transcript continues after termination')
        M=choose(A,B,h-k,masks,full); A,B=transition(A,B,M if v else full^M)
    S=[list(s[:2]) for i,s in enumerate(states) if (A|B)&(1<<i)]
    nxt=None
    if len(S)>1 and len(t)<h:
        M=choose(A,B,h-len(t),masks,full); a,x=masks[M]; nxt={'projection':['x','y','x+y','x-y'][a],'threshold':x,'relation':'<=','question_id':list(masks).index(M)}
    return {'compatible':S,'next_question':nxt,'remaining':h-len(t),'status':'unique' if len(S)==1 else 'incompatible' if not S else 'ambiguous','hypotheses':len(states),'menu_size':len(masks),'error_budget':1}

def graph(p):
    n=P.integer(p['vertices'],1,128); m=P.integer(p['modulus'],2,10**9); edges=p['edges']
    if not isinstance(edges,list) or len(edges)>512: raise ValueError('at most 512 edges')
    E=[]
    for u,v,d in edges:
        P.integer(u,0,n-1); P.integer(v,0,n-1); P.integer(d,0,m-1)
        if u==v: raise ValueError('self edges not supported')
        E.append((u,v,d))
    def solve(skip=None):
        adj=[[] for _ in range(n)]; z=[None]*n; comp=[None]*n; c=0
        for i,(u,v,d) in enumerate(E):
            if i!=skip: adj[u].append((v,d));adj[v].append((u,-d))
        for root in range(n):
            if z[root] is not None: continue
            z[root]=0;comp[root]=c;c+=1;q=deque([root])
            while q:
                u=q.popleft()
                for v,d in adj[u]:
                    if z[v] is None: z[v]=(z[u]+d)%m;comp[v]=comp[u];q.append(v)
        bad=[{'edge':i,'residual':(z[v]-z[u]-d)%m} for i,(u,v,d) in enumerate(E) if i!=skip and (z[v]-z[u]-d)%m]
        return z,comp,c,bad
    z,comp,c,bad=solve(); repairs=[]
    if p.get('repair',False) is True and bad:
        for i,(u,v,d) in enumerate(E):
            a,b,_,err=solve(i)
            if not err and b[u]==b[v]: repairs.append({'edge':i,'replacement':(a[v]-a[u])%m})
    return {'consistent':not bad,'potential':z,'components':comp,'component_count':c,'violations':bad,'solution_count':str(m**c) if not bad else '0','single_edge_repairs':repairs,'repair_scope':'one changed observed edge; only enumerated for inconsistent graph when requested; consistent does not imply fault-free'}

def execute(request):
    try:
        op=request['op']; p=request['params']
        if op not in ('weighted_inquire','graph'):
            r=P.execute(request); r['version']=VERSION; return r
        result=weighted(p) if op=='weighted_inquire' else graph(p)
        return {'version':VERSION,'operation':op,'execution':'EXECUTED','result':result}
    except (ValueError,TypeError,KeyError,ZeroDivisionError,IndexError,AttributeError,OverflowError) as e:
        return {'version':VERSION,'execution':'NOT COMPUTED','error':str(e)}
if __name__=='__main__':
    try: print(json.dumps(execute(json.load(sys.stdin))))
    except (ValueError,TypeError) as e: print(json.dumps({'execution':'NOT COMPUTED','error':str(e)}))
