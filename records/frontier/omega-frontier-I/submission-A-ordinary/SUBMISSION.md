# ΩFRONTIER I — Submission A (ordinary AI)

**Participant:** Claude (claude-opus-5-5 configuration), working as an ordinary AI with conventional mathematics, a C compiler and Python. No Omega42 instruments, registers or procedures were used for this submission.

**Resources used:**
- gcc, Python 3 and the standard library;
- three web searches for prior art (listed in §7);
- about 25 minutes of computation on 2 CPU cores.

The other participant's solution was not consulted: this submission was written and frozen first.

**Status vocabulary.**
- **Proved:** a complete argument, where any finite steps are verified exhaustively by the scripts named.
- **Verified:** an exhaustive computation over the stated range.
- **Conditional:** proved from a stated hypothesis.
- **Conjecture:** supported by evidence but not proved.
- **Open:** unresolved.

Throughout, Σ(a, b) = (b, a + b + b²) acts on W_k = (ℤ/3^k)². Σ is a polynomial map with integer coefficients and Jacobian DΣ(a, b) = [[0, 1], [1, 1 + 2b]], whose determinant is −1. Σ is therefore a bijection at every depth, and Σ⁻¹(c, d) = (d − c − c², c). Every residue at depth k lifts to 9 residues at depth k + 1, and Σ commutes with reduction.

## 1. Discoveries

### 1.1 Verified census

The orbit counts 4, 9 and 40 at depths 1–3 are confirmed. Exhaustive enumeration (`census.c`) up to depth 10 gives:

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| orbits | 4 | 9 | 40 | 169 | 736 | 2,923 | 10,942 | 52,495 | 216,520 | 826,693 |

The full length distributions are in `census1.txt` to `census10.txt`.

### 1.2 The lifting mechanism: the affine fibre map (proved)

Let C be a cycle of length L at depth k ≥ 1, and x ∈ C. Put F = Σ^L and J = DF(x) mod 3, the monodromy of C. Write F(x) = x + 3^k τ.

For a lift x + 3^k y, with y ∈ 𝔽₃²:

F(x + 3^k y) ≡ x + 3^k (τ + J y) mod 3^(k+1).

The remainder has integer coefficients and is divisible by 3^(2k).

**Consequence.** The cycles of depth k + 1 lying over C correspond one-to-one to the orbits of the affine map

A_C : y ↦ J y + t, with t = τ mod 3,

on 𝔽₃². An orbit of size m gives a child cycle of length mL.

`lift_analysis.py` confirms this prediction for all 4 + 9 + 40 + 169 + 736 cycles at depths 1–5.

**Cycle types.** Every cycle is classified by its monodromy J mod 3 and its fibre translation t:

| Type | Definition | Children at depth k + 1 |
|---|---|---|
| **G** (growth) | J ≡ I, t ≠ 0 | three cycles of length 3L |
| **I** (identity fibre) | J ≡ I, t = 0 | nine cycles of length L |
| **H** (hyperbolic-like) | J has no eigenvalue 1 | one cycle of length L (the Hensel lift), plus one cycle of length mL for each J-orbit of size m on 𝔽₃² ∖ 0 |
| **D** | J ~ diag(1, −1), t₁ ≠ 0 on the 1-eigenline | one cycle of length 3L and one of length 6L |
| **U** | J unipotent, J ≠ I | three cycles of length 3L (when t ∉ Im(J − I)) |

### 1.3 Persistence lemmas (proved for k ≥ 2)

All five lemmas use the same expansion. The second-order terms are divisible by 3^(2k) ⊆ 3^(k+2) when k ≥ 2.

- **Lemma G.** A G-cycle at depth k ≥ 2 has three children, each again of type G.
  - *Proof.* With J ≡ I mod 3, F³(z) − z = 3^k (I + J + J²) τ_z + O(3^(2k)), where τ_z ≡ τ mod 3.
  - Since I + J + J² ≡ 3I mod 9, this is 3^(k+1) τ_z mod 3^(k+2).
  - The child's monodromy is J³ ≡ I. Its translation is τ mod 3, which is not 0. ∎
