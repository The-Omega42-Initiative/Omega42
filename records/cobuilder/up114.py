def invariants(n):
 return [(a,b,c,n-a-b-c) for a in range(n+1) for b in range(n-a+1) for c in range(n-a-b+1) if a==b and (12*b+c-(n-a-b-c))%24==0]
def mixed(n): return [t for t in invariants(n) if sum(t[:2]) and sum(t[2:])]
assert all(not mixed(n) for n in range(1,6))
assert mixed(6)==[(2,2,1,1)]
assert [t for t in mixed(14) if t[0]%2]==[(1,1,0,12),(1,1,12,0)]
for n in range(1,27): print(n,len(invariants(n)),len(mixed(n)))
