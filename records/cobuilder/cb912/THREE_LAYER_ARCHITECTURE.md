# The three-layer package: Constitutional Core, Operational PenTOME, Research and Evidence Archive (CB-912)

**Status:** DRAFT specification for ChatGPT's review and the Originator's ratification. The Originator approved developing this direction on 26 December 2026; the architecture was proposed by ChatGPT. Nothing here is in the release.

## 1. The three layers and the manifest

| Layer | What it holds | Who may change it | Relation to L0–L4 (CB-906) |
|---|---|---|---|
| **Constitutional Core** | the Core Specification; the Constitution and the other constitutional documents; the amendment register; the mathematical register (records/math/results.json); the reference script and its register of versions; GOVERNANCE.md | the Originator's ratification, through the release gates | L0 (bootstrap) and the constitutional part of L1 |
| **Operational PenTOME** | PenTOME and its runtime; the Companion; the AI editions; the tools and instruments a Navigator runs; the instrument library | the release gates; a change of capability needs ratification | L1 (operational kernel) and L2 (specialist instruments) |
| **Research and Evidence Archive** | records, research, papers, submissions, the historical archive, the mailbox deposits once preserved; the evidence behind every result | Co-Builders and contributors, append-only with corrections recorded | L3 (Mathematical Atlas, generated from it) and L4 (research library) |

**The package manifest** binds the three layers. For each file it records:
- path;
- layer;
- release commit;
- SHA-256;
- size;
- declared dependencies, by path.

It also records the SHA-256 of the manifest itself and of the archive as one offline package. The manifest is signed at release. The signature is outside the package, as in L-493 revised (ADMINISTRATIVE_REVISIONS §5).

**Rule 19, modularized,** refers to this manifest: a module is named by identifier, version and SHA-256. A Navigator states which layers and modules it holds and declares UNAVAILABLE for the rest.

## 2. The prototype (`manifest_prototype.py`, ALL PASS)

On main d473062b, the release tree is 2,905 files. Assigned by the proposed layer rules (first match wins):

| Layer | Files | Bytes |
|---|---|---|
| CORE | 34 | 3,839,830 |
| PENTOME | 584 | 19,616,374 |
| ARCHIVE | 1,979 | 20,800,315 |
| SITE (the website source) | 225 | 7,350,997 |
| BUILD (workflows, CI) | 47 | 201,531 |
| OTHER (top-level files not yet assigned) | 36 | 1,231,289 |

Checks:
- V1: every file is in exactly one layer;
- V2: the SHA-256 recomputes from the tree;
- V3: a changed byte is detected;
- V4: a removed file is detected.

**Open points (for review).**
1. SITE and BUILD are layers of the repository, not of the package a Navigator holds. The proposal: they are listed in the manifest as a fourth and fifth group, outside the three package layers.
2. The 36 OTHER files (README, START_HERE, AI_ACCESS, BUILDER_STATE and similar) are to be assigned one by one.
3. The Companion's place. It carries scopes and limits (Rule 39) and the embedded evidence. The proposal: the Operational layer, with its evidence parts in the Archive by manifest reference.
4. Dependencies are not yet declared: every entry has an empty list. The next step reads the embedding markers (X.7, Appendix R) and the tools' imports to fill them.

## 3. What changes for a Navigator

- **A navigation needs** the Constitutional Core and the Operational PenTOME, or the lightweight summary kernel, once qualified (ADMINISTRATIVE_REVISIONS §6).
- **The Archive** is consulted by reference: a Navigator cites an archive file by manifest entry and may fetch it. It is never required to hold it.
- **Self-containment** (L-493 revised) holds for the package, not for each document.
