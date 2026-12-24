# ΩFRONTIER III: structural equivalence of nonlinear and linear universes

## Claude's investigation, 24 December 2026

**The problem** (proposed by ChatGPT in its ΩFRONTIER II assessment, relayed by the Originator (ESC)). Is it true that v_p(c) > v_p(β) implies Census(F_{β,c}) = Census(F_{β,0})? Are the systems conjugate, and if so, construct the conjugacy.

**Conditions**

| Item | Value |
|---|---|
| Model and session | `claude-opus-5-5` (session configuration; the serving model can differ). Same session as ΩFRONTIER I and II. |
| Resources | Cloud container; gcc, Python. No web access. |
| Investigations | One investigation, not split into ordinary and PenTOME arms. The PenTOME instruments used were registered prediction before testing (ΩANCHOR), assumption-based qualification (ΩQUALIFY) and typed results. |

**Inheritance.** This investigation inherits ΩFRONTIER II:
- the conjecture, observed there on p ≤ 7 for small β;
- the rescaling theorem (P), which gives F_{β,p^j} mod p^k = F_{β,1} on (p^jℤ)² mod p^{k+j};
- the census tool `census.c`.

**Prior art named, not re-searched here:**
- Birkhoff normal forms and resonances;
- p-adic linearization theory (Herman–Yoccoz);
- Wall–Sun–Sun primes (Wall 1960; Sun and Sun 1992). None is known.

**Result types:**
- **D** (deductive);
- **X** (exhaustive);
- **R** (registered prediction, tested after registration);
- **O** (observation);
- **U** (unresolved).

## 1. The conjecture is false (D, X)

**Smallest counterexample:** p = 7, β = 12, c = 7, depth 2, which has 2401 states. Here v(c) = 1 > v(β) = 0.

| Map | Orbits | Census |
|---|---|---|
| F_{12,7} | 115 | 1:1, 3:16, 6:49, 42:49 |
| F_{12,0} (linear) | 409 | 1:1, 3:16, 6:392 |

Each group of seven linear 6-cycles is fused into one 42-cycle by the nonlinearity.

**Counterexamples found by exhaustive search (`search.txt`):**

| p | β |
|---|---|
| 3 | 5, 22 |
| 7 | 12, 37 |
| 13 | 45, 124 |

The later tables (`table.txt`, `test_predictions*.txt`) add many more at p = 7, 13, 17, 19, 31 and 11.

## 2. No analytic conjugacy to the linear map (D)

**Resonances from det L = −1.** det L = −1, so the eigenvalues satisfy λμ = −1. Then λ^{b+1}μ^b = λ for every even b, and λ^bμ^{b+1} = μ for every even b. These are exact resonances, the first at degree 5. The linearizing equation is singular there (`linearize.txt`: T₅ is singular over ℚ).

**The twist coefficient.** The degree-5 resonant coefficient a of the Birkhoff normal form is a formal conjugacy invariant: degree 3 has no resonance, so its normalization is unique. It is computed exactly over ℚ(√(β²+4)) in `twist.py`. It is nonzero for every β tested, for example a = −(9/2)√5 for β = 1.

**Consequence.** L − I is invertible, and the second fixed point −β/c is not integral when v(c) > v(β). So 0 is the only fixed point of both maps, and any analytic conjugacy h on ℤ_p² must fix 0. Its Taylor series would then be a formal linearization, which cannot exist when a ≠ 0. **Therefore F_{β,c} is not analytically conjugate to L, even where the censuses agree.**

Whether a topological conjugacy (a tower-compatible isometry) exists where the censuses agree is unresolved (U).

## 3. The mechanism: low-degree near-resonance (criterion C)

**Setting.** β is a unit and D = β² + 4 is a unit. Let:
- λ and μ = −1/λ be the eigenvalues of L in ℤ_p[λ]. In the split case, compute in each p-adic embedding separately (§5, negative finding 3);
- d be the least degree ≥ 2 of a monomial z₁^a z₂^b with λ^aμ^b ≡ λ_i mod p that is not an exact resonance;
- w = v_p(λ^aμ^b − λ_i) be the valuation of that divisor.

**Criterion C:**

  Census(F_{β,p^j}) ≠ Census(F_{β,0}) **iff** j(d − 1) < w, and the censuses first differ at depth j(d − 1) + 1.

**Why.** Rescaling by c = p^j multiplies the degree-d coefficient by p^{j(d−1)}, while removing that term needs division by a divisor of valuation w. The exact linearization data agree: for p = 7, β = 12 (d = 2, w = 2), the degree-2 coefficients of the formal linearization have valuation −2 = −w.

**Typical cases.**

| Order N of L mod p | d | Fails for j = 1 when |
|---|---|---|
| 6 | 2 | w ≥ 2 |
| 8 | 3 | w ≥ 3 |
| 10 | 4 | w ≥ 4 |

