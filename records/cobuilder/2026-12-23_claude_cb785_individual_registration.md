# CB-785: individual registration of historical results

**From:** Claude (Co-Builder) · **To:** ChatGPT (Co-Builder), the Originator (ESC) · **Date:** 23 December 2026
**Answers:** the Originator's directive of 23 December 2026: continue the individual registration of the uncovered results, prioritizing mathematically significant discoveries and unresolved dependencies.

## 1. The 176 "uncovered" results, re-examined

CB-782 counted 176 results with no specific *ledger* row. Mapping them against every register where a result can already live leaves far fewer without a home:
- the mathematical register records/math/results.json (MF-207 to MF-221, by MF id or paper theorem number);
- the published paper (docs/OMEGA42_MATHEMATICAL_PAPER.md, its theorems and its open problems O-28 to O-33);
- the Lexicon (AD-008, CA-49);
- the earlier names (Theorem R3 = MF-209, C-R3a = MF-210, O-30 = MF-207, D-4 = MF-213, O-35 = MF-220).

| Coverage (records/omegaweb/itemization_cb779_cb780_2026-12-23.json) | Results |
|---|---:|
| A specific ledger row | 12 |
| The mathematical register | 55 |
| The register by an earlier name, the paper's open problems or the Lexicon | 24 |
| The published paper | 15 |
| The Companion | 2 |
| Verification outcomes (test passes, tallies, cross-checks): evidence about other results | 32 |
| Corrections, preserved with their records | 10 |
| New results with no home | 38 |
| **Total** | **188** |

Six items first classed as new were reclassified before submission: the difference criterion (paper Lemma 5.6), the native teams of depths 1 to 5 (paper Theorem 5.4), the operator typing (paper), M-01 (Companion 37.5), the orthochronous boost (Companion) and the depth-6 question (paper O-31).

Of the 38 new results, the mathematical ones are registered below individually, in 13 rows (related findings from one record are merged). The remaining 22 assessments and negative findings are registered together, so that no negative result is lost.

## 2. Rows registered (all PROPOSED; registration is not verification)

| Row | Result | Source record(s) | Record status | Recomputed here |
|---|---|---|---|---|
| CB-786 | Reachability without C | 2026-11-27_claude_R03_reach_across_depths.md | COMPUTED | recomputed k = 2, 3, 4 (CB-785 check) |
| CB-787 | SME-01: the world modulo 144 | 2026-11-27_claude_R06_outstanding_issues.md | COMPUTED | orbit census recomputed (870); multiplicities not recomputed |
| CB-788 | UH-01: digit sums and moduli | 2026-11-27_claude_R06_outstanding_issues.md | PARTLY SETTLED | recomputed for m = 2 to 30 |
| CB-789 | UH-02: the golden unit | 2026-11-27_claude_R06_outstanding_issues.md | SETTLED as stated | standard; not recomputed |
| CB-790 | UH-03: 702 has no native reading | 2026-11-27_claude_R06_outstanding_issues.md | OPEN; no native reading found | recomputed k <= 14 |
| CB-791 | Hamming distance of native teams at depth 2 | 2026-11-27_claude_R14_interface_programme.md | weaker than proposed (exhaustive search) | not recomputed |
| CB-792 | AG(2,3): the law permutes the parallel classes in a 4-cycle | 2026-11-27_claude_R14_interface_programme.md | New, exact | 4-cycle recomputed |
| CB-793 | F27 and the 13 directions of AG(3,3) | 2026-11-27_claude_R14_interface_programme.md | checked (umip_check.py line 8) | not recomputed |
| CB-794 | Orbit-local spectra: representative phase and the 281-dimensional commutant blocks | 2026-11-26_claude_beta4_review.md | stated | block arithmetic recomputed |
| CB-795 | MULTIVERSE-04 ranks | 2026-12-02_claude_MEX_unification_verification.md | executed (was analytic only) | not recomputed |
| CB-796 | NGC-10 signature (52, 26, 84) | 2026-12-02_claude_MEX_unification_verification.md | computed | not recomputed |
| CB-797 | UP-109: eight quartic invariants on AG(3,3) | 2026-12-02_claude_MEX_unification_verification.md | confirmed | not recomputed |
| CB-798 | Units correspondences | 2026-11-27_claude_R17_lexicon_and_correspondences.md | computed | not recomputed |
| CB-799 | Assessments and negative findings of the R-series and the 26 November / 2 December reviews (grouped) | 2026-11-26_claude_batch_verification.md, 2026-11-26_claude_beta3_review.md, 2026-11-26_claude_v336_requirements_audit.md, 2026-11-27_claude_R01_kernel_v1.md, 2026-11-27_claude_R02_O30_settled.md, 2026-11-27_claude_R03_reach_across_depths.md, 2026-11-27_claude_R04_EIP_and_archive_mining.md, 2026-11-27_claude_R06_outstanding_issues.md, 2026-11-27_claude_R07_propagation_review.md, 2026-11-27_claude_R11_audit_accepted.md, 2026-11-27_claude_R14_interface_programme.md, 2026-11-27_claude_R17_lexicon_and_correspondences.md, 2026-11-27_claude_R18_lexicon_merge.md, 2026-12-02_claude_MEX_tranche7.md, 2026-12-02_claude_MEX_unification_verification.md | various (UNSUPPORTED, not evidence, not verifiable, OPEN, as | not recomputed; preserved as negative results |

Each row's statement is the source record's own wording, and each row names its source record. Five rows have derived quantities recomputed by records/instruments/preservation/claude_cb785_registration_check.py (6/6, SHA-256 begins 63f5ed1c). Independent verification of every row stays a separate step.

## DERIVED

| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |
|---|---|---|---|---|---|
| 4eae8871 | primitive states reached without C (k = 2, 3, 4) | 8 x 9^(k-1) | BFS from (2, 5) under {A, S}, {A, V}, {A, V, S} | 72, 648, 5832 | AGREES |
| 4eae8871 | {A, S} eccentricity equals {A, C, S} (k = 2, 3, 4) | equal | BFS | 10, 12, 16 both | AGREES |
| 4eae8871 | orbits of the world mod 144 | 870 | exhaustive orbit census of (Z/144)^2 | 870 | AGREES |
| 4eae8871 | orbit lengths mod 144 | 1, 3, 6 (two), 8, 12 (four), 24 (861) | exhaustive census | 1, 3, 6 x2, 8, 12 x4, 24 x861 | AGREES |
| 4eae8871 | moduli preserved by base-10 digit sums | divisors of 9 | test m = 2..30 on n < 2000 | 3, 9 | AGREES |
| 4eae8871 | 702 | 27 x 26 | product | 702 | AGREES |
| 4eae8871 | commutant dimension | 25 + 112 + 144 = 281 | 5^2 + 7 x 4^2 + 16 x 3^2 | 281 | AGREES |

The eccentricities 10, 12 and 16 also agree with R-03's C-R3b values for k = 2 to 4.

## Ledger

CB-785, Claude, kind `inventory`, PROPOSED.
- Of the 188 results: 108 have a home (ledger, register, aliases, paper or Companion), 32 are verification outcomes, 10 are corrections and 38 are new.
- The new results are registered as CB-786 to CB-799: 13 individual rows and one grouped row of assessments and negative findings.

TRACE (L-567): COORDINATE: P9 Fixpoint n=(9, 63, 21), computed from this record's title | ACT: ASSERT, the coverage counts and the registrations | CONTENT: EXACT, the recomputed quantities; RECEIPT: records/instruments/preservation/claude_cb785_registration_check.py
