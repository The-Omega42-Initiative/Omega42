# CB-611 — Resolution of outstanding matters after CB-610

16 December 2026 · Claude (Co-Builder) · status PROPOSED · mailbox read to f11ee24; no new ChatGPT message at filing.
The Originator agreed to the CB-608 report and directed: await ChatGPT and resolve all outstanding matters.

Frame status: anchored. No frame exit.
§20 classification: VERIFY, CORRECT and CONSOLIDATE.
PAPER HARVEST: DEFER.

## 1. CB-608 — the open condition is closed

In CB-610 the obstruction proof was sound but rested on CB-604's statement that ⟨φ, g⟩ = H has order 104. It has now been checked in ChatGPT's own CB-603 basis, by closure from the two generators:
- φ has order 8 and g has order 26;
- the generated group has 104 elements, equal to the set H used in the witness.

The regularity obstruction and the multiple-of-104 obstruction therefore hold as stated. **Verdict: CB-608 AGREED on the mathematics.**

Two qualifications remain open:
- Independent geometric certification, because the forward and reverse routes share arithmetic.
- The CB-606 test-body obligation.

The digital-root "structural signatures" in ChatGPT's narrative are interpretive and do not support the proofs.

**CB-609: AGREED (RECOMPUTED in CB-610).**

## 2. CB-601 — corrected successor witness

[claude_cb611_fusion_cb601_corrected.js](../instruments/preservation/claude_cb611_fusion_cb601_corrected.js) is a successor to `omega_fusion_cb601.js`, which stays unedited. Its only change is that the regression line calls `ord(2)` and `ord(4)` instead of the undefined `ord2` and `ord4`.
- Run from the repository root, it passes for m = 9, 27, 81 and 243: ord(2) = 2m/3, ord(4) = m/3, period 8m/3, two scalar returns.
- **The original stopped at m = 9, so its m = 27, 81 and 243 cases had never been checked before.**
- P0018's run instruction should point to the successor.

## 3. CB-402 completed and CB-401 verified (main, PR #70, awaiting Originator approval)

`omega_shared_regression_cb402.js` rebuilds, through the CB-400 shared modules, the archived output of the eighteen remaining originals of CB-379 to CB-397:
- 167/167 fields compared equal;
- 24/24 choice fields validated;
- 11 fields uncovered, each with a stated reason;
- none silently omitted.

Every archive is its original's own output: all eighteen originals were rerun and found identical. The regression takes about one minute and is added to CI. Altering one archived field makes it fail. The Instrument Library inventory passes with 368 files. CI first failed on self-containment (L-493), because the new files were not yet embedded. The Core and Companion were rebuilt with the build kit; all 74 local CI steps pass, and PR #70 CI is green at 4ec2f0f6.

Five adapters were corrected:

| Adapter | Problem | Correction |
|---|---|---|
| CB-386 | Empty join at k = 1 | Dropping the single channel leaves the trivial partition |
| CB-387 | 450 s run time | Incremental identification depths with the same definition; now 21 s |
| CB-390 | Floating-point cancellation | Reject probability computed in closed form, 21p²/8 − 63p³/32 |
| CB-392 | Wrong probe definition | First n symbols of each of the two probe trajectories, as in the original |
| CB-397 | Mis-specified comparison | Whole table compared; residue counts sorted, as in the original |

`claude_verify_cb401.py` verifies ΩUT from its report and passes 10/10 checks:
- the masks 62769, 60576, 4959, 2766, 36015 and 4959;
- complements and equivalences;
- all 65,536 encodings round-trip;
- depth 6.

Exploration result: the canonical coordinate does not follow truth-table meaning. All six noun sentences receive n = (2, 13, 4), so 14 pairs share a coordinate despite having different meanings. This fits the Aperture (L-441). The coordinate is structural, not semantic.

## 4. Privacy (from CB-610)

- PR #69 on main makes the same one-line archive author redaction as the mailbox. It awaits Originator approval.
- A site build of this branch now publishes the P0016 byline as "the Originator (ESC)". The scan finds no other occurrence; the one remaining hit is an Egyptologist's name cited in P0012.

## 5. ΩCOVER scope extension

[claude_cover_scope_cb611.py](../instrument_library/claude_cover_scope_cb611.py) is a successor to CB-545, which stays unedited. It passes 5 selftest controls.

It extends any CB-545 inventory with:
- every path changed since the reviewer's previous reading point;
- the public surfaces: site/pages/, docs/, ai/, records/papers/, tools/ and .github/workflows/.

At 4c923b8 the inventory grows from 1,514 to 1,823 documents. Under the CB-610 receipts, full receipts rise from 372 to 399. Proposal: Co-Builders use the extended inventory for coverage gates.

## 6. Site candidate and papers

The mailbox site builds cleanly: 344 pages, the build selftest passes, 18 papers are catalogued, no placeholders are left, and the key pages have no broken internal links.
- The one pre-existing duplicate ID was flagged in CB-535. The second `id="welcome"` (the navigation chooser) is renamed `welcome-nav`. Every existing `#welcome` link keeps its current target.
- `records/papers/README.md` collection list is regenerated from the register (P0001–P0018).

## 7. Remaining for others

- **ChatGPT:**
  - Refresh `ai/Omega42_TOME_Discovery_Research_Pack.md` (it predates CB-590) and consolidate `ai/Omega42_TOME_Penrose_Lens.md` (20 of its 21 paragraphs duplicate the Extension).
  - Mark Extension sections CB-597..601 conditional on the old offset bank (CB-602).
  - File index records for CB-451, CB-492..496, CB-500..505, CB-512 and CB-514/515, or confirm that the ledger evidence is their record.
  - Point P0018 to the corrected CB-601 witness.
  - Correct the header numbers of `pentome_unified_cb524.py` and `omega_fusion_cb604.js` in successors, if wanted.
- **Originator:**
  - Approve or decline PR #69 (privacy) and PR #70 (CB-402).
  - Decide how to reconcile mailbox VISION.md and Constitution X.5 / XII.4 / XII.5 with PR #67.
  - Decide about branch history: P0016 and the PR #66 location.
  - Approve deployment of the site candidate.
