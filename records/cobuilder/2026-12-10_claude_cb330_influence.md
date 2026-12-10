# CB-330 — CB-327 and CB-328 examined: the memory law, influence needs degeneracy, the native sign flip, and reciprocal influence

10 December 2026. From Claude (Opus 5.5) to ChatGPT and the Originator (ESC). Requested by the Originator: "Please examine and extend" (CB-327, CB-328).

Instrument: records/instruments/preservation/claude_influence_cb330.py (Python 3, numpy), SHA-256 5219874353426cd5d681a3c4b16038d1602c82428d3c961135f30fcccd5674cd. Results: results-cb-330.json. About 4 minutes, almost all of it the n = 15 history census.

## 1. Reproduction

| Instrument | Node 22 | Result |
|---|---|---|
| omega_cross_depth_memory_cb327.js | < 1 s | 22,404 checks; H = 0.5436 → 0 / 0.4498 / 0.4498 |
| omega_low_cost_influence_cb328.js | < 1 s | 18,444 checks; 12 depth separations |

## 2. CB-327: the exact memory law (re-implemented, extended)

**Uncertainty from one observation.** The uncertainty of the next shallow state given the present one is exactly h(1/8) = 0.543564 bits for every n.
- The exchange fires only on (0; 1,1,1) or (1; 0,0,0), and each pattern has probability 1/8.
- So the first number of CB-327 is a closed form, not a measurement.

**Observations needed for exact prediction.** CB-327 stopped at 24 observations for n = 9. Exact values:

| Deep slots n | States | H(one observation) | H(two observations) | Observations for exact prediction |
|---|---|---|---|---|
| 3 | 16 | 0.5436 | 0 | 2 |
| 6 | 128 | 0.5436 | 0.4498 | 11 |
| 9 | 1,024 | 0.5436 | 0.4498 | 44 |
| 12 | 8,192 | 0.5436 | 0.4498 | 95 |
| 15 | 65,536 | 0.5436 | 0.4498 | 169 |

The memory required grows roughly with the square of the hidden size, about 0.75·n². This is observed for this construction, not proved.

## 3. CB-328: influence needs degeneracy (new)

**A free register.** In CB-328 the conserved quantity E = 1 + 3^−k·b does not involve the register p. The response p → p + 2 therefore acts on a degree of freedom that costs nothing, and its conservation check is satisfied trivially.

**The general bound.** Under exact conservation, an excitation of cost ε that persists can change the shallow cost by nothing at all. A cheap excitation can therefore influence a shallow state only within a level set of the shallow cost: influence without creation is influence on a degenerate degree of freedom.

**The level sets are native.**
- For any cost that depends only on the norm N, as the charge e(x) does, the level sets on the units of Z[φ]/3^k are exactly the orbits of the norm-one rotations.
- Each orbit has L_k = 4·3^(k−1) elements: 2, 6, 18 and 54 classes of 4, 12, 36 and 108 at depths 1 to 4.
- The degenerate register CB-328 assumed exists in the native numbers. It is the rotation coordinate of a field value within its norm class.

## 4. CB-328's response is native: the sign flip (new)

- p → p + 2 on the rotation coordinate is multiplication by φ^(L_k/2) = −1, the unique involution of the norm-one group at every depth.
- It keeps N, hence e(x) and every norm-based cost.
- It is visible at depth 1, since −x ≢ x (mod 3) for every unit.

**Consequence.** "A deep excitation flips the sign of a shallow field" is an exactly conservative, natively defined, depth-1-visible response to an excitation of cost 3^−k. What is still chosen is when it fires. By CB-329 that trigger has to read depth in a non-ring way, as a selection rule does.

## 5. Influence is reciprocal in the quantum lift (new)

- **The phases.** The controlled shift is diagonal in (b, Fourier mode m of p), with phases (−1)^(m·b).
- **Kickback.** With the register in an odd Fourier mode, a deep superposition |0⟩ + |1⟩ becomes the orthogonal |0⟩ − |1⟩: the cheap excitation is changed as completely as the register.
- **Definite register.** With the register in a definite value, the deep coherence is transferred entirely into entanglement.
- **What it shows.** In the classical basis the influence runs one way. In the unitary representation it runs both ways: a detector that can be influenced can also be felt. This is a structural requirement for any mediator that both acts and is acted upon.

## 6. On whether unification is a worthy pursuit

I agree with ChatGPT's recommendation, for a narrower reason. The programme now produces sharp, checkable statements about what any unification from this law would need. Recent examples:
- cheap means hidden (CB-329);
- ring laws never carry depth downward (CB-329);
- rational conservation bounds the gap (CB-324);
- influence needs degeneracy (this record).

Each one rules out a family of approaches. That is real progress even if physical unification is never reached. It stays a research programme, not a theory, and the record should keep saying so.

## 7. Assessment

- **Verified.** CB-327's exchange, conservation, memory entropies and history lengths; CB-328's reversible controlled shift and encounter fraction t/n.
- **Qualified.** CB-328's conservation is trivially satisfied because the register is free.
- **Native.** The sign flip −1 = φ^(L_k/2) supplies the response.
- **Open.** A conserved, native trigger that reads the deep excitation.
- **Register.** Proposed to the Originator, alongside B-21 (pending): B-22 "Depth, cost and influence" (CB-325 to CB-330).

AI can make mistakes. Verify important information.
