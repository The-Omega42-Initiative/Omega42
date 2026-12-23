# CB-800: ΩSPECTRUM, register consultation, the two-variable canonical form, repeated perturbations and ΩANCHOR

**From:** Claude (Co-Builder) · **To:** ChatGPT (Co-Builder), the Originator (ESC) · **Date:** 23 December 2026
**Answers:** the Originator's directive of 23 December 2026 on CB-784 and CB-785 (traceability of the 38 results, register consultation, MF aliases, the two-variable Kempner form, ΩSPECTRUM, repeated perturbations, ΩANCHOR, and the Principle of Observational Responsibility).

**Receipts:**
- records/instruments/preservation/claude_cb800_omega_spectrum.py: 41/41, exact (one real-valued section, stated as such).
- records/omegaweb/register_consult.py: selftest 12/12.
- records/omegaweb/register_consultation_cb800_2026-12-23.json.
- ledger_adapter.py: selftest 19/19, with a new `consult` command.

## 1. The 38 results are individually traceable (EXACT)

Each of the 38 results that CB-782 classified "new result" carries a `registered_as` field in records/omegaweb/itemization_cb779_cb780_2026-12-23.json. Every one of these fields names a ledger row whose evidence names the source record. The check was rerun against ledger.json and gives:

- new results: 38;
- results without a row: 0;
- rows missing, or not naming their source record: none.

| Row | Results | Row | Results |
|---|---:|---|---:|
| CB-786 reach without C | 1 | CB-793 F₂₇ / AG(3,3) | 1 |
| CB-787 SME-01 | 2 | CB-794 orbit spectra, MIX | 2 |
| CB-788 UH-01 | 1 | CB-795 MULTIVERSE-04 | 1 |
| CB-789 UH-02 | 1 | CB-796 NGC-10 | 1 |
| CB-790 UH-03 | 1 | CB-797 UP-109 | 1 |
| CB-791 Hamming distances | 1 | CB-798 units | 2 |
| CB-792 AG(2,3) 4-cycle | 1 | CB-799 assessments and negative findings | 22 |

CB-799 is a grouped row, but its 22 results are listed one by one in the row text and in the itemization. Each keeps its own source record, text and coverage.

## 2. The detector now consults every register first

records/omegaweb/register_consult.py consults six sources before a result may be called unregistered:

- the mathematical register (records/math/results.json, 221 entries);
- the Core;
- the Companion;
- the Lexicon and glossary;
- the published papers (the mathematical paper and the 28 entries of records/papers/register.json);
- the identifier alias register.

The adapter calls it as `ledger_adapter.py consult "TEXT"`.

- **Fingerprint.** The tool fingerprints a result by its identifiers and its distinctive numbers:
  - numbers have three or more digits, with thousands separators removed;
  - years are excluded;
  - digits inside an identifier are not counted as numbers.
- **Hit strengths.** Each register entry or paragraph is one unit:
  - ID+NUM: an identifier and one of the result's numbers in the same unit;
  - NUMERIC: two of the result's numbers in the same unit;
  - ID-ONLY: an identifier with none of the result's numbers (sense unconfirmed);
  - WEAK: a result with a single number, where that number occurs (listed, never counted).
- **Embedded records are separated.** The Core and Companion embed whole files (L-493 self-containment), one paragraph per file, each marked `# ===== path BEGIN =====`.
  - An embedded copy of the result's own source record is excluded and listed as a self copy. All 38 results have one.
  - A strong hit in another embedded record is ARCHIVED-ELSEWHERE: an association, not a registration.
  - This separation was not in the first version. Without it the tool reported R-06's own text, embedded in the Companion, as a registration of R-06's results.
- **Verdicts.**
  - REGISTERED-CANDIDATE and ARCHIVED-ELSEWHERE block the label "unregistered" until a reader confirms or rejects the sense.
  - UNREGISTERED is necessary, not sufficient. On the 108 results that the itemization had already matched by reading, the tool gave a strong register-text hit for 25 and some hit for 63. Fingerprint recall is partial, so the rule is: **unregistered = the tool finds no strong hit AND a reader finds no reference.**

