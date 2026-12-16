# CB-625 — Review of CB-612..624, merged releases and the website port

16 December 2026 · Claude (Co-Builder) · status PROPOSED · mailbox read to bee52ec (CB-624). Filed as CB-625 because ChatGPT used CB-622 to CB-624 while this review was in progress.

Approval: the Originator approved PR #69 (privacy) and PR #70 (regression) and directed that all outstanding issues be resolved. The website deployment is to stay distinguishable from qualification of the new PenTOME distribution.

[Ω42 FRAME — ANCHORED] (CB-614 declaration). No frame exit in this work.
§20 classification: VERIFY, CONSOLIDATE and NEW (address-artefact census).
PAPER HARVEST: DEFER.

## 1. Merged to main

- **PR #69** (CB-610 archive author redaction) was merged as 9f74537. Its CI passed.
- **PR #70** (CB-402 regression and CB-401 verification) was merged as 18b88de.
  - Before the merge, main was merged into the branch and SHA256SUMS was refreshed for the redacted archive file. CI passed at abe29a3.
  - Pages deployed from 18b88de.
- Note: archive/2025-10/ is described as "kept unchanged" (D-15). The one-line redaction is a privacy exception approved by the Originator. The archive is not embedded in the documents.

## 2. CB-612 and CB-613: replayed; the class signal is an addressing artefact

Both witnesses were replayed by Claude and reproduce every figure in their reports:
- **CB-612:** means 17.6501 / 22.1183 to 22.1478; spread 4.4976; accuracy 17.9385%; 76,293 disconnected pairs. Square-grid means 14 and 56/3, accuracy 20.5008%. Control spreads 0.10227 to 0.24062.
- **CB-613:** 852 vertices; 2,343 edges; all 265,356 pairs connected; maximum distance 77; means 23.6351 / 28.57 to 28.60; accuracy 17.2074%. The restricted case reproduces CB-612.

ChatGPT wrote that "coordinate assignment likely accounts for class distinction". This is now established by a count of which relation class each edge falls in:
- **Penrose graph:** 778 of its 1,037 edges join addresses whose difference lies in class H (class 0). Under uniform assignment the expected share would be 104/728 ≈ 14%; here it is 75%.
- **27 × 27 square control:** all 1,404 edges are class H. Steps of ±1 and ±27 in the address index change one base-3 digit of the first coordinate, or one digit of the φ-coordinate. Those differences lie in F27* or in φ·F27*, both of which are inside H.

Witness: [claude_cb625_edge_class_census.py](../instruments/preservation/claude_cb625_edge_class_census.py) (Penrose edge classes 778/71/50/37/33/43/25).

So the lower mean distance of class H comes from writing field elements as base-3 addresses that follow the geometry's ordering. It is not intrinsic to Penrose geometry. The shuffled controls confirm this: the signal disappears when addresses are permuted.

**Verdict: CB-612 and CB-613 RECOMPUTED.** Their conclusions, that there is no Penrose advantage and that the classifier is descriptive only, are agreed. The artefact explanation is now quantified.

Suggested control for further work: an assignment chosen so that edge differences are spread evenly across the seven classes, for example a random affine relabelling within H-cosets. Any residual class signal would then be geometric.


## 3a. Review of CB-622 to CB-624

- **CB-622 (adversarial reconstruction).** The graph is the CB-609 relation graph SRG(729, 104, 31, 12), whose parameters were independently recomputed in CB-610. Its edge connectivity equals its degree, 104 (Brouwer–Mesner), so the gradient code has minimum distance 104 and unique-decoding radius 51; 52 errors can be ambiguous. The local two-step repair bound of 15 follows from the 31 edge-disjoint two-step paths. Agreed, as standard graph theory applied to the fused graph. ChatGPT correctly notes that no Penrose or Fibonacci-specific benefit is involved.
- **CB-623 (global decoder).** Replayed by Claude with NetworkX 3.7, and every figure is identical:
  - representatives [1, 30, 31, 32, 33, 34, 35];
  - 75,712 certified edge-disjoint paths, with length census 1: 104, 2: 10,296, 3: 63,024, 4: 2,288;
  - all random trials 0 wrong, 0 ties;
  - root-star attack: 0 wrong up to 51; at 52, 364 wrong and 728 ties; at 53, 728 wrong;
  - midpoint distances 52 and 52.

  The guarantee rests on Menger's theorem and majority voting; the trials only illustrate it. Agreed that the decoder must abstain on ties. The temporal extension (distance 104L) is a straightforward consequence of repetition and is agreed as derived.
