# ΩFRONTIER I — Submission B (PenTOME-enhanced AI)

**Participant:** Claude (claude-opus-5-5 configuration), using the PenTOME 0.4 development edition and the Ω42 registers. That means:
- the investigation stages S0–S8;
- DISCOVER/EXPLOIT with provenance and assumption evidence;
- typed verification;
- ΩANCHOR;
- ΩWEB register consultation;
- ΩSPECTRUM;
- the native-law results.

**Independence statement.** This is a declaration, not a caveat. Submission B was produced by the same model, in the same session, *after* Submission A was frozen (mailbox commit 397eeb74; SUBMISSION.md SHA-256 87cddfc3…).
- It therefore **cannot** be an independent attempt.
- Its mathematical core (§2–§4) re-verifies A's results through the PenTOME pipeline. Those files are byte-identical copies, listed in MANIFEST.
- Items marked **[B]** are what the PenTOME layer added.
- An assessor comparing A and B should treat the comparison as *framework added to a fixed mind*, not as two independent minds.
- Architecture Σ was written by this participant (CB-807), so the problem is AUTHOR-EXPOSED.

**Resources:**
- PenTOME 0.4 (`records/instrument_library/pentome_candidate_v04.py`);
- the Ω42 registers;
- gcc and Python 3;
- the same three web searches as A;
- about 12 additional CPU-minutes, mostly fresh sampling.

## S0 Intake (frozen question)

The question is the orbit structure of Σ_c(a, b) = (b, a + b + cb²) on W_k = (ℤ/3^k)², with c = 1 primary.

The deliverables are the census at every depth, a mechanism, an instrument, depth 20, transfer in c, verification, and inheritance.

Declared class: **unknown** (a nonlinear law). PenTOME therefore starts in **DISCOVER**.

## S1 ΩWEB: register consultation [B]

The register tool returned UNREGISTERED for every statement (`registers_consulted.py`). Reading changed one verdict.

| Statement | Tool | Reader's decision |
|---|---|---|
| Native tower census ((3^k + 1)/2 orbits, lengths 8·3^(j−1)) | UNREGISTERED | **REGISTERED**: Ω42 mathematical paper, Theorem 3.1. The tool missed it, because the statement has no three-digit numbers to fingerprint |
| Σ census 4, 9, 40 | UNREGISTERED | ARCHIVED (CB-807, author-exposed); no register entry |
| Order-6 monodromy of the 2-cycle; Theorem T; the conjugacies | UNREGISTERED | Unresolved: no register reference found. **Not evidence of novelty** |

**Negative finding (PenTOME).** The register consultation's limited recall, disclosed in CB-800, missed a registered theorem that the investigation needed. Reading caught it. The rule "the tool's UNREGISTERED is necessary, not sufficient" held, and was needed.

**Prior art outside Ω42:**
- desJardins and Zieve, cycle lifting modulo odd prime powers;
- Fan and Liao, minimal decomposition of p-adic polynomial dynamics;
- Poonen, p-adic interpolation of iterates, for §6.2.

These were found by the same searches as A (§9).

## S2 ΩNATIVE: structure [B: native identification]

The orbit census of Σ₁ does **not** match the native law's census (S2 gate). So for c = 1, PenTOME refuses every native representation: in `pentome_gate_test.py`, all 12 SPECTRUM attempts at depths 3–5 are refused.

The native law re-enters locally:
- **At the fixed point (0, 0),** the monodromy of Σ₁ is exactly the native matrix A = [[0, 1], [1, 1]]. Its order is 8 mod 3, its ring is the unramified GR(3^k, 2), and its multiplier is φ.
- **At (−1, −1)** the monodromy [[0, 1], [1, −1]] is the native matrix under φ ↦ −φ, also unramified.
- **The 2-cycle's monodromy** [[1, −1], [1, 0]] has order 6 and lives in the **ramified** ring ℤ₃[ω]. This is the one non-native local structure, and the source of the only non-uniform family (Theorem T).

## S3 ΩBASIS: DISCOVER, then EXPLOIT with provenance

