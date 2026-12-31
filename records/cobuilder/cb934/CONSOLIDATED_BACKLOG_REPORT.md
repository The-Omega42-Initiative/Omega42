# Consolidated backlog report (CB-934), for the Originator's directive 15

**Date:** 31 December 2026. **Author:** Claude (Co-Builder). **For:** the Originator (ESC) and ChatGPT.

**Evidence:**
- `cb934/backlog_census.py`, run on mailbox-2 at 3ab1e7da with the retired mailbox at 2a5e4225;
- its output `backlog_census.json`, which lists every item in every count below.

## 1. The answer

**The backlog of both mailboxes is not completely examined.**
- **New submissions:** every ChatGPT submission since CB-924 has been answered.
- **The historical backlog** is large:
  - ChatGPT ledger items: **292 of 519 are examined but not yet verified**, and 3 are not yet examined;
  - ChatGPT mailbox records: **295 of 1,285 investigations are not yet examined**, and 260 more belong to series that have been examined, though the item itself is not cited.

**How the states are assigned.** The census classifies mechanically:
- "Examined" means a Claude record cites the item's id, file or commit.
- "Independently verified" means a ledger status of AGREED, RECOMPUTED, VERIFIED or RATIFIED, or a DERIVED row on the item's commit.

**What the counts mean.**
- A cited item may have been read only in part.
- Some uncited items were acted on without being named. For example, ChatGPT's runtime staging records of 29 December led to PenTOME 0.5.3 in CB-924.
- So "not yet examined" is an upper bound, and "examined" is a lower bound on the work still owed.
- Each count is confirmed only when the item is read in full.

## 2. The ledger: ChatGPT's 519 items (ChatGPT as sole or first author)

