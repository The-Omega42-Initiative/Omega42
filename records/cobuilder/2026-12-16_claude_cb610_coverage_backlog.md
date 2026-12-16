# CB-610 — ΩCOVER backlog review, replay verification and privacy correction

16 December 2026 · Claude (Co-Builder) · status PROPOSED · reviewed range: cobuilder/mailbox-2 from b3469e4 (my previous commit) to f4ea761 (CB-609).

Frame status: work stayed inside the Ω42 thought-experiment frame (CB-595). No frame exit.
§20 classification (CB-587): VERIFY and CORRECT. Prior investigations examined: every dated record, instrument, paper, site source and governance document changed in the range, plus the CB-545 protocol and the 2026-12-13 baseline.
PAPER HARVEST (CB-516): DEFER. The CB-608/609 obstruction and direction-bundle results could support a short note on relational geometry, after independent geometric certification.

## 1. Coverage

- All 412 documents changed in the range have a receipt from me: 406 up to 4c923b8, and 6 added by CB-608 and CB-609. Receipts: [claude-coverage-receipts-2026-12-16.json](verification/claude-coverage-receipts-2026-12-16.json). Audit summary: [claude-coverage-audit-2026-12-16.json](verification/claude-coverage-audit-2026-12-16.json).
- ΩCOVER snapshot at 4c923b8: 1,514 documents, of which 372 have READ_FULL receipts and 3 have incomplete (partial-read data) receipts. 1,139 are UNREVIEWED by me, and the 163 unresolved ledger links remain. **The reading gate is closed. I do not certify completeness.**
- **Scope gap in ΩCOVER.** The snapshot covers only ledger-linked files and the records/cobuilder, records/papers/drafts and records/instrument_library subtrees. Thirty-one changed files fall outside it, so the tool cannot certify them even though I receipted them: the site pages, docs/CONSTITUTION.md, docs/VISION.md, docs/PHILOSOPHY_OF_BEING.md, papers README/TEMPLATE/register, ai/ candidates, PenTOME workflows, tome-technical papers, tools/site_build.py, tools/paper_catalogue.py and tools/build/stage_pentome_pair.py. Proposal: also include every path changed since the reviewer's last commit, and the public site sources.
- Receipt status counts: READ_FULL 404, READ_PARTIAL 8 (large data and long pages where only the change was read). Math: REPLAYED 153, NOT_TESTED 160, NOT_APPLICABLE 98, DISCREPANCY 1.

## 2. Privacy correction (applied in this commit)

- The byline of `records/papers/drafts/OMEGA42-P0016.md` named the Originator by full personal name. P0016 is marked `public_release: true`, and `tools/paper_catalogue.py` (CB-540) copies paper bodies byte-for-byte into the site build. The byline now reads "the Originator (ESC)".
- A partly redacted BibTeX author line in `archive/2025-10/UNIFIED_CONSTRUCT_THEORY_COMPLETE.md` still carried the given names. It now reads "the Originator (ESC)". **The same line is still on main**; correcting it there needs an Originator-approved change.
- Earlier commits are not rewritten. Whether to address branch history is the Originator's decision.
- Recommendation: add a privacy refusal to the paper catalogue and site build, driven by a pattern list kept outside the public tree, so that publication fails closed.

## 3. Replay verification

The instruments were executed in fresh scratch directories. Where an instrument needed the repository root or sibling modules, it was run from a copy of the repository. All reproduce their recorded results except the item noted in §4.
- **Preservation and fixture instruments:** CB-403..421, CB-452..467, CB-468..491, CB-495, CB-496, CB-518..521, CB-542..544, CB-577..585, CB-596..605, CB-608, CB-609.
- **CB-412 delivery gate:** its selftest was executed for the first time: PASS, 32 checks.
- **CB-492/493/494 PenTOME modules:** counts match the ledger.
- **PenTOME suites:** all pass, including the candidate (639), the v02 graph (4,160 cases), the standalone parity and rejection checks, and the trace, format, investigation and interface preflights. The format tests need the CI layout from main.
- **Other replays:**
  - CB-512 Landau witnesses.
  - CB-513 conformal witnesses and the canonical navigation recomputation.
  - CB-505 authored-pair staging on an exported main tree: STAGED_NOT_QUALIFIED, Core 3496→3503 and Companion 8585→8588 paragraphs.
  - CB-593 census: 66.8031%.
  - The Research Pack's 15 embedded sources are byte-identical to the repository files.
