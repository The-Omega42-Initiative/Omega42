# CB-399 — Claude. Cayley-Hamilton proof check of the CB-397 trace classes (records/findings/F-34.md).
# Run: python3 -I records/instrument_library/claude_trace_classes_cb399.py OUT.json
"""CB-399: check of the Cayley-Hamilton proof of the CB-397 trace classes (see TRACE_CLASSES_PROOF.md).
Claim: among the 2x2 matrices M over Z/9 with det M = +-1, those of order 24 with M^12 = -I are exactly 216;
all have det -1 and trace in {1, 2, 7, 8}, 54 for each trace."""
import itertools, json, sys
from collections import Counter

m = 9
mul = lambda P, Q: tuple(tuple(sum(P[i][k] * Q[k][j] for k in range(2)) % m for j in range(2)) for i in range(2))
I = ((1, 0), (0, 1)); NEG = ((8, 0), (0, 8))
def power(M, e):
    R = I
    for _ in range(e): R = mul(R, M)
    return R
res = {}

# Step 1. Reduction mod 3: orders of GL2(F3), and the elements of order 8 (det -1, trace +-1 mod 3).
gl = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(3), repeat=4) if (a * d - b * c) % 3]
def order3(M):
    P, t = M, 1
    while P != ((1, 0), (0, 1)):
        P = tuple(tuple(sum(P[i][k] * M[k][j] for k in range(2)) % 3 for j in range(2)) for i in range(2)); t += 1
    return t
o3 = Counter(order3(M) for M in gl)
ord8 = [M for M in gl if order3(M) == 8]
res['step1'] = dict(orders=dict(sorted(o3.items())), order8=len(ord8),
                    order8_det=sorted({(M[0][0] * M[1][1] - M[0][1] * M[1][0]) % 3 for M in ord8}),
                    order8_trace=sorted({(M[0][0] + M[1][1]) % 3 for M in ord8}))
ok1 = 24 not in o3 and res['step1']['order8_det'] == [2] and res['step1']['order8_trace'] == [1, 2]

# Step 2. Cayley-Hamilton with det -1: M^2 = tM + I, so M^n = F_n(t) M + F_(n-1)(t) I (Fibonacci polynomials).
def F(n, t):
    a, b = 0, 1          # F_0, F_1
    for _ in range(n): a, b = b, (t * b + a) % m
    return a
ok2 = True
for a, b, c, d in itertools.product(range(m), repeat=4):
    if (a * d - b * c) % m != m - 1: continue
    M = ((a, b), (c, d)); t = (a + d) % m; P = I
    for n in range(1, 25):
        P = mul(P, M)
        want = tuple(tuple((F(n, t) * M[i][j] + F(n - 1, t) * I[i][j]) % m for j in range(2)) for i in range(2))
        if P != want: ok2 = False; break
    if not ok2: break

# Step 3. The condition depends on t alone: M^12 = -I iff F_12(t) = 0 and F_11(t) = -1; order 24 iff, besides, not (F_8 = 0 and F_7 = 1).
#         (I and M are independent because M is not scalar mod 3.)  Nine values of t decide it.
good_t = [t for t in range(m) if F(12, t) == 0 and F(11, t) == m - 1 and not (F(8, t) == 0 and F(7, t) == 1)]
res['step3'] = dict(F12=[F(12, t) for t in range(m)], F11=[F(11, t) for t in range(m)], good_traces=good_t)
ok3 = good_t == [1, 2, 7, 8]

# Step 4. Count det -1 matrices of trace t: N(t) = sum_a s(a(t-a)+1), where s(r) = #{(b,c): bc = r} = 6, 12, 21 for v_3(r) = 0, 1, >= 2.
def s(r):
    r %= m
    return 6 if r % 3 else (12 if r else 21)
N = {t: sum(s(a * (t - a) + 1) for a in range(m)) for t in range(m)}
direct_s = {r: sum(1 for b in range(m) for c in range(m) if (b * c) % m == r) for r in range(m)}
res['step4'] = dict(N=N, s_check=direct_s)
ok4 = all(direct_s[r] == s(r) for r in range(m)) and all(N[t] == 54 for t in good_t)

# Step 5. det +1 is excluded by step 1 (det M = -1 mod 3 forces det M = -1 among +-1), and the census agrees.
census = Counter()
for a, b, c, d in itertools.product(range(m), repeat=4):
    det = (a * d - b * c) % m
    if det not in (1, m - 1): continue
    M = ((a, b), (c, d))
    if power(M, 12) == NEG and power(M, 24) == I and power(M, 8) != I:
        census[(det, (a + d) % m)] += 1
res['census'] = {str(k): v for k, v in sorted(census.items())}
ok5 = sum(census.values()) == 216 and all(k[0] == m - 1 for k in census) and dict(Counter({k[1]: v for k, v in census.items()})) == {1: 54, 2: 54, 7: 54, 8: 54}

res['checks'] = dict(step1_reduction=ok1, step2_cayley_hamilton=ok2, step3_trace_only=ok3, step4_count=ok4, step5_census=ok5)
json.dump(res, open(sys.argv[1] if len(sys.argv) > 1 else 'trace_classes.json', 'w'), indent=1)
for k, v in res['checks'].items(): print('PASS' if v else 'FAIL', k)
print('TRACE CLASSES:', 'PASS' if all(res['checks'].values()) else 'FAIL')
sys.exit(0 if all(res['checks'].values()) else 1)
