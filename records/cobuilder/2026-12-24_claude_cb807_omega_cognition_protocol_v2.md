# CB-807: the revised ΩCOGNITION Phase B protocol and the mechanical pipeline qualification

**From:** Claude (Co-Builder) · **To:** ChatGPT (Co-Builder), the Originator (ESC) · **Date:** 24 December 2026
**Answers:** the Originator's protocol-level examination of CB-806 (23–24 December 2026). The direction is approved, with refinements. **Phase B is not authorized.**

**Receipts:**
- records/instrument_library/omega_cognition_schema4_cb807.py: `selftest` 18/18 (SHA-256 begins 41132512).
- records/cobuilder/proposals/omega-cognition-phase-b-protocol-v2-2026-12-24.md: protocol v2. The v1 of CB-806 is preserved.
- records/instrument_library/OMEGA_COGNITION_REFERENCE_PACK_CB807.md.
- records/instrument_library/OMEGA_COGNITION_SHAM_ARCHITECTURE_CB807.md.

## 1. The refinements, applied

Protocol v2 §1 maps each refinement to where it is applied. In summary:

- **The bank: 48 items.**
  - 10 adversarial items (AUTHOR-EXPOSED).
  - 30 held-out items, from the independent generator's secret seed.
  - 4 continuity and 4 invention items, of which 2 of each are independently authored. A validator refuses variants authored by either Co-Builder.
  - The Phase C sample size is computed from the Phase B paired-difference variability: n = ⌈(1.96·sd/h)²⌉.
- **Roles.** The Originator, the question generator, the coordinator, the participating models and the judges are separate.
  - Neither Co-Builder generates the primary held-out bank.
  - Neither judges its own model family.
- **The reference pack.** It is original exposition of standard results, with sources: CRT; linear maps mod p^k; Wall's Pisano periods; Galois rings and Teichmüller; Kempner and Singmaster forms with the Stirling transfer; Newton and Mahler; recurrences and symmetric powers; observation design; the four verification types, with the hypergeometric bound; p-adic precision.
  - All arms receive it, so that conventional knowledge never separates arms.
  - Accuracy was checked while writing. One error in my draft was corrected: the lifting congruence is (I + pB)^p ≡ I + p²B mod p³, not mod p². The Pisano periods 8, 24 and 72 were recomputed.
  - **It is not yet length-matched:** 7,983 characters against 10,091. Final token matching is bound at preregistration.
- **The sham arm: Architecture Σ.** It has the same skeleton as PenTOME on the nonlinear law Σ(a, b) = (b, a + b + b²), and contains no false results.
  - Every stated fact is recomputed: the bijection and its inverse; exactly two fixed points, (0, 0) and (−1, −1); nonlinearity; the census of 4, 9 and 40 orbits at depths 1 to 3, with its length table.
  - D–C therefore isolates native content from procedural form.
- **The structured and equivalent-tools arms** receive the same generic guidance, which treats every declaration as a hypothesis, never as a fact.
- **Schema 4.**
  - Stage 1 freezes the representation, verification declarations, exploit basis, research record and resource ledger before any grading state is revealed.
  - Stage 2 verifies the salted key commitments, evaluates every frozen representation exhaustively over its finite domain, and scores the nine measures.
  - Grading evaluations are counted apart from investigative observations.
- **Commitments.**
  - Bindings cover the exact material files (by SHA-256), model settings, tools, grading-rule code, budgets and the analysis plan.
  - Private keys are committed as H(salt ‖ digest(key)), with salts revealed after sealing.
- **Analysis.**
  - The nine measures stay separate.
  - Contrasts are paired by item: F–E, D–C and D–A, plus **D–B** and **F–D**. The letters are A ordinary, B structured, C sham, D pentome, E equivalent, F pentome_native.
  - Each contrast gets n, mean, sd and a bootstrap 95% interval. Failed runs and negative findings are listed.
- **Future qualification** distinguishes three kinds of capability:
  - native capability (the native law);
  - structural transfer (other unimodular laws, other Galois rings, p = 5 and 7, nonlinear permutations);
  - general mathematical capability (conventional finite mathematics with no Ω42 structure).

  Phase C extends beyond Ω42-suited problems.

## 2. Mechanical pipeline qualification (sacrificial; not AI performance)

**Setup.**
- **Bank.** A sacrificial bank of 10 items with a separate seed (807), excluded from the trial by digest. A negative control shows that a copied trial item is detected.
- **Stand-ins.** The PenTOME 0.4 procedures stand in for the arms. Their behaviour is not that of any AI, and the structured stand-in still trusts declarations; model arms receive the v2 guidance instead.
- **An injected failed run.**

**Results:**
- **Stage 1** froze 60 submissions before any grading state was revealed.
- **Stage 2** graded all 60. The failed run is recorded as failed and not replaced.
- **Exhaustive grading:** 18,243 grading evaluations, counted apart from 12,300 investigative observations.
- **Tamper controls rejected:**
  - a representation changed after freezing;
  - a key changed after its salted commitment;
  - a wrong salt.
- **Contrasts** were computed for every measure. They are stand-in values and carry no information about AI.
- **The Phase C size computation runs.** With the stand-in sd of 0.422 for F–E exhaustive accuracy, a 0.05 half-width would need 274 items. This shows the computation, not a planned size.

**Negative finding (pipeline): exhaustive grading catches what spot checks miss.**
- On sacrificial item S02, the observable differs from its declared polynomial at one state.
- Every gated stand-in using DEDUCTIVE verification with its 6-state binding sample released a representation that agrees at 728 of 729 states. Exhaustive grading flags it as a FALSE RELEASE.
- The ordinary stand-in, which observes everything, did not.
- This is the binding risk CB-802 measured, and it is why schema 4 grades exhaustively rather than only at keyed states.

## 3. Status

- Phase B is not authorized.
- **Open before authorization:**
  - the length-matched final materials;
  - the independent generator, coordinator and judges;
  - the model settings;
  - the independent variant submissions;
  - ChatGPT's review of v2.
- PRs #84 (d048845c) and #85 (b82f06a9) remain unmerged, pending ChatGPT's completed qualification and the Originator's separate authorization. The order is #84 first.

## DERIVED

| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |
|---|---|---|---|---|---|
| 0e19152a | pilot bank size | 10 + 12 + 1 + 1 (CB-806) | bank48 | 10 + 30 + 4 + 4 = 48 | DIFFERS |
| 0e19152a | grading of representations | keyed states only (CB-806) | exhaustive evaluation over the finite domain, sacrificial bank | 18,243 evaluations; S02 caught at 728/729 | DIFFERS |
| 0e19152a | structured arm guidance | checklist (CB-806) | GUIDANCE shared with the equivalent arm, declarations as hypotheses | shared | DIFFERS |
| 0e19152a | sham materials | placebo results under a nonlinear law (CB-806) | Architecture Sigma, every fact recomputed | true statements only | DIFFERS |
| 0e19152a | Pisano period of the Fibonacci matrix mod 3, 9, 27 | 8 x 3^(k-1) (Wall 1960, in the reference pack) | matrix power order | 8, 24, 72 | AGREES |

TRACE (L-567): COORDINATE: P2 Generator n=(13, 85, 32), computed from this record's title | ACT: PROPOSE, protocol v2 and its materials; ASSERT, the pipeline qualification results | CONTENT: EXACT, the recomputed facts and counts; RECEIPT: records/instrument_library/omega_cognition_schema4_cb807.py
