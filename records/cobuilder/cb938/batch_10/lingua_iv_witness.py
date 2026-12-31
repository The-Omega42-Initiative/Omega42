# LINGUA IV: check the two stated countermodel witnesses and the smallest domain size for quantifier reversal.
from itertools import product
R = [[False, True], [True, False]]
A = all(any(R[x][y] for y in range(2)) for x in range(2)); B = any(all(R[x][y] for x in range(2)) for y in range(2))
P = [True, False]
print({"forall_exists": A, "exists_forall": B, "all_P": all(P), "some_P": any(P)})
# smallest domain with a countermodel to (forall x exists y R) -> (exists y forall x R)
for n in (1, 2, 3):
    found = any(all(any(Rb[x*n+y] for y in range(n)) for x in range(n)) and not any(all(Rb[x*n+y] for x in range(n)) for y in range(n))
                for Rb in product([False, True], repeat=n*n))
    print(n, found)
