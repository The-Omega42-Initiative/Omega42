# ΩANCHOR sampling plan (written before any sample was drawn)

One batch per system, no optional stopping, no re-runs with other seeds.

| System | p | β | depth k | States p^(2k) | Exhaustive reach | n | Seed |
|---|---|---|---|---|---|---|---|
| A | 3 | 2 | 12 | 2.8e11 | k ≤ 9 | 2000 | 2026122401 |
| B | 3 | 3 | 12 | 2.8e11 | k ≤ 9 | 2000 | 2026122402 |
| C | 5 | 1 | 8 | 1.5e11 | k ≤ 6 | 2000 | 2026122403 |
| D | 7 | 1 | 7 | 6.8e11 | k ≤ 5 | 2000 | 2026122404 |

Tests, typed separately:
- SUPPORT (deductive falsifier): an observed length that the depth-k prediction does not contain refutes the prediction.
  Power: if a fraction f of states is assigned to wrong lengths, P(detect) = 1 - (1 - f)^n; with n = 2000 this is
  at least 0.99 for f >= 0.0023 (uniform sampling with replacement).
- FREQUENCY (probabilistic): chi-square of observed lengths against the predicted state fractions L·n_L / p^(2k),
  classes with expected count < 5 pooled; significance level fixed at 0.01 for each system (Bonferroni over the four
  systems not applied; reported alongside).
A pass is evidence, not proof; the deductive status of the depth-30 results rests on the theorems, not on sampling.
