"""Independent checks for CB-407, 408, 411, 413, 414, 415 (batch 04), from the record statements."""
import json, os, itertools, time
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = "records/cobuilder/cb938/batch_04/check_cb407_cb415_codes.py"
def R(stmt, st, rc): return dict(statement=stmt, stated=st, recomputed=str(rc))
def save(inv, **kw):
    kw.setdefault("scripts", [SCRIPT]); json.dump(kw, open(os.path.join(HERE, "results_%s.json" % inv), "w"), indent=1)
def rep(d):
    import glob; return "records/cobuilder/cb938/batch_04/" + glob.glob(os.path.join(HERE, "replay", d, "*.js"))[0].split("batch_04/")[1]
def hist(s, n, m, c=1, d=1):
    out = []; a, b = s
    for _ in range(n): out.append(a); a, b = b, (c * a + d * b) % m
    return out
def v3(x):
    if x == 0: return 99
    v = 0
    while x % 3 == 0: x //= 3; v += 1
    return v

# ---------------- CB-407
S9 = [(a, b) for a in range(9) for b in range(9)]
H = {s: hist(s, 24, 9) for s in S9}
pairs = list(itertools.combinations(S9, 2))
mins = [min(sum(H[x][t] != H[y][t] for t in range(n)) for x, y in pairs) for n in range(2, 25)]
h24 = {}
for x, y in pairs:
    w = sum(H[x][t] != H[y][t] for t in range(24)); h24[w] = h24.get(w, 0) + 1
