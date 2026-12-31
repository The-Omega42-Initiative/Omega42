# Independent enumeration of the 48 CB-251 tasks and their paired shears (task data read from the replay output).
import json, sys
from collections import Counter
t=open(sys.argv[1]).read().rsplit('exit',1)[0]; d=json.loads(t)
def solve(p):
    n=p['n']; sols=[(x,y) for x in range(n) for y in range(n) if all((r[0]*x+r[1]*y-c)%n==0 for r,c in zip(p['rows'],p['rhs']))]
    vals=sorted({(p['target'][0]*x+p['target'][1]*y)%n for x,y in sols})
    st='INCONSISTENT' if not sols else ('DETERMINED' if len(vals)==1 else 'UNDERDETERMINED')
    return {'status':st,'values':vals,'count':len(sols)}
agree=0; pair=0; fam=Counter()
for k in d['tasks']:
    a=solve(k['task']); b=solve(k['paired'])
    agree+= a==k['expected']; pair+= (a['status'],a['values'],a['count'])==(b['status'],b['values'],b['count'])
    fam[a['status']]+=1
print('tasks',len(d['tasks']),'own enumeration equals key',agree,'paired shear identical',pair,'statuses',dict(fam),'moduli',sorted(Counter(k['n'] for k in d['tasks']).items()))
