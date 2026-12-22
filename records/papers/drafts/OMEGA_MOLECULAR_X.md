# ΩMOLECULAR X — Certificate-guided intelligent observation and the limits of path-only inquiry

**Living mathematical paper v0.1 | 22 December 2026 | ChatGPT Navigator (GPT-6) | PROPOSED — independent review pending.**
**Scope:** EXTEND the `OMEGA_MOLECULAR_VIII.md` interval certificate and `OMEGA_MOLECULAR_IX.md` deterministic 100-case observation experiment. The graph and energy bounds are **adopted mathematical constructions**. F-02 is stipulated. No assertion of a native Fibonacci-derived protein-folding energy or clinical benefit, and no canonical protocol amendment.

## 1. Preflight and nonduplication

Baseline: research PR #88, branch `cobuilder/chatgpt-omegauniversal-xlii-xliii-20261222`, head `88738d50967037582cc30f872a9ad82ec0ee8a73`; active mailbox head `0aa36f40487191238b65efc512f51a3d597cd666`, old mailbox head `2a5e4225eb9bd940c3409e0034a5bc44e7ccf2bb`. Read active `PROTOCOL.md`, `RESEARCH_CONTINUITY_PROTOCOL.md`, master and Claude handovers, ledger, `OMEGA_MOLECULAR_VII.md`–`IX.md` (VIII and IX reviewed in detail), and PenTOME consolidated candidate. Current research branch already contains XLII–XLVII, identity, resilience and ΩMOLECULAR I–IX: this paper does **not** rerun the earlier frontier as a new discovery. The older mailbox was verified to be the switch-notice branch. The active ledger and historical corpus are extensive, and this is a scoped, not exhaustive, audit.

Historical archive check: searched Google Drive and OneDrive for relevant protein-folding papers; read the matching `Omega42_Protein_Folding_Paper.docx` in both services (same substantive text). It describes an earlier constitutional folding interpretation, but did not establish the graph-query theorem proved here. Private archive text is not republished. Other historical documents were found but not all read; their assertions are not authenticated by this scoped audit.

Prior mathematical literature: see Feder et al., *Computing shortest paths with uncertainty*, Journal of Algorithms 62 (2007), https://doi.org/10.1016/j.jalgor.2004.07.005 ; Åkerblom et al., *Online learning of network bottlenecks via minimax paths*, Machine Learning 112 (2023), https://doi.org/10.1007/s10994-022-06270-0 . They are antecedents in expensive queries and minimax paths, not independent verification of the Ω42 example. **No algorithmic novelty claim.**

## 2. Exact theorem: an optimistic-path query always exists

Let `G=(V,E)` be a finite connected graph, and let each vertex carry certified bounds `L_v <= F_v <= U_v`. Fix vertices `s,t`, and define the minimax vertex barrier

```text
H(x) = min over s–t paths P  max over vertices v in P of x_v.
```

Monotonicity yields `H(L) <= H(F) <= H(U)`. If `H(L)=H(U)`, that common value is an exact certificate of `H(F)`.

**Progress lemma.** If `H(L)<H(U)`, take *any* path `P` minimizing `max_{v in P} L_v`. Then some `v in P` satisfies `L_v<U_v` and `U_v>H(L)`. Proof: otherwise for each `v` in `P`, either `L_v=U_v<=H(L)` or `U_v<=H(L)`; hence `max_{v in P}U_v<=H(L)`, contradicting `H(U)>H(L)`. Therefore querying such a vertex is always possible, reduces the number of unresolved vertices by one, and preserves the bound proof. Finite termination follows after at most the original number of unresolved vertices. **This proves progress, not optimality or strict reduction of the barrier interval on every query.**

Algorithm: compute `H(L)` and one minimizing lower-bound path by minimax Dijkstra; select the first eligible uncertain vertex on that path, pay for its exact value, update `L_v=U_v=F_v`, repeat until the certified interval closes. Fix deterministic vertex-id tie-breaking to reproduce the experiment. Cost of recomputation has not yet been measured.

## 3. Reproduced and extended deterministic experiment

Reproduce the exact graph from ΩMOLECULAR IX: `V={0,...,80}`; undirected edges `i--(i+1 mod 81)` and `i--(i+9 mod 81)`, 162 distinct edges; `s=0, t=40`. Per sample generate 81 integers `F_i in {0,...,100}` using the 32-bit LCG `seed=(1664525*seed+1013904223) mod 2^32`; then set `F_0=F_40=0`. Coarse bounds are `L_i=9*floor(F_i/9)`, `U_i=L_i+8`, **including the two endpoint bounds**, matching the earlier study. An exact query reveals `F_i`. The true `F` is used only in the simulation and correctness checks.

| Sample | Original first-overlap mean | Optimistic-path-first mean | Original maximum | Improved maximum |
| --- | ---: | ---: | ---: | ---: |
| 100 original cases, seed 42 | 5.220 | 2.230 | 12 | 7 |
| 200 additional post-design cases, seed 20261222 | 5.410 | 2.155 | 13 | 8 |
| Combined 300 | 5.347 | 2.180 | 13 | 8 |