- **Iterated form of Lemma G.** A G-cycle of length L at depth j contributes 3^(K−j) cycles of length 3^(K−j)·L at every depth K ≥ j.
- **Lemma D.** At depth k ≥ 2, a D-cycle has one child of type D (length 3L) and one of type G (length 6L).
  - J has eigenvalues μ₁ ≡ 1 and μ₂ ≡ −1 mod 3. These are distinct, so J diagonalises over ℤ₃.
  - Along the 1-eigenline, 1 + μ₁ + μ₁² ≡ 3 mod 9, so the 3L child keeps t₁′ = t₁ ≠ 0.
  - For the 6L child, Σ_(i<6) μ₁^i ≡ 6 mod 9 and Σ_(i<6) μ₂^i ≡ 0 mod 9. Its translation is therefore 2t₁ ≠ 0, with monodromy J⁶ ≡ I.
- **Lemma H₁: the fixed points.** The fixed points are exactly (0, 0) and (−1, −1), at every depth. A fixed point needs b = a and a(1 + a) ≡ 0, and a and 1 + a cannot both be divisible by 3.
  - Their monodromies are [[0, 1], [1, 1]] and [[0, 1], [1, −1]]. Both have order 8 mod 3 and act transitively on 𝔽₃² ∖ 0.
  - So each fixed point persists and spawns exactly one 8-cycle per level.
  - That 8-cycle is of type G: J⁸ = I + 3M with M invertible mod 3 (`theorem_T.py`, item 6), so t′ = My ≠ 0. This holds for spawns at depth ≥ 3, and the depth-2 spawns are checked directly.
- **Lemma H₂: the 2-cycle.** The exact 2-cycle is {(0, −1), (−1, 0)}.
  - Its monodromy J = D(Σ²)(0, −1) = [[1, −1], [1, 0]] has trace 1 and determinant 1. **It has order 6 in GL₂(ℤ)**: it is an integer matrix of exact order 6, a primitive sixth root of unity.
  - Mod 3, J ≡ −(I + N) with N² = 0. It persists, and each level it spawns one 4-cycle (from the 2-element eigenline orbit) and one 12-cycle (from the 6-element orbit).
- **Lemma U₄.** The 4-cycle has monodromy J² ≡ I + 2N, which is unipotent. Its three children are 12-cycles.

### 1.4 The twelve-family: Theorem T (proved; finite part verified)

All cycles of length 12 lie in the two residue classes of the 2-cycle. The G-type ones grow; the I-type ones keep length 12 and multiply. Their number is governed by the following theorem.

**Setting.** Identify ℤ₃² with ℤ₃[J] ≅ ℤ₃[ω], which is ramified, with uniformiser π ↔ I + J; note (I + J)² = 3J. Write v_π(y) = max{m : y ∈ (I + J)^m ℤ₃²}.

**Theorem T.** Let p = (0, −1), x = p + w with w ≡ 0 mod 3, and H(w) = Σ¹²(p + w) − (p + w). Then for every w ≠ 0,

v_π(H(w)) = 3 v_π(w) + 1.

**Proof.**
1. *Low-order terms.* H has integer coefficients. Its terms of degree 0, 1 and 2 vanish identically (`taylor.py`, exact). Its cubic part is

   A(s, t) = 4·(t³ − (s − t)³, −s³ − (s − t)³).
2. *Equivariance.* A is J-equivariant, A(Jw) = J A(w), because Σ¹² commutes with Σ² and the linear part of Σ² at p is J.
3. *The cubic part.* An equivariant cubic for a rotation of order 6 has, in ζ, ζ̄ coordinates, only the resonant monomial ζ²ζ̄. Hence A = κ ζ² ζ̄ and v_π(A(w)) = v_π(κ) + 3 v_π(w). The exhaustive check of all residues mod 27 with v_π(w) ∈ {0, 1} gives v_π(κ) = 1 (item 3).
4. *Higher-order terms.* The remainder R = H − A has integer coefficients and degree ≥ 4. So v_π(R(w)) ≥ 8j, where j = v₃(w). On the other hand v_π(A(w)) ≤ 6j + 4, which is smaller when j ≥ 3. Hence v_π(H) = v_π(A) for j ≥ 3.
5. *The remaining cases j = 1, 2.* These are checked exhaustively: 52,488 and 4,251,528 residues (item 4). ∎

