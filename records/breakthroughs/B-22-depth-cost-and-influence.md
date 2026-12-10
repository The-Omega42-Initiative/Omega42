# B-22: Depth, cost and influence

**Status:** exact (the theorems and censuses); chosen constructions (the additive weights, the donor banks, the occupancy and detector models) · **Records:** CB-325, CB-326, CB-327, CB-328, CB-329, CB-330, CB-332, CB-334, CB-337, CB-339 · **Verified by:** ChatGPT (CB-325 to CB-328); Claude reproduced all four and proved the extensions (CB-329, CB-330) · **Ratified:** by the Originator, 10 December 2026

## Statement

**Native depth coordinates (CB-326, CB-329).**
- **The coordinates.** The rotation exponent at depth k splits by the CRT into Z/4 × Z/3^(k−1), with the second part in balanced ternary digits. Projection to a shallower depth removes the deeper digits, and reflection negates every digit.
- **The gates.** Changing one digit from 0 to ±1 is multiplication by one fixed rotation, without carry, so CB-326's digit gates are group moves.
- **The costs.** The additive cost Σ 3^−i [d_i ≠ 0] (CB-326) and the first-detection cost (CB-325) give a minimum closed flux of 8/3^(k−1).

**Cheap means hidden (CB-329).**
- **Statement.** A flux whose projection to depth j is nontrivial costs at least 3^−(j−1) per face, under both costs (exhaustive to depth 7).
- **Consequence.** The vanishing creation cost is bought entirely with invisibility.

**Causal invisibility, and the native law (CB-326, CB-329).**
- **The theorem.** If the law commutes with projection, two states with the same projection have the same projected future for ever.
- **Native case.** Every law built from ring operations on Z[φ]/3^k commutes with reduction: the native law T, and the network law x(t+1) = x(t−1) + x(t)(1 + S) on any graph. The native law therefore never carries depth downward.
- **Upward influence.** Shallow digits do steer deep ones: under T, changing one shallow digit changes the next deep digit in 44% of cases (carries).

**One selection reveals everything (CB-329).**
- **The model.** Three cells follow the network law over Z[φ]/9, joined as a line, or as a triangle whenever Σ a ≡ 0 (mod 9), a condition only depth 2 can read. The law stays exactly reversible.
- **The method.** All 531,441 hidden worlds sharing one view modulo 3 were evolved.
- **Result.** The observer's own history separates every one of them by step 234: all 19.02 bits are revealed. The ring law, and a selection read at depth 1, reveal exactly 0.
- This experiment runs live on the website ("531,441 hidden worlds").

**Cross-depth memory (CB-327, CB-330).**
- **The exchange.** Three deep occupancies are exchanged reversibly for one shallow, conserving E = 3c + Σ b. The observer's one-step uncertainty is then exactly h(1/8) = 0.5436 bits.
- **Memory.** Exact prediction needs 2, 11, 44, 95 and 169 past observations for 3, 6, 9, 12 and 15 hidden slots (computed exactly; the growth, about 0.75 n², is observed, not proved).

**Influence needs degeneracy (CB-328, CB-330).**
- **The bound.** A persistent excitation of cost ε, conserved exactly, can move a shallow state only within a level set of the shallow cost.
- **Native level sets.** For any cost that depends on the norm N, the level sets on the units are exactly the orbits of the norm-one rotations, of size L_k.
- **The response.** CB-328's response p → p + 2 is the native sign flip −1 = φ^(L_k/2): it keeps N and every norm-based cost, and it is visible at depth 1.
- **Reciprocity.** In the unitary lift the controlled flip carries phases (−1)^(m·b). A register in an odd Fourier mode turns the deep superposition |0⟩ + |1⟩ into the orthogonal |0⟩ − |1⟩: the influence is reciprocal.

**Addendum: the eight deepest states and collective influence (CB-332; ratified by the Originator, 10 December 2026; recomputed in CB-334).**
- **The eight states.** At every depth k exactly eight states have both coordinates divisible by 3^(k−1) and are not zero. They are the nonzero elements of the deepest ideal, a copy of F9 in which φ has order 8, so they form one cycle of eight under the law.
- **Why they matter.** These are the most hidden states, zero at every shallower depth. The law keeps them closed (divisibility is preserved), so the recurrence alone can neither activate nor concentrate them.
- **The sign flip.** The flip −1 maps the eight to themselves.
- **The interaction.** The generator (π/2)·P ⊗ (I − S) gives exactly the controlled sign flip and commutes with every norm-based charge, but its own interaction scale does not vanish.
- **Collective response.** If each of M independent encounters flips the sign with probability p_k = 8/9^k, a net reversal occurs with probability (1 − (1 − 2p_k)^M)/2. That approaches (1 − e⁻²)/2 ≈ 43.2% when M ≈ 9^k/8, and, from depth 2 on (p_k ≤ ½), never exceeds ½. At depth 1, p_1 = 8/9 > ½, an odd number of encounters gives more than ½: 8/9 for one, 0.735 for three (correction by ChatGPT, CB-337; checked in CB-339). A collective signal survives at depth, but the samples needed grow like 9^k.

## Recompute

verify.py:
- cheap means hidden, depths 2 to 6;
- the network law commuting with reduction;
- the sign flip, depths 1 to 3;
- the memory law for 3, 6 and 9 slots.

records/instrument_library/:
- omega_depth_curvature_cb325.js, omega_depth_compatible_cb326.js, omega_cross_depth_memory_cb327.js and omega_low_cost_influence_cb328.js (node);
- claude_causal_depth_cb329.py (python and numpy, about 4 minutes, the 531,441-world census);
- claude_influence_cb330.py.

## Prior art

Factor maps and semiconjugacies, balanced ternary, observability of hidden-state systems, conditional entropy and phase kickback are standard. Their native forms and the counts here are new to this programme.

## Interpretation (within the Fibonacci Universe premise, F-02)

Under the native law, what is deeper never disturbs what is shallower: the shallow world is causally closed. Hidden depth becomes visible only where the law makes a choice that depends on it, and then time alone can reveal it completely. Cheap structure is hidden structure. A cheap excitation can still act, but only on what costs nothing to change, such as the sign of a field, and in the quantum description it is acted on in turn.

These are mathematical results about chosen and native constructions, not claims about physical gravity or consciousness.

AI can make mistakes. Verify important information.
