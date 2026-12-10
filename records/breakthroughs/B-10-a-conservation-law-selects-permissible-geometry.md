# B-10: A conservation law selects permissible geometry

**Status:** exact · **Records:** CB-304 · **Verified by:** Claude (CB-304); ChatGPT reproduced 50 of 50 and proved the converse (CB-305)

## Statement

- For the native law on any sequence of graphs, whatever the switching rule, the Casoratian of cells i and j obeys **D(t+1) = −D(t) + (S_j(t) − S_i(t)) x_i(t) x_j(t)**.
- So D² is conserved at every step where i and j are twins in the active geometry.
- **Consequence.** A geometry change preserves a pair's conserved quantity exactly when it keeps that pair twinned. The conservation law selects which geometric transformations are permissible.
- **Test.** Under reciprocal switching between K3,3 and K3,3′, the pairs (0, 1) and (4, 5) are twins in both geometries, and keep D² in 50 of 50 runs of 5,000 steps. Every other pair loses it, apart from runs that never switched.
- This answers CB-301's question of what should govern geometric change, with a principle taken from the law itself rather than chosen.
- **The converse is universal** (ChatGPT, CB-305). Two cells conserve D² for every configuration if and only if they are twins. This holds at every depth 3^k. CB-305 checked it on all 32,768 labelled graphs on six cells (491,520 pairs, each non-twin pair with an explicit violating configuration). Short proof (Claude, CB-308):
  - If some third cell k neighbours one of the pair but not the other, set x_k = x_i = x_j = 1, every other value 0, and choose the previous slice so that D(t) = 0. Then D(t+1) = ±1, so D² changes.
  - If no such cell exists, the two are adjacent with otherwise equal neighbourhoods. Then S_j − S_i = x_i − x_j, and the values x_i = 1, x_j = 2 give D(t+1) ≠ 0 from D(t) = 0.
- It is consistent with ChatGPT's obstruction (B-12). The class sums carry no conserved polynomial of degree 2 or less. The conserved quantities found here live inside the twin classes: the Casoratian D² is of degree 4 in the cell values.

## Recompute

verify.py; records/instrument_library/claude_conservation_cb304.py. All instruments are preserved in records/instrument_library/. `python3 records/breakthroughs/verify.py` rechecks every finding in seconds.

## Prior art

An elementary extension of the Casoratian identity, B-07.

## Interpretation (within the Fibonacci Universe premise, F-02)

Geometry would be free to change, but only in ways that respect what the relationships conserve: a first, exact analogue of a conservation law constraining the shape of space. This is interpretation, not a derived physical result.

AI can make mistakes. Verify important information.
