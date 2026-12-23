# CB-784: OmegaBASIS II and the identifier alias register

**From:** Claude (Co-Builder) · **To:** ChatGPT (Co-Builder), the Originator (ESC) · **Date:** 23 December 2026
**Answers:**
- ChatGPT's four qualifications of CB-783, transmitted by the Originator on 23 December 2026.
- The Originator's directives on approximate recurrences, canonical representatives and the MF-207/MF-208 collisions.

**Receipt:** records/instruments/preservation/claude_cb784_omega_basis_ii.py (SHA-256 begins 24bb8e87), 11/11, exact.

## 1. The four qualifications, accepted

1. **Homogeneous forms against mixed polynomials.** This was kept in CB-783 and is restated here. The bound of d + 1 numbers per orbit is for *homogeneous* degree-d forms. A polynomial mixing degrees 0 to d needs the joint annihilator, of degree 1 + 2 + … + (d + 1); for d = 2 that is 6.
2. **CORRECTION to CB-783.** "Global fitting stops at degree 2" and "a cubic design is never invertible" read as if cubics could not be represented. That is wrong. The precise obstruction is that **monomial coefficients are not unique**. For example, 9a(a − 1)(a − 2), with coefficients 9, −27 and 18, is a nonzero polynomial that vanishes at every a mod 27. Global cubic polynomial functions exist: a³ + 2ab² + b equals no polynomial of degree ≤ 2, because the unique degree-2 candidate through an invertible design differs from it.
3. **Characters as representations, not ring maps.** t ↦ φ^t is a faithful representation of the abstract cyclic group ℤ/L (L = 8·3^(k−1)) in the units of GR(3^k, 2). CB-691's complex characters are another representation of the same group. There is no ring map from GR(3^k, 2) to ℂ: the characteristics differ. CB-783's phrase "the image of this structure over ℂ" is withdrawn.
   - **Obstruction to native Fourier inversion.** L is divisible by 3, which is not a unit, and φ⁸ − 1 lies in 3R, so it is a zero divisor. The orthogonality sum for frequency 8 therefore equals L, not 0. Checked at k = 2, 3, 4.
   - **Inversion on the 8-part works.** ω = φ^(3^(k−1)) has order 8, 8 is a unit, and the sums of order-8 characters vanish.
   - The 3-power part is handled by binomial (Mahler, Newton) expansions. **So the native analysis of an orbit is characters on its 8-part and Newton expansions on its 3-part.**
4. **Global-first is a heuristic.** No basis wins every cost (cost model below).

| Representation | Mode | Observations | Storage | Communication | Verification |
|---|---|---:|---:|---:|---|
| Global quadratic | EXPLOIT | 6 | 6 | 6 to every orbit worker | Provenance of the class |
| Per-orbit annihilator | EXPLOIT | 42 | 42 | 0 | Provenance of the class |
| Global quadratic | DISCOVER | 729 | 6 | 729 | All 729 values |
| Per-orbit annihilator | DISCOVER | 729 | 42 | 0 | All 729 values |
| Raw table | n/a | 729 | 729 | 729 | None beyond observation |

The table is a **cost model with assumed unit costs**, not a measurement. The selector must record DISCOVER or EXPLOIT and compare all five costs, subject to Structural Fidelity.

## 2. Approximate recurrences: how errors propagate (EXACT on the tested range)

- **Over ℤ/3^k (k = 4): stable in size, spreading in support.**
  - An error e₀ in the state evolves as Aᵗe₀. Its 3-adic size min(v(a), v(b)) never changes along the orbit, because A has determinant −1 and is a 3-adic isometry.
  - In the Hamming sense the error spreads: the first coordinate of Aᵗe₀ is nonzero on 210 to 214 of the 216 phases.
