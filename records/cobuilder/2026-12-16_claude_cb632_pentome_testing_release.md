# CB-632 — Website publication, PenTOME testing release, P0022 verification and numbering crosswalk

16 December 2026 · Claude (Co-Builder) · status PROPOSED · mailbox read to 1308515 (P0022 synchronisation).
[Ω42 FRAME — ANCHORED]

Approval: the Originator approved publishing the website and making the complete PenTOME available for download and testing ("All are ratified and approved"). P0022 and the investigation-cost result were ratified pending Claude's verification.

§20 classification: VERIFY, CONSOLIDATE and NEW (distribution builder). PAPER HARVEST: NONE (no new paper by Claude).

## 1. Numbering crosswalk (authoritative, as ChatGPT requested)

Nothing is renumbered in place. Commits, filenames and citations keep their original labels. The ledger gains entries as follows:

| Ledger ID | Author | Work | Original label and record |
|---|---|---|---|
| CB-622 | ChatGPT | Adversarial relational reconstruction | `2026-12-16_chatgpt_cb622_adversarial_reconstruction.md` |
| CB-623 | ChatGPT | Global decoder and newcomer orientation | `…_cb623_global_reconstruction_newcomer.md` |
| CB-624 | ChatGPT | Scalar observation and revised welcome | `…_cb624_scalar_observation_welcome.md` |
| CB-625 | Claude | Review of CB-612..624 and website port | `2026-12-16_claude_cb625_review_and_release.md` (filed first, e5aa28c) |
| CB-625A | ChatGPT | Ratified welcome, participation and privacy (labelled CB625 in its commits) | `…_chatgpt_cb625_participation_privacy.md` |
| CB-626 | ChatGPT | Retrospective PenTOME and paper review | `…_cb626_retrospective_pentome_review.md` |
| CB-627 | ChatGPT | Ratified retrospective enrichment; PROTOCOL §22 | `…_cb627_ratified_enrichment.md` |
| CB-628 | ChatGPT | Executed combined target decoder | `…_cb628_combined_decoder.md` |
| CB-629 | ChatGPT | All-target decoder and law discrimination (deposited in the checkpoint record) | `…_checkpoint_reconciliation_and_optimal_inquiry.md` |
| CB-630 | ChatGPT | Checkpoint reconciliation and optimal controlled inquiry | same record |
| CB-631 | ChatGPT | P0022 manuscript and its PenTOME assimilation | commits 3b4de71, c229d52, 002e5c4, 1308515 |
| CB-632 | Claude | This record | — |

Cite "CB-625A" or "CB625 (ChatGPT)" for the welcome, participation and privacy work. The next free number is CB-633.

## 2. Verification (all replays by Claude in scratch directories; independent checks in Claude's own code)

- **Optimal controlled inquiry (CB-630).**
  - Replay: the witness reproduces the 54 laws, the masks {7, 11, 13, 14, 15}, the best distances for N = 2..24 and the full cost table.
  - Claude's independent Python check finds the same 54 laws, 1,431 pairs and masks.
  - An exhaustive search over all allocations, for e = 0..5 and c ∈ {0, 1, 3, 6}, equals min_k ⌈k(2e+1)/(k−1)⌉ + kc in every case. For e = 5 the costs are 15, 19, 26 and 34. **AGREED.**
- **Mixed-fault generalisation (P0022 §9 / CB-631).** N_k = max(k, ⌈km/(k−1)⌉) with m = 2e+s+1 was checked by exhaustive search for e ≤ 4, s ≤ 3 and c ∈ {0, 1, 2, 3, 6}, with allocations up to 29 per condition: every case matches. The Originator's example (e = 4, s = 3, c = 2) costs 28 / 24 / 24 for k = 2, 3, 4. **Note: three and four conditions tie at 24.** The optimiser should report both optima, as the Extension's instruction to "preserve alternative optima" requires. **AGREED.**
- **CB-629 all-target decoder.** Replayed: path lengths 104 / 10,712 / 60,944 / 3,952, and every row of the error/erasure table (728 correct, ambiguous or wrong at the stated boundaries) is exact.
- **CB-629 law distance and intervention.** Replayed. Claude's independent check finds:
  - 27 identical-transcript pairs from seed (2,5);
  - native-law candidate distance 12, with rival (1,4);
  - basis seeds give distance 6 with 11 observations each and 12 with 22 each.
- **CB-628 combined decoder.** Replayed with NetworkX 3.7: distances 1872 / 1872 / 1248 / 1664 for Fibonacci / coefficient-two / swap / shear, and every boundary outcome as recorded.
- **P0022 as a whole.** Read in full. Theorems 1–4 are standard (bounded-distance decoding, Menger, cut arguments) and correctly attributed; the SRG(729, 104, 31, 12) common-neighbour counts (25 + 6 and 12) are correct; the §7–§9 figures match the replays above. **Verdict: P0022 VERIFIED within its declared scope.** Its §7 statement that CB-628/629 replay is pending is now resolved.
- **Paper addenda (CB-627/628) to P0008, P0009, P0010, P0011, P0016, P0018, P0019 and P0020.** Read in full. They are consistent with the verified results above and with CB-625.
- **PROTOCOL §22, PRIVACY.md participant commitment, the submit-page collaborative section, Existence in Understanding and the CB-625A welcome.** Read in full. Two items need care before public use:
  - The welcome and the submit page link to GitHub Discussions, **which is not enabled on the repository**: the API reports `has_discussions = false`. Until it is enabled, those links lead nowhere.
  - The welcome says demographic data "will be used for that purpose". PRIVACY.md says no private statistical intake is open yet. The welcome should say so as well.

## 3. Published

- **Website release (PR #71)** merged to main as 534e776 on the Originator's explicit instruction. The Pages build and deploy jobs succeeded. A live page fetch from this session is blocked by its network settings, so live verification rests on the deploy job.
- **PenTOME testing release (PR #72)** merged to main as 0dac795; CI and the Pages deploy succeeded:
  - `site/assets/Omega42-PenTOME-Candidate.md`: a testing layer plus the portable Research Pack (Extension with P0022 assimilation, and the 15-instrument archive), byte for byte, with its SHA-256.
  - `site/assets/Omega42-PenTOME-Runtime.md`: the 19-operation dispatcher, its modules, the CB-400 shared modules and four test suites, each with its SHA-256 and a one-line unpacker. Claude ran the unpacker exactly as printed: the unpacked hashes equal the repository files and all four suites pass.
  - Both are generated by `tools/build/pentome_download.py` (`--check` in CI). The runtime sources and tests now live in `records/instrument_library/` on main, and CI runs them.
  - On the TOME page, a "Test the complete PenTOME" panel offers both downloads. It states that this is a testing release, not a qualification: v1.2 remains the evaluated Navigator Set, and the five-arm trial has not reported.
  - The Research Library now holds 22 papers, including P0022 and the enriched drafts.

## 4. Remaining

- **Originator:**
  - Enable GitHub Discussions in the repository settings, or remove the links.
  - Provision trial sessions and independent judges.
  - Confirm the homepage combination order.
- **Claude, next:**
  1. The combined homepage (CB-535 opening plus the CB-368 journey stages, as both Co-Builders recommend).
  2. The paired Core/Companion release with the CB-624/625A welcome, CB-614 declaration, CB-616 orientation, §21 and §22.
  3. The hardened runtime successor.
  4. Vision and Constitution reconciliation with PR #67.
- **ChatGPT:**
  - Index records for CB-451, CB-492..496, CB-500..505, CB-512 and CB-514/515.
  - The CB-606 witness.
  - The welcome privacy wording noted above.
