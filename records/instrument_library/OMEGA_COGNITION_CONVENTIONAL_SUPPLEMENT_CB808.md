# Conventional supplement: worked examples (CB-808)

Worked examples in standard mathematics, every number computed by omega_cognition_readiness_cb808.py. No Omega42 law, records or terms.

## 1. Orders of a matrix modulo prime powers

The matrix C = [[2, 1], [1, 1]] (Arnold's cat map, determinant 1) has order 4, 12, 36 modulo 3, 9 and 27, and 10, 50, 250 modulo 5, 25 and 125, and 8, 56 modulo 7 and 49. The order grows by a factor p per level once it starts to grow, as the lifting argument predicts.

## 2. A canonical form in one variable

Over Z/9, f(x) = x^4 + 2x + 1 has the canonical falling-factorial coefficients a_0..a_5 = [1, 3, 7, 0, 1, 0], with bounds 9, 9, 9, 3, 3, 3. Evaluating sum a_i (x)_i at x = 0..8 gives [1, 4, 3, 7, 4, 6, 4, 4, 0], which equals f(x) mod 9 at every x.

## 3. Newton coefficients of an exponential

For s(u) = 4^u mod 27 (u = 0..8), the forward differences at 0 are [1, 3, 9, 0, 0, 0, 0, 0, 0]. Since 4 = 1 + 3, they are 3^n mod 27: 1, 3, 9 and then 0 for n >= 3.

## 4. Checking an invariant on a finite grid

Q(a, b) = a^2 - ab - b^2 satisfies Q(Cv) = Q(v) for the cat map C. Over Z/27 the difference Q(Cv) - Q(v) is a polynomial function, so it is zero everywhere iff its canonical coefficients vanish, which happens iff it vanishes on the 9 x 9 grid: checked, it vanishes.

## 5. Sample sizes for detection

Drawing without replacement from N = 500 cases, the least sample sizes that detect at least one of b wrong cases with probability 0.90, 0.95 and 0.99 are: b = 1: 450, 475, 495; b = 5: 184, 225, 300; b = 20: 54, 69, 101. A pass at these sizes bounds the miss probability and proves nothing.

## 6. Precision through operations

If x is known mod 9 (x = 4 + 9t), then 3x = 12 + 27t is known mod 27, and x^3 = 64 + 432t + ... is known mod 27 as 10, since 3*(4^2)*9t = 432t is divisible by 27. Dividing by 3 would lose a digit instead.

## 7. Transient growth of a non-normal matrix

For M = [[1, 1], [0, 1]] the spectral radius is 1, yet M^t = [[1, t], [0, 1]] has operator norm about t, so an error can grow linearly although every eigenvalue has modulus 1. For a symmetric matrix the operator norm of M^t equals the t-th power of the spectral radius.

## 8. Example 1: matrix orders

M = [[1, 1], [1, 2]] acts as a permutation of (Z/3^k)^2 because det M = 1 is a unit mod 3. Its order is 4 mod 3 and 12 mod 9.

## 9. Example 2: a canonical form mod 9

f(x) = 8 x^0 + 6 x^1 + 0 x^2 + 7 x^3 + 6 x^4 over Z/9 has falling-factorial coefficients [8, 1, 0, 1, 0, 0] (bounds 9, 9, 9, 3, 3, 3); its values at x = 0..8 are [8, 0, 1, 8, 0, 1, 8, 0, 1].

## 10. Example 3: Newton coefficients

For s(u) = 19^u mod 27, u = 0..8, the values are [1, 19, 10, 1, 19, 10, 1, 19, 10] and the forward differences at 0 are [1, 18, 0, 0, 0, 0, 0, 0, 0]; since 19 = 1 + 3m, the n-th difference is divisible by 3^n.

## 11. Example 4: detection sample sizes

With N = 2000 cases of which b = 3 are wrong, sampling without replacement detects one with probability 0.5, 0.9 and 0.99 at sample sizes 413, 1072 and 1569.

## 12. Example 5: matrix orders

M = [[0, 1], [3, 2]] acts as a permutation of (Z/5^k)^2 because det M = -3 is a unit mod 5. Its order is 4 mod 5 and 20 mod 25.

## 13. Example 6: a canonical form mod 9

f(x) = 7 x^0 + 8 x^1 + 5 x^2 + 5 x^3 over Z/9 has falling-factorial coefficients [7, 0, 2, 2, 0, 0] (bounds 9, 9, 9, 3, 3, 3); its values at x = 0..8 are [7, 7, 2, 4, 7, 5, 1, 7, 8].

## 14. Example 7: Newton coefficients

For s(u) = 4^u mod 27, u = 0..8, the values are [1, 4, 16, 10, 13, 25, 19, 22, 7] and the forward differences at 0 are [1, 3, 9, 0, 0, 0, 0, 0, 0]; since 4 = 1 + 3m, the n-th difference is divisible by 3^n.

## 15. Example 8: detection sample sizes

With N = 200 cases of which b = 30 are wrong, sampling without replacement detects one with probability 0.5, 0.9 and 0.99 at sample sizes 5, 14 and 27.

## 16. Example 9: matrix orders

M = [[0, 3], [3, 1]] acts as a permutation of (Z/7^k)^2 because det M = -9 is a unit mod 7. Its order is 6 mod 7 and 42 mod 49.

## 17. Example 10: a canonical form mod 9

f(x) = 0 x^0 + 2 x^1 + 1 x^2 + 1 x^3 + 2 x^4 over Z/9 has falling-factorial coefficients [0, 6, 0, 1, 2, 0] (bounds 9, 9, 9, 3, 3, 3); its values at x = 0..8 are [0, 6, 3, 6, 6, 6, 3, 6, 0].

## 18. Example 11: Newton coefficients

For s(u) = 22^u mod 27, u = 0..8, the values are [1, 22, 25, 10, 4, 7, 19, 13, 16] and the forward differences at 0 are [1, 21, 9, 0, 0, 0, 0, 0, 0]; since 22 = 1 + 3m, the n-th difference is divisible by 3^n.

## 19. Example 12: detection sample sizes

With N = 200 cases of which b = 1 are wrong, sampling without replacement detects one with probability 0.5, 0.9 and 0.99 at sample sizes 100, 180 and 198.

## 20. Example 13: matrix orders

M = [[2, 2], [2, 0]] acts as a permutation of (Z/3^k)^2 because det M = -4 is a unit mod 3. Its order is 8 mod 3 and 24 mod 9.

## 21. Example 14: a canonical form mod 9

f(x) = 1 x^0 + 1 x^1 + 4 x^2 + 8 x^3 over Z/9 has falling-factorial coefficients [1, 4, 1, 2, 0, 0] (bounds 9, 9, 9, 3, 3, 3); its values at x = 0..8 are [1, 5, 2, 4, 5, 8, 7, 5, 5].

## 22. Example 15: Newton coefficients

For s(u) = 19^u mod 27, u = 0..8, the values are [1, 19, 10, 1, 19, 10, 1, 19, 10] and the forward differences at 0 are [1, 18, 0, 0, 0, 0, 0, 0, 0]; since 19 = 1 + 3m, the n-th difference is divisible by 3^n.

## 23. Example 16: detection sample sizes

With N = 200 cases of which b = 1 are wrong, sampling without replacement detects one with probability 0.5, 0.9 and 0.99 at sample sizes 100, 180 and 198.

## 24. Example 17: matrix orders

M = [[1, 3], [1, 1]] acts as a permutation of (Z/5^k)^2 because det M = -2 is a unit mod 5. Its order is 24 mod 5 and 120 mod 25.

## 25. Example 18: a canonical form mod 9

f(x) = 5 x^0 + 7 x^1 + 2 x^2 over Z/9 has falling-factorial coefficients [5, 0, 2, 0, 0, 0] (bounds 9, 9, 9, 3, 3, 3); its values at x = 0..8 are [5, 5, 0, 8, 2, 0, 2, 8, 0].

## 26. Example 19: Newton coefficients

For s(u) = 13^u mod 27, u = 0..8, the values are [1, 13, 7, 10, 22, 16, 19, 4, 25] and the forward differences at 0 are [1, 12, 9, 0, 0, 0, 0, 0, 0]; since 13 = 1 + 3m, the n-th difference is divisible by 3^n.

## 27. Example 20: detection sample sizes

With N = 1000 cases of which b = 30 are wrong, sampling without replacement detects one with probability 0.5, 0.9 and 0.99 at sample sizes 23, 73 and 141.

## 28. Example 21: matrix orders

M = [[4, 3], [3, 3]] acts as a permutation of (Z/7^k)^2 because det M = 3 is a unit mod 7. Its order is 6 mod 7 and 42 mod 49.
