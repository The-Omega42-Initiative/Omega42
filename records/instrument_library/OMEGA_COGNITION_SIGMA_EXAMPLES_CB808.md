# Architecture Sigma: worked examples (CB-808)

Worked examples for Architecture Sigma, every number computed by omega_cognition_readiness_cb808.py.

## 1. A Sigma orbit at depth 2

Starting from (1, 0) at depth 2 (mod 9), Sigma visits 30 states: (1, 0), (0, 1), (1, 2), (2, 7), (7, 4), (4, 0), (0, 4), (4, 2), (2, 1), (1, 4), (4, 3), (3, 7) ....

## 2. Running Sigma backwards

The inverse (c, d) -> (d - c - c^2, c) undoes Sigma: from (3, 5) mod 27, Sigma gives (5, 6) and the inverse returns (3, 5).

## 3. The Sigma census at depth 4

Modulo 81 Sigma has 169 orbits; the five most frequent lengths are 12 (40), 30 (36), 90 (27), 36 (27), 72 (18).

## 4. Sigma is not linear

Sigma((1, 1) + (1, 1)) = (2, 8), but Sigma(1, 1) + Sigma(1, 1) = (2, 6) (mod 27), so no characteristic polynomial governs Sigma orbits.

## 5. Example 1: a Sigma orbit mod 9

From (6, 1), Sigma returns after 15 steps; the first states are (6, 1), (1, 8), (8, 1), (1, 1), (1, 3), (3, 4), (4, 5), (5, 7). An observable constant on this orbit is fixed by one observation of it (Sigma-3).

## 6. Example 2: a Sigma orbit mod 27

From (6, 19), Sigma returns after 15 steps; the first states are (6, 19), (19, 8), (8, 10), (10, 10), (10, 12), (12, 4), (4, 5), (5, 7). An observable constant on this orbit is fixed by one observation of it (Sigma-3).

## 7. Example 3: a Sigma orbit mod 9

From (5, 6), Sigma returns after 4 steps; the first states are (5, 6), (6, 2), (2, 3), (3, 5). An observable constant on this orbit is fixed by one observation of it (Sigma-3).

## 8. Example 4: a Sigma orbit mod 27

From (13, 20), Sigma returns after 30 steps; the first states are (13, 20), (20, 1), (1, 22), (22, 21), (21, 25), (25, 23), (23, 10), (10, 25). An observable constant on this orbit is fixed by one observation of it (Sigma-3).

## 9. Example 5: a Sigma orbit mod 9

From (5, 1), Sigma returns after 30 steps; the first states are (5, 1), (1, 7), (7, 3), (3, 1), (1, 5), (5, 4), (4, 7), (7, 6). An observable constant on this orbit is fixed by one observation of it (Sigma-3).

## 10. Example 6: a Sigma orbit mod 27

From (4, 3), Sigma returns after 30 steps; the first states are (4, 3), (3, 16), (16, 5), (5, 19), (19, 7), (7, 21), (21, 10), (10, 23). An observable constant on this orbit is fixed by one observation of it (Sigma-3).

## 11. Example 7: a Sigma orbit mod 9

From (2, 0), Sigma returns after 12 steps; the first states are (2, 0), (0, 2), (2, 6), (6, 8), (8, 6), (6, 5), (5, 0), (0, 5). An observable constant on this orbit is fixed by one observation of it (Sigma-3).

## 12. Example 8: a Sigma orbit mod 27

From (1, 11), Sigma returns after 30 steps; the first states are (1, 11), (11, 25), (25, 13), (13, 18), (18, 4), (4, 11), (11, 1), (1, 13). An observable constant on this orbit is fixed by one observation of it (Sigma-3).

## 13. Example 9: a Sigma orbit mod 9

From (3, 0), Sigma returns after 8 steps; the first states are (3, 0), (0, 3), (3, 3), (3, 6), (6, 0), (0, 6), (6, 6), (6, 3). An observable constant on this orbit is fixed by one observation of it (Sigma-3).

## 14. Example 10: a Sigma orbit mod 27

From (14, 20), Sigma returns after 24 steps; the first states are (14, 20), (20, 2), (2, 26), (26, 2), (2, 5), (5, 5), (5, 8), (8, 23). An observable constant on this orbit is fixed by one observation of it (Sigma-3).

## 15. Example 11: a Sigma orbit mod 9

From (7, 6), Sigma returns after 30 steps; the first states are (7, 6), (6, 4), (4, 8), (8, 4), (4, 1), (1, 6), (6, 7), (7, 8). An observable constant on this orbit is fixed by one observation of it (Sigma-3).