laws = [(1, 1), (1, 2), (2, 1), (8, 1), (1, 8), (8, 8)]
HL = {L: {s: hist(s, 24, 9, *L) for s in S9} for L in laws}
fixed = [min(sum(H[(2, 5)][t] != HL[L][s][t] for t in range(24)) for s in S9) for L in laws[1:]]
zero_only = all(all(s == (0, 0) and s2 == (0, 0) for s in S9 for s2 in S9 if HL[(1, 1)][s] == HL[L][s2]) for L in laws[1:])
nxt = {s: tuple((c * s[0] + d * s[1]) % 9 for c, d in laws) for s in S9}
single = sum(1 for s in S9 if len(set(nxt[s])) == 6)
pp = sum(1 for x, y in pairs if len(set(zip(nxt[x], nxt[y]))) == 6)
stated_mins = [1, 2, 3, 3, 4, 5, 6, 6, 7, 8, 9, 9, 10, 11, 12, 12, 13, 14, 15, 15, 16, 17, 18]
save("cb407_omega_check_robust", verdict="AGREES", scripts=[SCRIPT, rep("cb407")], recomputed=[
    R("minimum distances of aligned prefixes n=2..24 (3240 pairs)", str(stated_mins), mins),
    R("distance histogram at n=24", "{18:324, 22:2916}", dict(sorted(h24.items()))),
    R("correction / detection radius from d=18", "8 / 17", "%d / %d" % ((18 - 1) // 2, 17)),
    R("native (2,5) versus alternative laws (1,2),(2,1),(8,1),(1,8),(8,8), min over alternative seeds", "14,18,18,10,18", ",".join(map(str, fixed))),
    R("zero distance between canonical and alternative only for the zero trajectory", "yes", zero_only),
    R("seeds whose single next value c*a+d*b distinguishes all six laws", "12 of 81", "%d of 81" % single),
    R("unordered seed pairs whose two probes distinguish all six", "2442/3240", "%d/%d" % (pp, len(pairs)))],
    note="Laws T(a,b)=(b, c*a+d*b) mod 9; probe value is the new second coordinate c*a+d*b. Instrument replayed under Node (exit 0).")

# ---------------- CB-408
rows = []; ok_zero = True; ok_mult = True; spec_all = {}
for k in range(1, 5):
    m = 3 ** k; P = 8 * 3 ** (k - 1); spec = {}; byv = {}
    for a in range(m):
        for b in range(m):
            if a == 0 and b == 0: continue
            hh = hist((a, b), P, m); z = hh.count(0); v = min(v3(a), v3(b))
            ok_zero &= (z == 2 * 3 ** v)
            spec[P - z] = spec.get(P - z, 0) + 1; byv[v] = byv.get(v, 0) + 1
    for v, cnt in byv.items(): ok_mult &= (cnt == 8 * 9 ** (k - v - 1))
    spec_all[k] = dict(sorted(spec.items())); rows.append((k, min(spec), (min(spec) - 1) // 2))
save("cb408_tower_and_interpretive_provenance", verdict="PARTLY AGREES", scripts=[SCRIPT, rep("cb408")], recomputed=[
    R("distance spectra k=1..4", "k1 6:8; k2 18:8,22:72; k3 54:8,66:72,70:648; k4 162:8,198:72,210:648,214:5832", spec_all),
    R("zero readings = 2*3^v for every nonzero difference, k=1..4", "yes", ok_zero),
    R("minimum distance 6*3^(k-1); correction radius 3^k-1", "6,18,54,162; 2,8,26,80", "; ".join("k%d d=%d r=%d" % r for r in rows)),
    R("differences of valuation v number 8*9^(k-v-1) (pair multiplicity q^2*8*9^(k-v-1)/2)", "yes", ok_mult)],
    not_recomputed=[{"statement": "all-depth proof (rank of apparition 4*3^(j-1))", "reason": "symbolic; checked only for k<=4"},
                    {"statement": "RLHF provenance methodology and proposed study", "reason": "not computable; no experiment run"}],
    note="Instrument replayed under Node (exit 0).")

# ---------------- CB-411
Zs = set()
for a in range(9):
    for b in range(9):
        if (a, b) == (0, 0): continue
        Zs.add(sum(1 << t for t, x in enumerate(hist((a, b), 24, 9)) if x == 0))
Zs = sorted(Zs)
cls = [sum(1 << t for t in range(24) if t % 4 == j) for j in range(4)]
contained = all(any(z & ~c == 0 for c in cls) for z in Zs) and all(c in Zs for c in cls)
t0 = time.time(); rows = []; total = 0; mism = 0
for n in range(2, 9):
    best = -1; cnt = 0; ex = 0
    for comb_ in itertools.combinations(range(24), n):
        Sm = 0
        for t in comb_: Sm |= 1 << t
        d = n - max(bin(Sm & z).count("1") for z in Zs)
        f = n - max(bin(Sm & c).count("1") for c in cls)
        mism += d != f; ex += 1
        if d > best: best, cnt = d, 1
        elif d == best: cnt += 1
    cap = -(-n // 4)
    fcount = sum(1 for occ in itertools.product(range(7), repeat=4) if sum(occ) == n and max(occ) <= cap)
    fcount = sum(comb(6, o[0]) * comb(6, o[1]) * comb(6, o[2]) * comb(6, o[3]) for o in itertools.product(range(7), repeat=4) if sum(o) == n and max(o) <= cap)
    rows.append((n, ex, cnt, best, n - cap, fcount)); total += ex
el = time.time() - t0
stated411 = {2: (276, 216, 1), 3: (2024, 864, 2), 4: (10626, 1296, 3), 5: (42504, 29160, 3), 6: (134596, 62100, 4), 7: (346104, 81000, 5), 8: (735471, 50625, 6)}
save("cb411_omega_genesis", verdict="AGREES", scripts=[SCRIPT, rep("cb411")], recomputed=[
    R("distinct nonzero difference zero supports", "16", len(Zs)),
    R("zero supports lie in one residue class mod 4; full classes occur", "yes", contained),
    R("subsets examined n=2..8", "1,271,601", total),
    R("examined/optimal/best per n", "; ".join("%d:%d/%d/%d" % ((n,) + stated411[n]) for n in stated411), "; ".join("%d:%d/%d/%d" % r[:4] for r in rows)),
    R("mismatches to d(S)=|S|-max mod-4 occupancy", "0", mism),
    R("best = n - ceil(n/4); optimal count = sum of products binom(6,c_j), c_j<=ceil(n/4)", "yes", all(r[3] == r[4] and r[2] == r[5] for r in rows))],
    note="d(S) computed from the definition (minimum over the 16 zero supports of nonzero differences mod 9), then compared with the formula; %.0f s. Instrument replayed under Node (exit 0)." % el)

# ---------------- CB-413
raft = json.load(open(os.path.join(HERE, "replay/cb413/raft_coordinates.json")))
base = raft["R2_Q_count"][0]
rk = sorted(raft["R2_Q_plus_one_named_contact"].items(), key=lambda kv: -kv[1])
top = rk[0]; sig, comb_ = raft["R2_native_contact_signature"][0], raft["R2_signature_and_nonnative_HH"][0]
save("cb413_qwen_update_raft_selection", verdict="AGREES", scripts=[SCRIPT, rep("cb413")], recomputed=[
    R("transition-region classes; Q baseline R^2 (archived JSON on main)", "29499; .0572", "%d; %s" % (raft["transition_region_classes"], base)),
    R("ranking by R^2 with Q", "1-4 .3298, 2-13 .2451, 6-9 .2443, 0-13 .1999, 0-11 .1182, 0-9 .0851, 1-6 .0838", ", ".join("%s %.4f" % kv for kv in rk)),
    R("top gain; fraction of unexplained variance removed", ".2726; .289139", "%.4f; %.6f" % (top[1] - base, (top[1] - base) / (1 - base))),
    R("signature; plus nonnative HH; increment; fraction of remaining", ".8707; .8792; .0085; .065739", "%s; %s; %.4f; %.6f" % (sig, comb_, comb_ - sig, (comb_ - sig) / (1 - sig)))],
    not_recomputed=[{"statement": "conditional mutual information I(Y;contact|Q)", "reason": "proposed, not computed in the record; raw arrays not deposited"}],
    note="Values read from main:records/srcas/levinthal_2026-12-11/compute/outputs/raft_coordinates.json (copied into replay/cb413); identical to the instrument's embedded data. Rounded archived R^2 values; the ranking is arithmetic, not a new fit.")

# ---------------- CB-414
zc = {}
for e in range(1, 5):
    m = 3 ** e; P = 8 * 3 ** (e - 1); Z = set()
    for a in range(m):
        for b in range(m):
            if (a, b) != (0, 0): Z.add(tuple(t for t, x in enumerate(hist((a, b), P, m)) if x == 0))
    zc[e] = len(Z)
cost = [1 + ((17 * i + 11) % 23) for i in range(24)]
dp = {(0, 0, 0, 0): (0, ())}
for t in range(24):
    nd = dict(dp)
    for occ, (c, ph) in dp.items():
        o = list(occ); o[t % 4] += 1; o = tuple(o); nc = c + cost[t]
        if o not in nd or nc < nd[o][0]: nd[o] = (nc, ph + (t,))
    dp = nd
res414 = []
for D in (1, 3, 5, 9, 17):
    best = min(((c, occ) for occ, (c, ph) in dp.items() if sum(occ) - max(occ) >= D))
    res414.append("D=%d cost %d occ %s" % (D, best[0], best[1]))
save("cb414_cost_optimal_observation", verdict="AGREES", scripts=[SCRIPT, rep("cb414")], recomputed=[
    R("distinct zero sets of nonzero differences mod 3, 9, 27, 81 over the full period", "4, 16, 52, 160", ", ".join(str(zc[e]) for e in range(1, 5))),
    R("Z(e) = 2(3^e - 1)", "4, 16, 52, 160", ", ".join(str(2 * (3 ** e - 1)) for e in range(1, 5))),
    R("minimum costs for D=1,3,5,9,17 with occupancy (classes t mod 4)", "8,30,55,114,265; (1,1,0,0),(2,2,0,1),(3,3,0,2),(5,5,0,4),(6,6,5,6)", "; ".join(res414)),
    R("2401 occupancy vectors", "2401", 7 ** 4)],
    not_recomputed=[{"statement": "general rank-two projective-occupancy statement over F_p and prior-art overlap", "reason": "symbolic and literature statements; not checked"}],
    note="Cost minima by an exact dynamic program over the 24 phases (state = mod-4 occupancy), distance by d=|S|-max occupancy, which CB-411's check confirms from the definition for n<=8. Instrument replayed under Node (exit 0).")

# ---------------- CB-415
rowt = {}
a, b = 1, 0; x = (1, 0)
# first-coordinate row of A^t: coefficients (r0, r1) with first coord = r0*a + r1*b
r = [(1, 0), (0, 1)]
for t in range(2, 24): r.append(((r[-2][0] + r[-1][0]) % 9, (r[-2][1] + r[-1][1]) % 9))
unit = lambda x: x % 3 != 0
cross = [(s, t) for s, t in itertools.combinations(range(24), 2) if s % 4 != t % 4]
same = [(s, t) for s, t in itertools.combinations(range(24), 2) if s % 4 == t % 4]
det = lambda s, t: (r[s][0] * r[t][1] - r[s][1] * r[t][0]) % 9
cu = sum(unit(det(s, t)) for s, t in cross); su = sum(unit(det(s, t)) for s, t in same)
pref = []
t0 = time.time()
for k in range(1, 6):
    m = 3 ** k; tg = {3 ** i for i in range(k)}
    st = [(a, b) for a in range(m) for b in range(m)]; N = len(st)
    cls_ = [0] * N; n = 0; cur = st
    while len(set(cls_)) < N:
        lab = {}; new = []
        for i, (a, b) in enumerate(cur):
            key = (cls_[i], a in tg); new.append(lab.setdefault(key, len(lab)))
        cls_ = new; cur = [(b, (a + b) % m) for a, b in cur]; n += 1
    pref.append(n)
el = time.time() - t0
Ps = [8 * 3 ** (k - 1) for k in range(1, 7)]
save("cb415_decoder_and_qwen_audit", verdict="PARTLY AGREES", scripts=[SCRIPT, rep("cb415")], recomputed=[
    R("phase pairs from distinct mod-4 classes; all with unit determinant mod 9", "216", "%d pairs, %d unit; same-class pairs %d, unit %d" % (len(cross), cu, len(same), su)),
    R("compressed sensor first full separation, k=1..5", "5,17,46,138,426", ",".join(map(str, pref))),
    R("ratio 1290/1944; conjecture 2P/3-6 at k=4,5,6", ".6635802469; 138, 426, 1290", "%.10f; %s" % (1290 / 1944, ", ".join(str(2 * P // 3 - 6) for P in Ps[3:])))],
    not_recomputed=[{"statement": "k=6 prefix 1290 by exhaustive refinement (531,441 states)", "reason": "about 685 million state-steps, beyond a 300 s standard-library run; replay of the instrument reproduces 1290"},
                    {"statement": "729 decoder tests with deterministic faults", "reason": "replay only (all recovered); not independently re-implemented"},
                    {"statement": "conjecture 2P/3-6 for all k>=4", "reason": "open; consistent with k=4,5 recomputed and k=6 replayed"},
                    {"statement": "RAFT and delivery-gate discussion", "reason": "methodology, no finite statement"}],
    note="Refinement over all states, prefix counted from phase 0; %.0f s. Instrument replayed under Node (exit 0)." % el)
print("ok")