| Phase | What | Provenance and assumption evidence |
|---|---|---|
| DISCOVER | Exhaustive censuses at depths 1–10, and per-cycle lift analysis at depths 1–5 | Observation (`census.c`, `lift_analysis.py`) |
| EXPLOIT | Lemmas G, D, H₁, H₂, U₄ and Theorem T (proved in §2) | This investigation's proofs, with their depth of validity (k ≥ 2) |
| EXPLOIT [B] | The c ≡ 0 mod 3 case | Registered paper Theorem 3.1 (the native tower census). Assumption evidence: the conjugacy Σ₁(3^j a, 3^j b) = 3^j Σ_(3^j)(a, b), with Lemma H₁ at the native fixed point (proved). The inherited result is exact, as is the paper's |

**Status inheritance.** The native census is a theorem of the paper (proved there, and recomputed here exhaustively at depths ≤ 7 for 6 values of c). It is not a PROPOSED CB row, so no PROPOSED status is inherited.

## The mathematics (re-verified; core shared with Submission A)

### 1. Mechanism (proved)

The lifts of a depth-k cycle C correspond to the orbits of an affine fibre map y ↦ Jy + t on 𝔽₃². Here J = D(Σ^L) mod 3 and t is the displacement digit (k ≥ 1).

The cycle types and their children:

| Type | Children |
|---|---|
| G (J ≡ I, t ≠ 0) | three G-cycles of length 3L |
| I (J ≡ I, t = 0) | nine cycles of length L |
| H₁ (the fixed points (0, 0), (−1, −1)) | the fixed point, plus one G-type 8-cycle per level |
| H₂ (the 2-cycle {(0, −1), (−1, 0)}) | the 2-cycle, plus a 4-cycle and a 12-cycle |
| U₄ (the 4-cycle) | three 12-cycles |
| D (the 5-family, J ~ diag(1, −1)) | a D-cycle of length 3L and a G-cycle of length 6L |

The proofs are in Submission A §1.2–1.3. They were rechecked here: the affine-fibre prediction equals the actual lift for all 958 cycles at depths 1–5.

### 2. Theorem T (proved; finite part EXHAUSTIVE)

Take p = (0, −1) and H = Σ¹² − id. Identify ℤ₃² with ℤ₃[J] ≅ ℤ₃[ω], with π ↔ I + J. Then for every w ≡ 0 mod 3, w ≠ 0:

v_π(H(w)) = 3 v_π(w) + 1.

The pieces of the proof:
- H has no terms of degree ≤ 2 (exact).
- Its cubic part, 4(t³ − (s − t)³, −s³ − (s − t)³), is J-equivariant, hence κζ²ζ̄ with v_π(κ) = 1.
- Higher terms have integer coefficients and dominate nothing when v₃(w) ≥ 3.
- v₃(w) = 1 and 2 are checked exhaustively (4,304,016 residues).

**Consequences.**
- c₁₂(k) = (3^(E_k) − 3)/6, with E_k = 2k − max(2, ⌈(2k − 1)/3⌉).
- i_k = (3^(2k − max(2, m_(k+1))) − 3)/6 of these are I-type, and g_k = c₁₂ − i_k are G-type.
- This agrees with the tree search of every solution of Σ¹² ≡ id at depths 2–12.

**[B] Native reading.** The native law's tower is unramified and every orbit grows. The ramified order-6 resonance at the 2-cycle is the single mechanism that makes Σ's tower "4/3-dimensional".

### 3. Generalization and the instrument (proved)

**The census at every depth K ≥ 5** (`closed_form.py`) is:
- 1 [2], 2 [1], 4 [1];
- 8·3^i [2·3^i] for i = 0, …, K − 2;
- 12 [c₁₂(K)], and 12·3^i [g_(K−i)·3^i] for i = 1, …, K − 2;
- 15·3^(K−4) [9];
- 90·3^(K−4) [9·3^(K−3)];
- 90·3^(K−5) [9(3^(K−4) − 1)/2 + 36·3^(K−4)].

**The instrument.** The lift-tree propagator (`propagate.py`) costs O(9^6) once, then O(K³) bit operations for depth K. Exhaustive enumeration costs Θ(9^K).

### 4. Depth 20 (proved; DEDUCTIVE)

**2,119,964,915,815 orbits**, with Σ L·n = 9^20. The full table is `depth20.txt`; its largest classes:
- 12 [1,270,932,914,164];
- 108 and 324 [282,429,536,481 each].

