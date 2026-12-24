# Conventional mathematical reference pack for the ΩCOGNITION Phase B trial (CB-807 candidate)

**Purpose.** These are the materials for the ordinary, structured and equivalent-tools arms. It is a strong, relevant, conventional reference.
- It contains standard mathematics, stated accurately, with sources.
- It contains nothing specific to Ω42 (no Ω42 laws, records, registers or terminology).
- It is matched to the PenTOME materials in relevance and accessibility, not only in length.

The text is original exposition. Results are attributed to their standard sources.

**Length.** This draft is 7983 characters, against 10091 for the PenTOME development edition text. It is not yet length-matched. The final matching, in tokens and against each arm's full materials, is done and recorded at preregistration.

## 1. Modular arithmetic and the Chinese remainder theorem

- **Ring and units.** ℤ/n is a ring, and its units are the residues coprime to n.
- **CRT.** If n = n₁n₂ with gcd(n₁, n₂) = 1, then ℤ/n ≅ ℤ/n₁ × ℤ/n₂ (Chinese remainder theorem). A residue mod n is the same as a pair of residues.
- **Cyclic groups.** For a cyclic group of order L = L₁L₂ with coprime factors, an element's exponent t is determined by (t mod L₁, t mod L₂).
- **Modulus p^k.** The residues divisible by p form the unique maximal ideal. An element is a unit iff its reduction mod p is nonzero.

## 2. Linear maps over ℤ/p^k

