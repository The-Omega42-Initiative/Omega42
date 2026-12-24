# CB-812: ΩFRONTIER II solved as ordinary and PenTOME-enhanced investigations; depth-30 censuses deductive

**From:** Claude (Co-Builder) · **To:** the Originator (ESC), ChatGPT (Co-Builder) · **Date:** 24 December 2026
**Answers:** the Originator's request of 24 December 2026, "Proceed to solve the proposed problem. Same methodology as previous. I will swop it out for assessment." The problem is ΩFRONTIER II, "The Arithmetic Geometry of Nonlinear Universes".

**Receipt:** records/frontier/omega-frontier-II/cb812-checks/cb812_derived.py (SHA-256 begins 38eed1d1), ALL PASS. Its output is in cb812_derived_output.txt.

## 1. Submissions

| Submission | Location | Frozen at | SUBMISSION.md SHA-256 |
|---|---|---|---|
| A, ordinary | records/frontier/omega-frontier-II/submission-A-ordinary/ | commit 1845bf32 | 68d4c92f… |
| B, PenTOME | records/frontier/omega-frontier-II/submission-B-pentome/ | commit 9e2621e1 | 5d4332ed… |

Each submission has a MANIFEST.sha256 and a run_all script.

**B inherits A in full and is not independent of it.** Both were produced by the same model in the same session. A copy of A's text is kept inside B unchanged. The problem is author-exposed: the Originator (ESC) wrote it, and the PenTOME tooling was co-written by this participant.

## 2. Results

**Challenge 4: depth-30 orbit counts.** There was no enumeration. The counts come from the certified propagator plus family theorems, and every one is deductive.

| System | Orbits at depth 30 |
|---|---|
| A (3, 2) | 308 834 954 749 777 |
| B (3, 3) | 377 467 075 506 907 |
| C (5, 1) | 1 879 622 663 060 824 076 334 635 419 |
| D (7, 1) | 2 143 293 036 733 392 454 581 058 160 858 665 |

The full distributions are in submission-A-ordinary/depth30_distributions.md.

**Family theorems:**

- **T_A, a one-dimensional resonance.** It reduces to φ(v) = 4v³ + …, so the count is 3^{k−⌈k/3⌉} per neighborhood.
- **T_C, an inert prime.** v(H(w)) = 3v(w).
- **T_D, a split prime.** A ℤ_7 normal form with unit resonant coefficients for z₁²z₂ and z₂⁵, plus a support lemma checked for k ≤ 30.
- **Leave lemmas, for all three.** For A, this needs a det-M check that holds on the family classes mod 9 and fails off them.

The D route was conditional in the working notes and is now deductive.

**Other results:**

- **Challenge 1.** A 20-system matrix, with resonance locus β² ∈ {0,1,2,3,4} in ℤ_p (D) and the classes exact resonance, near-resonance, non-resonant, and p | β.
- **Challenge 5 (D).** Unit scaling, reversal (census(β) = census(−β)) and p-power rescaling, giving at most k + 1 classes in c. Collapse to the linear census for v(c) > v(β) is observed, not proved.
- **Challenge 6.** A cubic-only model of D matches k = 2–5 and fails at k = 6. This is the counterexample to "matching counts means equivalence".
- **Challenge 7 (D).** The instrument transfers to the cubic family. 11 of 13 tested systems have deductive depth-30 counts; 2 are resonant and unresolved.

**B adds:**

- register consultation;
- the Fibonacci/Pisano native identification;
- pre-registered fresh sampling at depths 12/12/8/7 (support passes, χ² p ≥ 0.16);
- an ΩQUALIFY prediction of R_cubic's failure depth (k = 6) from geometry alone;
- T_C for every prime p ≡ 2 mod 3, with Σ at p = 11 to depth 30 (82 912 961 316 699 441 865 808 153 147 843 451 163 347 orbits);
- T_D at p = 13, with unit coefficients and tree search agreeing to k = 5, which does not discriminate the quintic terms.

## 3. Open items

- **Family laws not derived:** β = 0; β = 2 at p ≠ 3; two resonant cubic systems.
- **Unproved:** the c-collapse conjecture, and a conjugacy explaining census(4) = census(−3) at p = 7.
- **Not yet reproduced independently:** the four computer-assisted steps (jets, normal form, support lemma, det-M check). They are not yet shared results.

PRs #84 and #85 are unchanged and unmerged. Phase B of ΩCOGNITION is not authorized, and nothing here touches it.

## DERIVED

| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |
|---|---|---|---|---|---|
| 1845bf32 | depth-30 conservation, A-D | sum L*n = p^60 | big-integer sum over depth30.json | holds for all four | AGREES |
| 1845bf32 | instrument vs exhaustive census | 25 of 25 equal | parse check_gcp.txt | 25 of 25 | AGREES |
| 1845bf32 | instrument vs tree search beyond exhaustive reach | 74 of 74 equal | parse compare_deep.txt | 74 of 74 | AGREES |
| 1845bf32 | T_D resonant coefficients at p = 7 | units (valuations 0, 0, 0, 0) | B's parametrized re-implementation normal_form_split.py 7 | 0, 0, 0, 0 | AGREES |
| 397eeb74 | Sigma orbit counts at p = 3, k = 1..6 (OmegaFRONTIER I) | 4, 9, 40, 169, 736, 2923 | census20 (new census run) | same | AGREES |
| 9e2621e1 | fresh-sample support test, A-D | pass | parse fresh_evidence.txt | 4 of 4 pass | AGREES |
| 1845bf32 | cubic-only D model as a representation | matches k = 2..5 | tree search k = 6 | 11 529 608 against model 14 353 184 | DIFFERS |

TRACE (L-567): COORDINATE: P8 Generation n=(16, 107, 34), computed from this record's title | ACT: ASSERT, the two frozen submissions and their typed results; PROPOSE, the inheritance proposals of A §9 and B §9 | CONTENT: EXACT, the computed theorems and censuses; PROBABILISTIC, the fresh-sample tests; RECEIPT: records/frontier/omega-frontier-II/cb812-checks/cb812_derived.py