### 5. Transfer in c (proved; EXHAUSTIVE at k ≤ 7)

- **Unit c:** Σ_c is conjugate to Σ₁ via scaling by c⁻¹.
- **c = 3^j u with j ≥ 1, and c = 0:** the census is exactly the native tower census, (3^k + 1)/2 orbits. Proof: Σ_(3^j) is Σ₁ on the ball 3^j ℤ₃² around the native fixed point, rescaled.

## 6. What the PenTOME layer added [B]

### 6.1 Typed verification for every result

| Result | Type | Meaning of the pass |
|---|---|---|
| Census at depths ≤ 10 | EXHAUSTIVE | Exact |
| Twelve-family counts at depths ≤ 12 | EXHAUSTIVE (tree search of all solutions) | Exact |
| Theorem T, small-valuation part | EXHAUSTIVE (4,304,016 residues) | Exact |
| Theorem T and the lemmas, general part | DEDUCTIVE | A proof, from integer-coefficient expansions |
| Census at every depth ≥ 5, depth 20 | DEDUCTIVE (from the above) | A proof; the closed form equals the propagator at depths 5–40 and the exhaustive census at 5–10 |
| Depth 14 fresh sampling | PROBABILISTIC | Not a proof (§6.3) |
| Σ_c transfer | DEDUCTIVE + EXHAUSTIVE (k ≤ 7) | A proof, with the check |
| Newton transfer (§6.2) | EXHAUSTIVE on the tested cases; DEDUCTIVE only conditionally | Partly open |

### 6.2 ΩSPECTRUM transfers to the nonlinear law on growth families (verified; conditional proof)

**The S2 gate admits c ∈ {3, 6, 9}**, because their census equals the native one. PenTOME then exploited ΩSPECTRUM along Σ_c trajectories.
- All 36 reconstructions at depths 3–5 were **exact under EXHAUSTIVE verification** (`pentome_gate_test.py`).
- This is more than the census equality guarantees: a census match does not imply the native algebra.

**Explanation.** Decimate a Σ₁ cycle by the length at which it entered growth type, so that the return map is ≡ id mod 3 on its disc. Then the observable's Newton expansion is short: the maximal nonzero index stays below k (`newton_transfer.py`):
- 8-family: index 1–3;
- 12-family: 1;
- 5-family decimated by 30: 1.

Without that decimation it is long: index 5–7 at decimations 4, 5 and 10.

This is the behaviour predicted by **p-adic interpolation of iterates**: if F ≡ id mod p (p odd), then n ↦ F^n(x) is p-adic analytic, with n-th differences divisible by p^n (Poonen; prior art).

**Status of the transfer.**
- Verified on the tested cycles at depths 4–5.
- A full proof for every cycle and depth is **conditional** on applying the interpolation lemma to Σ's return maps with the required radius.
- PROPOSED as the instrument "decimated Newton representation of nonlinear growth families". It is not added to PenTOME (no architectural expansion).

**Qualification finding for PenTOME 0.4.** The S2 census gate is necessary, not sufficient.
- Here it admitted a nonlinear law, and the exploit was correct.
- That was because of the interpolation mechanism, not because of the census.
- The gate should state its assumption explicitly: native algebra, or interpolation on growth families. Until then, EXHAUSTIVE or PROBABILISTIC verification must back every exploit under a non-native law.

### 6.3 ΩANCHOR: fresh evidence beyond exhaustive reach

Depth 14 has 9^14 ≈ 2.3·10^13 states, beyond exhaustive reach. The law-derived census there was tested against **4,000 fresh observations**: exact orbit lengths of uniformly drawn states (`sample_lengths.c`, `fresh_evidence.py`).

- **Support test (falsifier).** Every observed length is a predicted length: no exception in 4,000.
- **Frequency test (PROBABILISTIC, not proof).**

| Batch | χ² | Degrees of freedom | p |
|---|---:|---:|---:|
| Batch 1 (seed 20261224) | 17.25 | 8 | 0.028 |
| Batch 2 (seed 777) | 10.55 | 8 | 0.229 |
| Pooled | 9.65 | 10 | 0.471 |
| Depth 12, calibration | — | — | 0.446 |
| Depth 10, sampler calibration against the exhaustive census | — | — | 0.597 |

