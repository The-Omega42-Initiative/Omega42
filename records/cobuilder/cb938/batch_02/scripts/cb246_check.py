# Independent brute force of the CB-246 10-variable 3-state ring (cost formulas as defined in the instrument).
import itertools
n=10
u=[[((i*7+a*5+i*a*3)%11)-5 for a in range(3)] for i in range(n)]
e=[[((i*13+j*7+i*j)%17)-8 for j in range(9)] for i in range(n)]
def E(s): return sum(u[i][s[i]] for i in range(n))+sum(e[i][s[i]+3*s[(i+1)%n]] for i in range(n))
best=None; arg=[]
shard_min={}
for s in itertools.product(range(3),repeat=n):
    v=E(s); k=s[0]+3*s[1]+9*s[2]
    shard_min[k]=min(shard_min.get(k,v),v)
    if best is None or v<best: best,arg=v,[s]
    elif v==best: arg.append(s)
print('assignments',3**n,'shards',len(shard_min),'per shard',3**7,'min',best,'count',len(arg),'witness',list(arg[0]),'shard',arg[0][0]+3*arg[0][1]+9*arg[0][2],'min of shard minima',min(shard_min.values()))
