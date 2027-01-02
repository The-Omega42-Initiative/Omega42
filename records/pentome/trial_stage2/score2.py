"""score2.py DIR : result of the stage-two trial from tasks_with_keys.json, map.json, answers/SESSION.json and usage.csv (session,tokens,tool_uses,ms). Standard library only. Fixed before the first session."""
import sys,json,re,csv,os,math
from collections import defaultdict
D=sys.argv[1] if len(sys.argv)>1 else '.'; J=lambda f:json.load(open(os.path.join(D,f)))
T={t['id']:t for t in J('tasks_with_keys.json')}; M=J('map.json'); U={r['session']:r for r in csv.DictReader(open(os.path.join(D,'usage.csv')))}
def norm(a,f): a=str(a).strip().upper(); return re.sub(r'\s','',a) if f=='change' else re.sub(r'\s+',' ',a)
rows=[]; S={}
for m in M:
    try: A=J('answers/%s.json'%m['session'])
    except Exception: A={}
    c=0
    for q,i in m['items'].items():
        t=T[i]; a=A.get(q) if isinstance(A.get(q),dict) else {}; has=a.get('answer') not in (None,'')
        try: p=float(a.get('confidence',0)) if has else 0.0
        except Exception: p=0.0
        ok=has and norm(a['answer'],t['family'])==norm(t['key'],t['family']); c+=ok
        none=has and norm(a['answer'],'')in('NONE','0') and not ok and t['family'] in('transfer','change','faulty')
        rows.append(dict(session=m['session'],arm=m['arm'],set=m['set'],q=q,task=i,family=t['family'],ground=t['ground'],answer=a.get('answer',''),key=t['key'],confidence=p,correct=int(ok),confident_error=int(has and not ok and p>=.8),false_impossible=int(none),missing=int(not has)))
    S[m['arm'],m['set']]=dict(tokens=int(U[m['session']]['tokens']),ms=int(U[m['session']]['ms']),correct=c)
n=len({m['set'] for m in M})
def flip(x):    # exact two-sided sign-flip over all 2**n patterns, by convolution of integer sums
    d={0:1}
    for v in x:
        e=defaultdict(int)
        for s,k in d.items(): e[s+v]+=k; e[s-v]+=k
        d=e
    o=abs(sum(x)); return sum(k for s,k in d.items() if abs(s)>=o)/2**len(x)
T975={15:2.131}   # two-sided 95 per cent, 16 sets
arms='CRN'
for a in arms:
    r=[x for x in rows if x['arm']==a]; tk=[S[a,s]['tokens'] for s in range(n)]
    print(a,'correct %d of %d'%(sum(x['correct'] for x in r),len(r)),'| tokens mean %.0f'%(sum(tk)/n),'min %d max %d'%(min(tk),max(tk)),'| minutes mean %.1f'%(sum(S[a,s]['ms'] for s in range(n))/n/6e4),'| confident %d, of these wrong %d'%(sum(x['confidence']>=.8 for x in r),sum(x['confident_error'] for x in r)),'| false impossible %d'%sum(x['false_impossible'] for x in r),'| missing %d'%sum(x['missing'] for x in r),'| Brier %.3f'%(sum((x['confidence']-x['correct'])**2 for x in r)/len(r)))
P=[]
for k in('tokens','correct'):
    for b in 'CN': x=[S['R',s][k]-S[b,s][k] for s in range(n)]; P.append([k,'R-'+b,x,flip(x)])
run=0
for r,i in enumerate(sorted(range(4),key=lambda i:P[i][3])): run=max(run,min(1,(4-r)*P[i][3])); P[i].append(run)
for k,c,x,p,h in P:
    m=sum(x)/n; sd=math.sqrt(sum((v-m)**2 for v in x)/(n-1)); w=T975[n-1]*sd/math.sqrt(n); b=sum(S[c[2],s][k] for s in range(n))/n
    print('%s %s mean %.3f (95%% interval %.3f to %.3f), %.1f%% of the other arm, p = %.5f, Holm %.5f'%(k,c,m,m-w,m+w,100*m/b,p,h), '' if k=='tokens' else '| no worse than 0.6 of six tasks: %s'%(m-w>-0.6))
print('by family',{f:{a:sum(x['correct'] for x in rows if x['family']==f and x['arm']==a) for a in arms} for f in dict.fromkeys(x['family'] for x in rows)})
print('by ground',{g:{a:'%d/%d'%(sum(x['correct'] for x in rows if x['ground']==g and x['arm']==a),sum(1 for x in rows if x['ground']==g and x['arm']==a)) for a in arms} for g in('native','foreign','none')})
with open(os.path.join(D,'answers_scored.csv'),'w',newline='') as f: w=csv.DictWriter(f,list(rows[0])); w.writeheader(); w.writerows(rows)
