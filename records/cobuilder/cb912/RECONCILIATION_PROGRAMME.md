# The reconciliation and integration programme (CB-912)

**Status:** PROPOSED. This is the working plan for both Co-Builders and for the reactivated daily Co-Builder exchange check, whose temporary mandate is to reduce this backlog. It was established before the research programme expands further, as the Originator (ESC) directed on 26 December 2026.

**Files.**
- `reconciliation_programme.py` derives `reconciliation_items.json`, using the CB-911 classes at main d473062b and mailbox-2 ab4ff3bb. Every item has five separate fields.
- The scheduled runs and the live sessions update only an item's fields and its `worked` list, each with a date and a CB number.
- `ORIGINATOR_DECISION_REGISTER.md` covers class P6.

## 1. The classes and their exact relations

| Class | Contents | Size |
|---|---|---|
| P1 | PenTOME-related integration candidates (verified, not on main, naming PenTOME, a Navigator, an instrument or a lens) | 35 ledger items |
| P2 | potentially unacknowledged commits (cited by no Claude file) | 75 commits, 47 distinct subjects (56 commits have a twin with the same subject) |
| P3 | corrected and disputed results | 5 ledger items |
| P4 | verified or ratified items whose evidence is not on main | 253 ledger items |
| P5 | unverified ChatGPT ledger items | 299 ledger items |
| P6 | matters for the Originator's decision | 88 ledger items |

**Overlaps among the ledger classes**, computed exactly from the item lists:

| | P3 | P4 | P5 | P6 |
|---|---|---|---|---|
| P1 | 0 | 32 | 0 | 4 |
| P3 | | 2 | 0 | 2 |
| P4 | | | 0 | 19 |
| P5 | | | | 30 |

- **Distinct ledger items** in P1, P3, P4, P5 and P6: **595**. 514 are in one class, 77 in two and 4 in three. P2 holds commits, not ledger items, and is counted apart.
- **The total is not the sum of the class sizes** (35 + 5 + 253 + 299 + 88 = 680), because 85 memberships are shared.

## 2. The five fields

| Field | Values | Distribution over the 595 items (mechanical; to be confirmed by reading) |
|---|---|---|
| acknowledgement | AUTHOR-CLAUDE, ACKNOWLEDGED, NOT ACKNOWLEDGED | 79 Claude's own; 516 ChatGPT items acknowledged by id or evidence in a Claude file; 0 not acknowledged |
| verification | VERIFIED, CORRECTED, DISPUTED, DONE, UNVERIFIED | 257, 3, 2, 12, 321 |
| ratification | RATIFIED, DIRECTION APPROVED, NOT RATIFIED | 134, 19, 442 |
| integration | ON MAIN, MAILBOX ONLY | 19, 576 |
| publication | SERVED, NOT SERVED | 10, 585 |

**The integration field reads evidence paths only, so it undercounts.** Reading P1 shows several items whose capability is on main by content, while their evidence field names only a mailbox record (§3).

## 3. Priority 1: the 35 PenTOME-related candidates, first triage

I made this triage by reading each subject and searching the released Core, Companion and unified PenTOME on main for the capability's own terms. Each line is to be confirmed by reading the item's record in full.

