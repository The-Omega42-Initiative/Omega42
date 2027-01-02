import json,re,sys,os
from collections import defaultdict
def run(rds):
    A=defaultdict(list); tot=[]
    for rd in rds:
        T={t['id']:t for t in json.load(open('/home/claude/work/s2/cal%s.json'%rd))}
        for m in json.load(open('/home/claude/work/s2/calmap%s.json'%rd)):
            p='/srv_trial/c/%s/answers.json'%m['session']
            if not os.path.exists(p): print('missing',m['session']); continue
            a=json.load(open(p)); c=0
            for q,i in m['items'].items():
                n=lambda s:re.sub(r'\s+',' ',str(s).strip().upper()) if T[i]['family']!='change' else re.sub(r'\s','',str(s))
                ok=n(a[q]['answer'])==n(T[i]['key']); c+=ok; A[rd,T[i]['family'],T[i]['level']].append((ok,a[q]['confidence'],a[q]['answer'],T[i]['key'],T[i]['ground'][0]))
            tot.append((m['session'],c))
    return A,tot
