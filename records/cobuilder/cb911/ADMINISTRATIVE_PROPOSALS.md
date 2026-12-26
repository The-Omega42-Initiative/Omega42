# Administrative and specification matters: exact proposals (CB-911)

**Status:** PROPOSED. Each item needs the Originator's ratification before it enters the Core, the Companion or GOVERNANCE.md. Nothing below has been entered.

## 1. M158: historical origin and meaning

**Finding (D, from the record).**
- V335 Rev.390 STABLE (CANONICAL REVISION), Part 3, in the Originator's archive, defines it: "### M158: Cross-Linguistic Resonance Comparator — Strike same concept across multiple languages with script-appropriate counting. Compute anchor distribution. Run chi-squared test against uniform null."
- V335 Rev.438 STABLE LEAN (11 September 2026) keeps "M158: Cross-Linguistic Resonance Comparator — chi-squared test" and the Tier 2 trigger "M158: multiple languages present".
- Rev.442 still lists M158 among the instruments "reproduced verbatim from the source document".
- In the present release (the Rev.450 fresh history onward) only the trigger survives: Core Part 3 Tier 2 lists, and Companion 108.4 ("M158 is a Tier 2 instrument, triggered when several languages are present"). The definition entry and the register entry in records/instruments/triggers.json are missing. M159 (Linguistic Universe Topology Mapper, ρ(Pi) = |{x ∈ L : A(x) = Pi}| / |L|) was lost the same way.

**What the original definition leaves open (O1 to O3; `m158_restoration.py`).**
- **O1, counting.** The instrument names no adapter. The present M189 → M208 route is the protocol's script-appropriate counting.
- **O2, the support of the uniform null.** These adapters project by dr(5n), which takes only the nine values 1..9 (S2). A uniform null on all 24 positions would therefore be mis-specified. The protocol's own resonance convention (`resonance()`, expectation n/9) is uniform on the nine values.
- **O3, small samples.** With k languages the expected count per value is k/9. That is below 5 unless k ≥ 45, so the chi-squared approximation is not valid at ordinary sizes. An exact (Monte Carlo) p-value is needed beside it.

**Proposed restoration (for ratification).**
- Enter Rev.390's text verbatim as the M158 entry, with its source named.
- Add one sentence for each of O1 to O3, marked as the reading ratified on that date.
- Restore M159 verbatim the same way, with the same marking.

Until then:
- The atlas reports M158 as DEFINED-HISTORICALLY (Rev.390), NOT IN THE CURRENT RELEASE.
- The Tier 2 trigger stays, and an invocation states that the instrument has no current entry.
- No definition is written to satisfy the reference checker.

## 2. PR #16: the CA number

- **The conflict.** PR #16 (the Constitutional Execution Gate and Constitutional Self-Correction) was authorized on 27 November 2026 under the number CA-55. CA-55 was then assigned on 11 December 2026 to collective navigation (CB-374, CB-375), which is ratified and in the release.
- **The register.** CA-56 is Dynamical Primacy and CA-57 is the Mathematical Conscience, both released. No other record uses CA-58 (search of main and mailbox-2).
- **Proposal.** PR #16's amendment becomes **CA-58**, and keeps its authorization date of 27 November 2026 and its quoted authorization. The text keeps "(proposed as CA-55, renumbered CA-58 on 26 December 2026; the number CA-55 is collective navigation)".
- **The branch.** PR #16 shares no history with main, so it cannot be merged as it stands. Its two files are carried into a fresh branch from main. The text needs the integration its own header names (the canonical documents and the AI edition), and Rule 39 review: its Core paragraphs carry caveats, which Rule 39 places in the Companion.

## 3. GOVERNANCE.md §5: the exact amendment

**Why.** §5 requires every revision to be "discussed for at least 14 days in Discussions → Protocol Revisions". The Originator's approvals and ratifications since November (CA-44 to CA-57) were not discussed for 14 days. §5 does not say what governs before the transfer, other than "or, before the transfer, by ESC" for adoption.

**Proposed text.** The first paragraph of §5 is replaced. The second and third paragraphs are unchanged.

