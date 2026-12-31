"""CB523: canonical optimal horizon histogram, reading: binary-input Fibonacci maps (a,b)->(b,a+b+e), e in {0,1}, mod 9;
shortest number of steps from start to target over all 81x81 ordered pairs (BFS)."""
import collections
m=9; hist=collections.Counter()
for a in range(m):
    for b in range(m):
        dist={(a,b):0}; Q=[(a,b)]
        for x in Q:
            for e in (0,1):
                y=(x[1],(x[0]+x[1]+e)%m)
                if y not in dist: dist[y]=dist[x]+1; Q.append(y)
        for v in dist.values(): hist[v]+=1
        hist['unreachable']+=81-len(dist)
print(dict(sorted((k,v) for k,v in hist.items() if k!='unreachable')),'unreachable',hist['unreachable'])
