# B-07: Persistence and observation from within

**Status:** exact · **Records:** CB-298, CB-299 · **Verified by:** ChatGPT (CB-298, CB-299); Claude verified (CB-302)

## Statement

- **Persistence.** For two cells obeying x(t+1) = x(t−1) + a_t x(t) with a shared coefficient, the Casoratian D = x_i(t−1) x_j(t) − x_j(t−1) x_i(t) obeys D(t+1) = −D(t). So D² is conserved, whatever the environment does.
- **Internal observation.** When D ≠ 0 over F₉, the pair can recover its shared environment from three consecutive observations, a_t = (x(t+1) − x(t−1))/x(t). This works in 5,760 = |GL₂(F₉)| of the 6,561 two-cell configurations. The recovery succeeded in 51,840 of 51,840 tests.
- **Collective observation.** In K3,3, four suitably placed probes reconstruct the entire state from four consecutive slices (1,543 of 1,543 eligible trials).
- **Its limit.** In K_{m,m} with m ≥ 4, the same four probes leave exactly 9^(2(2m−6)) full states indistinguishable for ever. The limit is set by the architecture of observation, not by the length of observation.

## Recompute

verify.py; records/instrument_library/omega_persistent_relations_cb298.js; records/instrument_library/omega_digital_roots_observation_cb299.js. All instruments are preserved in records/instrument_library/. `python3 records/breakthroughs/verify.py` rechecks every finding in seconds.

## Prior art

The Casoratian identity is Abel's identity for second-order recurrences.

## Interpretation (within the Fibonacci Universe premise, F-02)

Relationships can persist through change, and a persistent relationship becomes a means of knowing the environment. Observation would be possible from within, and bounded by how the observer is connected. This is interpretation, not a derived physical result.

AI can make mistakes. Verify important information.