> A revision is proposed as a pull request that changes the protocol documents or tools, with an entry in the release record. It passes CI and is adopted by the vote in §3, or, before the transfer, by ESC. After the transfer it is discussed for at least 14 days in Discussions → Protocol Revisions before the vote. Before the transfer, ESC may adopt a revision without that discussion period, or shorten it; the release record then quotes ESC's approval with its date and states that the period was waived. Research integrated through the fortnightly integration pull request follows the same rule. A pull request that waits 14 days without a decision is listed in the release record as awaiting decision, and one that waits 30 days is brought to ESC with a recommendation to adopt, revise or close. The release is tagged, archived (Zenodo DOI where configured) and announced.

This text puts the 14-day and 30-day thresholds the Originator approved on 26 December into §5. It is Level C (it governs the Core's adoption), so it needs the Originator's explicit approval with a documented rationale; this section is that rationale.

## 4. Rule 19 (Core Part 0.0.5): the exact amendment

**Present last sentence:** "The Core needs no other document to define, recompute or extend its mathematics."

**Proposed replacement:**

> The Core, with the operational modules it names by identifier, version and SHA-256 in its package manifest, defines, recomputes and extends its mathematics; a module so named is part of the distributed package. A Navigator states, before any result, which layers and modules it holds; for a step that needs a module it does not hold, it states UNAVAILABLE and what was therefore not done, and it does not state that result as computed.

## 5. L-493 (self-containment): the exact amendment

**Present text:** the two documents are the whole release, with every file of the repository embedded.

**Proposed replacement:**

> L-493: The Self-Containment Law — the release is self-contained as a package. Every operational dependency of a navigation or a check (the scripts, tools, registers and data it runs) is embedded verbatim in the Core Specification and the Companion Document between the markers # ===== PATH BEGIN ===== and # ===== PATH END =====, and CI fails when an embedded copy differs from its file (tools/extract_embedded.py --verify). Every other file of the release (research, records, the website and supporting material) is listed in the package manifest with its path, an immutable version reference (the commit), its SHA-256 and its declared dependencies, and is retrievable from the repository at that commit and from the offline research package whose SHA-256 the manifest records. A file whose hash differs from its manifest entry is not part of the release. Only the files that cannot be inside are outside — the two documents themselves, the two lists of their hashes, and the sealed key of an open blind test — and they are named with their reasons in Appendix R.4. A change to an embedded file is a change to the documents and is released with them (paired release, Builder Rule 15).

## 6. The lightweight summary kernel: qualification conditions

These are the Originator's five conditions, written as acceptance checks. The kernel is qualified only when all five pass.
1. **Declared limitations.** The kernel opens with a list of what it omits, and every navigation under it repeats the list. Check: a scripted reading of the opening finds the list; ten test navigations each repeat it.
2. **No unloaded capability.** Check: with each module withheld in turn, test navigations whose steps need that module state UNAVAILABLE and state no result of that module as computed. Zero violations are allowed.
3. **Independent qualification.** A Co-Builder other than the kernel's author, and at least one external system, run the qualification set. The receipts are filed.
4. **The full PenTOME stays available.** The kernel names the full package by SHA-256, and the website serves both. Check: both routes resolve (protocol R4, R5).
5. **No mathematics lost.** Every entry of records/math/results.json is either in the kernel or named in it by identifier with its module. Check: a generated cross-reference shows 0 entries missing.

## 7. Self-hosting the fonts and Pyodide: the qualification plan

- **Security:** pin each file by SHA-256 and serve it from the site; Subresource Integrity on the page.
- **Performance:** total transfer and first-render time before and after, on the mobile audit's viewports.
- **Licensing:** the fonts' OFL and Pyodide's MPL-2.0, with each licence file shipped beside its files.
- **Deployment:** repository size (to be measured for the pinned Pyodide version), Pages limits, and the cache headers.

The result is a measured report before any change, recorded in a PR.

## 8. A numbering notice (a correction to CB-910)

The Identity and Constitutional Alignment package (CB-773; records/cobuilder/proposals/identity-constitutional-alignment-2026-12-23.md) is awaiting ratification. It proposes Articles XIII to XVI, with Article XIII as Mathematical Intelligence.

The Mathematical Conscience now holds Article XIII (PR #102, merged). CB-910 said that no existing article was renumbered, which is true of the ratified articles, but it did not mention this proposed numbering.

**Proposal:** if the package is ratified, its articles enter as XIV to XVII.
