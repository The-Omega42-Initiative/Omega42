"""CB-952 (Claude): P0119 checked independently, and its question about non-consecutive observers answered. Standard library.
Graph view: two states may share a public message when every observer reads them differently. A reading vanishes on a line (its
kernel), so the allowed differences are the states outside the union of the observers' kernels; a message class is a clique in the
Cayley graph of (Z/9)^2. Cliques by bitset branch and bound, written without reading broadcast.py's search."""
from itertools import combinations, product
from collections import Counter, defaultdict
S = list(product(range(9), repeat=2)); ix = {s: i for i, s in enumerate(S)}
row = [(1, 0)]
for _ in range(23): a, b = row[-1]; row.append((b, (a + b) % 9))
row = [(1, 0), (0, 1)]                                   # first coordinate of T^t (a, b) = u a + v b
while len(row) < 24: row.append(tuple((x + y) % 9 for x, y in zip(row[-2], row[-1])))
ker = [frozenset(s for s in S if (u * s[0] + v * s[1]) % 9 == 0) for u, v in row]
assert len(set(ker)) == 12 and ker[:12] == ker[12:]
bad = [sum(1 << ix[s] for s in k) for k in ker[:12]]
direction = [next(j for j, t in enumerate(range(4)) if all((row[i][0] * row[t][1] - row[i][1] * row[t][0]) % 3 == 0 for _ in (0,))) for i in range(12)]
shift = {}
def nbr(x, allowed):                                     # allowed differences translated by x
    return sum(1 << ix[((d[0] + S[x][0]) % 9, (d[1] + S[x][1]) % 9)] for d in S if allowed >> ix[d] & 1)
def largest(sub):
    allowed = (1 << 81) - 1
    for t in sub: allowed &= ~bad[t]
    N = {}; best = [1]
    def go(c, n):
        if n > best[0]: best[0] = n
        while c and n + bin(c).count('1') > best[0] and best[0] < 9:
            x = c.bit_length() - 1; c ^= 1 << x
            if x not in N: N[x] = nbr(x, allowed)
            go(c & N[x], n + 1)
    go(allowed, 1); return best[0]
win = [largest(range(k)) for k in range(1, 13)]
print('largest message class for 1..12 consecutive observers', win, '-> lower bounds', [-(-81 // w) for w in win])
assert [-(-81 // w) for w in win] == [9, 9, 9, 12, 12, 17, 17, 17, 27, 27, 27, 81]
print('direction modulo 3 of reading t:', direction)
T = defaultdict(Counter)
for r in range(1, 13):
    for sub in combinations(range(12), r):
        pat = tuple(sorted(Counter(direction[t] for t in sub).values(), reverse=True)); T[pat][largest(sub)] += 1
assert sum(sum(c.values()) for c in T.values()) == 4095
print('observers per direction : largest class (number of schedules)')
for p in sorted(T, key=lambda p: (sum(p), p)): print('  %2d observers %-14s %s' % (sum(p), p, dict(T[p])))
# three directions: a reading in the fourth is a 9-label message for every observer
for sub in combinations(range(12), 9):
    d = {direction[t] for t in sub}
    if len(d) == 3:
        f = next(t for t in range(12) if direction[t] not in d); u, v = row[f]
        for t in sub: assert len({((row[t][0] * a + row[t][1] * b) % 9, (u * a + v * b) % 9) for a, b in S}) == 81
print('nine observers in three directions: 9 labels suffice; nine consecutive observers need', -(-81 // win[8]))