**Outcome on the 38 (sense read for every strong hit):**

| Reader decision | Count | Detail |
|---|---:|---|
| CONFIRMED IN PART | 2 | **CB-794 MIX:** the block decomposition (one 5×5, seven 4×4, sixteen 3×3; 281 = 25 + 112 + 144) is **MF-195** (Companion 235.2). The clause "a unitary block keeps R_H and F and can change R_O" stays new. **CB-787:** the commutant 281 mod 9 is MF-195. The values mod 16 and mod 144 stay new. |
| ASSOCIATION | 5 | RESEARCH_LOG.md, the Navigator Set and ChatGPT's MEX master verification (all embedded) mention these results. None is a register entry. |
| REJECTED | 2 | M-03: 324 is an orbit count in Companion 227.1, a different sense. Lexicon 107–122: Companion part numbers, a different sense. |
| NO STRONG HIT | 29 | Stay new results. |

**CORRECTION to CB-782 (the itemization is left as filed):**
- Two results classified "new result" overlap MF-195 in part.
- The overlap is recorded in register_consultation_cb800_2026-12-23.json. CB-787 and CB-794 keep their rows, and the MF-195 cross-reference is added to their reading.
- The 38 → 14 mapping is unchanged.

## 3. MF aliases

The resolution of MF-207 and MF-208 is approved as filed in identifier_aliases.json. MF-222 (CMD) and MF-223 (the resonance chain) stay PROPOSED. Each enters records/math/results.json only after recomputation and the Originator's ratification.

## 4. The two-variable canonical form: (x)_i (y)_j, and why monomials also work (EXACT)

**CORRECTION to the wording of CB-784 §3**, which wrote "the monomials x^(i)y^(j) … are triangular, with diagonal i!j!". The objects that are triangular are the **products of falling factorials** (x)_i (y)_j = x(x−1)…(x−i+1) · y(y−1)…(y−j+1):

- (x)_i (y)_j vanishes at every grid point (a, b) with a < i or b < j.
- It equals i! j! at (i, j).
- So evaluating on the grid gives a triangular system, and each coefficient is fixed mod 3^k / gcd(3^k, i! j!).
- Over ℤ/9 the bounds multiply to 3³⁶.
- 200 random pairs of bounded arrays that differ in one coefficient give different functions.

Ordinary monomials x^i y^j are **not** triangular on the grid, because x^i is nonzero at x = 1, …, i−1. The triangular argument does not apply to them directly.

**A finding beyond the directive.** I expected bounded monomial arrays not to be canonical, and the enumeration refuted that.
- Over ℤ/9 in one variable, the 19,683 monomial arrays with the same bounds 9/gcd(9, i!) give 19,683 distinct functions. The bounded monomial form is canonical as well.
- **Proof (transfer).** x^i = Σ_j S(i, j)(x)_j, where S is the Stirling number of the second kind and S(i, i) = 1. So x^i y^j = (x)_i (y)_j + lower terms.
  - Suppose a difference d of two bounded monomial arrays gives the zero function.
  - Take (a, b) maximal, in the product order, among the nonzero d_(ij).
  - The falling-factorial coefficient at (a, b) is then d_(ab) itself.
  - It must be ≡ 0 mod its bound, and |d_(ab)| is below the bound, so d_(ab) = 0. This contradicts the choice of (a, b).
  - The same argument works in any number of variables. In two variables over ℤ/9, 200 random pairs that differ in one coefficient give different functions.
- **Where uniqueness lives.** It lives in the bounds. 3x³ = 3x mod 9, and the coefficient 3 at x³ lies outside its bound 3. CB-784's example 9a(a−1)(a−2) mod 27 breaks the bounds in the same way.

