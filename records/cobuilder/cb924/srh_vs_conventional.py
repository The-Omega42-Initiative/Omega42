"""srh_vs_conventional.py -- the SRH code against a conventional code under equal conditions (CB-924).

Equal conditions: 24 messages, words of length 24, the same flip sets (all 190,050 sets of 1 to 6 flips), the same
minimum-distance decoder. SRH: the 24 rotations of the indicator of {0, 5, 8, 12, 18} (minimum distance 6).
Conventional: 24 rows of a Hadamard matrix of order 24 from the Paley construction over GF(23) (minimum distance 12),
mapped +1 -> 1, -1 -> 0. Standard coding theory: a code with minimum distance d corrects floor((d - 1) / 2) flips.
Python 3, standard library."""
from itertools import combinations
from collections import Counter
N = 24
q = 23
QR = {(x * x) % q for x in range(1, q)}
chi = lambda a: 0 if a % q == 0 else (1 if a % q in QR else -1)
# Paley I: H = I + S, with S the skew-symmetric conference matrix of order 24
S = [[0] * N for _ in range(N)]
for j in range(1, N): S[0][j] = 1; S[j][0] = -1
for i in range(1, N):
    for j in range(1, N): S[i][j] = chi(j - i)
H = [[S[i][j] + (1 if i == j else 0) for j in range(N)] for i in range(N)]
assert all(sum(H[i][k] * H[j][k] for k in range(N)) == (N if i == j else 0) for i in range(N) for j in range(N)), "not Hadamard"
had = [frozenset(k for k in range(N) if H[i][k] == 1) for i in range(N)]
srh = [frozenset((s + r) % N for s in (0, 5, 8, 12, 18)) for r in range(N)]

def mind(code): return min(len(a ^ b) for a, b in combinations(code, 2))

def table(code):
    out = {}
    for k in range(1, 7):
        c = Counter()
        for t in range(len(code)) if code is had else [0]:   # SRH is cyclic: codeword 0 represents all; Hadamard: all 24
            for flips in combinations(range(N), k):
                y = code[t] ^ frozenset(flips); d = [len(y ^ w) for w in code]; m = min(d); near = [i for i, x in enumerate(d) if x == m]
                c["correct" if near == [t] else "tie incl." if t in near else "wrong"] += 1
        tot = sum(c.values()); out[k] = round(c["correct"] / tot, 4)
    return out

print("minimum distance: SRH", mind(srh), "| Hadamard (Paley, 24 rows)", mind(had))
print("fraction decoded correctly and uniquely, by number of flips k:")
print("  SRH     ", table(srh))
print("  Hadamard", table(had))

# Within the same family: the 24 rotations of one weight-5 pattern. Which weight-5 patterns give the largest minimum
# distance, and where does the native pattern {0, 5, 8, 12, 18} stand?
best = Counter()
def rot_mind(P):
    s = set(P); return min(2 * (5 - len(s & {(x + r) % N for x in P})) for r in range(1, N))
for P in combinations(range(N), 5):
    best[rot_mind(P)] += 1
print("weight-5 rotation codes by minimum distance (number of patterns):", dict(sorted(best.items())))
print("native pattern {0, 5, 8, 12, 18}:", rot_mind((0, 5, 8, 12, 18)))