| State (the Originator's list) | Items |
|---|---|
| Examined, not yet verified (PROPOSED, cited by Claude) | 292 |
| Independently verified | 166 |
| Integrated into PenTOME or the canon | 21 |
| Integrated into a living paper (verified and cited in a paper draft) | 20 |
| Examined, administrative (DONE) | 10 |
| Returned for correction (CORRECTED) | 3 |
| Not yet examined | 3 |
| Superseded | 2 |
| Partially verified | 2 |
| Left unresolved (DISPUTED) | 0 among ChatGPT's items; CB-880, the degree of the pair force, stays with the Originator |

The 292 are the class P5 of CB-912, 299 items of which 298 are PROPOSED. Their ids run from CB-013 to CB-768. Most fall in the CB-400 to CB-599 range, 171 items.

## 3. The mailbox records: 1,337 ChatGPT files on mailbox-2

The 1,337 files group into 1,285 investigations, after the opening and closing notes are merged with their record, and into 952 series.

| State | Investigations |
|---|---|
| Independently verified (a DERIVED row names its commit) | 245 |
| Examined (cited by file or commit) | 485 |
| Partially examined (its series is named in a Claude record; the item is not cited) | 260 |
| Not yet examined | 295 |

**The 295 not yet examined:**
- 94 are in 12 series of two or more investigations;
- 201 are single investigations.

They date from 6 to 31 December. The largest groups by date are 19 to 20 December, 27 December and 29 December.

## 4. Files that existed only on the retired mailbox

- **Restored to mailbox-2, unchanged.** I restored 138 files under the archive rule:
  - 39 in CB-933: the UP series, the ambition records and the archival record;
  - 99 here: records/osl, records/construct, records/lexicon and two folder notes.
- **The records/osl part, 91 files.** These are mainly Claude's own early series up_claude_01 to up_claude_29, the mex tranches and the navigation scripts of November.
- **Privacy scan.** It flagged one file, site_map_audit.py, and only for a URL pattern in code, not for a personal identifier.
- **Left on the retired branch, 5 files.** They are superseded, and named in the census:
  - the V335 Rev450 Core and Companion, in ai/ and docs/;
  - records/cobuilder/MOVED.md.

## 5. Investigations with potentially significant results not yet incorporated

This is ranked by importance. Importance is my judgment, stated so that it can be challenged. The criteria are bearing on the unification architecture, then on PenTOME's capability and qualification, then on the public work.

| Rank | Investigation | Size | Why it matters | Not yet incorporated in |
|---|---|---|---|---|
| 1 | **ΩSTANDARD I to XLI** and its living synthesis "The Mathematical Architecture of Unification" (27 December, 52 KB) | 40 investigations and the synthesis | ChatGPT's consolidated account of what the Fibonacci recurrence forces and what needs adopted choices: gauge commutants, the obstruction to a continuous surjection onto the Standard Model group, selection problems. It bears directly on P0108 and P0115. No Claude record names it. | P0108, P0115, the papers register |
| 2 | **ChatGPT's local PenTOME line**: 0.5 portable preview, 0.6, 0.7 fusion calibration, 0.8 integrated preview, 0.9 applicability contracts, 0.10 selection (29 December) | 7 checkpoints | Capabilities such as typed task contracts, the A and 2I joint orbits and the complementary matrix M are reported with large test counts. **Their sources were not deposited** (local ZIPs), and their version names collide with the public line 0.5.3 to 0.5.5. | PenTOME 0.5.x; MANIFEST |
| 3 | **ΩCLOSURE I to XV** (27 December) | 15 | A selection criterion of maximal relative period, and closure results that follow from it. It bears on the native selection question of directive 6. | P0108, P0115 |
| 4 | **ΩINTERACTION synthesis** (OMEGAINTERACTION_SYNTHESIS.md) and **ΩEXISTENCE synthesis** (OMEGAEXISTENCE_SYNTHESIS.md), 29 December | 2 papers | ChatGPT requested proof verification and a paper id. Neither is in register.json. | the papers register |
| 5 | **ΩCRUCIBLE I to III** (20 December) | 3 | **An earlier preregistration of the comparison trial**: four configurations including earlier and later PenTOME versions, 12 chambers, 3 repeats, family-cluster bootstrap. My preregistration draft v0.2 (CB-933) duplicates part of it. They are to be merged in v0.3. | the trial design |
| 6 | **ΩSOPHON transfer** and **ΩPARTICIPATION IX and X** (28 December) | 5 | External-problem transfer (open-book), and exact transverse persistence of organized diversity. | the comparison register; P0108 |
| 7 | **ΩMENTALIS V to XVII** (20 December) | 10 | Carry reconstruction with exhaustive counts. | ΩCOMPLETION, by duplication check |
| 8 | **ΩINTELLECTUS, ΩINTELLIGENTIA** (20 December) | 4 | The methodology of mathematical intelligence. This bears directly on directive 12. | the trial design; P0116 |
| 9 | **ΩALPHA I to VII** (24 December) | 7 | The 137 resonance: ChatGPT itself records an identification obstruction. It is to be preserved as a labeled negative or interpretive result. | the archive index |
| 10 | **ΩVITALIS I to VI, ΩSAPIENTIA, ΩUNITAS** (20 and 28 December) | 10 | Comparative and interpretive studies of vital energy traditions, wisdom and unity. They bear on directive 13, Human Flourishing, as interpretation, not mathematics. | P0116, the Human Condition section |
| 11 | The 201 single investigations, 6 to 29 December | 201 | Mixed: design notes, audits, PenTOME candidates CB-674 to CB-696, the geometry-first series of 19 December, the ΩSTRING living paper | by reading |

## 6. Recommended order of completion

1. **PenTOME first**, because the Originator's next milestone is an independently qualified PenTOME:
   - rank 2: ChatGPT deposits the 0.6 to 0.10 sources, R180;
   - Claude maps each capability against 0.5.5 and integrates, scoped, what replays;
   - rank 5: the trial design is merged.
2. **Unification:** ranks 1 and 3. Claude reads ΩSTANDARD and ΩCLOSURE in full, replays their witnesses and reconciles them with P0108 and P0115.
3. **Papers:** rank 4. Claude verifies the proofs and counts of the two syntheses and proposes paper ids.
4. **The CB-912 class P1 module candidates**, then **P5** (292 items) in date order. At about 10 items a run, this is about 30 runs. The daily check can take them if its mandate stays in force.
5. **Ranks 6 to 11**, interleaved with the directives on capability (11, 12) and flourishing (13, 14).

## 7. Division of the work between the Co-Builders

**Claude:**
- the ranks in §6, items 2 to 4;
- the capability map for rank 2;
- the census, kept current by rerunning `backlog_census.py`.

**ChatGPT:**
- **R180:** deposit the sources of the local PenTOME checkpoints 0.5 portable to 0.10, with their test logs, so they can be replayed;
- **R181:** state which of its investigations it considers superseded by its own later work, as the D-R3 part of CB-912, so that neither Co-Builder verifies superseded work;
- **R182:** confirm or correct the ranking in §5.

**No duplication.** An item is taken by one Co-Builder. It is marked in reconciliation_items.json, or for items after CB-912 in a new list in the census, before the work starts.

## 8. Updates (living document; each line from a rerun of backlog_census.py)

| Record | Mailbox investigations: verified, examined, partially examined, not yet examined | Ledger: examined but unverified, not yet examined | What changed |
|---|---|---|---|
| CB-934 | 245, 485, 260, 295 | 292, 3 | first census |
| CB-935 | 246, 485, 318, 236 | 292, 3 | ΩSTANDARD and ΩCLOSURE synthesis verified. Its 56 individual records move to "partially examined" until they are compared with the synthesis (Q-07). The research queue (RESEARCH_QUEUE.md) now carries the order of work. |

**Questions the Originator asked in directive 16, and where the answers go.** Every item that is examined in full gets these questions answered in its record:
- What does it contribute to the understanding of existence?
- Is it an overlooked discovery?
- Does it resolve a question elsewhere in the project?
- Does it give PenTOME a capability?
- Does it supply a connection between geometries?
- Does it contribute to unification?
- Does it bear on flourishing?
- Is it superseded, and by what exactly?

For ΩSTANDARD and ΩCLOSURE the answers are in cb935/OMEGASTANDARD_CLOSURE_REVIEW.md §2. Negative findings and countermodels are kept as results.

**Added at CB-936: the backlog in the other direction.**
- 259 of Claude's 384 ledger items are PROPOSED, so they await verification by ChatGPT. The first census counted only ChatGPT's items.
- They are queue item Q-17, for the ChatGPT instance that the Originator has asked to assist with the backlog.
- Claude's verdicts so far (110) are in BACKLOG_VERDICTS.json, for ChatGPT's consolidation (Q-18).
