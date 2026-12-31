"""Independent gematria arithmetic for CB563 (standard values; final forms equal base letters)."""
import itertools, collections
letters='אבגדהוזחטיכלמנסעפצקרשת'
val=dict(zip(letters,[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400]))
for f,b in zip('ךםןףץ','כמנפצ'): val[f]=val[b]
dr=lambda n:1+((n-1)%9)
print('residue hist',[sum(1 for l in letters if val[l]%9==r) for r in range(9)])
print('ordinal==value mod 9',all((i+1)%9==val[l]%9 for i,l in enumerate(letters)))
M=sum(val[c] for c in 'אמש'); D=sum(val[c] for c in 'בגדכפרת'); T=sum(val[c] for c in letters)
print('mothers',M,dr(M),'doubles',D,dr(D),'simples',T-M-D,dr(T-M-D),'total',T,dr(T))
pairs=list(itertools.combinations(letters,2))
ph=[sum(1 for a,b in pairs if (val[a]+val[b])%9==r) for r in range(9)]
print('pairs',len(pairs),'pair-sum residue hist',ph,'3/6/9 family',ph[0]+ph[3]+ph[6])
print('mod3 class sizes',[sum(1 for l in letters if val[l]%3==r) for r in range(3)])
dh=[sum(1 for a,b in itertools.permutations(letters,2) if (val[a]-val[b])%9==r) for r in range(9)]
print('directed pairs',len(list(itertools.permutations(letters,2))),'difference hist',dh)
rows='אבגיתצ קרעשטן נגדיכש בטרצתג חקבטנע יגלפזק שקוצית'.split()
sums=[sum(val[c] for c in r) for r in rows]
print('rows',sums,[dr(s) for s in sums],'total',sum(sums),dr(sum(sums)))
seq=[val[c]%9 for r in rows for c in r]
print('residues',seq,'hist',[seq.count(r) for r in range(9)])
fibt=sum(1 for i in range(len(seq)-2) if (seq[i]+seq[i+1])%9==seq[i+2]); print('fib tests',fibt,'of',len(seq)-2)
lag=sum(1 for i in range(len(seq)-12) if (seq[i]+seq[i+12])%9==0); print('lag12 complement',lag,'of',len(seq)-12)
can=[2,5]
while len(can)<24: can.append((can[-1]+can[-2])%9)
best=[]
for s in range(24):
    for dirn,cc in (('fwd',can),('rev',can[::-1])):
        best.append((sum(1 for i in range(42) if seq[i]==cc[(i+s)%24]),s,dirn))
print('best dihedral match',max(best),'ties',[b for b in best if b[0]==max(best)[0]])
