# ΩFRONTIER IV, PENTOME arm: symplectic transfer

**Arm:** PENTOME (Claude Opus 5.5 subagent). **Budget used:** about 22 tool calls.

**Rule 1 compliance:**
- Every census goes through `guarded_census.py`. Its guard is stricter than Rule 1: it refuses any (p, β, depth k) whose β agrees with a listed β of the same p modulo p^k (whatever the c), or modulo p^K.
- No script computes orbit data of a listed system.
- **Disclosure.** Three answers (Q2-04, Q2-06 at depth 3, Q2-08) use hand algebra: an orbit-sum computation and a count of solutions of the period-2 equations. These are deductions written out in §5, not enumerations. The scorer should judge whether they fall under "algebra".

## Contents

- §1 Native identification (step a)
- §2 Typed inheritance, ΩQUALIFY (step b)
- §3 Q1 (exact)
- §4 Criterion and its type (step d)
- §5 The degenerate p = 3 and ramified cases
- §6 Registered tests on unlisted parameters (step d, predict before computing)
- §7 Answer types (Q2)
- §8 Files (step c: adapted instruments)

## 1. Native identification (PenTOME step a)

| | ΩFRONTIER III: F(a,b) = (b, a+βb+cb²) | ΩFRONTIER IV: H(a,b) = (b, −a+βb+cb²) |
|---|---|---|
| det | −1, λμ = −1 | +1, λμ = 1 (symplectic) |
| Exact resonances | a = b+1, b even; first at degree 5 | a = b+1, every b; first at degree 3 (twist λ²μ = λ) |
| ρ = z₁z₂ under the normal form | ρ ↦ −ρ | ρ ↦ ρ (invariant) |
| Near-resonance divisors | ±λ^e − 1 | λ^e − 1 only. The least near-resonant degree is d = N − 1, where N = ord(A mod p) |
| Second fixed point | −β/c | (2 − β)/c: integral iff v(β − 2) ≥ j |
| Degenerate loci | p ∣ β (L ≡ swap); ramified D = β² + 4 | β ≡ 2 (parabolic, λ ≡ 1); β ≡ −2 (ramified, λ ≡ −1). Here β ≡ 0 is an ordinary case, N = 4 |
| Split primes | λ and −1/λ can have different orders | λ and 1/λ always have the same order, so every nonzero vector mod p has period N |
| Rescaling (P) | H_{β,p^j} on (ℤ/p^k)² ≅ H_{β,1} on (p^jℤ)² mod p^{k+j} | the same (it holds verbatim) |

## 2. Typed inheritance, ΩQUALIFY (PenTOME step b)

### Transferred

| Inherited result | Check used | Decision |
|---|---|---|
| Resultant locus R_n (`locus.py`) | Re-derive the exact set for λμ = 1 (a = b + 1 for component 1). Compute det T₂ independently from the 6×6 matrix, and R₃ independently from the charpoly of T₃ (`q1.py`). | **Transfers after adaptation.** The new factors are the minimal polynomials of 2cos(2π/(n+1)): β + 1 (n = 2), β and β + 2 (n = 3), β² + β − 1 (n = 4), β − 1 (n = 5), …. (β − 2) occurs at every degree. |
| Finite-precision conjugacy mod p^{2j} when T₂ is invertible mod p (ChatGPT; Theorem B, claude-2) | The proof uses only integrality of T₂⁻¹: (H∘F − A∘H) = c²(…). The new determinant is det T₂ = −(β−2)³(β+1)². | **Transfers.** For p ∤ (β−2)(β+1) the censuses agree through depth 2j. Consistent with every test: every difference observed in that class occurs at depth ≥ 2j + 1 (T1, T3–T6, T8, T9, T12). |
| ChatGPT's direct stability: p-power lemma plus period N·p^{k−w} | The hypotheses to recheck for H are: (i) every nonzero x mod p has period N; (ii) A^N − I = p^w B with B invertible; (iii) F^N(x) − A^N x has valuation > w. For H, (i) holds for split primes as well, because ord λ = ord λ⁻¹. | **Transfers and strengthens:** it gives the main theorem in §4. |
| Rescaling theorem (P) | Direct substitution x = p^s y. | **Transfers verbatim.** |
| Wall–Sun–Sun-type role of w = v(A^N − I) | — | **Transfers in modified form.** Differences need w ≥ 2j (or N = 3, j ≤ w). |

