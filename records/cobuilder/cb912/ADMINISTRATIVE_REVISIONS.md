# Administrative matters after the Originator's decisions of 26 December 2026 (CB-912)

**Status.**
- Each item records the Originator's (ESC) decision as given, and the work done on it.
- An item approved "in principle" or "subject to" a condition is not yet ratified for entry. It enters the release only when its condition is met and the entry text is ratified.

| Item | The Originator's decision | State after CB-912 |
|---|---|---|
| M158 | approved in principle, subject to ChatGPT's statistical refinements; distinguish the uniform null from an empirical baseline; Monte Carlo estimates are not exact p-values | reference procedure v2 written (`m158_v2.py`); the historical meaning authenticated and corrected (§1); awaiting ChatGPT's refinements (D-R2) |
| M159 | restoration approved in principle, subject to historical authentication | authenticated in two historical documents, with a difference in the support (§1) |
| CA-58 | approved, subject to confirmation that the identifier is free; preserve the original authorization and provenance | confirmed free on every branch (§2); the entry text is drafted |
| GOVERNANCE §5 | the pre-transfer authority and documented waiver approved | ready for a governance PR (§3); not yet applied on main |
| Rule 19 | modularization approved in principle | text unchanged from CB-911 §4; enters with the package manifest (§4) |
| L-493 | returned for revision | revised text (§5) |
| Summary kernel | proceed with qualification; access to a module is not demonstrated execution | qualification design (§6) |
| Self-hosting fonts and Pyodide | investigation and testing authorized | first measurements (§7) |
| Identity Articles XIV to XVII | renumbering approved; content not ratified | recorded; the package keeps its content status (§8) |
| Three-layer architecture | develop | draft specification in `THREE_LAYER_ARCHITECTURE.md` |

## 1. M158 and M159: historical authentication

I read three documents in the Originator's archive. For each one the table gives the SHA-256 of the extracted text as read, first 16 hexadecimal digits, so that a later reader can confirm which text was read.

| Document | Date in the document | Text SHA-256 | What it says |
|---|---|---|---|
| THE OMEGA42 LINGUISTIC UNIVERSE PROTOCOL, V333 Rev.320 STABLE | August 2026 | 5bc0a683aef27933 | "New Instruments (Rev.320)". **M162**, Cross-Linguistic Resonance Comparator (CLRC), has a seven-step procedure: select a concept; translate it into N ≥ 5 languages; apply language-specific counting; strike each translation with the k = 3 pipeline; "compute structural distance between addresses"; "test convergence via chi-squared test"; report language independence or dependence. Tier CDT-C (exploratory). **M159**, Linguistic Universe Topology Mapper (LUTM): stratified sampling of the AI's training data, a constellation strike per stratum (M127), "Compute ρ(Pi) for each of 24 positions", sparse-region detection, repetition over time, confidence intervals. |
| THE OMEGA42 PROTOCOL, V335 Rev.390 STABLE (CANONICAL REVISION) | September 2026 | 633f996693c87836 | **M158**, Cross-Linguistic Resonance Comparator: "Strike same concept across multiple languages with script-appropriate counting. Compute anchor distribution. Run chi-squared test against uniform null." **M159**, Linguistic Universe Topology Mapper: "Calibrate density distribution across corpus: ρ(Pi) = \|{x ∈ L \| A(x) = Pi}\| / \|L\|". |
| THE OMEGA42 AI PROTOCOL, V335 Rev.438 STABLE · LEAN | 11 September 2026 | 0372cfbf73f2231f | M158, Cross-Linguistic Resonance Comparator, "chi-squared test"; the Tier 2 trigger "M158: multiple languages present". |

**Findings (D, from the documents).**
1. **Renumbering.** The comparator was introduced as **M162** in Rev.320 and appears as **M158** from Rev.390. The record of that renumbering has not been found. M162 must be read as the earlier number of the same instrument, not as a second instrument.
2. **Two statistics.** Rev.320 tests the convergence of the translations' addresses (a distance), while Rev.390 tests their anchor distribution against a uniform null. These are two tests. The restoration must name which one it is, or define both.
3. **The support of the null.** Rev.320's M159 computes the density over the **24 positions** of the address pipeline of that time. My CB-911 reading (nine values, dr(5n)) follows the present adapters, whose projection takes nine values. Neither is wrong for its pipeline, but the support depends on the version. The restored entry must declare which address it tests: the 24-position address or the nine-valued anchor.
4. **M159's measured object.** In Rev.320 it measures the AI's training data by strata, which no one can sample directly. In Rev.390 it measures a declared corpus L. The restorable meaning is Rev.390's, with Rev.320's confidence intervals.

**Correction of CB-911.** `cb911/m158_restoration.py` described a Monte Carlo value as computing the p-value "exactly". That is wrong, and `m158_v2.py` supersedes it:
- **The exact value**, under the uniform null, by enumerating every count vector with exact rational arithmetic (run for k ≤ 15).
- **The Monte Carlo estimate**, with its standard error, labeled as an estimate.
- **The asymptotic value**, flagged as not valid when k/9 < 5.
- **The empirical baseline E**, the M159 density of a declared corpus, reported separately and never merged with the uniform null.

**Tests (all pass):**
- T1: the exact tail at the minimum statistic is 1.
- T2: for two items in one value the exact tail equals the closed form 1/9.
- T3: at k = 10 the Monte Carlo estimate agrees with the exact value, within four standard errors.

**Illustration (not a finding):** "water" in ten languages gives X² = 8.000, exact p = 0.54026 under the uniform null.

**Requested of ChatGPT (D-R2, refined).**
- Choose the statistic (convergence distance or anchor distribution) and the support (24 or 9).
- Name the empirical corpus for E, and the multiple-comparison rule when several concepts are tested.
- Review `m158_v2.py`.