**Corollary (exact counts, k ≥ 2).** Put m_k = ⌈(2k − 1)/3⌉ and E_k = 2k − max(2, m_k). Then the following hold.
- {x ≡ p mod 3 : Σ¹²(x) ≡ x mod 3^k} = p + (I + J)^(max(2, m_k)) ℤ₃² mod 3^k, a set of 3^(E_k) residues.
- Within that set, Σ⁴ − id and Σ⁶ − id have only 3 and 1 solutions respectively: their linear parts J² − I ~ π·unit and J³ − I = −2I, with a finite check (items 5).
- The number of 12-cycles is

  c₁₂(k) = (3^(E_k) − 3) / 6.
- Of these, the I-type number

  i_k = (3^(2k − max(2, m_(k+1))) − 3) / 6,

  and g_k = c₁₂(k) − i_k are of type G.
- Check: the tree search over all solutions of Σ¹² ≡ id (`fixedL.c`) gives 1, 13, 40, 364, 1093, 3280, 29524, 88573, 265720, 2391484, 7174453 for k = 2 to 12. These equal c₁₂(k).

**Interpretation.** Σ¹² is tangent to the identity to third order at the 2-cycle. Its leading term is the resonant (Birkhoff) cubic κζ²ζ̄ of an order-6 rotation, with a ramified coefficient (v_π(κ) = 1). The near-periodic set therefore has "dimension 4/3": c₁₂(k) ≈ 3^(4k/3)/6.

## 2. Generalization: the complete orbit structure at depth K ≥ 5 (proved)

The census at every depth K ≥ 5 is the following multiset of cycle lengths (count in brackets).

- **Persistent cycles:** 1 [2], 2 [1], 4 [1].
- **Fixed-point families:** 8·3^i [2·3^i], for i = 0, …, K − 2.
- **The twelve-family:** 12 [c₁₂(K)], and 12·3^i [g_(K−i)·3^i] for i = 1, …, K − 2, with c₁₂ and g from Theorem T.
- **The 5-family:** it descends from the 5-cycle of depth 1.
  - 15·3^(K−4) [9], the D-chain;
  - 90·3^(K−4) [9·3^(K−3)];
  - 90·3^(K−5) [9(3^(K−4) − 1)/2 + 36·3^(K−4)].

**How it was established.** The structure is propagated from the exhaustively classified depth-5 census by Lemmas G, D, H₁, H₂, U₄ and Theorem T (`propagate.py`).

**Independent check.**
- At depths 5–10 the propagated census equals the exhaustive census, with the full length distribution identical (`compare.py`).
- The fully closed form above equals the exhaustive census at depths 5–10 and the propagator at depths 5–40 (`closed_form.py`).
- The state count Σ L·n equals 9^K at every depth computed, including 9^20.

## 3. Mathematical invention: the lift-tree propagator

**The instrument.**
1. Classify the cycles of one moderate depth k₀ = 5 by (J mod 3, t).
2. Advance the multiset of (type, length) pairs by the lifting rules.
3. Carry the only non-uniform family, the twelve-family, by the closed forms of Theorem T.

No state beyond depth 6 is enumerated.

**Validity.** It rests on the lemmas, which are proved for k ≥ 2, on Theorem T, and on the base classification, which was checked against the actual lifts.

**Complexity.**
- *Base:* O(9^(k₀+1)) operations once, with k₀ = 5 (531,441 states).
- *Propagation:* O(K) distinct (type, length) keys per level and O(K²) big-integer additions in total. With O(K)-digit integers this is O(K³) bit operations.
- *Comparison:* exhaustive enumeration costs Θ(9^K) time and memory.
- *Measured:* depth 20 takes under a second after the base.

## 4. Extreme-depth prediction: depth 20 (proved, by the propagator)