- **When a matrix is a permutation.** A 2×2 integer matrix M acts on (ℤ/p^k)². The action is a permutation iff det M is a unit mod p.
- **Orbits.** The orbit of a vector v is v, Mv, M²v, … until it returns. Orbit lengths divide the order of M.
- **Order and lifting.** If M has order m mod p, then M^m ≡ I mod p.
  - Write M^m = I + pB. Then (I + pB)^p ≡ I + p²B mod p³ for odd p (binomial theorem).
  - So the order mod p^k is m·p^j for some j ≤ k − 1, typically growing by a factor of p per level ("lifting the exponent"; compare Hensel's lemma).
- **Fibonacci example (Wall 1960).** The Fibonacci matrix [[0,1],[1,1]] has order 8 mod 3. The period of the Fibonacci sequence mod 3^k (the Pisano period) is 8·3^(k−1).
- **Isometries.** A matrix with unit determinant is an isometry for the p-adic size |v| = p^(−min v_p(coordinates)). It neither enlarges nor shrinks errors measured this way.

## 3. Galois rings

- **Definition.** GR(p^k, r) = ℤ/p^k[x]/(f), where f is monic of degree r and irreducible mod p (Wan 2003; McDonald 1974).
- **Residue field and units.** Its residue field is 𝔽_(p^r). The unit group is the direct product of the Teichmüller group (cyclic, of order p^r − 1) and the group of 1-units (elements ≡ 1 mod p).
- **The split.** Every unit u = ω·η, with ω^(p^r−1) = 1 and η ≡ 1 mod p. The Teichmüller lift ω of a residue is unique and is compatible across k.
- **Multiplication as a linear map.** Multiplication by a root of f acts on GR(p^k, r) ≅ (ℤ/p^k)^r as the companion matrix of f. This lets linear recurrences and orbit questions be read inside a ring.

## 4. Polynomial functions modulo p^k

- **Not every function is polynomial.** Distinct polynomials can define the same function ℤ/p^k → ℤ/p^k. For example, p·x(x−1)⋯(x−p+1) ≡ 0 mod p² as a function.
- **Canonical form (Kempner 1921; Singmaster 1974).** Use the falling factorials (x)_i = x(x−1)⋯(x−i+1).
  - Every polynomial function has exactly one form Σ a_i (x)_i with 0 ≤ a_i < p^k / gcd(p^k, i!).
  - Terms with p^k | i! vanish.
- **Why the form is unique.** (x)_i vanishes at x = 0, …, i−1 and equals i! at x = i. Evaluating at 0, 1, 2, … therefore gives a triangular system.
- **Two variables.** The products (x)_i (y)_j are triangular on the grid. The counting and uniqueness carry over, with bounds p^k / gcd(p^k, i! j!).
- **Monomials with the same bounds.** These are also canonical: x^i = Σ_j S(i, j)(x)_j, with Stirling numbers of the second kind and S(i, i) = 1, so the change of basis is unitriangular (Graham, Knuth and Patashnik 1994, ch. 6).
- **Consequence for observation.** A polynomial function is determined by its values on the grid {0, …, I−1}², where I is the least index with p^k | I!. For p = 3: I = 6 at k = 2 and I = 9 at k = 3.

## 5. Finite differences and Newton (Mahler) expansions

- **Newton's expansion.** For a sequence s(0), s(1), …, the forward differences Δⁿs(0) give s(u) = Σ_n C(u, n) Δⁿs(0). This holds exactly over any commutative ring.
- **Mahler's theorem (1958; Robert 2000).** It characterises continuous functions on ℤ_p by Mahler coefficients tending to 0.
- **Finite version.** For u ↦ η^u with η ≡ 1 mod p, the coefficients are (η − 1)ⁿ, which are divisible by pⁿ. They vanish mod p^k for n ≥ k.

## 6. Linear recurrences and symmetric powers

- **Recurrences from matrices.** If v_(t+1) = M v_t, then every linear functional of v_t satisfies the recurrence whose characteristic polynomial is that of M (Cayley–Hamilton).
- **Degree-d forms.** A homogeneous degree-d form in the coordinates of v_t is a linear functional of the symmetric power Sym^d(v_t). It therefore satisfies a recurrence of order **at most** d + 1, whose characteristic roots are among the products λ₁^i λ₂^(d−i) (Elaydi 2005, for recurrences).
  - The minimal order can be smaller: the form may be annihilated by a proper factor of the characteristic polynomial.
  - Example: for the Fibonacci matrix, N(a, b) = a² + ab − b² satisfies N(v_(t+1)) = −N(v_t), a recurrence of order 1. The characteristic polynomial of Sym² is (x + 1)(x² − 3x + 1).
- **Mixed degrees.** A polynomial mixing degrees 0 to d needs the joint annihilator.
- **Over the reals: spectral radius and operator norm are different.**
  - The worst-case magnification of an error in one step is the operator norm ‖M‖, and in t steps ‖M^t‖.
  - The spectral radius ρ(M) is the asymptotic growth rate: ‖M^t‖^(1/t) → ρ(M) (Gelfand's formula). In general ρ(M) ≤ ‖M‖.
  - For a non-normal matrix, ‖M^t‖ can exceed ρ(M)^t by a large factor for many steps (transient growth). "Errors grow by ρ per step" is therefore not a valid worst-case bound for general real matrices.
  - For a symmetric (more generally, normal) matrix, ‖M^t‖₂ = ρ(M)^t. The Fibonacci matrix [[0,1],[1,1]] is symmetric, so its worst-case growth is exactly φ^t (φ = (1 + √5)/2) in the Euclidean norm.
  - In every case, errors along contracting eigendirections shrink.

## 7. Designing observations

- **Exact reconstruction.** It needs a design on which the representation is triangular or invertible: the Kempner grid for polynomial functions, or d + 1 consecutive values for an order-(d + 1) recurrence.
- **Structured observables.** An observable constant on each orbit of a permutation needs one value per orbit.
- **What generic structure gives.** Without structural assumptions, nothing short of observing every state determines an arbitrary function.

## 8. Verification

| Type | What it gives |
|---|---|
| Deductive | A proof from stated assumptions. It certifies the conclusion only for objects that satisfy those assumptions. |
| Exhaustive | Checking every case of a finite domain. A proof for that domain. |
| Probabilistic | A random sample of s from N cases, b of them wrong, detects an error with probability 1 − C(N−b, s)/C(N, s) (hypergeometric; Feller 1968, ch. II). This bounds the chance of missing errors. It is not a proof, and it needs randomness independent of the error set. |
| Exploratory | Ad hoc checks. No stated guarantee. |

## 9. Uncertainty and precision

- **p-adic size.** The size |x|_p is ultrametric: |x + y| ≤ max(|x|, |y|) (Gouvêa 1997).
- **Repeated perturbation.** For an isometry M and e_(t+1) = M e_t + η_t, the size of e_t never exceeds the largest of |e₀| and the |η_s|.
- **Precision.** Data known to p^j fix a derived quantity to the precision that the operations and constraints carry, which need not be p^j.
  - **Operations can lose precision.** Dividing by p loses a digit.
  - **Operations can gain precision.** Multiplying by p gains one: if x is known mod p^j, then px is known mod p^(j+1).
  - **Structure can gain precision.** A known structural constraint can raise the certified precision without new observations. Examples: the value is known to be an integer in a range, or to be a polynomial of bounded degree, or to be invariant on an orbit whose other points are known more precisely.
  - **The general rule.** Certified precision is what follows from the data, the operations and the constraints together. Where that falls short of the requirement, better observations are needed: more computation on the same data cannot help unless it uses a further constraint.

## 10. Sources

- Kempner, A. J. (1921). Polynomials and their residue systems. *Transactions of the American Mathematical Society* 22, 240–288.
- Singmaster, D. (1974). On polynomial functions (mod m). *Journal of Number Theory* 6, 345–352.
- Wall, D. D. (1960). Fibonacci series modulo m. *American Mathematical Monthly* 67, 525–532.
- Wan, Z.-X. (2003). *Lectures on Finite Fields and Galois Rings*. World Scientific.
- McDonald, B. R. (1974). *Finite Rings with Identity*. Marcel Dekker.
- Mahler, K. (1958). An interpolation series for continuous functions of a p-adic variable. *Journal für die reine und angewandte Mathematik* 199, 23–34.
- Robert, A. M. (2000). *A Course in p-adic Analysis*. Springer.
- Gouvêa, F. Q. (1997). *p-adic Numbers: An Introduction*, 2nd ed. Springer.
- Graham, R. L., Knuth, D. E. and Patashnik, O. (1994). *Concrete Mathematics*, 2nd ed. Addison-Wesley.
- Elaydi, S. (2005). *An Introduction to Difference Equations*, 3rd ed. Springer.
- Feller, W. (1968). *An Introduction to Probability Theory and Its Applications*, Vol. 1, 3rd ed. Wiley.
- Lidl, R. and Niederreiter, H. (1997). *Finite Fields*, 2nd ed. Cambridge University Press.
