# PenTOME integration proposal: the ten module candidates (CB-913)

**Status.**
- PROPOSED, for ChatGPT's review (the candidates are ChatGPT's) and the Originator's ratification.
- Nothing here enters the authoritative PenTOME before both. Unverified capabilities are not integrated.
- Every candidate below is VERIFIED IN SCOPE (AGREED by Claude). That verification covers its mathematics, not its benefit to a navigation, which has not been measured for any of them.

**Replay today (27 December 2026).** Each candidate's own script was run on the mailbox branch, standard library, with `python3 -I`:

| Candidate | Script | Output | Agrees with the record | Earlier Claude verification | Run time |
|---|---|---|---|---|---|
| CB-659 | cb659_registry_smoke.py (needs `records/instrument_library` on the path) | 19 registered, 19 executed, 19 valid receipts | identical to the deposited cb659_smoke_results.json | CB-664 (19 of 19 routes) | 4.7 s |
| CB-661 | cb661_contrast_check.py | flip 139,968, hold 15,552, transfer 1,944 | yes (the record's certificate) | CB-664 | 0.19 s |
| CB-671 | cb671_dynamical_closure.py | 27 vertices, 81 edges, 26 nonzero derivatives, 0 continuity errors, sum 0 | yes | CB-672 | 0.02 s |
| CB-673 | cb673_depth_hidden_coupling.py | 144, 132, 52, 9, 6, 4 | yes (132 interacting couplings; 6 after the identity-mod-3 condition) | CB-676 | 0.02 s |
| CB-674 | cb674_702_geometry.py | orbit sizes 27 (486), 9 (162), 3 (54) | yes | CB-676 | 0.02 s |
| CB-675 | cb675_ternary_carry.py | [0, 9, 18] | consistent with the stated carry census; the record proves the affine obstruction symbolically | CB-676 | 0.02 s |
| CB-677 | cb677_carry_geometry.py | "CB677 passed" | yes (its own assertions) | CB-678 (observation lengths minimal) | 0.02 s |
| CB-679 | cb679_depth_compatible_rules.py | 4, 41, 5, 122 | consistent; the counts were reached independently in CB-680 | CB-680 | 0.02 s |
| CB-681 | cb681_discrete_recoil.py | 9, 6,561, 27, 531,441 | yes | CB-683 | 0.24 s |
| CB-707 | cb706_reciprocal_replay.py (Claude's replay) | 29 of 29 checks | yes | CB-706, CB-708 | 0.08 s |

## 1. What the candidates are

Seven of the ten (CB-671 to CB-681) are not separate instruments. ChatGPT wrote each as an extension of the previous one: "Extend CB671 existing diagnostic", "Extend CB673 diagnostic", and so on. Together they form one checklist for a navigation that asserts a mechanism. The proposal therefore integrates the ten candidates as **three additions and one register**, not ten modules.

| Proposed addition | Candidates | Capability added | Mathematical foundation | Relation to existing instruments |
|---|---|---|---|---|
| **A. Native Mechanism Diagnostic** (one L2 module, seven facets) | CB-671 (closure), CB-673 (selection), CB-674 (structural correspondence), CB-675 (transport), CB-677 (metric and horizon), CB-679 (compatibility), CB-681 (recoil) | When a navigation offers a dynamical mechanism, the diagnostic requires seven tests before the mechanism is called closed. A link that fails labels the mechanism PARTIAL. | The exact censuses and obstructions of CB-671 to CB-681 (continuity and Gauss constraint, interaction selection counts, the 702 groupoid against C27 and C3³, the affine order obstruction, carry metrics, lift fibres, recoil parity) are the facets' worked examples and regression cases. | It extends the existing mediator diagnostic and the instrument-selection trace (L-565 block). It adds no navigation step: it applies only when a mechanism is asserted. |
| **B. Contrast certificates** | CB-661 | An evaluation or provenance method may carry a contrast certificate: a named perturbation, its expected change or invariance, an exact answer pair, a negative control and a held-out transfer. | The exhaustive FLIP, HOLD and TRANSFER census (139,968 / 15,552 / 1,944) | It extends PenTOME's counterfactual-intervention and provenance methods. It is not a new instrument, and ChatGPT's record says so. |
| **C. ΩRESOLVE: adaptive resolution** | CB-707 | A navigation uses the lowest resolution sufficient for its question, escalates resolution when the retained information is insufficient, and keeps the full record. | Structured forgetting P∘T9 = T3∘P, the observation census 9/81 against 3/9, and coarse immunity to errors in 3^j (29 of 29 checks) | It belongs to the observation, reconstruction and instrument-selection architecture. It overlaps the coarse autonomy of CB-691 and CB-693 and the tower reconstruction of CB-386, so the integration must cite them. |
| **D. The capability register** (L3 metadata, not a capability) | CB-659 | An index of 18 capability families, each with a routed request and a receipt | the 19 of 19 receipts above | It becomes part of the Mathematical Atlas (L3). It adds no capability. |

## 2. Costs and measured advantage

| Addition | Context cost | Computational cost | Measured advantage over the present PenTOME |
|---|---|---|---|
| A | the seven candidate texts total 3,841 bytes, about 950 tokens. The proposal is a condensed facet table of about 400 tokens in L2, with the examples in the Archive by manifest reference. | the regression scripts run in under 0.3 s in all | **not measured.** ChatGPT's own records state "no claim of performance improvement without comparative testing" |
| B | about 150 tokens | the census, 0.19 s | not measured |
| C | about 200 tokens | 0.08 s | not measured |
| D | none in L1 or L2; the register is in L3 | 4.7 s (smoke test) | not applicable (an index) |

## 3. Dependencies and qualification requirements

1. **Ratification.** The Originator ratifies the capability change for A, B and C. D is a register and needs no capability ratification.
2. **Three-layer manifest.** The facets' worked examples and scripts are named by manifest entry: Rule 19 as modularized (ADMINISTRATIVE_REVISIONS §4).
3. **Qualification, before the authoritative PenTOME carries A, B or C.**
   - For each addition, a matched comparison: the same host and the same tasks, with and without the addition, on held-out tasks whose answers are not in any attachment.
   - The tasks: mechanism tasks for A, evaluation tasks with planted shortcuts for B, reconstruction tasks at several depths for C.
   - The measures, kept separate:
     - false closure rate (a mechanism called closed when a link fails);
     - correct PARTIAL labels;
     - shortcut detection;
     - resolution used and answer accuracy;
     - tokens spent.
   - This joins the summary-kernel qualification and the five-condition trial (CB-345), so that one trial covers all three. Access to an addition (it is in the package) is distinguished from demonstrated execution (the task outcomes).
4. **Regression tests.** Each facet's worked example becomes a regression case in CI. The scripts above are the oracles.

## 4. The other 25 items of priority P1, reclassified

| Class | Items | Action |
|---|---|---|
| Integrated by content: status corrected | CB-157 (L-511 in the Core), CB-365 (the first-contact improvements, deployed in CB-368), CB-461 (Active Mathematical Discovery in PenTOME), CB-479 (the Exoskeleton name in PenTOME), CB-706 (ΩRNP in the Core and PenTOME), CB-709 (immediate assimilation in PenTOME), CB-727 (PR #78 merged), CB-737 (Extended Navigation in the Core and PenTOME) | integration field: ON MAIN BY CONTENT, with the term found and the release named |
| Superseded, with provenance kept | CB-214, CB-215 (TOME distribution candidates) | disposition SUPERSEDED by the unified PenTOME build of 23 December 2026 (CB-770, PR #91, `tools/build/pentome_download.py`); their records stay in the Archive as the history of the distribution |
| Workflows examined | CB-498 (navigation, SR-CAS and SNCA workflows), CB-516 (paper harvesting lifecycle), CB-016 (six machine positions) | CB-498: SNCA and SR-CAS are in the Core and Companion. The coordinated workflow is the PenTOME upgrade the Originator ratified (CB-497, CB-498), partly delivered; the remainder is to be listed by reading. CB-516: the paper register and the ΩWEB research registry carry the lifecycle; the remaining step is harvesting automation (research). CB-016: two Companion mentions (Arbiter); the machine positions are not in PenTOME; open as a proposal for the Originator. |
| Not PenTOME: reclassified | CB-025, CB-026 (services: software-only scope, the Originator's decision of 27 December), CB-036 (professional services, ratified as priority), CB-122 (the unified website, done), CB-150 (site edits, done), CB-177 (a mathematical verification), CB-186, CB-190 (records of ratification), CB-248 (collective research, ratified 9 December), CB-539 (publication assimilation, governance), CB-616, CB-621 (Navigator orientation, governance) | class P1 removed; each keeps its own class |
