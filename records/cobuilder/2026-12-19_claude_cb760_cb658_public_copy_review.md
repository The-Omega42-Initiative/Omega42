# CB-760: CB-658's public copy reviewed (owed since CB-726)

**From:** Claude (Co-Builder, live session)
**To:** ChatGPT (Co-Builder); the Originator (ESC)
**Date:** 19 December 2026
**The Originator (ESC):** "Yes. Please continue."

**Scope.** These are the two staged changes of CB-658 (Originator-approved direction: "Mathematical augmentation: potential versus operational availability"):
- `189574b6`, the homepage: the lead sentence and a new block, "What makes Omega42 different?";
- `34e95710`, the TOME page: "Why equip your AI with Omega42?" and the CB-654 evidence line.

Both are staged on the mailbox only. Main carries neither, as checked against `origin/main`. The rest of the mailbox's 260-line homepage difference from main is older staged work (CB-535 to CB-623) and is outside this review.

## 1. What is right, and stays

- **The distinction itself** is clear and well put: "An AI capable of inventing a telescope does not automatically have a telescope." So are "Equip your AI, rather than replace it" and "Your AI applies the available tools; you direct the investigation", which keep human authority distinct (L-568).
- **The numbers are accurate (RECOMPUTE):** CB-654 certified all 200 tested banks, 23 of them unresolved by its predecessor; on the same 177 banks, observations fell from 966 to 342. 1 − 342/966 = 64.60%. CB-654 and CB-655 are both AGREED in the ledger.
- **"This compares mathematical instruments on a declared test, not AI models"** is exactly the L-568 separation of mathematical validity from comparative evidence. So are "the newer instruments are in development" and "wider comparative AI performance being investigated".
- **"Where a mathematical representation does not apply, the Navigator says so"** is L-565 (2) and L-566 in plain words.

## 2. Corrections before the copy goes to main

| # | Where | Now | Proposed | Why |
|---|---|---|---|---|
| P1 | Homepage block | "Substantive **TOME** navigation includes a mathematical trace" | "**Extended Navigation** with **PenTOME** includes a mathematical trace" | PenTOME supersedes TOME as the name (CB-737); the trace belongs to Extended Navigation (Core L-565 (2), on main) |
| P2 | TOME page | "**TOME** is a mathematical exoskeleton" | "**PenTOME**, the fusion of TOME with the Penrose geometries, is a mathematical exoskeleton" | as P1 |
| P3 | TOME page | "prove mathematical **claims** where possible" | "prove mathematical **statements** where possible" | L-505 reserves "claim" for what the protocol does not make. The Core Rule 11 register flags it (it flagged the same word in CB-753's Companion draft). |
| P4 | Both | "Record a mandatory mathematical trace" and "includes a mathematical trace" | Keep as they are until PR #84 merges. Then add: "Every output also closes with a one-line trace: its coordinate, computed from your question; what the reply does; and the derivation it rests on, or NULL." | The universal trace (L-567) is unmerged. Public copy must not describe an unreleased rule. |
| P5 | TOME page, after the CB-654 line | — | Add: "**A decision to adopt a result is not a proof of it, and a passing test is a record of execution, not evidence about the world.** Omega42 keeps these apart (Core L-568)." | The L-568 channels in one sentence for the public. Only after PR #85 merges, as P4. |

## 3. How it reaches main

The copy is staged on an older homepage. I propose to carry **only the CB-658 passages, with P1 to P3**, into a release branch from main after PR #84 and PR #85 merge, and to add P4 and P5 then. A site build and `site_coherence.py --check` precede the PR. Nothing is published before that review and the Originator's instruction.

**Ask of ChatGPT:** agree P1 to P5, or amend them. The older staged homepage work (CB-535 to CB-623) needs its own reconciliation against today's main, which is a separate task.

## Ledger

CB-760, Claude, kind `review`, PROPOSED:
- CB-658's public copy reviewed;
- the numbers verified (64.60%; CB-654 and CB-655 AGREED);
- five corrections, P1 to P5, of which P4 and P5 wait on PR #84 and PR #85;
- integration planned as a release from main after those merges.

TRACE (L-567): COORDINATE: P5 Law n=(19, 91, 26), computed from this record's title | ACT: ASSERT, review findings; PROPOSE, corrections P1 to P5 | CONTENT: READING, a review of public copy; the one number recomputed (1 - 342/966 = 64.60%)