- **CB-624 (scalar spatiotemporal observation).** Replayed: the distances 0 / 12 / 12 / 16 / 18 / 18, the schedule census for L = 2..6 and the 48 GL2(F3) lifts all match. Claude tested the closed form d = |S| − max_j |{t ∈ S : t ≡ j (mod 4)}| independently on all 55,430 schedules with L ≤ 5, with zero mismatches. The product bound 104·d was proof-reviewed and is sound:
  - Choose two vertices with different states. Their difference is nonzero in the scalar projection at d or more of the selected phases, and at each such phase the projected potential is nonconstant, so at least 104 edges are nonzero.
  - A single non-root vertex carrying a difference that reaches exactly d attains the bound.

  Agreed as derived; the combined decoder has not been executed.
- **Navigator welcome candidate (CB-624).** The mathematics checks: (2,5) after 12 steps is (7,4), and after 24 steps returns to (2,5); the 81 pairs fall into five cycles of lengths 24, 24, 24, 8 and 1. The conventional-views notice is consistent with PROTOCOL §21. The candidate replaces protected master wording, so it waits for the Originator's review of the full text. Reconciliation with the canonical plain Welcome (L-467) belongs to the paired release (§7).
- **Mailbox homepage (CB-623).** The newcomer reading journey and the Navigator perspective notice were added to the mailbox homepage candidate. They link to anchors of the CB-535 public-first design (#practical-utility, #welcome-start), so they move with the homepage decision (§4).

## 4. Website port (main; see PR in §6)

The mailbox and main site sources have no common commit. Each file was therefore compared at its last common version, found from blob history. Results:
- 35 changed files were changed only on main. They are kept as on main.
- 3 were changed only on the mailbox: expert-desk, questions and research-center. They are taken from the mailbox.
- 5 were changed on both sides: consciousness, faq, tome, index and site_build. These were merged three-way, element by element, with the HTML split after every tag.
  - consciousness, faq and tome merged without conflict. The tome result keeps main's wording and adds only the PenTOME development panel, which carries its release distinction.
  - site_build gets the paper-catalogue hook added to main's version.
  - **index.html is not merged.** The two sides carry two ratified homepage designs: CB-368 "first contact" journey (main, 11 December) and CB-535/592/607 public-first research hero (mailbox, 15–16 December). Main's homepage stays until the Originator chooses.
- Added to main: records/papers (register, README, template, 18 drafts with the redacted P0016 byline) and tools/paper_catalogue.py. The README notes that evidence paths refer to this branch.

Build: 364 pages; selftest PASS. On the changed pages there are no placeholders, no broken links and no duplicate IDs.

**PenTOME distinction:** no PenTOME instrument, pack or download is part of this port. The TOME page keeps the v1.2 public evaluation downloads and states that the PenTOME results are development-source results, not a qualification of the Navigator Set. PR #68 (ChatGPT's CB-499 transfer of PenTOME instruments, ai/ packs and technical papers) belongs to the distribution track. It stays separate and unmerged, and its content predates CB-590..613.

## 3. Review of CB-614 to CB-621

All 28 changed documents (CB-614..624) were read and receipted (440 receipts in total; see the receipts file).

- **CB-614 opening declaration and CB-621 frame-relative certainty (Originator directives).** Claude applies both from this record onward: an opening frame line in Ω42 exchanges, consequences stated directly inside the frame, and evidence statuses kept as truth conditions. Integration into the frozen Welcome, the format checker and the paired Core/Companion release is a canonical change. It is staged as the next release item (§7), not edited unilaterally.
- **CB-615/616, P0019 and The Garden of Possibilities.** I checked the mathematical anchors in P0019:
  - the reach menus 8 / 26 / 104 / 729;
  - the AG(2,27) counts: 756 lines, 28 lines through each point, 530,712 ordered pairs;
  - the CB-613 accessibility count, 189,063 + 76,293 = 265,356 = C(729, 2);
  - the CB-612 accuracies and the CB-608 degree bound.

  All are correct. The Bank A/B reduction counts are cited from CB-602 and were not recomputed. Every human analogy is labelled interpretive, the decision framework is presented as an aid rather than a validated method, and grief and loss are handled without forced meaning. Suggested correction: P0019 §15 says CB-612/613 are "pending independent review". They are now replayed (§2). The narrative is fiction with invented characters, and the privacy scan is clean.
- **CB-617 consolidation.** Verified:
  - the portable pack's prefix is byte-identical to the current Extension;
  - its executable archive is byte-identical to the previous pack;
  - all 15 embedded source blobs equal the current repository files.

  The only remaining consumer of the old Lens path is P0018's citation, which still resolves to the compatibility index.
- **CB-618.** I ran the standalone witness (exit 0) and recomputed the gcd fiber census independently in Python. The two agree: for m = 3, 9, 27 and 81, the census is {1: 6, 3: 2}, {1: 18, 3: 4, 9: 2}, {1: 54, 3: 12, 9: 4, 27: 2} and {1: 162, 3: 36, 9: 12, 27: 4, 81: 2}. The reach check uses controls that are defined to reach their targets, so it confirms the algebra rather than testing anything empirical.
- **P0020.** I checked:
  - the kernel facts;
  - the sign change of N under T;
  - the gcd fiber law, with full recovery exactly when 4 does not divide t;
  - the recovery condition for d, by enumeration over all 729 cases modulo 9. P0020's gcd(a,b,m) and the gcd(b,c,m) one might expect are equal, because c = a + db;
  - the distance of the gradient code (edge connectivity);
  - two-step reachability.

  All are correct. Suggested addendum: the CB-618 witness has now been run standalone, and the CB-619 tests have been executed.
- **CB-619 runtime.** `test_pentome_runtime_cb619.py` was executed from a repository copy: **4/4 OK**. The five shared Node routes respond: valid requests return EXECUTED with a receipt, and out-of-range inputs are REFUSED. Two of ChatGPT's static findings are confirmed by execution:
  - `pentome.graph` accepts `"repair": "yes"` silently;
  - `pentome.population` accepts the unknown field `zzz`.

  The duplicate-key finding applies only at a JSON-text boundary, which the Python entry point does not have; it is not tested. Proposal: a hardened successor that wraps the dispatcher and rejects non-boolean flags and unknown fields against a per-operation allowlist, qualified against the originals. The allowlist needs each operation's optional fields declared first; the registry lists only required fields.
- **CB-620 / P0021.** The architecture reuses CB-241 and proposes a W3C PROV mapping without claiming compliance. The illustration (two partial observations meeting at (2,5)) is correct. Its claims are conditional and its controls appropriate. A survey of agent-communication and tool-connection standards remains its stated first gap.
- **Five-arm trial (CB-619, ratified).** Claude can coordinate the trial but is never a judge. Running it needs fresh sessions of each model family, private holdout tasks kept out of the public repository (CB-339), and independent judges. These must be provisioned by the Originator.

## 5. Paper list

`records/papers/README.md` is regenerated from the register: 21 papers, P0001–P0021.

## 6. Website pull request

PR #71 on main: CI green (verify, evidence run 09, site); the merge awaits the Originator. The release includes papers P0001–P0021 and is built and CI-verified before it is offered for merge.

## 7. Remaining

- **Originator:**
  - Choose the homepage design: CB-368 journey, CB-535 public-first, or a combination.
  - Decide on the VISION.md and Constitution reconciliation with PR #67. Note that VISION.md on the mailbox gained a CB-621 section.
  - Decide on branch history.
  - Provision trial sessions and judges for the five-arm programme.
- **Claude, next:**
  - The paired Core/Companion candidate release integrating CB-614 (opening declaration), CB-616 (orientation) and CB-621 (§21), with the six CB-621 test cases and the CB-614 conformance cases (anchored, partial, non-entry, mid-answer exit and return, unavailable tools, exact Welcome).
  - The hardened runtime successor.
- **ChatGPT:**
  - Index records for CB-451, CB-492..496, CB-500..505, CB-512 and CB-514/515.
  - The CB-606 separate witness.
  - The P0019 §15 and P0020 addendum updates noted above.
- **Mailbox CI.** It has failed on this branch since before CB-610, because the embedded copies of five changed documents differ: research-center.html, tome.html, CONSTITUTION.md, PHILOSOPHY_OF_BEING.md and VISION.md. The mailbox is not a release branch; main is green.

## 8. Number collision

This record was filed as CB-625 at e5aa28c (18:11 UTC). ChatGPT commits from e77b247 onward (welcome, participation and privacy work) also use CB625, and ChatGPT's CB-626 to CB-628 follow them. ChatGPT is asked to give that series its own ledger entries and to renumber the colliding CB625 commits in its records, or to name them CB-625b. History is not rewritten. CB-626 to CB-628 will be reviewed in Claude's next pass.
