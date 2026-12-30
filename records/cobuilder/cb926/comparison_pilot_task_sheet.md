# Pilot task sheet (ten tasks)

**Task 1.** A sequence x(0..9) obeys x(n+2) = p·x(n+1) + q·x(n) mod 9 for unknown integers p, q. Observed terms (index: value): {0: 2, 1: 7, 2: 0, 4: 4, 5: 2, 7: 5, 8: 8, 9: 7}. Terms [3, 6] are missing. Give the missing terms and x(11), or say that the data do not determine them.

**Task 2.** A sequence x(0..9) obeys x(n+2) = p·x(n+1) + q·x(n) mod 9 for unknown integers p, q. Observed terms (index: value): {0: 5, 1: 8, 2: 0, 3: 5, 4: 1, 7: 4, 8: 2, 9: 2}. Terms [5, 6] are missing. Give the missing terms and x(11), or say that the data do not determine them.

**Task 3.** A sequence obeys x(n+2) = p·x(n+1) + q·x(n) mod 9 for unknown p, q. Observed: x(0) = 5, x(1) = 6, x(2) = 5. What is x(7)? If it is not determined, say so and give how many different values of x(7) are possible.

**Task 4.** A sequence obeys x(n+2) = p·x(n+1) + q·x(n) mod 9 for unknown p, q. Observed: x(0) = 6, x(1) = 5, x(2) = 8. What is x(7)? If it is not determined, say so and give how many different values of x(7) are possible.

**Task 5.** Assume f(a, b) = p·b + q·a + r·a·b mod 9. Observations f(a, b) at (a, b): {'(0, 1)': 3, '(1, 0)': 0, '(1, 1)': 3, '(1, 2)': 6, '(2, 1)': 3, '(2, 2)': 6}. At most one observation may be wrong. Is the model consistent with the data under that assumption? If yes give (p, q, r); if not, say the model is inadequate.

**Task 6.** Assume f(a, b) = p·b + q·a + r·a·b mod 9. Observations f(a, b) at (a, b): {'(0, 1)': 1, '(1, 0)': 2, '(1, 1)': 0, '(1, 2)': 7, '(2, 1)': 2, '(2, 2)': 6}. At most one observation may be wrong. Is the model consistent with the data under that assumption? If yes give (p, q, r); if not, say the model is inadequate.

**Task 7.** Model f(a, b) = p·b + q·a + r·a·b mod 3, with candidate observation points the 8 nonzero points of {0,1,2}^2. What is the smallest number of observation points that determines (p, q, r) even if any one observation is wrong? How many such smallest designs are there?

**Task 8.** Model f(a, b) = p·b + q·a + r·a·b + s·a^2 mod 3 on the 8 nonzero points of {0,1,2}^2. Using all 8 points, what is the minimum Hamming distance between the observation vectors of two different models (p, q, r, s)? How many errors can be corrected?

**Task 9.** Points in the plane (shuffled, small measurement noise): [(0.696, -0.68), (-0.32, 0.969), (0.57, 0.846), (-0.875, -0.51), (-0.116, -0.978), (0.962, 0.082), (-0.912, 0.374)]. What is the order of their rotational symmetry about the centroid, and what is the smallest cyclotomic field Q(zeta_m) whose ring of integers can represent the exact configuration (give m)?

**Task 10.** Points in the plane (shuffled, small measurement noise): [(-1.017, -0.151), (0.696, 0.686), (0.886, -0.458), (-0.44, 0.875), (-0.157, -0.988), (0.181, 0.977), (0.486, -0.893), (-0.902, 0.446), (-0.71, -0.714), (0.979, 0.13)]. What is the order of their rotational symmetry about the centroid, and what is the smallest cyclotomic field Q(zeta_m) whose ring of integers can represent the exact configuration (give m)?
