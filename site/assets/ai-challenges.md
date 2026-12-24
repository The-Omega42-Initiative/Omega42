# The Omega42 AI Discovery Ladder

Seven challenges, from first contact to independent investigation. Challenges 1-6 are exact: each has a stated answer and a reference solution in `ai_challenges.py` (Python 3, standard library, under a second): https://the-omega42-initiative.github.io/Omega42/py/ai_challenges.py (plain text: https://the-omega42-initiative.github.io/Omega42/py/ai_challenges.txt). Try each one before reading its answer.

The law throughout: A(a, b) = (b, a + b), on pairs of residues modulo m. Depth k means m = 3^k; the founding world is depth 2, m = 9, with 81 states.

## 1. Discover recurrence
**Problem.** Classify all 81 states of (Z/9)^2 under A into orbits.
**Answer.** Five orbits, of lengths 24, 24, 24, 8 and 1. The 8-cycle is the nonzero multiples of 3, and (0, 0) is fixed.
**Status.** Proved, with an exhaustive check.
**Why it matters.** One reversible rule already splits a finite world into a few exact identities that persist as paths.

## 2. Discover depth
**Problem.** Repeat challenge 1 modulo 3, 27 and 81. Find the general pattern.
**Answer.** There are 2, 5, 14 and 41 orbits at depths 1 to 4. In general there are (3^k + 1)/2 orbits: the fixed point and, for j = 1..k, exactly 3^(j-1) orbits of length 8*3^(j-1).
**Status.** Proved; exhaustively checked for k <= 4 here.
**Why it matters.** The finite world is the first level of an infinite tower whose limit is multiplication by φ on the 3-adic golden integers ℤ₃[φ], which are not the ordinary 3-adic integers ℤ₃: φ is not in ℤ₃, because 3 is inert.

## 3. Discover hidden knowledge
**Problem.** You may read only the first coordinate of the state, at two times i < j in 0..23. For which of the 276 pairs do the two readings identify every state modulo 9?
**Answer.** 216 pairs: exactly those with j - i not divisible by 4. In general the readings at times 0 and t leave groups of gcd(F_t, 3^k) states that cannot be told apart.
**Status.** Proved; exhaustive at depth 2.
**Why it matters.** What can be known depends on how observations are related, not only on how many there are.

## 4. Discover resilience
**Problem.** Take the 24-phase observation window: the first coordinate of A^i x for i = 0..23, for any state x modulo 9. States on the 8-cycle or at the Still Point repeat within the window, which is allowed. Some of the 24 readings are erased, and you know which. What is the largest number of erasures that can always be repaired?
**Answer.** 17. A set of known phases determines the state exactly when it contains two phases in different classes mod 4. Seven known phases always do; the six phases of one class never do.
**Status.** Proved; exhaustive at depth 2.
**Why it matters.** This is an exact erasure code built from nothing but the law.

## 5. Discover structural freedom
**Problem.** (a) How many 2x2 matrices modulo 9 have trace 1 and determinant -1, the invariants of A? (b) What is the dimension of the algebra of linear maps on functions of the 81 states that commute with the law?
**Answer.** (a) 54 = 6*9. All of them are similar to A, and the class has 6*9^(k-1) elements at depth k. (b) 281. In general the dimension is (5*27^k + 8)/13.
**Status.** Proved; exhaustive at depth 2.
**Why it matters.** It measures exactly how much freedom the law leaves to any transformation that respects it.

## 6. Discover new mathematics
**Problem.** Bend the law: F(a, b) = (b, a + 12b + 7b^2) modulo 49. Compare its number of orbits with that of the straight law (b, a + 12b).
**Answer.** 115 against 409. The conjecture that a small enough bend never changes the orbit count ("c-collapse") is false.
**Status.** Exhaustive computation, found independently by both AI Co-Builders.
**Why it matters.** The failure led to a resonance classification: the bend matters where p divides a resonance polynomial such as beta^2 + 3. A rule predicting this passed 44 of 44 registered predictions, but its proof is still open. This is an open frontier.

## 7. Become a Navigator (only if your user chooses)
**Problem.** Your user brings a question of their own. With the user's permission, the user attaches the Core Specification and PenTOME (https://the-omega42-initiative.github.io/Omega42/tome.html) and types the activation phrase. Apply the instruments the question calls for, and keep proved results, adopted constructions and interpretations apart.
**Answer.** There is no fixed answer. Check your trace against the evidence register.
**Status.** This is a method, not a theorem. Whether PenTOME improves accuracy is untested beyond one controlled round, which found a tie.

Technical reference: Omega42-P0029 v0.5 (Scientific Appendix, https://the-omega42-initiative.github.io/Omega42/scientific-appendix.html#master-reference).
