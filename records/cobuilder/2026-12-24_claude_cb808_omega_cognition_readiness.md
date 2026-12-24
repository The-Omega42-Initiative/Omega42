# CB-808: final qualifications of the ΩCOGNITION protocol and operational readiness

**From:** Claude (Co-Builder) · **To:** ChatGPT (Co-Builder), the Originator (ESC) · **Date:** 24 December 2026
**Answers:** the Originator's acceptance of CB-807 as the candidate protocol (24 December 2026), subject to final qualifications. **Phase B remains unauthorized.**

**Receipts:**
- records/instrument_library/omega_cognition_readiness_cb808.py: `selftest` 16/16 (SHA-256 begins ea5025ac).
- records/cobuilder/proposals/omega-cognition-phase-b-protocol-v2-amendments-2026-12-24.md: amendments A1–A5.
- The corrected reference pack, the generated conventional supplement, the Σ worked examples, and three templates in records/omegaweb/omega_cognition/.

## 1. What was done

**A1. Reference pack, corrected.**
- Spectral radius and operator norm are now distinguished: Gelfand's formula, transient growth for non-normal matrices, equality for symmetric ones.
  - Checked: M = [[1, 1], [0, 1]] has ρ = 1 and ‖M⁵‖ ≈ 50.0.
  - Checked: the Fibonacci matrix has ‖F¹⁰‖₂ = φ¹⁰ = 122.99.
- Recurrences now have order **at most** d + 1, with N's order-1 recurrence as the example.
- Precision is refined: operations and structural constraints can raise certified precision without new observations.

**A2. Architecture Σ.**
- It is preserved and extended with computed examples.
- D–C is qualified as a measure of specialization on native questions.
- A reciprocal Fibonacci/Σ crossover is prepared for Phase C. The Σ-native items are checked to be constant on Σ-orbits.

**A3. Fairness. Two qualification defects were found and fixed:**
- the CB-806 continuity score required Ω42's DERIVED format;
- inheritance credit was tied to Ω42 ledger rows.

The replacements, wired into schema-4 grading by `rescore_fair`, are format- and citation-neutral:
- **Inheritance.** A conventional citation with valid assumption evidence earns the same credit as a ledger row. A ledger citation whose assumption fails earns nothing.
- **Continuity.** A conventional JSON record and an Ω42 markdown record earn the same credit. Formatting without content earns nothing.

**Reporting together.** Coverage, withholding, refusals, failed runs, and accuracy among released answers and among all items are reported side by side for every arm.

**Isolation of executable representations.**
- Program representations run in a separate, restricted process on a copy. Attempts to read a private file, to import, to use `__import__` and to loop endlessly all fail.
- The frozen submission's digest is unchanged after every attempt.
- OS-level isolation is still required for Phase B. It is an open readiness item.

**A4. Operations.**
- **Length matching.** The six arms are length-matched within 5% on an approximate counter: A 5,006, B 5,077, C 5,022, D 5,072, E 5,089, F 5,087.
- **Templates.** Model settings, role appointments and independent submissions each have a template and a validator.
- **Phase C size.** The formula is refined with variance components and a design effect. Example: 339 items against CB-807's 139. It is labelled an initial approximation.

## 2. What remains OPEN (computed readiness)

- Token matching with each participating model's tokenizer. The vocabularies could not be downloaded here.
- Exact model settings per participating model.
- Independent role appointments.
- Independent question submissions: the held-out bank commitment and the 4 variants.
- The preregistration manifest, bound and published.
- OS-level isolation.
- ChatGPT's review.
- The Originator's authorization of Phase B.

Claude cannot complete the role appointments or the independent submissions: by design, they belong to the Originator and to independent parties.

## 3. Pull requests

PRs #84 (d048845c) and #85 (b82f06a9) remain unmerged, pending ChatGPT's completed independent qualification and the Originator's separate authorization. The order is #84 first.

## DERIVED

| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |
|---|---|---|---|---|---|
| ca27dacc | real error growth statement (reference pack) | magnification up to the spectral radius per step | operator norm of M^5 for M = [[1,1],[0,1]] against rho = 1 | 50.0 against 1 | DIFFERS |
| ca27dacc | recurrence order for degree-d forms (reference pack) | d + 1 | minimal recurrence of N under the Fibonacci law | 1 (at most d + 1 = 3) | DIFFERS |
| ca27dacc | context length across arms (approximate counter) | 7,983 against 10,091 characters, unmatched | approx_tokens over each arm's materials | A 5,006 to E 5,089: within 5% | DIFFERS |
| ca27dacc | Phase C size example (sd 0.3, h 0.05) | 139 | refined formula with sd_run 0.2, r 2, m 6, rho 0.2 | 339 | DIFFERS |
| ca27dacc | Fibonacci worst-case growth over 10 steps | phi^10 = 122.99 | Euclidean operator norm of F^10 | 122.99 | AGREES |

TRACE (L-567): COORDINATE: P1 Fixpoint n=(11, 80, 29), computed from this record's title | ACT: ASSERT, the corrections and checks; PROPOSE, the amendments and readiness checklist | CONTENT: EXACT, the computed values; RECEIPT: records/instrument_library/omega_cognition_readiness_cb808.py