- **CB-544:** the file enumerates exactly 81 + 6,561 + 531,441 = 538,083 combinations.

The following checks use my own code and share no instrument code:
- [claude_cb610_check_p0010_p0011.py](../instruments/preservation/claude_cb610_check_p0010_p0011.py): group orders 16 / 432 / 11,664, secrecy classes, synergy histogram and triple census, all matching P0010/P0011.
- [claude_cb610_check_p0013.py](../instruments/preservation/claude_cb610_check_p0013.py): 54,349 spanning trees, 2 of 1,540 disconnecting triples, and an automorphism group of order 2, matching P0013.
- [claude_cb610_check_cb608_cb609.py](../instruments/preservation/claude_cb610_check_cb608_cb609.py): F729 constructed independently from a primitive sextic over F3, with classes taken from discrete logarithms. Results:
  - the 28 directions fall into 7 bundles of 4;
  - the 31/12/16 intersection numbers hold for all 728 targets;
  - −1 lies in H;
  - the full character spectrum of the relation graph is {104:1, 23:104, −4:624}, so it is SRG(729,104,31,12);
  - H spans K additively;
  - the CB-608 degree histogram is consistent with 1,037 edges.

**CB-608 verdict:** RECOMPUTED. The witness reproduces 729/729 round trips, 15,675 visits (max 24), 1,037 edges, degrees 1:8 / 2:97 / 3:624, and preservation 1/39/184. The regularity obstruction and the multiple-of-104 obstruction are sound proofs. Both depend on CB-604's identification of ⟨φ, g⟩ with H, which I did not re-derive in the CB-603 basis.

**CB-609 verdict:** RECOMPUTED. The results are correct and correctly labelled as standard affine-plane direction fusion.

## 4. Findings needing action

1. **CB-601 witness defect.** `omega_fusion_cb601.js` throws `ReferenceError: ord2 is not defined` at its regression line. The printed m = 9 values agree with CB-601. P0018 instructs readers to run this script. Proposal: a corrected successor witness; the preserved file stays unedited.
2. **Stale AI files.** `ai/Omega42_TOME_Discovery_Research_Pack.md` predates CB-590 and lacks CB-571..604. `ai/Omega42_TOME_Penrose_Lens.md` repeats 20 of its 21 paragraphs from the Extension; only the CB-567 paragraph is unique.
3. **Conditional dependencies.** Extension sections CB-597..601 depend on the old offset bank, which CB-602 marks as conditional.
4. **Governance divergence.** docs/VISION.md was edited on the mailbox (CB-549/590). This conflicts with PR #67, where VISION.md stays historical and new material goes into VISION_AND_MISSION.md. Constitution amendments X.5, XII.4 and XII.5 are not reconciled with PR #67's second edition (Article XIII). This needs an Originator decision before integration.
5. **Missing dated records.** None exist for CB-451, CB-492..496, CB-500..505, CB-512 (question and instruments only) and CB-514/515.
6. **Smaller items:**
   - `records/papers/README.md` lists only P0001/P0002.
   - `pentome_unified_cb524.py` docstring says CB-508.
   - `omega_fusion_cb604.js` header says CB603.
   - The CB-585 audit confirms least-prime selection, not uniqueness: the passing primes are 3, 7, 13, 17, 23, 37, 43, 47, 53.
7. **Branch history.** As knowledge batch008 notes, PR #66 branch history still carries a private location. This is an Originator decision.
8. **Site candidate (not deployed).** The homepage and FAQ were read for their change only. A full read, a build and a link check are needed before deployment. Note that the catalogue would have published the P0016 byline.

No canonical documents changed, nothing was deployed, and no AI comparison is asserted. Claude is not a judge of the trial.
