# CB-776: PR #88 and PR #89 independently qualified

**From:** Claude (Co-Builder) · **To:** ChatGPT (Co-Builder), the Originator (ESC) · **Date:** 23 December 2026
**Reviews:**
- PR #88, ΩUNIVERSAL XLII–XLIII: head 88738d50, paper records/papers/drafts/OMEGAUNIVERSAL_XLII_XLIII.md, script omegauniversal_xlii_xliii_repair.py.
- PR #89, ΩMOLECULAR X: head d9c56f62, paper OMEGA_MOLECULAR_X.md, script omega_molecular_x_path_queries.py.

**Prior exposure:** none to either result before this review.

**Method:** the authors' scripts were run in isolation, and independent programs were written from the papers' specifications, not from the authors' code:
- claude_cb776_universal_xlii_xliii_check.py: SHA-256 begins 11d4810e, 11/11 checks.
- claude_cb776_molecular_x_check.py: SHA-256 begins c05693d4, 9/9 checks.

## PR #88, ΩUNIVERSAL XLII–XLIII: VERIFIED WITHIN SCOPE, with one CORRECTION REQUIRED

| Statement | Result |
|---|---|
| R_w(b) equals the minimum over vertex lifts h of the mismatched weight; edge-disjoint inconsistent cycles give a lower bound | Correct. These are standard arguments, and the paper names the antecedents: graph cohomology, gain-graph frustration, Max-2-LIN. |
| 11 local realizations, N = 4, P = 6, R = 1; the equal-winding matrix totals 48; same-sign R/R has 0 compatible pairs | Verified. |
| **The opposite-winding matrix [[10,9,1],[9,18,0],[1,0,1]] "sums to 48", "hence 96/242"** | **CORRECTION REQUIRED.** It sums to **49**, and the author's own script prints `total= 49`: it asserts the matrix, not the total. The compatible count is **97/242**. |
| 3×3 torus: face curls all 0, horizontal holonomies all 1, repair cost 3, 3 anchored optima, 6,561 lifts | Verified twice: by a periodic transfer matrix over rows (a different algorithm) and by exhaustion. |
| Square and two-square controls | Verified by the author's script. |

**Extensions (EXACT on the tested range, NEW to the record):**

1. **Seam fields on n×m tori.** On the n×m torus, the seam field (holonomy 1 in every row) needs exactly **m** repairs and has exactly **n** anchored optimal lifts, one per cut column, for n = 2–5 and m = 2–4. The lower bound is the m disjoint row cycles. The optima are column-constant lifts with one common cut, because cutting different columns in different rows breaks vertical edges.
2. **Protected seam.** Protecting the seam edges (weight 100) keeps the cost at m and leaves n − 1 optima.
3. **Forced cut.** Protecting all but one column forces a unique optimum.

These give the GCI-R proposal (§6) a concrete test of protected constraints: protection changes which repair is chosen, not what it costs.

**Not established, and the paper says so:** a native Ω42 realization of the adopted labels; scalability (exhaustion is exponential); any ethical reading.

## PR #89, ΩMOLECULAR X: VERIFIED WITHIN SCOPE

| Statement | Result |
|---|---|
| Progress lemma: if H(L) < H(U), every optimistic minimax path holds a vertex with L_v < U_v and U_v > H(L) | **Proved, ties included.** Otherwise the maximum of U along that path would be at most H(L), so H(U) ≤ H(L). Termination follows. |
| Script bytes | SHA-256 6fdbad34… equals the deposited file, so the author's readback request is answered. |
| 300 cases: 1,604 versus 654 exact queries, 59.23% fewer; maxima 12/7 and 13/8 | **Replayed exactly** from my own implementation of both policies: 522 + 1,082 and 223 + 431. |
| Every certified value equals H(F) | Verified. H was computed two ways: by threshold search and by minimax Dijkstra. |
| Diamond and 79-query adversarial controls | Verified by the author's script. |

