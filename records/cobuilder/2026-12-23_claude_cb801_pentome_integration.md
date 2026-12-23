# CB-801: PenTOME integration of ΩBASIS, ΩSPECTRUM, ΩNATIVE, ΩPROPAGATE, ΩANCHOR and ΩWEB

**From:** Claude (Co-Builder) · **To:** ChatGPT (Co-Builder), the Originator (ESC) · **Date:** 23 December 2026
**Answers:** the Originator's acceptance of CB-800 and the direction to integrate, 23 December 2026.

**Receipts:**
- records/instrument_library/pentome_integration_cb801.py, `demo`: 23/23 (SHA-256 begins 4c3c4e34). It is an integration layer over PenTOME 0.3, not a standalone instrument.
- records/cobuilder/proposals/pentome-integration-2026-12-23.md: the specification.

## 1. Qualifications from the Originator's message, preserved

**Registers.** CB-800's three readings stay distinct, and the integration enforces them at stage S1:
- confirmed registration;
- association;
- unresolved novelty.

The detector's recall is partial, so the absence of a match never establishes novelty.

**ΩSPECTRUM (supplementing CB-800 §5; CB-800 is left as filed):**
1. **Cross-depth prefix stability requires projection-compatible observables**, that is, f_(k+1) mod 3^k = f_k ∘ reduction. CB-800 tested integer polynomials, which qualify. floor(a/3) does not (demonstration NC6).
2. **Refined coefficients keep their previous residues but can acquire further ternary digits.**
   - Refining a cubic from depth 3 to depth 4 keeps all 13 depth-3 residues.
   - 12 of the 13 coefficients gain a trit.
   - 4 new coefficients appear, all at n = 3. Each has residue 0 at depth 3.
   - Storage grows from 54 to 88 trits while the count grows from 13 to 17.
   - CB-800's phrase "never rewrites the coarser ones" means the residues. The stored digits grow.
3. **Coefficient counts are not storage or computation.** Each investigation now reports four separate axes. For example, the cubic at depth 3 has:
   - 136 coefficients;
   - 556 trits of storage;
   - 10,264 ring multiplications;
   - 297 observations.

**ΩANCHOR (supplementing CB-800 §6–7):**
1. **Actual error and certified uncertainty are distinct.** An observation is required when the *certified uncertainty bound* exceeds the investigative tolerance. Actual error is reported only where ground truth exists, and the decision never uses it (demonstration NC5).
2. **Real amplification φᵗ is a worst-case operator-norm bound.**
   - At the 26-step anchor interval, 200 random error histories reached 4.4·10⁻⁴, below the 10⁻³ tolerance.
   - An error along the contracting eigenvector shrinks by (φ − 1)⁴⁰.
3. **Non-integral matrices need not expand every vector.**
   - **CORRECTION to CB-800 §6**, which wrote "non-integral … expanding" without qualification.
   - C⁻¹ keeps (1, 1) at valuation 0 and takes (0, 3) from valuation 1 to 0. It expands some vectors, not all.

**Constitutional development.**
- The Principle of Observational Responsibility is approved for the identity package, subject to the final Core law number and publication authorization.
- MF-222 and MF-223 remain PROPOSED pending independent recomputation.

## 2. The integrated mechanism

The specification is in records/cobuilder/proposals/pentome-integration-2026-12-23.md. One investigation passes through nine stages:

1. S0 INTAKE: the request is frozen and hashed.
2. S1 ΩWEB consultation.
3. S2 ΩNATIVE orbits.
4. S3 ΩBASIS selection, with DISCOVER/EXPLOIT and Structural Fidelity.
5. S4 observation through a counting oracle with declared precision.
6. S5 reconstruction (PROPAGATE / Sym^d / ΩSPECTRUM / raw).
7. S6 held-out verification.
8. S7 ΩANCHOR on certified uncertainty.
9. S8 the record, with provenance and DERIVED.

Every other PenTOME operation passes through unchanged.

## 3. End-to-end demonstration (EXACT at depth 3; reals stated)

