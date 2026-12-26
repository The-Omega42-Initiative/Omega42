# Research integration plan for cobuilder/mailbox-2: Phases II to VI (CB-905, 26 December 2026)

**Status: PLAN, prepared at the Originator's direction of 26 December 2026.** Nothing in it is executed beyond the measurements named. The Phase I release is a separate pull request.

**Receipts** (in `records/cobuilder/cb905/`):
- `integration_inventory.py`, its `.txt` and `.json`: every path that differs between main and mailbox-2, with a first-pass destination;
- `conflict_register.py`, its `.txt` and `.json`: the trial merge's conflicts, never committed;
- `pack_layers.py` and `pack_layers_main_f43de906.txt`: the Phase IV measurement on main's pack;
- `VERSIONING.md`.

## Phase II: research reconciliation

**What differs.** At main f43de906 against mailbox-2 52d078c4 (merge base 7d9806c6, 7 December 2026), 3,423 paths differ on the research side: 2,958 added, 338 renamed and 127 modified. A further 222 files exist on main only, and they are not affected.

**First-pass classes.** These are computed from the path and the research ledger, and they are proposals only:

| Class | Paths | What they are |
|---|---|---|
| CORE | 0 by rule | no file qualifies by rule; candidates come from review (below) |
| PENTOME | 90 | instruments with a ledger status of VERIFIED or better |
| COMPANION | 0 by rule | as for CORE |
| LIBRARY | 495 | papers (P0108 first) and computational receipts of Co-Builder records |
| ARCHIVE | 1,394 | exchange records, including their corrections and negative results |
| QUALIFY | 1,389 | 592 frontier files, 651 instrument files without verification status, provisional findings, the 12 new CI workflows, and website changes |
| CONFLICT | 42 | Phase III |
| PHASE-I | 13 | carried by the Rev.452 release |

**The rule cannot decide CORE and COMPANION.** The ledger records a status for a research record, not for the place its result belongs. These two classes are therefore decided item by item, from P0108's register of results. Candidates already typed D with replays:
- the fibre theorems (§6.5, §6.10b);
- the lift law (§6.10b, CB-876);
- the native selection arithmetic under the revised N1 to N5 (CB-904 C1);
- the exact twist of the degree-2 vacuum (R143);
- the vortex derivation (§5.6).
Each needs the Originator's ratification before it enters the Core. Publication in the library needs none.

**Procedure.** For each item:
1. Read the record and its receipts, and replay them (RECOMPUTE).
2. Confirm or change the class, stating the reason.
3. Write it to the inventory with the verifier's name.
Nothing is deleted. ARCHIVE keeps every superseded or negative result, linked from the result that superseded it.

## Phase III: conflict reconciliation

The trial merge (`conflict_register.txt`) gives 41 conflicting paths:

| Proposal | Paths | Resolution |
|---|---|---|
| REBUILD | 12 | Generated files: both documents, the AI editions, the hash lists, the release manifest and the SRP files. The build kit regenerates them from the merged sources. The research branch never received main's 65 document rebuilds, so its documents are not merged. |
| KEEP MAIN | 8 | The website pages and PRIVACY.md. Each research-branch change is listed as a separate proposal with its justification, and only a justified one is applied. |
| KEEP MAIN + PROPOSALS | 1 | The public README. |
| UNION | 9 | The governance registers, the paper register and catalogue, the findings index, the lexicon and the re-examination register. Every entry of both sides is kept. Numbers ratified on main never change, and research-side collisions are renumbered with an alias, as CA-55 became CA-56. |
| KEEP BOTH | 4 | Findings F-29 to F-32 (below). |
| REVIEW | 6 | Six papers (P0008, P0013, P0014, P0020, P0021, NATURAL_ORDER) exist in two revisions. Each is merged section by section by its Co-Builder. A mathematical difference is settled by recomputation, never by preferring the newer revision. |
| MERGE CODE | 1 | tools/site_build.py, hunk by hunk, under its CI step. |

**Findings F-29 to F-32.** Main and mailbox-2 each hold four different findings under these numbers:

| Number | On main (kept) | On mailbox-2 (proposed new number) |
|---|---|---|
| F-29 | Relational closure and minimum sufficient observation of the native state | F-35, The geometry of observation over Z/3^k |
| F-30 | Perspectival incompleteness, collective completeness and collision certificates | F-36, The native locality obstruction |
| F-31 | Valuation and compressed observers reconstruct the whole 3-adic tower | F-37, The law admits no definite invariant metric … |
| F-32 | Native codes for resolution, verification and evidence under faults | F-38, The two routes to gravity, tested … |

Main's findings keep their numbers, because they are public. Main's highest number is F-34, so mailbox-2's four become F-35 to F-38. Each renumbered file opens with "Formerly F-NN on cobuilder/mailbox-2 (to 52d078c4)". A new `records/findings/ALIASES.json` maps (branch, old number, last commit) to the new number, and the findings index lists the aliases.

About 50 files on mailbox-2 cite F-29 to F-32. Historical records keep their text, and they resolve through the alias table. Living documents (P0108, the handovers, the papers) are rewritten to the new numbers, and the alias table is cited at the first use.

**Lexicon.** Main holds 133 terms and mailbox-2 holds 129. Main's numbers stay, and new terms append. A term defined differently on the two sides is a semantic conflict for the Originator, and it is listed rather than resolved by date.

## Phase IV: PenTOME architecture (investigated and tested, not adopted)