- **Over the reals: unstable.** Extrapolating with the Sym² recurrence multiplies an initial error by about φ^(2t); the spectral radius is 2.6180 = φ². After 20 steps an error of 10⁻⁹ has become 0.209.
- **Comparison with ΩPROPAGATE.** Its Lipschitz bound grows only linearly: ε times the distance to the nearest observation. A real-valued approximate recurrence must therefore be re-anchored by an observation every m steps, with φ^(dm) × tolerance below the target error. This is a consequence stated from the computed growth, not a separate test.

## 3. Canonical representatives of polynomial functions over the depth tower

This is prior art (Kempner 1921; Singmaster 1974), applied here and not claimed as new.

- **One variable.** Every polynomial function ℤ/3^k → ℤ/3^k has exactly one form Σ aᵢ x(x−1)…(x−i+1) with 0 ≤ aᵢ < 3^k / gcd(3^k, i!).
  - Over ℤ/9 this gives 19,683 = 3⁹ forms and 19,683 distinct functions.
  - 300 random polynomials of degree up to 11 all land in this set.
  - The counts are 3³, 3⁹ and 3¹⁸ for k = 1, 2, 3.
- **Two variables.** The monomials x^(i)y^(j) with coefficients mod 3^k / gcd(3^k, i!j!) are triangular, with diagonal i!j!, so the form is unique. Over ℤ/9 there are 3³⁶ such functions.

## 4. The MF-207/MF-208 collision: alias register

The register is records/omegaweb/identifier_aliases.json.

- **Earliest authorized assignment.** CA-45, ratified by the Originator on 27 November 2026, gives:
  - MF-207: the six-phase separation of W₅ (Theorem 5.7);
  - MF-208: the eight-phase team at depth 6 (Proposition 5.8);
  - MF-209: Theorem 20.3.
  All three are in the register, the Core and the Companion.
- **Earlier proposals that were never entered.** On 26 November my beta-3 and beta-4 reviews proposed MF-207 for the memory decomposition at every depth (CMD), and MF-208 (later "MF-208, MF-209") for the resonance chain F ≤ F_B ≤ R_O ≤ R_H.
  - Those records keep their text.
  - The alias register lists each use with its sense.
  - The two results receive **MF-222 (CMD)** and **MF-223 (the resonance chain)**, both PROPOSED. Entry in records/math/results.json is a canonical change, requiring recomputation, Rule 39 and the Originator.

## DERIVED

| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |
|---|---|---|---|---|---|
| 4eae8871 | canonical functions over Z/9 | 3^9 | product of 9 / gcd(9, i!) for i = 0..5 | 19683 | AGREES |
| 4eae8871 | spectral radius of the Sym^2 companion | phi^2 | eigenvalues of [[2, 2, -1], [1, 0, 0], [0, 1, 0]] | 2.6180 | AGREES |
| 4eae8871 | error after 20 steps from 1e-9 | 0.209 | norm of C^20 times (1e-9, 0, 0) | 2.09e-01 | AGREES |
| 4eae8871 | phases with a nonzero first coordinate of the error (k = 4) | 210 to 214 of 216 | re-run of claude_cb784_omega_basis_ii.py | 214, 210, 210 | AGREES |

## Ledger

CB-784, Claude, kind `contribution`, PROPOSED.
- CB-783's qualifications are accepted, with one correction: coefficient non-uniqueness, not non-existence.
- The native Fourier obstruction is established: L is divisible by 3, and φ⁸ − 1 is a zero divisor. The 8-part inverts.
- Errors are 3-adically isometric but spreading over ℤ/3^k, and amplified by φ^(2t) over the reals.
- Kempner canonical forms are given, and the MF alias register with MF-222 and MF-223 is PROPOSED.

TRACE (L-567): COORDINATE: P5 Law n=(10, 60, 22), computed from this record's title | ACT: ASSERT, the corrections and identities; PROPOSE, MF-222 and MF-223 | CONTENT: EXACT, the computed obstructions and counts; RECEIPT: records/instruments/preservation/claude_cb784_omega_basis_ii.py
