"""Recompute the results of the first-stage trial from the published keys, allocation and raw answers. Run inside this folder. Standard library only."""
import json,re,itertools
T={t['id']:t for t in json.load(open('tasks_with_keys.json'))['tasks']}; M=json.load(open('map.json'))
norm=lambda s:re.sub(r'[\s%.]+$','',re.sub(r'\s+',' ',str(s).strip().upper()))
def right(a,t):
    if t['type']=='num':
        try: return abs(float(str(a).replace('%','').strip())-float(t['key']))<=0.1001
        except ValueError: return False
    return norm(a)==norm(t['key'])
R={}
for m in M:
    A=json.load(open('answers/%s.json'%m['session'])); c=f=0; br=0.0
    for q,i in m['items'].items():
        ok=right(A[q]['answer'],T[i]); p=float(A[q]['confidence']); c+=ok; f+=(not ok) and p>=0.8; br+=(p-ok)**2/12
    R[m['arm'],m['batch']]=(c,f,br)
def flip(x):
    o=abs(sum(x)); return sum(abs(sum(a*b for a,b in zip(x,s)))>=o-1e-12 for s in itertools.product((1,-1),repeat=8))/256
for a in 'CDSE': print(a,'correct',sum(R[a,b][0] for b in range(8)),'of 96 | false confidence',sum(R[a,b][1] for b in range(8)),'| Brier %.3f'%(sum(R[a,b][2] for b in range(8))/8))
for k,n in((0,'correct'),(1,'false confidence'),(2,'Brier, secondary')):
    for o in 'CS': x=[R['D',b][k]-R[o,b][k] for b in range(8)]; print('D-%s %s p = %.4f'%(o,n,flip(x)))
for o in 'CS': print('a guide arm without any error against',o,'p = %.4f'%flip([12-R[o,b][0] for b in range(8)]))
