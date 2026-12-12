# CB-381, ChatGPT. Run: python3 omega_rcr_channels_cb381.py
# Standard library; exact finite census, phase-addressed noiseless binary observations.
from collections import Counter
from functools import lru_cache
import json

def run():
    states=[(a,b) for a in range(9) for b in range(9)]
    hist=[]
    for a,b in states:
        h=[]
        for p in range(24):
            h.append(a)
            a,b=b,(a+b)%9
        hist.append(h)
    full=(1<<81)-1
    rows=[]
    for rule in range(256):
        sig=[tuple(int(a!=0 and bool(rule&(1<<(a-1)))) for a in h) for h in hist]
        distinct=len(set(sig))
        row=dict(rule=rule,distinct=distinct)
        if distinct==81:
            d=next(k for k in range(1,25) if len({s[:k] for s in sig})==81)
            masks=[sum(s[p]<<i for i,s in enumerate(sig)) for p in range(24)]
            @lru_cache(None)
            def can(m,k):
                n=m.bit_count()
                if n<=1:return True
                if n>1<<k or k==0:return False
                splits=[]
                for q in masks:
                    a=m&q
                    b=m^a
                    na=a.bit_count()
                    nb=n-na
                    if min(na,nb)>0 and max(na,nb)<=1<<(k-1):
                        splits.append((abs(na-nb),a,b))
                for _,a,b in sorted(splits):
                    if can(a,k-1) and can(b,k-1):return True
                return False
            opt=next(k for k in range(7,d+1) if can(full,k))
            can.cache_clear()
            first=[0]*81
            for k in range(1,d+1):
                cnt=Counter(s[:k] for s in sig)
                for i,s in enumerate(sig):
                    if not first[i] and cnt[s[:k]]==1:first[i]=k
            row.update(consecutive=d,adaptive=opt,total_sequential=sum(first))
        rows.append(row)
    good=[r for r in rows if r['distinct']==81]
    summary=dict(total=len(rows),complete=len(good),
        consecutive=dict(Counter(r['consecutive'] for r in good)),
        adaptive=dict(Counter(r['adaptive'] for r in good)),
        joint=dict(Counter(str(r['consecutive'])+'/'+str(r['adaptive']) for r in good)),
        best=[r for r in good if r['total_sequential']==min(s['total_sequential'] for s in good)],
        reference=rows[241])
    assert rows[241]['adaptive']==7 and rows[241]['consecutive']==9
    assert rows[0]['distinct']==1
    return dict(summary=summary,rows=rows)

if __name__=='__main__':
    print(json.dumps(run(),indent=2))