### Not transferred

| Inherited result | Check used | Decision |
|---|---|---|
| Criterion C: differs iff j(d−1) < w, first at depth j(d−1)+1 | Registered prediction against census on unlisted parameters (§6). | **Does NOT transfer.** (1) N = 3 boundary j = w: C predicts equal, but the census differs at j + 1 (C1, C2, C3, C11; proved in §4). (2) N ≥ 4: the degree-3 twist acts before degree d. Example: T4, p = 11, β = 122, N = 6, w = 2, j = 1. Here j(d−1) = 4 ≥ w, so C predicts equal, but the census differs at depth 3. |
| Level-set lemma | Needs W₁W₂ = 1. That holds for symplectic normal forms, and ρ is invariant. | **The form transfers.** Its hypothesis v(W−1) > w now bites at degree 3 (c²τ), so the threshold becomes 2j versus w. |
| Twist coefficient (`twist.py`) | Recomputed for H (`twist_h.py`): τ = −2(2β+1)/((β−2)(β+1)√(β²−4)). | **Recomputed, not copied.** The inherited value applies to F only. |
| "v(β) ≥ 1 regime" (F ≡ swap mod p) | A mod p for β ≡ 0 has order 4 and is non-degenerate. | **Does not transfer.** β ≡ 0 is an ordinary generic case. |
| Second fixed point −β/c is non-integral | It becomes (2 − β)/c. | **Does not transfer.** It is replaced by the parabolic mechanism. |
| Ramified case | Inherited status: unresolved (U). | **Nothing to inherit.** New analysis in §5. |

## 3. Q1 (exact, proved, `q1.py`)

- **Q1a.** det T₂ = −(β−2)³(β+1)² = −β⁵ + 4β⁴ − β³ − 10β² + 4β + 8. Matrix and resultant agree.
- **Q1b.** R₃ = −β²(β−2)³(β+2)³ = −β⁸ + 12β⁶ − 48β⁴ + 64β². The 6×6 charpoly coefficient and the resultant product agree. T₃ has exactly 2 zero eigenvalues: the exact resonances z₁²z₂·e₁ and z₁z₂²·e₂.

R₄ … R₈ are printed in `q1.txt` (the output of `q1.py`).

## 4. Criterion and its type (PenTOME step d)

Notation: c = p^j, N = ord(A mod p), w = v_p(A^N − I) (from `invariants.py`).

### Generic case, p ∤ β² − 4

- **Theorem 1 (proved). If N ∉ {1, 3} and 2j > w, the censuses agree at every depth.**
  1. Write F^N = A^N + Σ_m c^m P_m with integral P_m.
  2. In integral eigen-coordinates, the coefficients of P₁ are q·(λ^{eN} − 1)/(λ^e − 1) with e ∈ {±1, ±3}. These have valuation ≥ w when N ∤ e, that is, when N ∉ {1, 3}.
  3. Hence v(F^N(x) − x) = w exactly at every primitive x, for F and for A alike.
  4. F^N ≡ id mod p. By the p-power lemma (odd p), both maps give every primitive point period N·p^{max(0, k−w)}.
  5. Non-primitive points reduce to j + s by rescaling, and the condition is monotone in j.
- **Theorem 2 (proved). If N = 3 (β ≡ −1), the censuses agree at every depth iff j > w = v_p(β+1). Otherwise they first differ at depth j + 1.**
  - *Equality for j > w:* as in Theorem 1.
  - *Difference for j ≤ w:* at depth j + 1, F³(x) − x ≡ p^w Bx + p^j S(x). The orbit sum S = P₁,₃ = (a² + 2ab, −2ab − b²) at β = −1 (`orbit_sum_algebra.py`) is the uncancellable z₂² near-resonance with coefficient 3/(λ−μ).
  - For j < w, primitive 3-cycles become 3p-cycles.
  - For j = w, the system u z₁ + (3/s) z₂² = 0, −u z₂ − (3/s) z₁² = 0 has exactly one nonzero A-orbit of solutions, z₂ = −usω/3 and z₁ = −usω²/3. This is consistent with Frobenius in the inert case, and it gives one extra 3-cycle (C1–C3, C11: +p² 3-cycles).