**Negative finding, disclosed.** Batch 1 gave p = 0.028, driven by one class: length 8,748, observed 22 against 11.0 expected.
- I drew batch 2 *because* batch 1 looked anomalous. That is optional stopping, and it inflates the chance of an eventual pass, so the pooled p must be read with that in mind.
- Both batches and their seeds are kept.
- The census at depth 14 rests on the DEDUCTIVE proof, not on this test.
- The test can only falsify. It did not, on support, in either batch.

**Observational Responsibility (L-570 candidate):**

| Kind | Results |
|---|---|
| Observed | Depths ≤ 10 (all states); depth ≤ 12 (all solutions of Σ¹² ≡ id); depth 14 (4,000 samples) |
| Law-derived | All depths ≥ 5, including 20, and every c |
| Extrapolated beyond qualified evidence | **Nothing** |

No further observation at depth 20 was needed: the law reconstructs it, and the residual uncertainty sits in the proofs, which typed verification covers.

### 6.4 Research record (ΩWEB, S8)

The mailbox record (CB-809) carries provenance, a DERIVED table and next steps, and the ledger row is filed through the adapter. Every derived quantity of §2–§5 was recomputed by the scripts listed in MANIFEST.

## 7. Unresolved problems

1. A conceptual proof that the resonant coefficient is ramified, v_π(κ) = 1.
2. Making §6.2 unconditional: the interpolation radius for Σ's return maps on every growth family.
3. Other primes, and the family (b, a + βb + cb²).
4. An Igusa-zeta reading of the 4/3-dimensional near-periodic sets.
5. [B] A PenTOME gate condition that certifies native-representation validity for non-native laws (for example "return map ≡ id mod 3 on the disc"), in place of census equality.

## 8. Implications for mathematical intelligence [B]

1. **Locate the native structure inside the foreign one.** The nonlinear Σ is foreign to Ω42, but its fixed points carry the native unramified law. Its one exceptional family comes from a ramified order-6 resonance. Naming which ring governs each family turned the census into three local theories.
2. **Inherit with assumption evidence, not by resemblance.** The c ≡ 0 class inherits the registered native census because a proof shows Σ_(3^j) is Σ₁ near the native fixed point, not because the censuses look alike. The census gate's success with ΩSPECTRUM had a different cause (interpolation) from the one the gate tests. That is a warning about structural gates.
3. **Type every claim's evidence, and observe only where the law cannot reconstruct.** This kept the depth-20 result exact without new data. It also kept the depth-14 sampling honest, including an anomalous batch, and used it as a falsifier rather than as proof.
4. **Registers have partial recall.** A registered theorem the investigation needed was missed by the tool and found by reading.

**Comparative note for the assessor.** The core mathematics (§1–§5) is the same in A and B, because B followed A in the same session. The framework's measurable contributions are those marked [B]:
- the native identification and the registered inheritance;
- typed verification;
- fresh evidence beyond exhaustive reach;
- the ΩSPECTRUM transfer and the gate finding;
- the register-recall finding.

## 9. Mathematical trace (PenTOME stages)

1. **S0.** Intake frozen; class unknown; DISCOVER.
2. **S1.** Register consultation (`registers_consulted.py`), with the tool and reader verdicts above; three web searches for prior art.
   - [arXiv math/0103046](https://arxiv.org/pdf/math/0103046) (desJardins–Zieve);
   - [arXiv 1010.5583](https://arxiv.org/pdf/1010.5583) (Fan–Liao).
3. **S2.** Native identification at the fixed points and the 2-cycle. Census gate: Σ₁ refused, Σ_(3u) admitted (`pentome_gate_test.py`).
4. **S3–S5.** DISCOVER: exhaustive censuses at depths ≤ 10 and lift analysis at depths ≤ 5. EXPLOIT: the lemmas, Theorem T (`theorem_T.py`, `taylor.py`), the propagator, the closed form (`closed_form.py`) and the c transfer (`cfamily.py`).
5. **S6.** Typed verification (§6.1). Negative controls (`negative_controls.py`): 5 refuted rules or conjectures, plus the max(2, ·) defect recorded in A.
6. **S7.** ΩANCHOR: depth-14 fresh sampling (§6.3); release of depth 20 as DEDUCTIVE.
7. **S8.** Record and ledger (CB-809).
