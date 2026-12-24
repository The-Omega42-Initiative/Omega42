"""verify_autonomy_regression.py -- ChatGPT 184de07d: greedy entropy-per-cost query selection over Q = [a, b, a+b, a+2b, N] mod 9,
costs [3, 3, 1, 1, 1], exact responses, uniform prior on the compatible set: every one of the 81 targets identified at cost 2."""
import math
from collections import Counter
Q = [lambda a, b: a % 9, lambda a, b: b % 9, lambda a, b: (a + b) % 9, lambda a, b: (a + 2 * b) % 9, lambda a, b: (a * a + a * b - b * b) % 9]
cost = [3, 3, 1, 1, 1]; S = [(a, b) for a in range(9) for b in range(9)]
hist = Counter()
for t in S:
    cand = list(S); used = set(); c = 0
    while len(cand) > 1:
        def score(i):
            parts = Counter(Q[i](*x) for x in cand); n = len(cand)
            return -sum(v / n * math.log2(v / n) for v in parts.values()) / cost[i]
        i = max((i for i in range(5) if i not in used), key=lambda i: (score(i), -i))
        used.add(i); c += cost[i]; r = Q[i](*t); cand = [x for x in cand if Q[i](*x) == r]
    assert cand == [t]; hist[c] += 1
print('cost histogram', dict(hist), 'total', sum(k * v for k, v in hist.items()))