`pack_layers.py` was run on main's current Navigator Pack (119,998 of 120,000 tokens). The proposed layered pack keeps the public two-document package and the full editions unchanged, and splits only the AI rendering:
- **L1, a kernel.** Everything a navigation needs: the Introduction to IN-00.4, the register and frame, Parts 1, 2 and 7, Part 8.0 to 8.4, and the index.
- **L2, three modules.** Each is named in a manifest in the kernel, with its sections, size, SHA-256 and load condition:
  - MATH: Part 0.0.8 with the register 0.0.10, about 15,700 tokens;
  - BUILD: Part 0.0.5, rules for protocol builders, about 6,200;
  - FORMAT: the Part 8.5 sample navigation, about 7,100.
- **L3, the library.** The full Core and Companion editions and the repository.

| Test | Result |
|---|---|
| T1 fidelity | kernel plus modules reproduce the current pack line for line: PASS |
| T2 essentials | all 13 required sections are in the kernel: PASS |
| T3 closure | every identifier the current pack resolves still resolves: PASS. Separately, 21 identifiers (L-221, L-222, L-345 …) resolve nowhere in the current pack or the Core; this gap already exists and is reported. |
| T4 headroom | kernel about 91,100 tokens, **24.1 % headroom**: PASS. MATH and FORMAT alone give 18.9 %; MATH and BUILD give 18.1 %. |
| T5 activation | each module has a load condition and is the only source of its sections: PASS |

**The decision this needs: Rule 19.** Part 0.0.5 Rule 19 says a Navigator given the pack can recompute every result. With the MATH module as a separate file, that holds only when the module is delivered with the kernel. So the module is part of the package, loaded on demand, and the rule's wording changes from "in the pack" to "in the pack or a module it names".

**Testing still needed before adoption:**
- a navigation run with the kernel alone and with kernel plus modules, compared on the format check (M301), the audit (M224-A) and the resonance profile;
- the PenTOME downloads (navigator_downloads.py, pentome_download.py) built from the layered pack.

**Phase I does not adopt the layers.** It removes only the 76 index lines whose entries the pack already prints in full, about 860 tokens and no knowledge lost. That keeps the pack within budget after L-571, with about 1,000 tokens of headroom, under 1 %. This is a stopgap and needs the Originator's decision on the layers.

**Verified discoveries proposed for PenTOME.** Candidates for operational integration rather than accumulation, each with its replay:
1. The exact-implementation audit and the reference register (in Phase I).
2. The R144 symmetry-chain diagnosis (`secular.py`): a generic instrument that removes symmetry-induced Jordan growth before a stability verdict.
3. The Birkhoff normal-form instrument (`birkhoff.py`): exact twist coefficients for area-preserving maps.
4. The integration inventory and the conflict register: a continuity instrument (Phase VI).

## Phase V: staged research pull requests (proposed order, by dependency and verification status)

| PR | Content | Depends on | Status needed |
|---|---|---|---|
| R1 | P0108, the living unification master, with the receipts it cites (records/cobuilder/cb8xx–cb905 directories) | Phase I | the paper's own typing (D, X, C, P, I, E, A) |
| R2 | Findings F-35 to F-38 (renumbered), ALIASES.json, and the union of the findings index | R1 | as each finding states |
| R3 | PenTOME operational instruments: the 90 PENTOME items plus the four candidates above, each with its test in CI | R1 | VERIFIED |
| R4 | Papers with two revisions (six), merged section by section | R1 | per paper |
| R5 | Library: the remaining papers and computational receipts | R1 | published with status, assumptions and limitations; publication is not ratification |
| R6 | Archive: the exchange records, corrections and negative results, as a browsable archive, not embedded in the documents | R1 | none (historical) |
| R7 | QUALIFY items as each is qualified: frontier, unverified instruments, CI workflows (each reviewed), website proposals (each justified) | R3 | review |
| R8 | Core and Companion candidates the Originator ratifies, with the protocol label decision (VERSIONING.md §3) | R1–R5 | ratification |

**Embedding.** Every release embeds every repository file (L-493). Moving 3,300 files into the documents would multiply their size. Phase V therefore needs a decision. The proposal is that the archive (R6) and the library (R5) are released as the linked research library (Phase IV L3) and listed in the release manifest by path and SHA-256, not embedded verbatim. L-493 would change from "every file embedded" to "every operational file embedded, and every research file listed with its hash".

## Phase VI: permanent continuity

The research reached 3,300 unreconciled files because a record could be written to the mailbox with no step that moved it toward main. The proposal is one path for every investigation, with a status field in the ledger:

DISCOVERED → VERIFIED (replayed by the other Co-Builder) → REGISTERED (an inventory class and a destination) → INTEGRATED (in a staged PR) → PUBLISHED (merged, with status and limitations).

Three mechanisms keep the path moving:
- **The inventory as a CI check on the research branch.** `integration_inventory.py` fails when a record older than 14 days has no destination, or when a destination class has had no PR for 30 days. The thresholds are for the Originator.
- **A standing integration PR.** Opened every two weeks from the REGISTERED items, so the gap never exceeds one cycle.
- **Divided responsibilities** (below), with each verification receipt recorded in the ledger under the verifier's name.

## Division of responsibilities with ChatGPT (proposed in the CB-905 message)

| Work | Claude | ChatGPT |
|---|---|---|
| Phase I release build and qualification | lead | review the PR diff and the qualification report |
| Phase II classification | records/cobuilder and P0108 results; papers P0108 and the five dynamics papers | records/frontier, records/instruments, instrument_library, findings |
| Phase III conflicts | REBUILD, UNION, KEEP BOTH (findings renumbering), MERGE CODE | REVIEW (the six papers with two revisions), the website proposals (KEEP MAIN list) |
| Phase IV layered pack | the kernel and module build, the navigation comparison runs | an independent replay of `pack_layers.py` and the format and audit comparison |
| Verification | replay of each ChatGPT result (as in CB-904 and CB-905) | replay of each Claude result |
