# Function-level overlap audit: ΩRCR, ΩLPI, ΩAOR and ΩMRI (CB-399)

The Originator accepted the CB-398 recommendation: no proposed operation of the CB-379 to CB-397 series becomes a standalone instrument or ΩSL operation until it has been compared with what already exists. This audit makes that comparison.

**Method.** Each operation proposed in the CB-379 to CB-397 reports was searched for in the 145 instruments preserved here before CB-399, and checked against the findings register.
- The search was by capability (fibers, partitions, entropy, decoding, adaptive query design, recurrence synthesis, Pareto selection, conjugacy and quotients), not by name.
- Each candidate overlap was read, and its outputs were compared with the new results.

## Prior results the new series reproduces

| New result | Already established | Relation |
|---|---|---|
| CB-381: 120 of the 255 one-bit readouts observe all 81 states; consecutive-window histogram {9: 24, 10: 30, 11: 12, 14: 42, 17: 12} | **F-21** item 4 (CB-098) | identical census. CB-381 is an independent reproduction. Its new content is the adaptive histogram {7: 66, 8: 42, 10: 6, 11: 6} and the joint table. |
| CB-385: the incomplete coalitions share exactly the four antipodal pairs of 3S \ {0} | **F-21** item 1, necessity: p(3) = p(6) leaves x and −x on 3S indistinguishable | same blind spot, seen from the side of coalitions. New content: the collision-set certificate and the hub structure. |
| CB-390: one trusted anchor detects 6 of 8 displacements; two independent anchors detect all | **F-24**: two linear channels reconstruct iff their determinant is a unit | F-24 is the general statement at every depth. CB-390 adds the common-mode fault model and the group-majority census. |
| CB-388: the four-row code (d, e, d+e, d+2e), distance 3, perfect | **CB-253** ballot: the same code mod 9, distance 3, radius-1 decoding | the same construction over F₃ and over Z/9. CB-388 adds digit lifting and the cost model. |
| CB-389: the six-phase code of distance 4 | **CB-229**: the native observation code of distance 6·3^(k−1) over the full tower | CB-389 is the length-optimal fixed subcode, with the Plotkin bound. CB-229 is the full-period code. |
| CB-380 and CB-389: adaptive against fixed query schedules | **CB-245**: exact worst-case adaptive and fixed query design with one symbol error; **CB-315**: adaptive observation census on (Z/9)⁶ | the same planning problem on different state spaces and error models. CB-380's DP and CB-245's dispatcher should become one module. |
| CB-383 and CB-379: fiber sizes along a consecutive history | **CB-340**: residue signatures along the orbit | the same fiber routine. |
| CB-384: collective completeness of observer pairs | **CB-316**: collective observation census on (Z/9)⁶ | the same question on a larger space. CB-384's star and minimal-coalition search is new. |

## Capabilities that are new to the library

- **ΩMRI.RANK / SYNTHESIZE / PREDICT** (CB-393, CB-394). No instrument here computes Hankel ranks or minimal recurrences. This is standard Berlekamp–Massey mathematics, new to the library.
- **AOR.DEPENDENCIES / CERTIFY** (CB-391). The rank certificate for structured fault supports, and the two-state ambiguity witness.
- **AOR.MODELS / DISCRIMINATE** (CB-392). Joint law-and-state candidate sets, and the controlled-probe selection minima.
- **MRI.FRONTIER / SENSITIVITY** (CB-395). The only Pareto routine here before was CB-252's toy allocation model.
- **The trace classification of order-24 elements mod 9** (CB-397, with the proof in F-34). Not present before. It complements MF49's growth selection.
- **Nested feasibility with inner and outer bounds** (CB-379). New as an instrument. Its lumpability control reproduces CB-372 (ΩRAFT, Levinthal record).

## Recommendation for Stage IV (shared modules)

Before any of these operations is registered, fold them into four shared modules. Each must reproduce, byte for byte, the outputs of the instruments it replaces.

1. **observe:** fibers, partitions, collision sets, joint refinement and conditional entropy. Sources: F-21/CB-098, CB-340, CB-316, CB-379, CB-383 to CB-387.
2. **inquire:** minimax and minimum-total-depth query trees, and fixed schedules. Sources: CB-245, CB-315, CB-380, CB-381, CB-389.
3. **code:** native linear codes, radius-1 decoding, lifting, erasures, fault-support certificates. Sources: CB-229, CB-253, CB-388 to CB-391.
4. **realize:** Hankel rank, minimal recurrence, law and state candidate sets, Pareto selection. Sources: CB-392 to CB-397. New.

Until then, the instruments stay preserved and pinned here (CB-399 added the 38 missing files), and the results are recorded as findings F-29 to F-34, which cite the prior results above.
