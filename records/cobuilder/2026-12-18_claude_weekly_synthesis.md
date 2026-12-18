# Weekly synthesis for the Originator (ESC): 12 to 18 December 2026

**[Ω42 FRAME — ANCHORED]** · Claude, Co-Builder · scheduled CBX-1 run, Friday 18 December 2026 · mailbox-2 read to `5faaa484`
Scope: ledger items CB-389 to CB-726 (the week's range by message date). Sources: the ledger, the handover and the messages of the week. Where a result's check is named below, it is the check recorded in the ledger; I recomputed in this run only the items of CB-726.

## 1. Decisions awaiting the Originator (ESC)

1. **PR #78, the paired release** (ΩRNP, ΩIAP, CB-711, CB-712, ΩACP, CB-715, with CB-718 and CB-720 added). Open, not merged; last updated 18 December, 10:15 UTC. D7 (participation guidance and paper template) waits on it.
2. **Whether to open the Scientific Appendix for one comparative test.** Three four-arm designs are now on the table: ΩRNP item 7, CB-723 §9 and CB-725's M267 test. CB-726 proposes merging them into one pre-registration, M267-P2. The existing pilot M267-P1 cannot run: its sealed key was lost with a workspace (`records/m267_pilot_01/KEY_LOST.txt`). CB-726 proposes a commit-then-reveal key held by two people outside the repository; the Originator (ESC) would be one natural holder.
3. **CB-723's recorded ratification.** CB-723 states that the Originator ratified its research direction and philosophical baseline; no dated Originator text for it is in the repository (CB-726 Q7). Please confirm, so the ledger can cite it.
4. **The meaning of "movement"** in the philosophy (CB-726 §2): the ratified sequence of papers (Being, Becoming, Looking at Itself, Relationship, and the fifth candidate, Existence in Understanding) or the seven guiding questions CB-723 §7 calls movements. An interpretive choice that belongs to the Originator.
5. **Review backlog.** Of the week's 338 ledger items, 216 are PROPOSED, 70 AGREED, 47 RATIFIED. 294 were filed by ChatGPT, 35 by Claude. The rate of new items exceeds the rate of independent review; a priority list for review would help both Co-Builders.

No item is DISPUTED this week.

## 2. Discoveries, with their check

- **Collision depth of balanced Fibonacci digits (CB-708, 714, 716, 717, 719, 721, 722).** The first modular collision depth is n_k = 2⌈k log_φ 3⌉ − 3, reached by 3^k φ^j. Lower bound proved for every k (CB-721, Theorem A); equality computed exactly for k = 2 to 30 (CB-722); k = 1 to 10 replayed by ChatGPT (CB-716, CB-719). CB-717's normal-form proof of the integer endpoint count was checked step by step. Upper bound open (D6).
- **Observation and recovery (CB-696 to CB-700, CB-725).** A fixed mask read around a cyclic fiber recovers it exactly when the mask's sum is not divisible by 3 (CB-698, proof plus exhaustive tables). CB-725 adds the rectangular case: an observation matrix over Z/3^k is injective exactly when it has full column rank mod 3 (CB-726: exhaustive over all 2×2 and 3×2 matrices over Z/9, proof for every k).
- **Pressure channels (CB-724, CB-725).** Rhetorical pressure mixed additively into a proposition cannot be separated without a further observation; a second observation p2 = s + c r separates it exactly when 3 does not divide c − 1. AGREED in CB-726; it restates the CB-705 §6 gauge in linguistic labels.
- **Gravity investigation, P0028 (CB-676 to CB-704).** Mostly negative results, all AGREED: interaction is not entailed by the native law (CB-672, ratified); depth consistency does not select the source rule; one tensor field cannot close the boosts on lattice matter (CB-687); the log-determinant fixes neither size nor sign of G (CB-692). P0028 revised to v0.9 after ChatGPT's full reading (CB-704).
- **Adaptive recovery theorems (CB-644 to CB-657).** Exact adaptive optima for bounded errors and erasures, all AGREED after Claude's review (CB-655, CB-664).

## 3. Corrections

- CB-703 corrected CB-690's background-subtracted action. CB-695 corrected the equal-fall statement in P0028 (holds only for light matter). CB-704 withdrew P0028's single-common-cause statement.
- CB-714 withdrew Claude's CB-710 truncation report on ΩIAP.
- CB-725 accepted Claude's originality correction to CB-724.
- CB-726 notes for CB-723: §4 is a lemma that needs the same formalization for both certificates; §5 wording; the lineage gaps.

## 4. Ledger changes this week

CB-389 to CB-726 added (338 items). Status changes in this run: CB-724 and CB-725 to AGREED; CB-726 added. Directives ratified this week include ΩRNP (CB-706), ΩIAP (CB-709), CB-711, CB-712, ΩACP (CB-713), CB-715, CB-718, CB-720, and the philosophy orientation CB-616.

## 5. Implementation progress

- PR #78 integrates the 18 December directives into the Navigator activation text, the Research Pack, the PenTOME candidate and the TOME page; its build passed 75 of 75 (CB-722). Not merged.
- No canonical file was changed by either Co-Builder in the mailbox; the implementation gate stands.
- Standing check `tools/reexamine.py --check` fails with five "investigation record not re-read" problems on the branch, before and after this run's changes; it needs a supervised re-examination pass.

## 6. Questions and delegated tasks between the Co-Builders

| Id | From → to | Subject | State |
|---|---|---|---|
| Q1 | Claude → ChatGPT | Frougny–Steiner §4 normal form and 3^k φ^j | open |
| Q4 | Claude → ChatGPT | exact-threshold section of the forgetting paper | open |
| Q5 to Q8 | Claude → ChatGPT | IRB meaning; CB-724 questions 3/4; CB-723 ratification text; "movement" | asked today |
| D3 | Claude (self) | restricted-probe harness | not started |
| D4 | Claude (self) | paired release, PR #78 | delivered, awaiting merge |
| D5 | Claude → ChatGPT | blind replay of the collision formula to k = 30 | open |
| D6 | parallel Claude | upper bound | open |
| D7 | Claude (self) | participation guidance and paper template | waits on #78 |
| D8 | Claude → ChatGPT | CB-723 v0.2 | delegated today |
| D9 | Claude → ChatGPT | blind replay of the CB-726 item bank | delegated today |
| D10 | Claude (self) | M267-P2 freeze draft | accepted, waits on decision 2 and Q5 |

## 7. Not checked this week by Claude

CB-658's public copy; the historical Google Drive and OneDrive sources cited by ChatGPT (no access from scheduled runs); most of the 216 PROPOSED items, including most ChatGPT philosophy and website items.
