# CB-315/CB-316: ten resettable 3+3 partition probes on hidden rank vectors r in {0..8}^6 (uniform).
# Probe outcome: 0 if a tie inside either side; else (rank-matching of the two sides, argmin of the first side).
import json, itertools, math
from collections import Counter, defaultdict
PARTS = [(P, tuple(v for v in range(6) if v not in P)) for P in itertools.combinations(range(6), 3) if 0 in P]
assert len(PARTS) == 10
def outcome(r, k):
    P1, P2 = PARTS[k]
    if len({r[i] for i in P1}) < 3 or len({r[i] for i in P2}) < 3: return 0
    s1 = sorted(P1, key=lambda i: r[i]); s2 = sorted(P2, key=lambda i: r[i])
    return (frozenset(zip(s1, s2)), s1[0])
def H(counter, tot):
    return -sum(c/tot*math.log2(c/tot) for c in counter.values())
TOT = 9**6
# weak orders (contiguous rank patterns), weight C(9,d)
reps = []
for r in itertools.product(range(6), repeat=6):
    d = max(r) + 1
    if set(r) == set(range(d)): reps.append((r, math.comb(9, d)))
assert sum(w for _, w in reps) == TOT
OUT = [[outcome(r, k) for k in range(10)] for r, _ in reps]
W = [w for _, w in reps]
def classes(sub):
    c = Counter()
    for o, w in zip(OUT, W): c[tuple(o[k] for k in sub)] += w
    return c
res = {"weakOrders": len(reps), "outcomes_probe0": len(classes([0]))}
c1 = classes([0]); res["probe0_bits"] = H(c1, TOT)
call = classes(range(10)); res["all"] = {"classes": len(call), "bits": H(call, TOT), "residual": math.log2(TOT) - H(call, TOT), "largest": max(call.values())}
blind = sum(w for (r, w) in reps if max(Counter(r).values()) >= 3)
blindclass = sum(w for (r, w), o in zip(reps, OUT) if all(v == 0 for v in o))
res["blind_by_predicate"] = blind; res["blind_by_outcome"] = blindclass
wk = Counter(); 
for r, w in reps: wk[r] = w
res["weakOrder_bits"] = H(wk, TOT)
multi = defaultdict(int)
for o in OUT: multi[tuple(o)] += 1
res["classes_with_multiple_weak_orders"] = sum(1 for v in multi.values() if v > 1)
res["weak_orders_in_blind_class"] = multi[tuple([0]*10)]
# direct check of class count over all 531441 states
direct = Counter(tuple(outcome(r, k) for k in range(10)) for r in itertools.product(range(9), repeat=6))
res["direct_all_classes"] = len(direct); res["direct_largest"] = max(direct.values())
# fixed lexicographic sequence and nonadaptive greedy
res["fixed_classes"] = [len(classes(range(j))) for j in range(1, 11)]
seq = []
for _ in range(10):
    best = max(range(10), key=lambda k: (-1 if k in seq else round(H(classes(seq + [k]), TOT), 12), -k))
    seq.append(best)
res["greedy_sequence"] = seq; res["greedy_classes"] = [len(classes(seq[:j])) for j in range(1, 11)]
res["greedy_bits"] = [H(classes(seq[:j]), TOT) for j in range(1, 11)]
# branch-adaptive greedy with stopping
stops = Counter(); level_classes = Counter()
def adapt(idx, depth):
    tot = sum(W[i] for i in idx)
    gains = []
    for k in range(10):
        c = Counter()
        for i in idx: c[OUT[i][k]] += W[i]
        gains.append(H(c, tot))
    if max(gains) < 1e-12:
        stops[depth] += tot; return
    k = max(range(10), key=lambda k: (round(gains[k], 12), -k))
    parts = defaultdict(list)
    for i in idx: parts[OUT[i][k]].append(i)
    level_classes[depth + 1] += len(parts)
    for p in parts.values(): adapt(p, depth + 1)
adapt(list(range(len(reps))), 0)
res["adaptive_stop_counts"] = [stops.get(j, 0) for j in range(11)]
res["adaptive_mean"] = sum(j*c for j, c in stops.items()) / TOT
# cb316: subsets
sub = {}
for mask in range(1024):
    ks = [k for k in range(10) if mask >> k & 1]; c = classes(ks); sub[mask] = (H(c, TOT), len(c))
full = res["all"]["bits"]
res["fullCount_by_k"] = {k: sum(1 for m, (h, _) in sub.items() if bin(m).count('1') == k and abs(h - full) < 1e-9) for k in range(11)}
res["mean_bits_by_k"] = {k: sum(h for m, (h, _) in sub.items() if bin(m).count('1') == k) / math.comb(10, k) for k in range(11)}
def pair(a, b):
    return {"a_bits": sub[a][0], "b_bits": sub[b][0], "joint": sub[a | b][0], "shared": sub[a][0] + sub[b][0] - sub[a | b][0], "gainA": sub[a | b][0] - sub[b][0]}
res["pair_173_850"] = pair(173, 850); res["pair_94_929"] = pair(94, 929)
# voting: number of probes that switch (nonzero outcome)
votes = Counter()
for o, w in zip(OUT, W): votes[sum(1 for v in o if v != 0)] += w
res["votes"] = dict(sorted(votes.items()))
pos = sum(w for n, w in votes.items() if n > 0); miss = sum(w for n, w in votes.items() if 0 < n < 6)
res["majority_miss"] = [miss, pos]
print(json.dumps(res))