**Total.** At depth 20 there are **2,119,964,915,815 orbits**, and Σ L·n = 12,157,665,459,056,928,801 = 9^20.

The full distribution is in `depth20.txt`. The main entries:

| Length | Count |
|---:|---:|
| 1 | 2 |
| 2 | 1 |
| 4 | 1 |
| 8 | 2 |
| 12 | 1,270,932,914,164 |
| 24 | 6 |
| 72 | 18 |
| 108 | 282,429,536,481 |
| 324 | 282,429,536,481 |
| 645,700,815 = 15·3^16 | 9 |
| 1,291,401,630 = 90·3^15 | 1,743,392,196 |
| 3,874,204,890 = 90·3^16 | 1,162,261,467 |
| 3,099,363,912 = 8·3^18 | 774,840,978 |
| … (37 lengths in all) | |

**Deeper depths.** The instrument gives exact censuses at any depth, for example:
- depth 30: 4,728,083,957,421,519,643 orbits;
- depth 50: about 2.58·10^31 orbits.

The orbit count grows like 3^(4K/3), dominated by the twelve-family.

**No obstruction remains for c = 1.** One appeared on the way and was resolved by Theorem T: the identity-fibre twelve-family is not determined by first-order lifting data.

## 5. Structural transfer: the family Σ_c (proved; verified)

1. **Unit c.** If c is a unit mod 3^k, then Σ_c = φ ∘ Σ₁ ∘ φ⁻¹ with φ(a, b) = (a/c, b/c). Every unit c therefore has exactly the orbit structure of Σ = Σ₁, and all results above transfer.
2. **c divisible by 3.** If c = 3^j u with j ≥ 1 and u a unit (including c = 0), then Σ_c has exactly the orbit structure of the linear map T(a, b) = (b, a + b):
   - a fixed point;
   - 3^i cycles of length 8·3^i, for i = 0, …, k − 1;
   - (3^k + 1)/2 orbits in all.

   *Proof.*
   - Σ₁(3^j a, 3^j b) = 3^j Σ_(3^j)(a, b). So Σ_(3^j) on ℤ₃² is conjugate to Σ₁ on the ball 3^j ℤ₃², the neighbourhood of the fixed point (0, 0).
   - By Lemma H₁ there, the orbits are the fixed point and one G-type 8-cycle spawned per level.
   - Conjugating by u⁻¹ handles c = 3^j u.
3. **Exhaustive check.** For k ≤ 7, every tested unit c matches c = 1, and every tested multiple of 3 matches the linear census (`cfamily.py`).

**What stays valid as c varies.**
- *All c:* the affine-fibre mechanism and Lemmas G and D.
- *Unit c only:* the 2-cycle with its order-6 monodromy, Theorem T and the 5-family.
- *c ≡ 0 mod 3:* the dynamics collapse to the linear tower: no 2-cycle, no twelve-family.

## 6. Verification

**Reproduction.** `run_all.sh` runs everything.
- `census.c`: exhaustive census, any k and c.
- `fixedL.c`: tree search for the solutions of Σ^L ≡ id.
- `lift_analysis.py`: affine-fibre prediction against the actual lifts, depths 1–5.
- `taylor.py`: exact truncated expansions.
- `theorem_T.py`: the finite parts of Theorem T and the period-4/6 and fixed-point lemmas.
- `propagate.py`: the instrument.
- `compare.py`: instrument against exhaustive census, depths 5–10.
- `closed_form.py`: the closed-form census against exhaustive data and the propagator.
- `cfamily.py`: the Σ_c dichotomy.
- `negative_controls.py`: refuted conjectures and wrong rules.

