import gen3 as g,matched,random,json,check3
g.world=matched.world
R=random.Random(52733)
levels=json.load(open('levels3.json'))['e']
count=0
for family,fn in g.F.items():
 for ground in ['native','foreign']:
    for trial in range(2):
        q,k=fn(R,ground,levels[family])
        record=dict(id=str(count),family=family,level='e',ground=ground if family!='voices' else 'none',question=q,key=k)
        assert check3.solve(record)==k
        count+=1
 print(family,count,flush=True)
