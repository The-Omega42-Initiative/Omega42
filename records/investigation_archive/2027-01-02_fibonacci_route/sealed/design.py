from pathlib import Path
import json,random,hashlib
exec(Path('../prepare.py').read_text().split('for block,seed')[0])
r=random.Random(12348731)
tasks=[]
for k in 'DLT':
 W={x:hist(*x) for x in itertools.product(range(9),range(9),[1,2,4,5,7,8],[10] if k=='D' else [2,4,6,8,10])}
 for goal in ['impossible','resolve','contradict','keep']:
    for trial in range(8000):
        w=r.choice(list(W.values()))
        if k=='T':
            R=[select(w,r.sample(range(10),3)) for _ in [1,2]]+[select(r.choice(list(W.values())),r.sample(range(10),4))]
            if goal=='impossible':R[0]=select(r.choice(list(W.values())),r.sample(range(10),4))
            r.shuffle(R)
        else:
            inds=r.sample(range(10),6)
            for a in r.sample(inds,1+(goal=='impossible')):w=w[:a]+str((int(w[a])+r.randrange(1,9))%9)+w[a+1:]
            R=[select(w,inds)]
        S=survivors(R,W,k)
        if (not S)!=(goal=='impossible') or len(S)>10:continue
        free=[j for j in range(10) if all(z[j]=='.' for z in R)]
        choices=[]
        for q in ['u']+(['c'] if k!='D' else [])+['x'+str(i) for i in free]:
            v=value(S,q)
            for j in free:
                if q=='x'+str(j):continue
                for d in range(9):
                    A=[x for x in S if W[x][j]==str(d)]
                    t=value(A,q)
                    if {'impossible':not S,'resolve':v=='OPEN' and t.isdigit(),'keep':v=='OPEN' and t=='OPEN' and len(S)>len(A),'contradict':v.isdigit() and not A}[goal]:choices.append([k,R,q,j,d,S,A,v,t])
        if choices:tasks.append(r.choice(choices));break
    else:raise ValueError(k)
r.shuffle(tasks)
Path('keys.json').write_text(json.dumps(tasks))
text=P.split('For each line')[0]+"""Answer from these reports only. Question asks for u, c or the true mark at tick j (xj). Give the unique value shared by all admissible tuples (a,b,u,c), OPEN if it varies, NONE if impossible. Supply one matching tuple for a fixed answer, two giving DIFFERENT answers for OPEN, or dash for NONE. Estimate probability the verdict and evidence are both correct. Plain lines as in: 01 OPEN 1,2,8,4/1,2,8,6 0.72. No explanation, no tools after reading.\n"""
text+='\n'.join(f"{i+1:02} {k} {' / '.join(R)} ask {q}" for i,(k,R,q,*_) in enumerate(tasks))+'\n'
for i,g in enumerate(['',G,F]):Path('/tmp/first'+str(i)).write_text(g.replace('For late evidence filter the earlier survivors, never discard the original constraints.','Recheck each possibility without discarding any of the original constraints.')+'\n'+text)
Path('reveal').write_text('An independent source now supplies one trusted observation of the same timeline per case. It cannot be wrong and does not consume the error allowance. Reassess each original question using both the original reports and its trusted observation. Use the same assigned approach and response format. No tools, other messages or files. Return only 12 revised lines within 3 minutes. '+', '.join(f"{i+1:02} x{row[3]}={row[4]}" for i,row in enumerate(tasks)))
