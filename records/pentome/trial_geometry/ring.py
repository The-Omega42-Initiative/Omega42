"""ring.py : tasks on the five rings of the step (a,b) -> (b,a+b) modulo 9 (all 81 states), for the geometric reasoning test. Standard library only.
A place is a ring letter and an index. At tick k a walker that started at place (R,i) reads the digit at index i+dk of ring R, d = 1 or -1."""
import random
def rings():
    seen=set(); out=[]
    for s in [(2,5)]+[(a,b) for a in range(9) for b in range(9)]:
        if s in seen: continue
        o=[]; x=s
        while x not in seen: seen.add(x); o.append(x[0]); x=(x[1],(x[0]+x[1])%9)
        out.append(o)
    out.sort(key=len,reverse=True); return dict(zip('ABCDE',out))
R=rings()
def read(r,i,d,k): return R[r][(i+d*k)%len(R[r])]
# geometric solver: turn the set of places that carry a digit back by the tick, and count how many sets hold each place
def geo(reports,e,dirs):
    votes={}
    for k,v in reports:
        for d in dirs:
            for r in R:
                n=len(R[r])
                for p in {(j-d*k)%n for j in range(n) if R[r][j]==v}: votes[r,p,d]=votes.get((r,p,d),0)+1
    return sorted(x for x,c in votes.items() if c>=len(reports)-e)
# scanning solver from Fibonacci coefficients, which does not use the rings
def fibc(j):
    a,b=(1,0),(0,1)
    for _ in range(j%24): a,b=b,((a[0]+b[0])%9,(a[1]+b[1])%9)
    return a
def scan(reports,e,dirs):
    out=[]
    for a in range(9):
        for b in range(9):
            for d in dirs:
                if sum((fibc(d*k)[0]*a+fibc(d*k)[1]*b)%9!=v for k,v in reports)<=e: out.append((a,b,d))
    return out
def place(a,b):
    for r in R:
        n=len(R[r])
        for i in range(n):
            if (R[r][i],R[r][(i+1)%n])==(a,b): return r,i
def name(x,two): return x[0]+str(x[1])+(('+' if x[2]>0 else '-') if two else '')
def verdict(S,T):
    v={read(*x,T) for x in S}; return 'NONE' if not v else str(v.pop()) if len(v)==1 else 'OPEN'
def make(rng,n,e,two,want,lo,hi):
    dirs=(1,-1) if two else (1,)
    while True:
        r=rng.choice('AAABBBCCCD'); x=(r,rng.randrange(len(R[r])),rng.choice(dirs)); ks=rng.sample(range(0,24),n+1); T=ks.pop(); ks.sort()
        vs=[read(*x,k) for k in ks]
        for j in rng.sample(range(n),e if want!='NONE' else e+1): vs[j]=rng.choice([v for v in range(9) if v!=vs[j]])
        rep=list(zip(ks,vs)); S=geo(rep,e,dirs); v=verdict(S,T)
        if (v if v in('OPEN','NONE') else 'FIXED')!=want: continue
        if want!='NONE' and not lo<=len(S)<=hi: continue
        if len(scan(rep,e+1,dirs))<4: continue     # several near misses, so that a quick look does not settle it
        assert sorted((*place(a,b),d) for a,b,d in scan(rep,e,dirs))==S
        return dict(reports=rep,errors=e,two=two,target=T,survivors=[name(s,two) for s in S],verdict=v)
def text(t):
    s='A walker starts at an unknown place on one of the five rings'+(' and walks in an unknown direction, the same at every step (+ means towards higher indices, - towards lower ones)' if t['two'] else ' and walks towards higher indices')+'. At tick 0 it stands at its starting place. At every tick it moves one place. At tick k it reads the digit of the place where it stands.\n'
    s+='Reports: '+', '.join('tick %d: %d'%tuple(x) for x in t['reports'])+'.\nAt most %d of these %d reports are wrong.\n'%(t['errors'],len(t['reports']))
    return s+'Give every starting place'+(' with its direction' if t['two'] else '')+' that fits (for example '+('B7+, C12-' if t['two'] else 'B7, C12')+'), or NONE. Then give the digit at tick %d: the digit if all fitting starts agree on it, OPEN if they do not, NONE if no start fits.'%t['target']
HEAD='Five rings. Each ring is a closed circle: after the last index comes index 0 again.\n'+'\n'.join('Ring %s, indices 0 to %d: %s'%(r,len(R[r])-1,' '.join(map(str,R[r]))) for r in R)

# the same question in two dresses: the rule in symbols, or the rings. Answers are starting pairs in both.
def pair(x): n=len(R[x[0]]); i=int(x[1:]); return '(%d,%d)'%(R[x[0]][i],R[x[0]][(i+1)%n])
def text2(t,rings):
    s=('A walker starts at an unknown place on one of the five rings. At every tick it moves one place towards higher indices. At tick k it reads the digit of the place where it stands. Tick 0 is the starting place.\n' if rings else
       'The start (a,b) is unknown. At tick k the first number of the pair is read. Tick 0 is the start.\n')
    s+='Reports: '+', '.join('tick %d: %d'%tuple(x) for x in t['reports'])+'.\nAt most %d of these %d reports are wrong.\n'%(t['errors'],len(t['reports']))
    return s+'Give every start that fits'+(', written as the digit at the starting place and the next digit on the ring, for example (2,5) for A0' if rings else ', for example (2,5)')+'. Then give the digit at tick %d: the digit if all fitting starts agree on it, OPEN if they do not, NONE if no start fits.'%t['target']
RULE='A pair of digits (a,b), each from 0 to 8, changes at every tick into (b, a+b), and a+b is taken modulo 9. All 81 pairs can occur, (0,0) as well.'
METHOD={'R':'Use the method you think best. Before you write an answer down, check every start that you report against all the reports of its question.',
'S':'Go through the possible starting places one after another. For each starting place read off the digit that it gives at every reported tick, and count how many of them differ from the reports. Keep the starts whose count is allowed. Before you write an answer down, check every start that you report against all the reports of its question.',
'G':'Work with the rings as circles. For each report mark all the places that carry its digit, and turn this set of places back by the number of its tick. Each turned set holds the starts that agree with the report. Keep the starts that lie in enough of the sets. Before you write an answer down, check every start that you report against all the reports of its question.'}