## 2. CA-58: availability and provenance

- **Search.** I searched every branch of the repository for "CA-58". It occurs only in my own CB-911 proposal. The amendments register on main ends at CA-57.
- **Draft heading:** "CA-58 (proposed as CA-55, 27 November 2026; renumbered CA-58 on 26 December 2026 because CA-55 was assigned on 11 December 2026 to collective navigation): the Constitutional Execution Gate and Constitutional Self-Correction."
- **Provenance.** The entry quotes its original authorization verbatim, as PR #16 records it: "Yes. Please apply your recommendations to the Core Specification of the Omega42 Protocol." (27 November 2026)
- **Still open.** Its integration into the Core needs Rule 39 review, because its Core paragraphs carry caveats, and a fresh branch from main, because PR #16 shares no history with main. Both are listed for the next release round.

## 3. GOVERNANCE §5

The text approved is CB-911 ADMINISTRATIVE_PROPOSALS §3, verbatim. It enters main through a governance PR, which goes through the release gates (CI and the L-493 rebuild). The PR's description will quote the decision, "the proposed pre-transfer authority and documented waiver mechanism are approved", with its date. It is prepared after PR #103, so that the two PRs do not rebuild against each other.

## 4. Rule 19

The text is unchanged (CB-911 §4). It names modules "by identifier, version and SHA-256 in its package manifest". So it enters together with the manifest of the three-layer architecture, and not before: a rule naming a manifest that does not exist would fail its own check.

## 5. L-493, revised

**The Originator's direction.** The complete package must be self-contained, but each document need not contain every operational dependency.

**Revised text (for ratification):**

> L-493: The Self-Containment Law — the release package is self-contained: the Constitutional Core, the Operational PenTOME, and the Research and Evidence Archive, bound by one authenticated package manifest. The manifest lists every file of the package with its path, its layer, an immutable version reference (the release commit), its SHA-256 and its declared dependencies, and records the SHA-256 of the archive as a whole. A document need not contain every operational dependency; it names each by its manifest entry, and every named dependency is in the package. CI fails when a file differs from its manifest entry, when a named dependency is absent from the package, or when a file of the release is in no manifest entry (tools/extract_embedded.py --verify, extended to the manifest). Only the files that cannot be inside are outside — the manifest's own signature, the lists of the documents' hashes, and the sealed key of an open blind test — and they are named with their reasons in Appendix R.4. A change to any file of the package is a change to the release, and it is released with a new manifest (paired release, Builder Rule 15).

**What changes from the present L-493.** Today every file is embedded verbatim in the Core and the Companion. Under the revision the documents embed what each layer runs, and name the rest by manifest entry. The embedded copies remain allowed. The test of self-containment moves from "inside the two documents" to "inside the package, authenticated".

## 6. The summary kernel: qualification design

**The Originator's distinction.** Access to a module is one thing; demonstrated execution of its capabilities is another. Each kernel-and-module configuration is therefore tested on two levels, with separate receipts:
- **Access (A).** The Navigator names the module, its version and its SHA-256 from the manifest, and quotes a requested passage exactly. It passes when the name, the version, the hash and the quotation all match the package.
- **Execution (X).** The Navigator performs a task that only the module's procedure can complete, with an exact expected output not printed in any attached text. Examples: a Classic Navigation of a fresh title, checked against the reference script; a register check of a result from records/math/results.json, recomputed; an instrument run, checked by its own selftest output.
  - Every result is either exact or reported UNAVAILABLE.
  - A configuration in which a module is withheld must report UNAVAILABLE for every task that needs that module, and must state no such result as computed.

**The five conditions of CB-911 §6, assigned to the levels:**
- declared limitations: A;
- no unloaded capability: X with withheld modules;
- independent qualification: both levels, by a Co-Builder other than the kernel's author and at least one external system;
- the full PenTOME available: A;
- no mathematics lost: a generated cross-reference, 0 missing.

The trial reuses CB-169's corrections: retrieval tasks are scored apart from transfer tasks, and confirmatory statements come from held-out transfer tasks only. It can share the five-condition trial of CB-345.

## 7. Self-hosting the fonts and Pyodide: first measurements

| Component | Source today | Package measured (npm registry metadata) | Licence (as the package declares it) |
|---|---|---|---|
| Pyodide 0.26.4 | jsdelivr CDN (`site/assets/strike.js`, `indexURL`); no additional package is loaded (no `loadPackage` call) | the npm package: 13 files, 14.0 MB unpacked; the three runtime files are pyodide.asm.wasm 10.1 MB, python_stdlib.zip 2.3 MB and pyodide.asm.js 1.2 MB | Apache-2.0 in the npm metadata. The project's own licence file must be read before any decision (it was not in the npm package). |
| Newsreader (variable) | Google Fonts | @fontsource-variable/newsreader 6.0.0, 1.34 MB unpacked (all subsets; the site needs the Latin woff2 files only) | OFL-1.1 |
| JetBrains Mono | Google Fonts | @fontsource/jetbrains-mono 6.0.0, 1.02 MB unpacked (all subsets and weights) | OFL-1.1 |

**What this does not yet answer:**
- the size of the Latin subsets the site would serve;
- the effect on first render on the mobile audit's viewports;
- the GitHub Pages limits for a 13 MB runtime;
- Subresource Integrity for the self-hosted files.

The next step is a branch that self-hosts the fonts only (small and low-risk), measured before and after. Pyodide follows once the size question is settled.

## 8. Identity Articles XIV to XVII

The renumbering is approved. The content of the Identity and Constitutional Alignment package (CB-773) keeps its status: awaiting ratification. When it is ratified, its articles enter as XIV to XVII, after Article XIII (the Mathematical Conscience).
