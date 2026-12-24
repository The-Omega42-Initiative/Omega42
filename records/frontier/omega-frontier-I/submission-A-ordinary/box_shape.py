"""Shape of the subgroup Lambda_k = S_k(12) - p near the 2-cycle point p = (0, -1): Smith-type invariants."""
def sig(x, q): return (x[1], (x[0] + x[1] + x[1] * x[1]) % q)
def it(x, n, q):
    for _ in range(n): x = sig(x, q)
    return x
def v3(n, cap):
    if n == 0: return cap
    v = 0
    while n % 3 == 0: n //= 3; v += 1
    return v
S = [(a, b) for a in range(3) for b in range(3) if it((a, b), 12, 3) == (a, b)]
q = 3
for k in range(1, 9):
    if k > 1:
        q1 = q * 3
        S = [(a + u * q, b + v * q) for (a, b) in S for u in range(3) for v in range(3) if it((a + u * q, b + v * q), 12, q1) == (a + u * q, b + v * q)]
        q = q1
    p = (0, q - 1)
    D = [((x[0] - p[0]) % q, (x[1] - p[1]) % q) for x in S if x[0] % 3 == 0 and x[1] % 3 == 2]
    a = min(v3(s, k) for s, w in D)                 # D projects onto 3^a Z/3^k in the first coordinate
    b = min(v3(w, k) for s, w in D if s == 0)       # kernel of the projection: 3^b Z/3^k in the second
    # slope: for an element with v(s) = a, w = lam * s mod 3^b
    s0, w0 = next((s, w) for s, w in D if v3(s, k) == a)
    print('k=%d |Lambda|=%d = 3^%d : first coordinate in 3^%d, kernel 3^%d (check %d), generator (%d, %d)' % (
        k, len(D), round(__import__('math').log(len(D), 3)), a, b, (k - a) + (k - b), s0, w0))
