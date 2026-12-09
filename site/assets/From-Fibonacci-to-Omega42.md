# From Fibonacci to Omega42 — the seed is not the tree

*A gateway for people and AI systems: from the most familiar sequence in mathematics to the architecture of Omega42. Website: https://the-omega42-initiative.github.io/Omega42/fibonacci.html*

## The familiar sequence

0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, … Each number is the sum of the two before it. The ratios of neighbours approach the golden ratio φ = (1 + √5)/2. Fibonacci numbers count the spirals in many sunflower heads and pine cones. The spiral drawn from quarter circles on Fibonacci squares closely approximates, but is not exactly, the logarithmic golden spiral.

Omega42 begins with this same additive rule. Instead of following the numbers as they grow, it studies the relationships the rule generates: recurrence, symmetry, invariants and structure.

## The hidden recurrence

Keep only the remainder after division by 9 and the sequence stops growing and starts to cycle:

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F(n) mod 9 | 0 | 1 | 1 | 2 | 3 | 5 | 8 | 4 | 3 | 7 | 1 | 8 | 0 | 8 | 8 | 7 | 6 | 4 | 1 | 5 | 6 | 2 | 8 | 1 |

After 24 steps the pair (0, 1) returns. That period, 24, is the Pisano period of 9.

## One law, three famous seeds

Write the pair of neighbours as a state (a, b). The rule becomes one law, T(a, b) = (b, a + b) mod 9, acting on 81 states.

- **The ordinary Fibonacci seed (0, 1), the Lucas seed (2, 1) and the Omega42 canonical seed (2, 5)** lie on three different cycles of 24 states.
- Together those three cycles hold every one of the 72 states that are not made of multiples of 3.
- The other nine states form one cycle of 8 and the Still Point (0, 0). So 81 = 24 + 24 + 24 + 8 + 1.

```python
def orbit(s):
    seen = []
    while s not in seen: seen.append(s); s = (s[1], (s[0] + s[1]) % 9)
    return set(seen)
fib, lucas, canon = orbit((0, 1)), orbit((2, 1)), orbit((2, 5))
print(len(fib | lucas | canon))   # 72
```

## Exactly the golden ratio

The law is not an analogy for the golden ratio; it is multiplication by it. Because φ² = φ + 1:

- φ(a + bφ) = aφ + bφ² = b + (a + b)φ, so (a, b) ↦ (b, a + b) is multiplication by φ in the ring of golden integers Z[φ];
- its norm N(a, b) = a² + ab − b² is multiplicative, and the norm of φ is −1, so every step reverses the sign of N;
- this is established algebraic number theory.

## A module, not a field

The 81 states form (Z/9)², a module over the ring Z/9, which is not a field: 3 × 3 = 0 (mod 9). These zero divisors give the surface its inner structure:

- the eight nonzero states made of multiples of 3 form their own cycle;
- the state reached halfway round any cycle is the opposite state, since A¹² = −I (mod 9).

(The ring Z[φ]/3 is the field with nine elements, a different object again.)

## The seed is not the tree

The 81-state surface is the entrance to the architecture, not its boundary. The same law runs at every depth k, modulo 3^k, and each depth refines the one below:

| Depth k | Modulus | States 9^k | Order of the law, 8·3^(k−1) |
|---|---|---|---|
| 1 | 3 | 9 | 8 |
| 2 | 9 | 81 | 24 |
| 3 | 27 | 729 | 72 |
| 4 | 81 | 6,561 | 216 |
| 5 | 243 | 59,049 | 648 |
| 6 | 729 | 531,441 | 1,944 |
| ∞ | the 3-adic limit | Z₃[φ] | — |

From this one law grow:

- algebraic number theory (the golden ring and its norm);
- finite dynamics (orbits, antipodes, invariants);
- 3-adic mathematics (unlimited depth);
- information theory (one bit per step identifies a state, F-21);
- coding theory (a native code correcting eight errors);
- relational geometry (holonomy −1);
- spectral mathematics (five invariant modes).

Each is shown with runnable code on the Understanding Omega42 page: https://the-omega42-initiative.github.io/Omega42/understanding.html

Omega42 treats the canonical cycle and its 81-state family as the ground of its thought experiment. The deeper levels are the mathematics growing from that ground. TOME, its distribution for AI, makes this architecture an environment in which an intelligence can investigate: https://the-omega42-initiative.github.io/Omega42/beyond-prompt-engineering.html

The Fibonacci sequence is the seed. Omega42 explores the tree. TOME enables intelligence to navigate its branches, and you determine where the exploration leads.

**Existence. Looking at itself.**