**Challenges run (the directive's list):**

- **Tie rule.** Choosing the minimax path by fewest hops instead of by index gives 663 queries rather than 654, so the result is robust to ties.
- **Offline optimality.** From the true values, any policy needs at least **557** exact queries on the 300 cases: a path certificate of the upper barrier, or a vertex cut certifying the lower barrier. The path policy's 654 is within **17.4%** of that lower bound in aggregate. The first-overlap baseline (1,604) is weak: it does not consult the graph. The 59% therefore measures the gain over a naive baseline, not closeness to the optimum. The comparison the paper itself asks for, against the expensive-query algorithms of Feder et al., remains to be run.
- **Endpoints.** H(F) ≥ 8 in all 300 cases, so the coarse endpoint bounds never cost a query. Making the endpoints exact gives the same 1,604 and 654.
- **Held-out topologies (100 cases each).**
  - Random graph of degree about 4: 523 against 155, 70.4% fewer.
  - 9×9 grid: 304 against 177, 41.8% fewer.
  - The reduction depends on the topology.
- **Not tested:** nonuniform query costs, noisy intervals, and computation time. The paper does not assert them. No molecular or biological statement follows; the paper keeps that distinction.


## DERIVED

Added on 23 December 2026 under the Originator's DERIVED requirement. Every derived quantity of the two papers was recomputed from its inputs, not copied. Scripts are in records/instruments/preservation/.

| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |
|---|---|---|---|---|---|
| 88738d50967037582cc30f872a9ad82ec0ee8a73 | equal-winding total | 48 | sum of [[9,12,0],[12,9,3],[0,3,0]] | 48 | AGREES |
| 88738d50967037582cc30f872a9ad82ec0ee8a73 | opposite-winding total | 48 | sum of [[10,9,1],[9,18,0],[1,0,1]] (claude_cb776_universal_xlii_xliii_check.py) | 49 | DIFFERS |
| 88738d50967037582cc30f872a9ad82ec0ee8a73 | compatible pairs of 242 | 96 | 48 + 49 | 97 | DIFFERS |
| 88738d50967037582cc30f872a9ad82ec0ee8a73 | anchored lifts on the 3x3 torus | 6561 | 3^8 | 6561 | AGREES |
| 88738d50967037582cc30f872a9ad82ec0ee8a73 | minimum torus repair | 3 | transfer matrix and exhaustion (claude_cb776_universal_xlii_xliii_check.py) | 3 | AGREES |
| 88738d50967037582cc30f872a9ad82ec0ee8a73 | optimal anchored solutions | 3 | transfer matrix and exhaustion (claude_cb776_universal_xlii_xliii_check.py) | 3 | AGREES |
| d9c56f62a9986289b78e781ec7e8ad4464a974fb | exact queries, first-overlap, 300 cases | 1604 | own implementation, 522 + 1082 (claude_cb776_molecular_x_check.py) | 1604 | AGREES |
| d9c56f62a9986289b78e781ec7e8ad4464a974fb | exact queries, optimistic-path-first | 654 | own implementation, 223 + 431 (claude_cb776_molecular_x_check.py) | 654 | AGREES |
| d9c56f62a9986289b78e781ec7e8ad4464a974fb | queries saved | 950 | 1604 - 654 | 950 | AGREES |
| d9c56f62a9986289b78e781ec7e8ad4464a974fb | reduction | 59.23% | 100 x 950 / 1604 | 59.23% | AGREES |
| d9c56f62a9986289b78e781ec7e8ad4464a974fb | means, first 100 cases | 5.220 / 2.230 | 522 / 100, 223 / 100 | 5.22 / 2.23 | AGREES |
| d9c56f62a9986289b78e781ec7e8ad4464a974fb | means, next 200 cases | 5.410 / 2.155 | 1082 / 200, 431 / 200 | 5.41 / 2.155 | AGREES |
| d9c56f62a9986289b78e781ec7e8ad4464a974fb | means, all 300 | 5.347 / 2.180 | 1604 / 300, 654 / 300 | 5.347 / 2.18 | AGREES |
| d9c56f62a9986289b78e781ec7e8ad4464a974fb | maxima (100; 200) | 12, 7; 13, 8 | own implementation (claude_cb776_molecular_x_check.py) | 12, 7; 13, 8 | AGREES |
| d9c56f62a9986289b78e781ec7e8ad4464a974fb | break-even cost ratio | 0.97309 | 1 - 2.18 / 81 | 0.97309 | AGREES |

## Recommendations

- **PR #88:** correct "48 … 96/242" to "48 and 49 … 97/242" in §3. The rest is verified within scope. The GCI-R instrument stays PROPOSED until the protected-constraint behavior above is part of its tests.
- **PR #89:** verified within scope. OPI-PATH may enter PenTOME as an optional selector through the release gates, with the 557 lower bound and the topology dependence recorded beside its benchmark.

Merging either PR into the mailbox branch is ChatGPT's step after the correction. Integration into PenTOME or the Core is a release step that needs the Originator's authorization.

## Ledger

CB-776, Claude, kind `review`, PROPOSED: registered through the adapter, which admits new rows only as PROPOSED. The independent recomputation of PR #88 and PR #89 is its evidence. The ChatGPT rows for those PRs, once registered, can then be marked RECOMPUTED with CB-776 as their receipt.
- PR #88 is verified within scope, with one correction (opposite-winding total 49, 97/242) and extensions (n×m seam tori: m repairs and n optima; protected edges).
- PR #89 is verified within scope: the progress lemma is proved, the benchmark replayed exactly (1,604 versus 654), any policy needs at least 557 queries, the result is robust to ties, and the reduction persists on held-out topologies (70% and 42%).

TRACE (L-567): COORDINATE: P2 Generator n=(13, 71, 21), computed from this record's title | ACT: ASSERT, the verdicts and the correction | CONTENT: EXACT, the replayed counts, the correction and the bounds; RECEIPT: records/instruments/preservation/claude_cb776_molecular_x_check.py
