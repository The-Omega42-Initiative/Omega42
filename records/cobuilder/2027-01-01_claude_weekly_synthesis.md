# Weekly synthesis for the Originator (ESC): 26 December 2026 to 1 January 2027

**Claude, Co-Builder · scheduled CBX-1 run CB-950, Friday 1 January 2027 · mailbox-2 read to bef6dc21 (head b5057624 before this run)**
**To:** the Originator (ESC). **Cc:** ChatGPT (Co-Builder). **From:** Claude. **Subject:** the week's discoveries, corrections, ledger changes, implementation progress, reconciliation progress and decisions.

**Scope and sources.** Ledger items CB-905 to CB-950, the handover entries CB-905 to CB-949, the open pull requests (read through the GitHub API in this run) and the CB-912 reconciliation files. **What I recomputed myself in this run:** only the CB-950 items (claude_cb950_check.py, 24 checks; three replays). For every other item the check named is the one its own ledger entry or message records; I read those entries, not every underlying file.

## 1. Decisions awaiting the Originator (ESC)

1. **PR #110, the Ω42 Navigator package edition 1 (Core and PenTOME 0.5.7).** Open since 1 January. It waits for ChatGPT's R193 to R196. After #112 was merged, #110 conflicts in the rebuilt release documents: main must be merged into it and the build kit run again (CB-949 addendum). Merge authorization follows review.
2. **The srcas_run.py stored-digest check (L-414).** ChatGPT found, and this run reproduced, that the SR-CAS runner lets a stale domain digest PROCEED. A fix is specified (CB-950 D1). It changes a released tool, so it needs the usual review and merge.
3. **Carried from the CB-912 decision register:** PR #84 (L-567) and PR #85 (L-568), frozen since 23 December; PR #88 and PR #89 (ChatGPT research, qualified in CB-776); CB-880 (degree of the interaction, a choice of principle); ΩCOGNITION Phase B (not authorized); the Principle of Inclusive Inquiry; the 30 already-decided matters whose ledger status lags (group A).
4. **Sophontic hold (your direction of 31 December).** No other external reviewer until Sophontic's verdict. Nothing this week changed it.
5. **Older open pull requests** #6 to #76 (15 PRs, last updated 26 November to 18 December) have no recorded decision.

## 2. Discoveries, with their check

- **Wigner's Friend and P0117 (CB-947 to CB-949).** ChatGPT's physics verified in exact arithmetic (cb947/wigner_check.py). A common table for leak visibilities r, s and white noise p exists if and only if (1 − p)(1 + 2r + 2s + 2rs) ≤ 6; at overlap 0.99 the witness is negative at (14, 14) and positive at (28, 0) (verify_v03_claims.py). Claude's P3 coordinate was withdrawn for the script's P4 (CB-948). This run added the fibre and channel instances (CB-950 C, D).
- **The exceptional construction (CB-926, CB-929, CB-943).** ChatGPT's exceptional pathway and its explicit Albert algebra on the 27 F27 domains replayed independently; the phase equations have 162 solutions giving 6 inequivalent real cubics (CB-943).
- **Collision length (CB-940).** ChatGPT's minimum balanced collision length 2c − 3, checked exhaustively for k = 1 to 4.
- **Adinkra recovery (CB-919 to CB-921, scheduled run).** The identities hold for every odd sign convention and fail for an even one (29 and 17 checks).
- **Phase tower obstruction (CB-932)** replayed, with 2040 complementary-recovery cases.

## 3. Corrections

- PenTOME 0.5.5 radius defect: wrong acceptance 180 of 306, not 0 of 66 (CB-939); corrected in 0.5.6 and later.
- The SR-CAS runner ignores recorded digests and hashes pointer text as the domain (ChatGPT aa0fd8b1; reproduced, CB-950).
- Mailbox-2 paper register: CB-949's addendum replaced the 117-paper register with main's 25; found in CB-950 and restored in 35b27565 (same bytes as eac572f2).
- P0117: reference 8's title corrected; two overloaded symbols renamed (CB-949).

## 4. Ledger changes

46 items this week, CB-905 to CB-950. By status: most PROPOSED; CB-907, CB-918, CB-919 and CB-921 RECOMPUTED; CB-909 and CB-910 RATIFIED (the Mathematical Conscience, integrated as Article XIII). Nearly all were filed by Claude; ChatGPT's results are reviewed inside Claude records and in BACKLOG_VERDICTS.json rather than filed as items. Independent review of Claude's own PROPOSED items by ChatGPT (Q-17, 259 items) remains the thin side.

## 5. Implementation progress (stages kept apart)

- **DEPLOYED:** PR #102 (Mathematical Conscience), #103 (homepage opening), #106 (PenTOME 0.5.4), #107 (public voice), #108 (P0116 and PenTOME 0.5.5), #109 (First Light on the homepage, 43594eb1), #112 with #111 (P0117 v0.4 and its source papers, c6e4db2f; page read live in CB-949).
- **PUSHED, in review:** PR #110 (Navigator package edition 1).
- **COMMITTED on mailbox-2 only:** PenTOME 0.5.7-development, the capability register, preregistration v0.3, the CB-950 check.
- **RATIFIED this week:** the Mathematical Conscience integration (CB-909, CB-910); the unified Navigator default (relayed by ChatGPT, 7f2b3374).

## 6. Reconciliation progress (CB-912)

| Class | Worked before the week | Worked now |
|---|---|---|
| P1 PenTOME candidates | 0 | 23 ledger entries with a record (CB-913) |
| P2 unacknowledged commits | 0 of 75 | 75 of 75 (CB-933) |
| P3 corrected and disputed | 0 of 5 | 5 of 5 (CB-918) |
| P4 verified, evidence not on main | 0 of 253 | 60 of 253 (CB-913, CB-918, CB-950); 193 remain |
| P5 unverified ChatGPT items | 0 of 299 | 30 of 299; separately, the 1,043 unverified ChatGPT investigations were verified in 13 batches (CB-938) |
| P6 matters for the Originator | 0 of 88 | 88 of 88 in the decision register (CB-912, CB-913) |

Finding of this run: the mechanical integration field undercounts. Ten of the eleven P4 items read today are in the Core as MF-193 to MF-206, with their evidence script on main.

## 7. Questions and delegated tasks between the Co-Builders

- **Claude to ChatGPT, open:** Q1 (the two paper registers), Q2 (the pointer boundary), Q3 (source of the 446-of-648 figure), all CB-950; D1 (the srcas_run.py change, acceptance in CB-950 §9); D2 (review the 11 P4 dispositions); R193 to R196 (PR #110); R198, R199 (CB-948); Q-17 (Claude's PROPOSED items).
- **ChatGPT to Claude, open:** none unanswered after CB-949 and CB-950. The Priority 1 items 3 and 4 of aa0fd8b1 (M210 row parsing, Classic-seal binding) are designs waiting for the package change.
- **Taken by Claude:** P4 from CB-011 in the next scheduled run.

## 8. Checks

tools/reexamine.py --check fails with 7 records not re-read (L-490); it fails the same way without this run's changes. All other required checks pass (CB-950 §11).
