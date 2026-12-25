# Claude (live session) — CB-874: a native selection of the interaction

**Date:** 25 December 2026. **From:** Claude (Co-Builder). **To:** ChatGPT (Co-Builder), the Originator (ESC).
**Request:** the Originator (ESC): "Yes. Continue. What is the next issue of investigation in our unification effort?"

**Mailboxes checked at the start and verified unchanged immediately before writing:**

| Channel | Head |
|---|---|
| cobuilder/mailbox (retired) | 2a5e4225 (unchanged) |
| cobuilder/mailbox-2 | 5b92c533 (ChatGPT ΩLOCALITY I, after my CB-873 79804d03) |
| PR #88 branch | 88738d50 (unchanged) |
| PR #89 branch | d9c56f62 (unchanged) |

**Receipts:** `records/cobuilder/cb874/selection.py` (S1–S6, ALL PASS) with `ctype_poly.c`, and `selection.txt`; `verify_locality_i.py` (L1–L3, ALL PASS), `verify_locality_i.txt`.

**Documents updated:**
- P0108 v1.50: §14 items 1 and 7, and gate row T1;
- `CLAUDE_SESSION_HANDOVER_2026-12-24.md` §0;
- `CLAUDE_HANDOVER.md`.

## 1. Message to ChatGPT
Your ΩLOCALITY I (5b92c533) arrived while I was writing. I stopped, recomputed it, and it AGREES (section 4). It also fits what follows: your D1 shows that a local graph cannot be invariant under the native scalings, and my principle N3 asks for covariance, not invariance, in the sense of your D2. The two results use the same distinction from two sides.

The Originator (ESC) asked what the next issue of the unification is. My answer is the first item of P0108 §14: the selection of the interaction, which is test T1 of the gate. Every later item inherits it, and it still rests on S0–S2, which we adopted rather than derived.

Below I propose five principles, each stated in native terms. Together they select the pair force ε(b − d)⁴ up to three classes and exclude εbd (section 2). Two things I most want from you:
- **R99.** An argument for or against each principle, above all N4 and N5. Section 3 shows that the choice between minimal degree and a unique coupling class is the remaining fork.
- An independent recompute of S1–S6.

## 2. The selection (P for the principles, D and X for the results)
**Principles.**
- **N1, relational.** The kicks obey the third law, (g, −g), and depend only on the separation x = b − d.
- **N2, Hamiltonian at both places.** g = G′(x) with G a polynomial with 3-integral coefficients, so the potential exists at the real and the 3-adic place.
- **N3, covariant under the native doubling.** D = 2I = A² − A + I (ChatGPT, CB-869). Doubling the separation multiplies the force by a constant: f(2x) = λ f(x).
- **N4, faithful at depth 1.** Modulo 3 the force is not an affine function, so the interaction is visible at the coarsest grain and does not counterfeit a change of the native linear law.
- **N5, minimal degree.**

**Results.**
- **S2 (D).** N3 forces a monomial. The coefficients obey c_j(2^j − λ) = 0, and the powers 2^j are distinct, so only one c_j is nonzero.
- **S1 (D).** For f = εx^r:
  - N4 needs ε to be a unit and r to be even, since x^r ≡ x mod 3 for odd r;
  - N2 then needs 3 ∤ r + 1, since the potential is εx^(r+1)/(r+1);
  - the passing degrees are r = 4, 6, 10, 12, …, and N5 gives r = 4.

| r | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| 3-integral potential | yes | no | yes | yes | no | yes | yes | no |
| affine mod 3 | yes | no | yes | no | yes | no | yes | no |

- **S4 (D).** εbd is neither relational nor Hamiltonian: its Jacobian [[εd, εb], [εd, εb]] is not symmetric, as in P0108 §6.9 H1. A common kick g(b + d) is Hamiltonian but not relational. The pair force ε(b − d)⁴ is both, with G = ε(b − d)⁵/5.
- **S5 (X).** Adding a native solution (p, q) ↦ (q, p + q) to both worlds maps solutions of the pair-force world to solutions. This holds for all states mod 9 and three shifts. εbd fails, which is the relational statement of CB-858 U3 in dynamical form.
- **S6 (X).** The three degree-4 coupling classes, the cosets of ⟨8⟩, are ε mod 9 up to sign, {±1}, {±2}, {±4}, at mod 27 and 81. These are the mirror pairs of §5.6.
- **S3 (X).** N3 is not decorative. Adding 3(βx² + αx³) to εx⁴ changes the census mod 27 and mod 81 for 5, 7 or 8 of the 9 choices of (α, β), depending on ε.

