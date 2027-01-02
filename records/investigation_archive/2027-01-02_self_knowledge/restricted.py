"""Two restricted observations. Direct enumeration on the native surface."""
from observer import R,check,pattern
from pathlib import Path
import json
policy=json.loads(Path(__file__).with_name('policy.json').read_text())
def replay(r):
    q=policy['then']
    ts=[0]
    while 'read_tick' in q:
        t=q['read_tick']
        check(ts[-1]<t<=20)
        s=next((str(i) for i in ts if r[i]==r[t]),'new')
        q=q['answers'][s]
        ts.append(t)
    check(tuple(q['pattern'])==pattern(r) and len(ts)<=7)
    return ts
for k,r in R.items():
    ts=replay(r)
    if k==(1,(2,5)):print('canonical path',ts,[r[t] for t in ts])
def words(u,T,n):
    return {tuple(int(x in T) for x in r[:n]) for (v,s),r in R.items() if u==v and s!=(0,0)}
def classify(bits):
    if len(bits)!=11 or any(b not in (0,1) for b in bits):raise ValueError("11 bits required")
    return [u for u in (1,8) if tuple(bits) in words(u,{1,2,3,4},11)]
for n in [10,11]:
    good=[]
    for mask in range(256):
        T={j+1 for j in range(8) if mask>>j&1}
        if not words(1,T,n)&words(8,T,n):good.append(T)
    check(len(good)==(22 if n==11 else 0))
    print(n,len(good),good[:1])
for (u,s),r in R.items():
    if u in (1,8) and s!=(0,0):
        check(classify([int(x in (1,2,3,4)) for x in r[:11]])==[u])
for n in (10,11):
    phases={tuple(a==b for a,b in zip(r,r[1:]+r[:1]))[:n] for (u,s),r in R.items() if u==1}
    print('repeat phases',n,len(phases))
    check((len(phases)==17)==(n==11))
