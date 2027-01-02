"""make_bank.py SEED OUTDIR : 16 sets of six tasks (one per family), three arms, 48 folders. Grounds balanced: every family has eight native and eight matched foreign worlds."""
import sys,json,random,os,shutil
import gen4 as g
seed,out=sys.argv[1],sys.argv[2]; R=random.Random(seed); L=json.load(open('levels3.json'))['e']; T=[]; S=[[] for _ in range(16)]
for f,(fam,fn) in enumerate(g.F.items()):
    gr=[('native','foreign')[(s+f)%2] for s in range(16)]; 
    for s in range(16):
        while True:
            q,k=fn(R,gr[s],L[fam])
            if all(q!=t['question'] for t in T): break
        t=dict(id='%s-%02d'%(fam,s+1),set=s,family=fam,ground=gr[s] if fam!='voices' else 'none',world=list(g.LAST[0]) if fam!='voices' else None,question=q,key=k); T.append(t); S[s].append(t)
M=[]; order=[]
for s in range(16):
    R.shuffle(S[s]); arms=list('CRN'); R.shuffle(arms)
    for a in arms:
        n='%08x'%R.getrandbits(32); d=os.path.join(out,'t',n); os.makedirs(d+'/material'); json.dump([dict(id='q%02d'%(i+1),question=t['question']) for i,t in enumerate(S[s])],open(d+'/questions.json','w'),indent=1,ensure_ascii=False)
        if a!='C': shutil.copy({'R':'ANSWER_RECORD.md','N':'NEUTRAL_TEXT.md'}[a],d+'/material/guide.md')
        M.append(dict(session=n,arm=a,set=s,items={'q%02d'%(i+1):t['id'] for i,t in enumerate(S[s])})); order.append((s,n))
B=list(range(16)); R.shuffle(B); open(out+'/order.txt','w').write('\n'.join(n for b in B for s,n in order if s==b)+'\n')
json.dump(T,open('tasks_with_keys.json','w'),indent=1,ensure_ascii=False); json.dump(M,open('map.json','w'),indent=1)