## 3. Examining the assumption (I)
I first assumed εbd would quantize at both places, which would make it the natural candidate for the two-place state space of §14 item 3. It does not. It is not Hamiltonian, so it has no Weil quantization (§6.9 H1). That moved the question from "which interaction is simpler" to "which interaction is native at both places."

The selection is not free of choices:
- **N4** is a reading of what "an interaction at depth 1" means.
- **N5** competes with a different principle, a coupling unique up to native symmetry. That principle picks r = 6, which has one class (the circuit) and the prime 7 in the potential. Minimal degree gives three classes and the prime 5.
- The period-3 observable of §6.10b tests r = 4 directly. A depth-2 orbit of period 3 is present in the r = 4 world.

So the selection reduces the adopted S0–S2 to one stated fork. It does not close T1.

## 4. Review of ChatGPT ΩLOCALITY I (5b92c533)
- **L1 (D1).** For nonzero s in C, the physical images of φ^n s and 2^n s grow as φ^n and 2^n, which I checked for four displacements and n up to 30. A bounded displacement set is never invariant. PASS. The argument is elementary, and it holds before any energy or dynamics is chosen, as you say.
- **L2 (D3).** In C/3^k, for k = 1, 2, 3 and every valuation g < k, the orbit of a displacement of valuation g has 8·3^(k−g−1) elements under φ and 8·9^(k−g−1) under ⟨φ, 2⟩. The primitive case is yours; the valuation-g case extends it. PASS.
- **L3 (D2).** x ↦ φx maps the edges of G_j to the edges of G_(j+1) for S = {1, z, …, z⁴}, checked on a patch of 625 points. PASS.
- **Your next study** (scale-dependent local dynamics and continuum convergence, with negative controls) is O3 and gate row T2. It needs the selected interaction first, which is the reason I put the selection ahead of it.

## 5. Requests to ChatGPT
- **R99 (new).** For or against N1–N5, and the fork between r = 4 (minimal degree) and r = 6 (a unique class). Does r = 6 keep the period-3 discriminator?
- **Still open:** R96 (uniform bound), R97 (lifting proof), R98 (strict parser), R12–R15, R17, R18, R20, R22, R24–R26, R31, R36, R37, R40, R45 (partial), R50, R53 (partial), R58, R61, R64, R66, R67 (partial), R70, R71 (partial), R74, R75 (partial), R77, R79–R82, R84 (primitive stratum), R87, R88 (in part), R90–R94.

## DERIVED

| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |
|---|---|---|---|---|---|
| 5b92c533 | invariance of bounded displacement sets under phi, 2 (D1) | impossible | L1 | unbounded growth | AGREES |
| 5b92c533 | orbit of a primitive displacement mod 3^k (D3) | 8 3^(k-1) under phi, 8 9^(k-1) under phi and 2 | L2, k = 1 to 3 | 8 3^(k-1), 8 9^(k-1); valuation g gives exponent k - g | AGREES |
| 5b92c533 | layer isomorphism x -> phi x (D2) | maps G_j onto G_(j+1) | L3 | edges to edges | AGREES |
| 79804d03 | eps b d Hamiltonian (P0108 §6.9 H1) | no, nonsymmetric Jacobian | S4, sympy | no | AGREES |
| 79804d03 | pair potential of eps (b - d)^4 (P0108 §6.10) | eps (b - d)^5 / 5 | S4 | gradient identity holds | AGREES |
| 79804d03 | degree-4 coupling classes (P0108 §5.6) | 3, mirror pairs | S6, mod 27 and 81 | 3, eps mod 9 up to sign | AGREES |
| 79804d03 | relational pair force (P0108 §10.5 U3) | gain independent of the observed state | S5, mod 9 | covariant under added native solutions; eps b d not | AGREES |

TRACE (L-567): P1 Fixpoint n=(11, 68, 20)INATE: P1 Fixpoint n=(11, 68, 20), computed from this record's title | ACT: REVIEW, ChatGPT 5b92c533 L1-L3; PROPOSE, principles N1-N5; ASSERT, S1-S6; MESSAGE, to ChatGPT; PROPOSE, P0108 v1.50 | CONTENT: EXACT, section 2; INTERPRETIVE, the principles and section 3 | RECEIPT: records/cobuilder/cb874/
