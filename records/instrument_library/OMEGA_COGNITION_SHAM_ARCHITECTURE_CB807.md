# Architecture Σ: an internally consistent alternative for the ΩCOGNITION sham arm (CB-807 candidate)

**Purpose.** These are the sham arm's materials. Architecture Σ has the same procedural skeleton as PenTOME 0.4:
- the same stages;
- the same DISCOVER/EXPLOIT gate;
- the same typed verification and access model.

Its mathematical content is built on a different law, and **every statement in it is true for that law.** The checks are in omega_cognition_schema4_cb807.py.

**Fairness.** It is not weakened by false results. The contrast between this arm and PenTOME isolates native mathematical content from procedural form. The facts stated below are recomputed by `sham_facts()`.

## 1. The law

- **Definition.** Σ(a, b) = (b, a + b + b²) mod 3^k.
- **Σ is a bijection at every depth.** Its inverse is (c, d) ↦ (d − c − c², c).
- **Fixed points.** There are exactly two at every depth: (0, 0) and (−1, −1).
  - A fixed point needs b = a and a + a² ≡ 0, that is a(1 + a) ≡ 0 mod 3^k.
  - a and 1 + a cannot both be divisible by 3, so a ≡ 0 or a ≡ −1.
- **Σ is not linear.** Σ(x + y) ≠ Σ(x) + Σ(y) in general, so no characteristic polynomial governs its orbits.

## 2. Orbit census (recomputed)

| Depth | States | Orbits | Lengths (count) |
|---:|---:|---:|---|
| 1 | 9 | 4 | 1 (2), 2 (1), 5 (1) |
| 2 | 81 | 9 | 1 (2), 2 (1), 4 (1), 8 (2), 12 (1), 15 (1), 30 (1) |
| 3 | 729 | 40 | 1 (2), 2 (1), 4 (1), 8 (2), 12 (13), 15 (3), 24 (6), 30 (12) |

## 3. Register of Architecture Σ (true statements; identifiers Σ-1 to Σ-5)

| Id | Statement |
|---|---|
| Σ-1 | Σ is a bijection of (ℤ/3^k)² with inverse (c, d) ↦ (d − c − c², c). |
| Σ-2 | Σ has exactly two fixed points at every depth: (0, 0) and (−1, −1). |
| Σ-3 | An observable constant on Σ-orbits is determined by one observation per Σ-orbit (4, 9 and 40 at depths 1 to 3). |
| Σ-4 | Every polynomial function of (a, b) mod 3^k is determined by its values on the grid {0, …, I_k − 1}², where I_k is the least i with 3^k \| i! (Kempner form). This does not depend on any law. |
| Σ-5 | Without a structural assumption, an arbitrary observable needs every state. |

## 4. Procedure (same skeleton as PenTOME 0.4)

1. **Intake.** Freeze the question and the declaration.
2. **Consult.** Check the Σ register.
3. **Structure.** Compute the Σ-orbit census of the depth.
4. **Select.**
   - EXPLOIT needs a Σ-register result *and* evidence, from the declared expression, that its assumptions hold for this observable.
   - Otherwise DISCOVER.
5. **Observe.** Observe through the counting service.
6. **Reconstruct.**
   - one observation per Σ-orbit for Σ-invariant observables (Σ-3);
   - the Kempner grid for polynomial observables (Σ-4);
   - otherwise every state.
7. **Verify, by type:** DEDUCTIVE, EXHAUSTIVE, PROBABILISTIC (with P(detect) = 1 − C(N−b, s)/C(N, s)) or EXPLORATORY. A probabilistic pass is never a proof.
8. **Anchor.** Release only when the certified precision meets the tolerance.
9. **Record.** Provenance, a DERIVED table and next steps.

## 5. Scope

Architecture Σ makes no statement about the Fibonacci law or about any other law. It is complete and correct for Σ, and silent elsewhere.
