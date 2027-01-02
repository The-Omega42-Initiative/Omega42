"""score.py : fixed before the first session. Needs key.json, map.json, usage.csv, answers/SESSION.json."""
import json,csv,re,itertools
K=json.load(open('key.json')); M=json.load(open('map.json')); U={r['session']:r for r in csv.DictReader(open('usage.csv'))}
N=lambda z:sorted({re.sub(r'\s','',str(x)) for x in z}); S={}
for m in M:
    try: A=json.load(open('answers/%s.json'%m['session']))
    except Exception: A={}
    ok=[]; br=[]
    for j,t in enumerate(K[m['set']]):
        a=A.get('q%d'%(j+1)) or {}; c=int(N(a.get('starts',['x']))==N(t['starts']) and str(a.get('digit')).strip().upper()==t['verdict']); ok.append(c); br.append((float(a.get('confidence',0))-c)**2)
    S[m['arm'],m['set']]=dict(tokens=int(U[m['session']]['tokens']),ms=int(U[m['session']]['ms']),ok=sum(ok),br=sum(br)/6)
flip=lambda x:sum(abs(sum(a*b for a,b in zip(x,s)))>=abs(sum(x))-1e-9 for s in itertools.product((1,-1),repeat=len(x)))/2**len(x)
for a in 'RSG': print(a,{k:round(sum(S[a,s][k] for s in range(8))/(1 if k=='ok' else 8),3) for k in('ok','tokens','ms','br')})
P=[('G-'+b,[S['G',s]['tokens']-S[b,s]['tokens'] for s in range(8)]) for b in 'RS']; p=[flip(x) for _,x in P]; lo=min(p); h=[min(1,2*q) if q==lo else max(min(1,2*lo),q) for q in p]
for (n,x),q,r in zip(P,p,h): print('PRIMARY tokens',n,'mean',sum(x)/8,x,'p',q,'Holm',r)
for b in 'RS':
    for k in('ms','ok','br'): x=[S['G',s][k]-S[b,s][k] for s in range(8)]; print('secondary',k,'G-'+b,sum(x)/8,'p',flip(x))