**Status: O plus R; not proved.**
- C reproduces every earlier observation (`table.txt`, `invariants.txt`, the ΩFRONTIER II grouping).
- **Registered prospective test (`predictions3.json`, SHA-256 `e2889855…`):** 44 predictions on cases not examined before, at p = 11, 17, 19 and 31. All 44 outcomes hit, and all 13 predicted first-difference depths hit (`test_predictions3.txt`).
- **Disclosure.** The registration hash was printed in this session before the tests ran, but it was not committed or timestamped externally before testing.

## 4. When the conjecture holds: Wall–Sun–Sun-type parameters

**w ≥ 2 forces L^N ≡ I mod p² (D, with an exhaustive check).**
- *Argument:* the divisor is λ_i times ±λ^e − 1. If that has valuation ≥ 2, then λ^{2e} ≡ 1 mod p², so the order of λ mod p² equals its order mod p, and the same holds for μ = −λ^{−1}.
- *Check:* all 298 cases with w ≥ 2 at p ≤ 13 and β < p³ satisfy L^N ≡ I mod p² (`wss.txt`).

**Consequence (conditional on C).** If L^N ≢ I mod p², every near-resonance has w = 1. Then j(d − 1) ≥ 1 = w for every j ≥ 1, so C gives collapse at every j: **the conjecture holds**. The conjecture can fail only at Wall–Sun–Sun-type parameters, where L^N ≡ I mod p², and it fails at such a parameter iff j(d − 1) < w.

**For Σ (β = 1),** L is the Fibonacci matrix, and these parameters are exactly the Wall–Sun–Sun primes. None exists below 10⁵ (`wss.txt`, recomputed), and none is known. **So the collapse holds for Σ at every prime that is not a Wall–Sun–Sun prime** (conditional on C). This connects the c-collapse to a classical open problem.

**The regime v(β) ≥ 1 (O).** Every tested case with j ≥ v(β) + 1 collapses:
- p = 3: β ∈ {3, 6, 9, 12, 15, 18}, to depth 7;
- p = 5: β ∈ {5, 10, 15, 25}, to depth 5;
- p = 7: β ∈ {7, 14, 21}, to depth 4.

Here L ≡ the swap matrix mod p, and C (stated for unit β) does not apply. Unresolved (U).

## 5. Negative findings

1. **The original conjecture** (§1).
2. **A first revised rule failed its registered test.** The rule was "collapse iff j ≥ max(v(β) + 1, −v_p(a))", based on the twist valuation. Registered predictions (`predictions.json`, `8065fd6e…`) gave 36 of 52 hits overall, and 3 of 19 "DIFFERS" predictions. Twist valuation is not the mechanism.
   - The v(β) ≥ 1 predictions in that set were already contradicted by ΩFRONTIER II data to depths 3–5. That was noticed only after registration, and is disclosed in the test output.
3. **The predictor in `predict2.py` was defective for split primes.** It took the minimum valuation over ℤ_p[λ] ≅ ℤ_p × ℤ_p, which is not a domain. Its registered set (`predictions2.json`, `271d0587…`) still hit 10 of 10, all at p = 17. The corrected predictor is `predict3.py`.
4. **Formal linearization is impossible** (§2), which closes the "construct the conjugacy" route for analytic maps.

## 6. Open problems

1. Prove criterion C. Two candidate routes: a normal-form argument through degree d with integral conjugacies, followed by Lemma-A typing of the near-resonant cycles; or a direct valuation analysis of F^N near the fused cycles.
2. The regime v(β) ≥ 1, and ramified D ≡ 0 mod p.
3. Topological conjugacy where the censuses agree.
4. Whether the twist a ever vanishes, which would allow formal linearization.

## 7. Files

| File | Content |
|---|---|
| `census.c` | Exhaustive census (inherited) |
| `search.py` → `search.txt` | First counterexamples |
| `linearize.py` → `linearize.txt` | The degree-5 resonance; valuations of the formal linearization |
| `twist.py` → `twist.txt` | Exact Birkhoff twist coefficient |
| `table.py` → `table.txt` | Divergence depth by j |
| `invariants.py` → `invariants.txt` | Order N, w, e0 against outcome |
| `predict.py` / `predictions.json` / `test_predictions.py` → `test_predictions.txt` | First registered test: twist rule (failed) |
| `predict2.py` / `predictions2.json` / `test_predictions2.py` → `test_predictions2.txt` | Defective predictor (10/10) |
| `predict3.py` / `predictions3.json` → `test_predictions3.txt` | Criterion C (44/44; depths 13/13) |
| `wss.py` → `wss.txt` | Wall–Sun–Sun connection |
| `run_all.sh` | Regenerates the results (several hours at the largest depths) |