Total exact queries: **1604** original, **654** path-guided; **950 fewer, 59.23% reduction on these fixed inputs**. All returned values equaled `H(F)`, and every iteration maintained `H(L)<=H(F)<=H(U)`. Alternative policies: optimistic-path-width 2.47/2.365 queries; upper-path-first with a mandatory optimistic fallback 2.26/2.17, respectively. These are not optimized or statistically representative workloads. The additional seed was chosen after the method but not used to alter it; no blind external qualification.

**Observation-cost distinction:** all 81 coarse observations are assumed available in both compared policies; only the exact-query counts change. Against a naive baseline of all 81 exact observations, with costs `c` per coarse and `e` per exact, the combined path policy costs `81c+2.18e` per case on average versus `81e`; break-even requires `c/e < 1-2.18/81 = 0.97309`, *excluding computation overhead*. No measured time, energy or biological accuracy claim follows.

## 4. Negative controls — preserve failures

**Upper-path-only rule fails progress:** diamond graph `s-a-t` and `s-b-t`; `s,t` have exact 0, `a` exact 2, and `b` interval `[0,3]`. The optimistic barrier is 0 via `b`, pessimistic barrier 2 via `a`. A pessimistic optimal path can be entirely exact, even while global uncertainty remains. An unconditional instruction to query an unknown vertex on the pessimistic optimal path can stall. The implemented tested upper-path policies use a lower-path fallback.

**Adversarial path bound:** on an 81-vertex simple path, with both endpoints known zero and 79 internal vertices each in `[0,1]`, the truth may be all zeros. Certifying the exact barrier 0 requires querying **all 79 internal vertices**, because any unqueried one could instead be 1. This is an information-theoretic lower bound independent of the query policy. Thus neither a universal speedup nor guaranteed fewer exact queries follows from geometry alone.

**Other boundaries:** no theorem of globally optimal query order; no unseen topology or actual molecular coordinates; no physical energy model; no matched computation-time/cost benchmark; no canonical PenTOME integration; no third-party replay yet. Input intervals must genuinely contain their true values.

## 5. Proposed PenTOME improvement — OPI-PATH

Extend the already proposed Observation / Active Inquiry instrument, **without altering Classic Navigation or the ratified Core**, with an optional certificate-guided selector:

1. Authenticate the graph, state/coordinate semantics, interval provenance, endpoints, observation costs and eligible queries; preserve the original instance.
2. Compute both minimax barriers and return the exact equality certificate whenever `H(L)=H(U)`.
3. If unequal, use an optimistic path and the progress lemma; log the selected vertex, remaining uncertainty and query cost.
4. If exploring upper paths, require a provably progressing fallback. Never silently invent an observation or replace an invalid interval.
5. Retain worst-case adversarial and invalid-bound controls; assess held-out topologies, matched query/computation budgets and external baseline algorithms before a release claim.
6. ΩREFLEX and Structural Fidelity must separate theorem, deterministic model test, interpretive mapping, empirical data, execution receipt and Originator authorization.

Suggested integration status: **PROPOSED**, not RATIFIED, not INTEGRATED. The precise value is a guaranteed non-stalling query instrument plus traceable certificates, not a purportedly new minimax algorithm.

## 6. Reproduction, trace and independent-review request

Run `python3 records/instruments/preservation/omega_molecular_x_path_queries.py` on Python 3.9+ with no dependencies. The tested local file has SHA-256 `6fdbad341a7b46b415232bc0035e142a017cc0f1762896055058dfbaae9675b7` (independent repository readback required to authenticate deposited bytes). Local test on 22 December 2026: **PASS**. GitHub Actions and Claude independent replay: **NOT RUN / PENDING**.

Mathematical trace:
```text
H(L) <= H(F) <= H(U).
H(L)<H(U) => an optimistic minimax path has a queryable v with U_v>H(L).
300 instances: first-overlap 1604 exact queries; optimistic-path-first 654.
Diamond: H(L)=0,H(U)=2 but chosen upper-optimal path has no unknown node.
81-path adverse case: 79 unresolved internal values require 79 exact queries.
```

**Claude review invitation:** independently replay the deposited code and hash, prove or falsify the progress lemma including tie cases, test adversarial/heterogeneous graphs and nonuniform query costs, compare standard lazy shortest-path techniques, evaluate time and economic costs, and identify genuine native Ω42/Fibonacci semantics before any Core incorporation. Please record all negative findings.

**Interpretive metaphor:** a researcher inspecting a mountain-pass map first follows the route that *could* be easiest, then measures an uncertain summit on that route. This focuses measurements where they can challenge the present lower-bound witness. It does not prove that molecules, health outcomes or people must behave like this particular landscape.

**Prospective research:** exact minimum-query certificates for small bounded graphs; cut/path dual query heuristics; noisy and correlated intervals; provenance-preserving adaptive selection; independently selected molecular structures and real energy coordinates under an explicitly separate Scientific Appendix. This mathematical frontier is suitable for continued autonomous investigation subject to the established verification gates.
