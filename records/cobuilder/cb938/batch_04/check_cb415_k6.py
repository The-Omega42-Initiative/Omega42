"""CB-415 compressed sensor at k=6: first prefix separating all 531,441 states (own refinement)."""
import time
t0 = time.time(); k = 6; m = 3 ** k; tg = {3 ** i for i in range(k)}
A = [a for a in range(m) for b in range(m)]; B = [b for a in range(m) for b in range(m)]
N = len(A); cls = [0] * N; n = 0; nc = 1
while nc < N:
    lab = {}
    isin = bytearray(m)
    for t in tg: isin[t] = 1
    cls = [lab.setdefault(2 * c + isin[a], len(lab)) for c, a in zip(cls, A)]
    nc = len(lab)
    A, B = B, [(a + b) % m for a, b in zip(A, B)]; n += 1
print("k=6 first full separation prefix", n, "classes", nc, "seconds %.0f" % (time.time() - t0))