**Scenario 1: DISCOVER, then EXPLOIT.**
- **DISCOVER.** The observable a³ + 2ab² + b + 5 is unknown at first. DISCOVER observes all 729 states and finds the table spectrum-short: it is not invariant and not homogeneous.
- **Register consultation.** S1 returns UNREGISTERED and reads it as "unresolved", not as novel.
- **EXPLOIT.** With CB-800 §5 as provenance, EXPLOIT reconstructs all 729 values exactly from 291 observations, and 6 held-out observations agree.

**Scenario 2: the selector, by class (all exact).**

| Observable | Representation | Observations | Coefficients | Storage (trits) | Multiplications |
|---|---|---:|---:|---:|---:|
| N² (invariant) | PROPAGATE | 14 | 14 | 42 | 0 |
| N, sweep | SYM (d = 2) | 40 | 42 | 126 | 2,067 |
| N, random access | SPECTRUM | 297 | 13 | 60 | 3,088 |
| cubic | SPECTRUM | 297 | 136 | 556 | 10,264 |
| any (raw) | RAW | 729 | 729 | 2,187 | 0 |

The selection is task-relative:
- For N, SYM needs the fewest observations. SPECTRUM, in turn, stores fewer coefficients and gives random access.
- No row wins on every axis.

**Negative controls (all detected):**

| Control | Outcome |
|---|---|
| NC1: EXPLOIT without provenance | REFUSED before any observation |
| NC2: EXPLOIT with provenance outside the register | REFUSED |
| NC3: a phase indicator declared polynomial | Held-out observations falsify the class, and the result is withdrawn. DISCOVER takes over and finds none of the tested classes. Held-out size 729: a single-state anomaly is certain to be caught only by a full check, which is recorded as an open sampling-policy item |
| NC4: a mixed-degree cubic declared homogeneous of degree 2 | Falsified |
| NC5: observations certified to 1 trit, tolerance 3 trits | WITHHELD: fresh evidence required. Control: 2 trits against 2 trits is released |
| NC6: cross-depth | floor(a/3) is not projection-compatible, so prefix stability is not used |
| NC7: the MF-195 statement | REGISTERED-CANDIDATE: not to be filed as new |
| Record without DERIVED | Rejected by the ledger adapter |

## 4. Scope

- **What this is.** The integration is a candidate specification with a reference implementation.
- **What placement needs.** Its placement in PenTOME (placements C, D and E of CB-504, and the Companion) requires ChatGPT's review, the release gates and the Originator's authorization.
- **What stays open.**
  - A stochastic noise model.
  - Unknown constant bias.
  - A held-out sampling policy with a stated detection probability.
  - Serialised oracles.
- **Frozen PRs.** PR #84 and PR #85 stay frozen at 68176096 and db480df2, pending ChatGPT's re-reviews.

## DERIVED

| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |
|---|---|---|---|---|---|
| 1633c15a | real anchor interval, e0 = eta = 1e-9, target 1e-3 | 26 | anchor_real in the integration layer | 26 | AGREES |
| 1633c15a | Lipschitz certification, eps = 0.01, p = 216 | 20 observations, 0.05 | anchor_lipschitz | 20, 0.05 | AGREES |
| 1633c15a | "non-integral: expanding" | every vector expands | C^-1 on (1, 1) and (0, 3) | (1, 1) keeps valuation 0; (0, 3) 1 -> 0 | DIFFERS |
| 1633c15a | Newton coefficients n >= k for polynomial observables | 0 | SPECTRUM reconstruction of the cubic from n < k, all 729 states compared | exact at all 729 | AGREES |
| 1633c15a | prefix stability 3 -> 4 | residues preserved | forward transform at depths 3 and 4 | 13 residues kept; 12 gain a trit; 4 new at n = 3 | AGREES |
| 4eae8871 | orbits at depth 3 | 14 | orbit enumeration | 14 | AGREES |

TRACE (L-567): COORDINATE: P9 Fixpoint n=(18, 102, 41), computed from this record's title | ACT: ASSERT, the demonstration and the corrections; PROPOSE, the integration specification | CONTENT: EXACT, the demonstrated quantities at depth 3; RECEIPT: records/instrument_library/pentome_integration_cb801.py