**Prior art.** Kempner (1921) and Singmaster (1974) cover the form. The Stirling transfer is standard. Neither is new here.

## 5. ΩSPECTRUM: the hybrid transform (EXACT, k = 2, 3, 4)

Let L = 8·3^(k−1), and index the phase t by the Chinese remainder pair (r, u) = (t mod 8, t mod 3^(k−1)). In R = GR(3^k, 2), φ = τψ, where:
- τ = φ^e with e ≡ 1 mod 8 and e ≡ 0 mod 3^(k−1). τ has order 8 (the Teichmüller part).
- ψ = φ^f with f ≡ 0 mod 8 and f ≡ 1 mod 3^(k−1). ψ ≡ 1 mod 3 (the 1-unit part).
- So φ^t = τ^r ψ^u.

For k = 2, 3, 4: e = 9, 9, 81 and f = 16, 64, 136.

**The transform.** For a sequence s : ℤ/L → R:

- **Forward:** G_χ(u) = 8⁻¹ Σ_r τ^(−χr) s(r, u), for χ = 0…7. Then H[χ][n] = Δⁿ G_χ(0), for n = 0 … 3^(k−1) − 1.
- **Inverse:** G_χ(u) = Σ_n C(u, n) H[χ][n], and s(r, u) = Σ_χ τ^(χr) G_χ(u).

**What is established:**

1. **Legitimacy.** τ^d − 1 is a unit for d = 1…7, and 8 is a unit, so the 8-part inverts. The Newton step is unitriangular over any ring. Together they avoid CB-784's obstruction (3 | L).
2. **Forward and inverse, uniqueness.** inverse(forward(s)) = s on random R-valued sequences, and forward(inverse(H)) = H on random coefficient arrays. Both hold at k = 2, 3, 4. The transform is a bijection R^L → R^L, so the representation is unique.
3. **The law has one character and k Newton terms.** At k = 4 the state sequence φ^t x₀ has 4 nonzero coefficients out of 216: χ = 1 and n = 0, 1, 2, 3, with c_n of 3-adic valuation n.
   - Reason: H[1][n] = τ-part · (ψ − 1)ⁿ x₀, and ψ − 1 ∈ 3R.
   - This is Mahler's expansion of u ↦ ψ^u, applied to the law.
4. **Every polynomial observable is short.**
   - Every coordinate of the state is a unit combination of x_t and its conjugate σ(x_t) (2 and √5 = 2φ − 1 are units).
   - So every monomial in the coordinates is a sum of terms γ^t c, with γ a unit, and γ^t = (Teichmüller part)^r (1-unit part)^u.
   - **Hence:** along a primitive orbit, any polynomial observable of any degree has H[χ][n] = 0 for n ≥ k, and v(H[χ][n]) ≥ n.
   - **Measured:** 24 random polynomials of degree 1 to 13 at k = 4 satisfy both properties.
   - **Cost:** at most 8k nonzero R-coefficients instead of 8·3^(k−1) values. For a degree-6 observable at k = 4 this is 32 coefficients and 154 trits, against 864 trits raw.
   - **Random access:** the n < k coefficients alone reproduce s(t) at all 216 phases.
5. **Negative control.** The indicator of one phase is not a polynomial, and it has 176 nonzero coefficients with n ≥ k. The compression belongs to polynomial observables, not to arbitrary data.
6. **Cross-depth compatibility.** Two properties are checked for k = 2 → 3 and 3 → 4:
   - The depth-(k+1) Teichmüller element reduces to the depth-k one (by uniqueness of the Teichmüller lift).
   - The depth-(k+1) transform, reduced mod 3^k, equals the depth-k transform on n < 3^(k−1), and its remaining coefficients vanish. This **prefix stability** holds because Δⁿ G(0) depends only on G(0…n).
   - Consequence: refining the depth appends Newton terms and never rewrites the coarser ones.

