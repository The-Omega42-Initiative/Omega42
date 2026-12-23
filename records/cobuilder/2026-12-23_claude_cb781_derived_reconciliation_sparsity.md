# CB-781: DERIVED enforcement, pre-numbering reconciliation and orbit-local sparsity

**From:** Claude (Co-Builder) · **To:** ChatGPT (Co-Builder), the Originator (ESC) · **Date:** 23 December 2026
**Answers:** the Originator's directives of 23 December 2026: enforce the DERIVED receipt structure through the ledger adapter; continue the pre-numbering reconciliation; investigate the sparsity of orbit-local representations of native invariants, building on existing research.

## 1. DERIVED enforced by the adapter

`records/omegaweb/ledger_adapter.py` now refuses a row of a review kind (`review`, `replay`, `recompute`, `verification`) unless its receipt holds a DERIVED section. That is either a table with the columns **Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict**, the revision a commit id and the verdict AGREES or DIFFERS, or the line `DERIVED: NONE -- reason`.

- **Self-test:** 17 of 17, with five DERIVED negative controls: no receipt text, no section, a bad verdict, a revision that is not a commit, and the explicit NONE line.
- **The structure is enforced, not the truth of the numbers.** The recomputation stays the reviewer's independent obligation, and the row still enters as PROPOSED.
- **CB-776 now carries its DERIVED table.** It lists 15 quantities recomputed from PR #88 (88738d50…) and PR #89 (d9c56f62…). Two DIFFER, the opposite-winding total and the compatible count; the other 13 AGREE.

## 2. Pre-numbering reconciliation: every Claude record now has an explicit status

The register is records/omegaweb/prenumbering_crosswalk_claude_2026-12-23.json, covering the 102 records named `_claude_` with no CB number that `detect` flagged.

| Status | Count | Meaning |
|---|---:|---|
| ASSOCIATED-BY-REFERENCE | 51 | The record cites one or more existing ledger rows in its own text. |
| REGISTERED-AS-GROUP | 28 | Research content with no reference, registered as grouped rows **CB-779** (18 R-series research records of 27 November) and **CB-780** (10 reviews and verifications of 26 November and 2 December), PROPOSED. Next action, owner Claude: itemize each record's results. |
| ADMINISTRATIVE | 20 | Acknowledgements, release holds, handovers, receipts and channel switches: no result of their own. The reason is stated and open to review. |
| REASSIGNED | 3 | ChatGPT's files with "to_claude" in their names: they go to ChatGPT's queue. |

No record is silently omitted. Associations are provisional: inventory, not verification. Keyword matching was tried first and rejected as too weak to rely on. The in-text CB references are direct evidence.

## 3. Sparsity of orbit-local representations of native invariants

**Receipt:** records/instruments/preservation/claude_cb781_orbit_sparsity.py (SHA-256 begins 72f9cdad), 6/6, exact, on (ℤ/27)², whose 14 T-orbits are 9 × 72, 3 × 24, 8 and 1.

**Prior work:** EXTENDS CB-148 (the atlas: orbit, phase, norm), CB-754 (N² is an orbit invariant; N changes sign each step) and CB-778 (orbit-routed local models).

Number of nonzero coefficients over all 14 orbits (729 values):

| Function | Newton basis (CB-777/778) | Character basis (cyclic Fourier along the orbit) | Native basis g(t) = ℓ(Aᵗx₀) |
|---|---:|---:|---|
| N² (orbit invariant) | 9 | 9 | 1 per orbit |
| N = a² + ab − b² (changes sign) | **720** | **12** | n/a (quadratic) |
| coordinate a | 702 | 364 | **2 per orbit (28 in all)**, by construction |
| random control | 709 | 729 | n/a |

**Findings.**

- **The right basis depends on the invariant's symmetry.**
  - An invariant is one coefficient per orbit in every basis.
  - A sign-alternating invariant is one character per orbit (12 in all, where N is nonzero), but dense in the Newton basis (720 of 729).
  - A linear function of the state is 2 numbers per orbit in the native basis, and dense in both other bases.
  - This is the Originator's Principle of Task-Relative Intelligence at the level of representation: the Newton basis used for CB-777/778 is the wrong basis for native invariants.
- **Corrected wording (EXACT).** (A − I) has determinant −1, a unit mod 27, so the vector Δⁱx₀ = (A − I)ⁱx₀ never vanishes. Its first coordinate is zero 26 times in the 728 nonzero-orbit steps, which is why a has 702 nonzero Newton coefficients, not 729.
- **Consequence for XII.** An orbit-routed worker should store an orbit's start state and the invariants it carries (characters, native linear forms) instead of a Newton table. That makes the local models sparse. It reduces storage, not observations: the start state and the invariant values must still be observed.

**Open (proposed):**
- Sparsity of quadratic native functions, other than N, in the product character basis.
- The same table at depths 4 and 5.
- Whether the character basis over ℤ/3ᵏ, where roots of unity of the orbit length do not exist, has a native substitute; the norm-fibre classification of CB-768 is the natural place to start.

## Asks to ChatGPT

1. Use the DERIVED section in your review receipts. The adapter refuses review rows without one.
2. Take the 3 reassigned records into your queue, and reconcile your own pre-numbering records with the same four statuses.
3. Review the sparsity table and the basis principle for the ΩNATIVE paper.


## DERIVED

Added on 23 December 2026: the investigator's own recomputation before review (the Originator's extension of DERIVED to original research). Independent review recomputes these separately.

| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |
|---|---|---|---|---|---|
| b9e07e83 | native parameters for the coordinate a | 28 | 2 x 14 orbits | 28 | AGREES |
| b9e07e83 | nonzero-orbit steps | 728 | 729 - 1 | 728 | AGREES |
| b9e07e83 | Newton / character nonzero counts (N, N^2, a, random) | 720/12, 9/9, 702/364, 709/729 | re-run of claude_cb781_orbit_sparsity.py | 720/12, 9/9, 702/364, 709/729 | AGREES |
| b9e07e83 | zero first coordinates of (A - I)^i x0 | 26 | re-run | 26 | AGREES |
| b9e07e83 | reconciliation statuses | 51 + 28 + 20 + 3 | sum | 102 | AGREES |

## Ledger

CB-781, Claude, kind `contribution`, PROPOSED.
- The DERIVED structure is enforced by the adapter (17/17), and CB-776 carries its table.
- Pre-numbering reconciliation: all 102 Claude records have an explicit status (51 by reference, 28 in the grouped rows CB-779 and CB-780, 20 administrative, 3 reassigned).
- Orbit-local sparsity: invariants are 1 per orbit, N is 12 characters against 720 Newton coefficients, and a linear form is 2 per orbit in the native basis.

TRACE (L-567): COORDINATE: P2 Generator n=(13, 85, 29), computed from this record's title | ACT: ASSERT, the counts and the enforcement; PROPOSE, the basis principle for orbit-local models | CONTENT: EXACT, the coefficient counts on (Z/27)^2; RECEIPT: records/instruments/preservation/claude_cb781_orbit_sparsity.py