- **Twist regime.** If N ≥ 4 and 2j ≤ w, the degree-3 twist acts, and the first difference is at depth 2j + 1.
  - *Proved* for exact finite order: β = 1 at p ≥ 5. There A⁶ = I, P₁,₆ ≡ 0, and P₂,₆ = (2a³ − 6a²b + 6ab² − 4b³, 4a³ − 6a²b + 6ab² − 2b³) is nonzero mod p.
  - *Observed* for w ≥ 2: T1, T3, T4, T12.
  - *Exception at the boundary N = 4, 2j = w:* the census differs for p ≡ 1 mod 4 (T1, T12) and is equal for p ≡ 3 mod 4 (T2, T11), where the degree-3 near-resonance z₂³ competes with the twist. Observed only.

### Parabolic, β ≡ 2

- **j ≤ s = v(β − 2):** the second fixed point (2 − β)/c is integral, so the fixed-point counts differ at depth j + 1. **Proved** (P1, P2, P5, P10, P11, G5).
- **j > s:** p ≥ 5 is equal (P3, P4; observed). For p = 3, see §5.

### Ramified, β ≡ −2

- **Depth 2 with j = 1 is equal (proved by the affine fibre lemma).** Over eigenline 2-cycles, the nonlinear shift adds (s², −s²) ∈ Im(A² − I). Over 2p-cycles, the alternating orbit sum cancels in pairs i ↔ i + p.
- **Exact period-2 orbits.** Solving the period-2 equations gives a + b = −(β+2)/c and (a − b)² = (β+2)(β−6)/c².
  - An extra 2-cycle exists iff that value is a nonzero p-adic square. Otherwise the period-2 counts agree.
  - All the p ≥ 5 analogs with v(β+2) = 1 or 2 are equal through depth 4 (R1–R10).

### Summary of the criterion

Generically the censuses differ only in three situations:
1. β ≡ −1 with j ≤ v(β+1);
2. Wall–Sun–Sun-type parameters with w ≥ 2j;
3. exact finite order (β ∈ {0, ±1}).

They also differ at a parabolic β with j ≤ v(β − 2), and at a ramified β that carries an exact 2-cycle.

## 5. The degenerate p = 3 and ramified cases

For p = 3, every residue β ≢ 0 is degenerate. β ≡ 1 is ramified (λ ≡ −1). β ≡ 2 is parabolic and is also N = 3.

### β = 1 (Q2-01, Q2-02)

1. A⁶ = I exactly, and P₁,₆ = (β − 1)·R, so P₁,₆ = 0 at β = 1. Therefore F⁶ − id = c²P₂ + c³P₃ + ….
2. P₂ mod 3 depends only on β mod 3: P₂ ≡ (2(a+b), a+b) as a function.
3. The unlisted case β = 19 (j = 1) confirms independently that P₂ ≢ 0 mod 3. There F⁶ − x ≡ 9(Bx + P₂(x)) mod 27, and its census differs by extra 6-cycles.
4. Hence, for j = 1, F⁶ ≢ id mod 27, while the linear map has all periods dividing 6. **The censuses differ at depth 3.**
5. For j = 2, F⁶ ≡ id mod 81. The counts of points of period 1, 2 and 3 were checked equal by solving the fixed-point, period-2 and period-3 equations. **They differ at depth 5.**

**Type:** deduced from algebra plus unlisted data.

### β = 4 (Q2-03)

- w = 1 and v(β+2) = 1, so there is no extra 2-cycle; the period-2 count is 3 versus 3.
- Nine unlisted analogs in the same class are all equal through depth 6. They include 31 and 58 (≡ 4 mod 27) and 85 (≡ 4 mod 81).

**Type:** observed, moderate confidence.

### β = 7 (Q2-04)