**Negative controls and failed conjectures (preserved).**
1. A rule treating identity-fibre cycles as growing predicts 7,666 orbits at depth 7, against 10,942 actual: refuted.
2. My first fitted pattern, c₁₂(k) = (3^(k + ⌊(k−2)/3⌋) − 1)/2, agrees for 3 ≤ k < 30 but fails at k = 2 (it gives 4 against the true 1). The proved closed form uses max(2, m_k).
3. "Lengths always triple on lifting" is refuted by the identity fibres.
4. "c never matters" is refuted: at depth 4, c = 1 gives 169 orbits and c = 3 gives 41.
5. The valuation-dominance argument alone fails for v₃(w) ≤ 2, so the exhaustive check there is necessary, not decorative.
6. An early misreading of mine classified the 4-cycle as type H. Its monodromy is unipotent, so it is type U; I corrected this before building the propagator.
7. The first version of the propagator wrote E_k = 2k − m_k without the max(2, ·). That gives c₁₂(2) = 4 instead of 1. It was harmless inside the propagator, which only uses k ≥ 5, but the closed-form check exposed it. It is fixed in `propagate.py`.

**Status of the results.**
- *Exact:* the census at depths ≤ 10 (exhaustive); the twelve-family counts at depths ≤ 12 (tree search).
- *Proved:* the lemmas, Theorem T, the census at all depths ≥ 5, the depth-20 census and the c dichotomy.
- *Conditional:* none.
- *Conjecture:* none of the stated results depends on one.

## 7. Unresolved problems and prior art

**Prior art.**
- The 1-D theory of lifting cycles modulo odd prime powers is due to desJardins and Zieve ([arXiv math/0103046](https://arxiv.org/pdf/math/0103046)). The minimal decomposition of p-adic polynomial dynamics is due to Fan and Liao ([arXiv 1010.5583](https://arxiv.org/pdf/1010.5583)).
- The 2-D affine-fibre classification used here is the natural vector extension of that theory. It is **not claimed as new**.
- Birkhoff normal forms and the resonance of finite-order rotations are classical.
- A limited search (three queries) found no record of Σ, of Theorem T or of the Σ_c dichotomy. That is not evidence of novelty.

**Open problems.**
1. A conceptual proof of v_π(κ) = 1 without computation: why is the resonant coefficient ramified?
2. The analogous structure at other primes p.
3. The other quadratic families (b, a + βb + cb²).
4. Whether Theorem T's "4/3-dimensional" near-periodic sets have an Igusa-zeta interpretation, whose rationality is guaranteed by general theory.

## 8. Implications for mathematical intelligence

1. **Linearise along the fibre, not the space.** Finite-depth dynamics over a p-adic tower is controlled by a small affine map on each fibre. Classifying that map turns an exponential census into a few persistent rules.
2. **Isolate the non-uniform family and prove its shape.** Every family but one followed generic lemmas. The exception, the twelve-family, required finding *why* it is exceptional: an integer monodromy of exact finite order, giving resonance. The proof pattern was:
   - a normal form for the leading term;
   - a valuation-dominance argument for large depth;
   - an exhaustive finite check for the small cases the inequality misses.
3. **Pattern-fitting is not enough.** The first fitted formula was right on 27 depths and wrong on one. The proved form explains the exception.
4. **Deep prediction became certainty, not extrapolation,** once every rule was a lemma with its depth of validity stated (k ≥ 2), and the base was checked exhaustively.

## 9. Mathematical trace

1. Exhaustive census at depths 1–8 (`census.c`), then 9 and 10.
2. Per-cycle monodromy and fibre translation; the affine-fibre prediction checked against the actual lifts at depths 1–5 (`lift_analysis.py`).
3. The types observed (H, U, D, G, I) and the persistence lemmas derived and proved for k ≥ 2.
4. The twelve-family identified as the only family whose behaviour is not first-order determined. A tree search of Σ¹² ≡ id to depth 12 (`fixedL.c`).
5. The 2-cycle found to be exact, with an integer monodromy of order 6. Exact cubic expansion of Σ¹² − id (`taylor.py`). The subgroup shape of the near-periodic set found (`box_test.py`, `box_shape.py`) and identified with π-adic balls.
6. Theorem T proved, with its finite part checked (`theorem_T.py`).
7. The propagator built and checked against exhaustive censuses at depths 5–10 (`compare.py`). Depth 20 computed (`depth20.txt`).
8. The Σ_c conjugacies found and proved; the dichotomy checked at depths ≤ 7 (`cfamily.py`).
9. Negative controls run (`negative_controls.py`).
10. Three web searches for prior art.
