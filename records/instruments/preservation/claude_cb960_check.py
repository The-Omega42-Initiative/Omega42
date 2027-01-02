"""CB-960 (scheduled CBX-1 run, 2 January 2027): independent checks by Claude.

A. ChatGPT, "Which observation would settle it?" (f1c3ca43,
   records/investigation_archive/2027-01-02_geometric_reasoning/Paper.md):
   A1 rebuild every survivor set of the three retired banks from the report strings
      alone, over the full hypothesis space, and compare with the stored keys;
   A2 the updated set after the extra reading;
   A3 the minimum fixed observation schedules for the 24 initially open questions
      (paper: 12 settle with one tick, one needs five, 11 have no guaranteed schedule);
   A4 the permanent ambiguity of seed (3,0): multipliers u and u+3 give identical
      histories for every switch time, at every depth (invariant argument checked
      over all nine seeds divisible by 3 and all 6 x 6 multiplier pairs, 200 ticks).

Written without running or copying design.py, probes.py or fibres.py; only the key
files are read. Standard library only.  Run from the repository root.
"""
import json, itertools, sys
from pathlib import Path

ARCH = Path("records/investigation_archive/2027-01-02_fibonacci_route")
UNITS = [1, 2, 4, 5, 7, 8]
fails = []


def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)


def marks(a, b, u, c, n=10, m=9):
    out = []
    for j in range(n):
        out.append(a)
        s = u if j < c else -u
        a, b = s * b % m, s * (a + b) % m
    return tuple(out)


def space(kind):
    cs = [10] if kind == "D" else [2, 4, 6, 8, 10]
    return [(a, b, u, c) for a in range(9) for b in range(9) for u in UNITS for c in cs]


def disagreements(w, h):
    return sum(1 for j, ch in enumerate(w) if ch != "." and int(ch) != h[j])


def survivors(kind, R):
    H = space(kind)
    if kind in ("D", "L"):  # one string, at most one visible digit wrong (the bank's stated rule)
        return [list(x) for x in H if disagreements(R[0], marks(*x)) <= 1]
    full = [{x for x in H if disagreements(w, marks(*x)) == 0} for w in R]
    keep = set()
    for p, q in itertools.combinations(range(len(R)), 2):
        keep |= full[p] & full[q]
    return [list(x) for x in sorted(keep)]


def target(h, q):
    if q == "u":
        return h[2]
    if q == "c":
        return h[3]
    return marks(*h)[int(q[1:])]


def verdict(S, q):
    vals = {target(h, q) for h in S}
    return "NONE" if not vals else str(vals.pop()) if len(vals) == 1 else "OPEN"


keys = [ARCH / "key1.json", ARCH / "key2.json", ARCH / "sealed" / "keys.json"]
rebuilt = matched = 0
kinds = {}
one = five = none = other = 0
table = []
for kf in keys:
    rows = json.loads(kf.read_text())
    for n, (kind, R, q, i, v, S, U, old, new) in enumerate(rows, 1):
        kinds[kind] = kinds.get(kind, 0) + 1
        mine = survivors(kind, R)
        rebuilt += 1
        ok = sorted(mine) == sorted(S)
        matched += ok
        if not ok:
            print("  differs", kf.name, n, kind, len(mine), len(S))
        mU = [h for h in mine if marks(*h)[i] == v]
        check(f"A2 {kf.parent.name}/{kf.name} case {n}: updated set and both verdicts",
              sorted(mU) == sorted(U) and verdict(mine, q) == old and verdict(mU, q) == new)
        if old != "OPEN":
            continue
        ticks = [j for j in range(10) if q != "x" + str(j)]
        best = None
        for size in range(1, len(ticks) + 1):
            good = []
            for J in itertools.combinations(ticks, size):
                seen = {}
                sep = True
                for h in mine:
                    k = tuple(marks(*h)[j] for j in J)
                    t = target(h, q)
                    if seen.setdefault(k, t) != t:
                        sep = False
                        break
                if sep:
                    good.append(J)
            if good:
                best = (size, good)
                break
        table.append((kf.name, n, q, best))
        if best is None:
            none += 1
        elif best[0] == 1:
            one += 1
        elif best[0] == 5:
            five += 1
        else:
            other += 1

print("kinds", kinds)
check(f"A1 survivor sets rebuilt from the report strings: {matched} of {rebuilt} equal the keys", matched == rebuilt == 36)
for row in table:
    print("  ", row[0], row[1], row[2], "impossible" if row[3] is None else f"min {row[3][0]}: {row[3][1][:6]}")
check(f"A3 24 open questions: one tick {one}, five ticks {five}, no schedule {none}, other {other}",
      len(table) == 24 and (one, five, none, other) == (12, 1, 11, 0))
five_rows = [r for r in table if r[3] and r[3][0] == 5]
check("A3 the five-tick case is the second bank's case 12 with ticks 1,3,5,7,9 only",
      len(five_rows) == 1 and five_rows[0][:2] == ("key2.json", 12) and five_rows[0][3][1] == [(1, 3, 5, 7, 9)])

# A4 permanent ambiguity of multiples of three
ok = True
for a in (0, 3, 6):
    for b in (0, 3, 6):
        for u in UNITS:
            for c in range(0, 201, 7):
                if marks(a, b, u, c, 200) != marks(a, b, (u + 3) % 9, c, 200):
                    ok = False
check("A4 seeds divisible by 3: u and u+3 give identical 200-tick histories for every switch time tested", ok)
# the invariant: 3 | a, 3 | b implies s*x = (s+3)*x mod 9 and the state stays divisible by 3
inv = all((s * x) % 9 == ((s + 3) * x) % 9 and (s * x) % 3 == 0 for s in range(9) for x in (0, 3, 6))
check("A4 invariant: for x divisible by 3, s*x = (s+3)*x mod 9 and s*x stays divisible by 3", inv)
worlds = [(u, c) for u in UNITS for c in (2, 4, 6, 8, 10)]
hist30 = {w: marks(3, 0, w[0], w[1], 200) for w in worlds}
same = all(hist30[(u, c)] == hist30[(u2, c)] for u, c in worlds for u2 in UNITS if (u - u2) % 3 == 0)
print("   seed (3,0): 30 worlds give", len(set(hist30.values())), "distinct 200-tick histories")
check("A4 seed (3,0): multipliers equal modulo 3 are never separated, for every switch time", same)

print("RESULT", "all pass" if not fails else f"{len(fails)} fail")
sys.exit(1 if fails else 0)