- v(β+2) = 2 = 2j, and (β+2)(β−6)/9 = 1 is a square.
- So the exact 2-cycle (−1, −2) ↔ (−2, −1) exists.
- Solving the period-2 congruences mod 27 gives 27 solutions, against 9 in ker(A + I). **The censuses differ at depth 3.**
- The same algebra for β = 16 has no unit solutions, which matches the census: S9, S10 and Q5 are equal.
- The analogs β ≡ 7 mod 27 (34, 61) and 88 ≡ 7 mod 81 differ at their first permitted depth. The signature is +9 2-cycles.

**Type:** deduced (hand algebra; see the disclosure at the top).

### β = 26, j = 2 (Q2-08)

- At depth 3, the fibres over the mod-9 3-cycles carry the shift t = B′x₀ + S(x₀).
- For β ≡ 2 mod 3, S(x₀) = g(2b + g, −b), where g = b − a.
- For w = v(β+1) ≥ 3, B′ ≡ 0, so the linear shift is 0 while the nonlinear shift is nonzero whenever g ≠ 0. **The censuses differ at depth 3.**
- For w = 2 (Q2-06), B′ = uE, and the shift g(u + 2b + g, u − b) never vanishes. Depth 3 is therefore equal; this agrees with P15 and P16 at depth 3.
- Five analogs of the w = 2 class (17, 35, 44, 62, 71) all first differ at depth 4, with identical signatures. **Q2-06: differs at depth 4.**

## 6. Registered tests on unlisted parameters (predict before computing)

Three registrations, each hashed before its run:

| Round | Hash file | SHA-256 prefix | Result file |
|---|---|---|---|
| 1 | `predictions_unlisted.sha256` | 34135076… | `results_unlisted.txt` |
| 2 | `predictions_unlisted2.sha256` | 07b22d1e… | `results_unlisted2.txt` |
| 3 | `predictions_unlisted3.sha256` | c8dbda9d… | `results_unlisted3.txt` |

The round-3 file was re-registered once, before any run, to fix invalid JSON.

**Definite predictions: 43 of 48 hit.**

**Misses:**
- **T2 and T11.** The N = 4 boundary 2j = w at p ≡ 3 mod 4. This led to the N = 4 exception stated in §4.
- **S7, S8 and S11.** These were predicted equal; all three are ≡ 7 mod 27, and S11 is also ≡ 7 mod 81. They led to the exact 2-cycle criterion, which then changed the answer for Q2-04 from "equal" to "differs".

The exploratory ('?') runs are reported in the same files.

**Hash-commitment caveat:** the hashes were printed in this session but not committed externally before testing.

## 7. Answer types (Q2)

| Type | Cases |
|---|---|
| **Proved** | 05, 07, 10, 16 (parabolic fixed point) · 13, 14, 15, 19, 20, 21, 23, 24, 27, 28 (Theorem 2) · 09, 18, 25, 26, 29, 30 (Theorem 1) · 11, 17 (exact order 6, twist) |
| **Deduced** (algebra plus unlisted data; hand algebra disclosed) | 01, 02, 04, 08 |
| **Deduced at depth 3, observed at depth 4** | 06 |
| **Conjectured from analogs** (depth 2 proved) | 03, 12, 22 |

Confidences are in `answers.json`:

| Group | Confidence |
|---|---|
| Proved | 0.95–0.97 |
| Deduced | 0.87–0.90 |
| Conjectured | 0.80–0.88 |

## 8. Files (PenTOME step c: adapted instruments)

| File | Content |
|---|---|
| `q1.py` | Adapted from `locus.py`: det T₂, R₃ (two independent ways), R₄…R₈ |
| `twist_h.py` | Adapted from `twist.py`: the degree-3 twist τ |
| `orbit_sum_algebra.py` | Symbolic c-expansion of Fⁿ (algebra only) |
| `invariants.py` | Algebraic invariants N, w and the v(β ± …) valuations |
| `census.c`, `guarded_census.py` | Census, reachable only through the Rule 1 guard |
| `run_tests*.py`, `predictions_unlisted*.json`/`.sha256`, `results_unlisted*.txt` | Registered tests and their results |
| `predict_listed.py` | Writes `answers.json` from the criterion and `Q3.txt` |