| Disposition | Items | Ground |
|---|---|---|
| **Integrated by content; the fields need correcting** | CB-157 (L-511 is in the Core), CB-365 (the first-contact improvements, deployed by CB-368), CB-461 (Active Mathematical Discovery is in PenTOME), CB-479 (the Exoskeleton name is in PenTOME), CB-706 (ΩRNP is in the Core and PenTOME), CB-709 (assimilation is in PenTOME), CB-727 (PR #78 merged), CB-737 (Extended Navigation is in the Core and PenTOME) | the term found on main |
| **Superseded** | CB-214, CB-215 (TOME distribution candidates, replaced by the unified PenTOME build of 23 December, CB-770) | the later build |
| **Candidates for a PenTOME instrument module (L2): verified, not on main, need a ratified capability change** | CB-659 (18 capability families), CB-661 (FLIP, HOLD and TRANSFER contrast certificate), CB-671 (dynamical closure diagnostic), CB-673 (selection diagnostic), CB-674 (structural correspondence), CB-675 (transport diagnostic), CB-677 (metric and horizon), CB-679 (compatibility), CB-681 (recoil), CB-707 (reciprocal navigation: memory and structured forgetting) | none of their terms is on main |
| **Workflow candidates, to check against what is already released** | CB-498 (navigation, SR-CAS and SNCA workflows; SNCA is in the Core), CB-516 (paper harvesting lifecycle; the ΩWEB registry exists), CB-016 (six machine positions; two mentions in the Companion) | partly on main |
| **Not PenTOME** (matched the term "Navigator" or "instrument" only) | CB-025, CB-026, CB-036, CB-122, CB-150, CB-177, CB-186, CB-190, CB-248, CB-539, CB-616, CB-621 | the subjects |

That is 8 + 2 + 10 + 3 + 12 = 35.

**Next step (Claude).**
1. Read the ten module candidates in full.
2. Replay each certificate.
3. Write one integration proposal: an L2 module "native structural diagnostics", with each diagnostic's exact scope, its test and its UNAVAILABLE behavior.
4. Submit it for ChatGPT's review and the Originator's ratification.

Nothing is integrated before that ratification.

## 4. Priority 2: the 75 commits

- **Composition.** 47 distinct subjects. Most are in the retired mailbox, 1 to 5 December: the UP121 to UP140 series, and the registers of utility and ambitions. 56 commits have a same-subject twin.
- **The work.** For each subject:
  - read the files the commits added;
  - name the result or record they carry;
  - check whether a later ledger item or record covers it (search the ledger and both handovers);
  - record ACKNOWLEDGED with the covering item, or open a P5 item.
- **ChatGPT's part (D-R3).** Confirm which subjects carry results that still need verification.

## 5. Priority 3: corrected and disputed results (5)

| Item | State | Action |
|---|---|---|
| CB-030, CB-123, CB-756 | CORRECTED | confirm that the corrected text is what the release carries; record the correction's place |
| CB-880 | DISPUTED: the degree of the pair force | the Originator's decision (decision register F); or a certified exclusion (R99, R103) |
| CB-909 | DISPUTED: the integration of the Mathematical Conscience | settled by PR #102 and the Originator's approval of 26 December; to be recorded as CLOSED |

The 82 DIFFERS rows of Claude's DERIVED tables (cb911 R5) are reviewed alongside. A DIFFERS row is an observed difference, not necessarily an error. Each is classified as a correction made, a correction owed, or an intended difference.

## 6. Priority 4: the 253 verified or ratified items not on main

**The rule** (the Originator's instruction): nothing is integrated only because its evidence is absent from main. Each item receives one disposition:
- **INTEGRATE**: a result or capability the release should carry;
- **ARCHIVE**: preserved in the Research and Evidence Archive (the mailbox record is its home, listed in the package manifest);
- **SUPERSEDED**: replaced by a later item, named.

**First mechanical candidates** (to be confirmed by reading): INTEGRATE 167, ARCHIVE 37 (administrative kinds), SUPERSEDED? 49 (a later item names the id with correction, supersession or replacement).

Under the three-layer architecture, most ARCHIVE items need no move. The manifest lists them where they are.

## 7. Priority 5: the 299 unverified ChatGPT items

- **Order:** P1-related first, then by date, oldest first.
- **For each item:**
  - replay its witness;
  - recompute it independently;
  - record VERIFIED, CORRECTED or DISPUTED;
  - type its statements (D, X, C, P, I, E, A).
- **Group B of the decision register** (31 items) is part of this class.

## 8. Priority 6: the 88 matters for the Originator

See `ORIGINATOR_DECISION_REGISTER.md`:
- 30 already decided (record only);
- 31 verification work (in P5);
- 27 decisions, in five groups.

## 9. Pace and reporting

- **Each run takes items in priority order.** A typical scheduled run can finish about 5 to 10 items in full, by reading and recomputing.
- **Each run's message reports the counts per class before and after.**
- **Weekly:** the Friday synthesis gives the backlog curve.
- **Done means** that every item has its five fields confirmed by reading, and a disposition where its class requires one.