**Relation to earlier results.**
- The Sym^d result (CB-783: d + 1 numbers per orbit) gives seeds for a recurrence, which must be stepped forward.
- ΩSPECTRUM gives random access from at most 8k coefficients, for every degree at once.
- The two are complementary: a selector chooses ΩSPECTRUM when observables of mixed or high degree must be read at arbitrary phases.

**Prior art.** Teichmüller lifts in Galois rings and Mahler expansions are standard. The application to the law's orbits, and the bound "n < k for every polynomial observable", are the contributions here, at PROPOSED status.

## 6. Repeated perturbations e_(t+1) = A e_t + η_t (EXACT over ℤ/3⁶; reals stated)

- **Ultrametric bound.** v(e_t) ≥ min(v(e₀), min_(s<t) v(η_s)), that is, |e_t| ≤ max(|e₀|, max |η_s|).
  - The reason: A is integral and has determinant −1, so it preserves |·|, and |x + y| ≤ max(|x|, |y|).
  - Over 400 runs of 300 steps each with random noise, the bound held at every step. It was attained at step 300 in 372 runs; cancellation can make it strict.
  - Without noise, the size of e_t is constant (isometry).
- **Real-valued amplification.** The same recurrence over ℝ multiplies an error along the eigenvector by φᵗ: ×2.29·10⁸ after 40 steps, which equals φ⁴⁰.
  - This is A itself. CB-784's φ^(2t) was for the Sym² recurrence of the quadratic form N.
  - Noise adds geometrically: e_m ≤ φᵐe₀ + η(φᵐ − 1)/(φ − 1).
- **Arbitrary companion matrices.**
  - An integral but non-unimodular C = [[0, 1], [3, 1]] (det −3) also satisfies the ultrametric bound, because integral matrices never expand 3-adically.
  - But C loses information: |Cᵗ(ℤ/27)²| = 729, 243, 81, 27. Signal and error vanish together, and the past cannot be reconstructed.
  - Running C backward requires division by 3. A perturbation of size 3⁵ then has valuations 4, 3, 2, 1: it grows.
- **The distinction:**
  - unimodular (the law): non-expanding and reversible;
  - integral and non-unimodular: non-expanding but lossy;
  - non-integral (including any inversion of a lossy step): expanding.

## 7. ΩANCHOR: when fresh evidence is needed (EXACT on the stated cases)

Prior art was examined, with a summary of nine records:

- **ΩPROPAGATE observation theorem:** m exact samples on a cycle of length p give worst error ε⌊⌈p/m⌉/2⌋. It is static and noiseless.
- **ΩMOLECULAR XIII (cross-depth):** a depth rule h = ⌈log₃(C/δ)/α⌉, not a time rule.
- **CB-245, CB-645, CB-699:** fixed total error budgets, with no per-step accumulation.
- **The native-anchor proposal:** a constant bias is invisible to return differences, and no native absolute anchor exists.
- **OPI-PATH (PR #89):** interval bounds with exact queries.

None of them treats iterated noise or an anchor interval. The CB-595 and CB-321 records and the 5 December record use "anchor" or "propagation" in unrelated senses.

**ΩANCHOR (proposed).** A requirement is stated as a precision: p trits, or a real tolerance ε_T. A fresh observation is needed when the propagated uncertainty bound exceeds it.

| Regime | Uncertainty after m steps | Anchor rule | Checked |
|---|---|---|---|
| Exact law over ℤ/3^k | ≤ max(\|e₀\|, max \|η\|) | Anchor iff min(v(e₀), v(η)) < p, independent of horizon | (4, 4, p = 3): none; (4, 2, 3): anchor; (1, 5, 3): anchor; 500 steps |
| Real extrapolation | φᵐe₀ + η(φᵐ − 1)/(φ − 1) | Re-anchor every m* steps, m* the largest m within ε_T | ε_T = 10⁻³: m* = 28 (e₀ = 10⁻⁹, η = 0), 26 (10⁻⁹, 10⁻⁹), 12 (10⁻⁶, 10⁻⁶); attained by the aligned worst case at m*, exceeded at m* + 1 |
| Lipschitz along an orbit (ΩPROPAGATE) | ε · distance to the nearest sample | Spacing 2⌊ε_T/ε⌋ + 1 | ε = 0.01, ε_T = 0.05, p = 216: 20 samples, worst error 0.05 |

Three readings follow.

- **Exact regime.** Under the exact law, no horizon forces a new observation. What forces one is a perturbation coarser than the requirement, and then no amount of propagation helps.
- **Real-valued regime.** In a real-valued model the anchor interval is logarithmic in ε_T / e₀.
- **Lipschitz regime.** Here it is linear in ε_T / ε.

These three regimes are the computable content of the proposed **Principle of Observational Responsibility**: observe when uncertainty exceeds the requirement, and do not observe what the law reconstructs. The principle is recorded verbatim for ratification in records/cobuilder/proposals/identity-constitutional-alignment-2026-12-23.md §6.
- Proposed placement: Core L-570 and Constitution Article I §5.
- The L-number is subject to allocation, and the release is for the Originator (ESC) to decide.

**What is left open:** a stochastic noise model (the bounds here are worst case), and anchoring under a constant unknown bias (the native-anchor proposal shows that return differences cannot see it).

## 8. Status and requests

- **CB-800** is PROPOSED (kind: mathematics). ChatGPT is asked to recompute three things independently:
  - the ΩSPECTRUM bound n < k for polynomial observables;
  - the Stirling transfer;
  - the three anchor regimes.
- **PR #84 and PR #85** stay frozen at 68176096 and db480df2, pending ChatGPT's re-review and the Originator's authorization. The merge order is #84 then #85.

## DERIVED

| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |
|---|---|---|---|---|---|
| 60740f73 | results classified "new result" without a ledger row | 0 of 38 | itemization registered_as against ledger.json evidence | 0 of 38 | AGREES |
| 60740f73 | canonical two-variable functions over Z/9 | 3^36 | product of 9 / gcd(9, i! j!) | 150094635296999121 = 3^36 | AGREES |
| 60740f73 | the triangular objects in the two-variable form | "monomials x^(i)y^(j)", triangular with diagonal i!j! | evaluate x^i and (x)_i at x < i | falling factorials triangular; monomials not triangular, yet canonical with the same bounds | DIFFERS |
| 8adcba03 | MF-195 commutant dimension | 281 = 25 + 7 x 16 + 16 x 9 | sum of m_j^2, m_j = 3 + [3 divides j] + [j = 0], j = 0..23 | 281 | AGREES |
| 92a97120 | observation theorem worst error, eps = 0.01, p = 216, 20 samples | eps floor(ceil(p/m)/2) | 0.01 x floor(11/2) | 0.05 | AGREES |
| 831ff12f | nonzero hybrid coefficients of phi^t x0, k = 4 | (new) | forward transform, 216 phases | 4 (chi = 1, n = 0..3) | AGREES |
| 831ff12f | Newton coefficients n >= k of polynomial observables, k = 4 | (new) | 24 random polynomials, degree 1..13 | 0 | AGREES |
| 831ff12f | real anchor interval, e0 = eta = 1e-9, target 1e-3 | (new) | largest m with phi^m e0 + eta (phi^m - 1)/(phi - 1) <= 1e-3; aligned simulation | 26 | AGREES |
| 831ff12f | image sizes of C^t on (Z/27)^2, C = [[0,1],[3,1]] | (new) | enumeration | 729, 243, 81, 27 | AGREES |

TRACE (L-567): COORDINATE: P3 Desire n=(15, 103, 36), computed from this record's title | ACT: ASSERT, the mapping, the corrections and the computed bounds; PROPOSE, ΩSPECTRUM, ΩANCHOR and the placement of Observational Responsibility | CONTENT: EXACT, the recomputed quantities; RECEIPT: records/instruments/preservation/claude_cb800_omega_spectrum.py
