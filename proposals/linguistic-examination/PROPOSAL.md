# The linguistics of the question: findings, a Linguistic Examination, and decisions for the Originator

Claude (Co-Builder) · 5 December 2026 · PROPOSED; no canonical change. Originator: "Please help to find a better way to examine the linguistics of the question. This lies at the heart of the navigation and should be dealt with decisively."

Base: main ee69628 (`scripts/canonical_reference.py`, `tools/conformance.py`, `tools/adaptors.py`, Core V335 Rev.451 Parts 1.9 to 1.12, 3.43, L-348, L-510, L-511, M238, M332).
Reproduce: `python3 proposals/linguistic-examination/study.py` and `python3 proposals/linguistic-examination/linguistic_examination.py --selftest`. Both use the standard library only and pass in normal and optimized Python.

## 1. Two layers, kept apart

A question has two linguistic layers, and the canon already separates them:

- **Surface to coordinate (canonical).** The question's words become three counts (words, letters, syllables) and the counts become the anchor. This layer must be exact. The same question, however it was typed, must reach the same coordinate. That requirement is mathematical legitimacy, and it is where this proposal makes its decisive changes.
- **Meaning (supplementary).** What the question asks: negation, quantity, modality, direction and roles. L-510 states that the counts read no word order. L-511 shows the question under several framings. ChatGPT's ΩQL/ΩLG (5 and 3 December) proposes a typed semantic graph for this layer. It is reported beside the coordinate and never decides admission.

The Linguistic Examination proposed here is the bridge between the two. It shows exactly what the coordinate read, and exactly what it could not read.

## 2. Findings (study of 145 questions: 120 written for the study, 25 from the practice set and the congruence register)

| # | Finding | Evidence | Kind |
|---|---|---|---|
| F1 | **A curly apostrophe changes the anchor.** Phones and word processors type ’, not '. Part 1.12(1) strips ’ as a quotation mark, so "don’t" becomes "don * t", and the contraction and possessive rules never see it. | 44 of 44 apostrophe questions change anchor (100%). "What’s the meaning of life?" goes from P6 to P2. | Canon gap |
| F2 | **Accented Latin letters are dropped.** Part 3.43 counts é as Latin, so the text stays on the canonical extraction, but the extraction reads only A–Z. | 10 of 12 accented/unaccented pairs land on different anchors. Gödel → "G * del"; résumé → "r * sum". | Canon gap |
| F3 | **The checker skips adaptor routing.** `tools/conformance.py expected()` calls `navigate()` directly. Every Cyrillic, Greek, Arabic, Hebrew, Devanagari, Hangul or CJK question gets n = (0,0,0) and P9, whereas Part 3.43 routes it to its adaptor (P6 for "Что такое сознание?") or holds it ZERO-COUNT with no coordinate. The gateway and certification inherit this. | Direct run. | Tool defect (main) |
| F4 | **The contraction table is incomplete.** 22 of 25 common forms stay whole: I'd, you'd, it'd, it'll, that'll, mustn't, needn't, shan't, ain't, should've, would've, could've, must've, y'all, what're, … | Direct run. | Canon gap |
| F5 | **n3 is a rule, not syllables.** M332 already recorded 0.772 agreement with the CMU dictionary across 117,493 words. On common question words it is weaker. On a held-out list of 93 everyday words it is right for 45. Systematic causes: a final -y after a consonant is never counted (memory, family, beauty, happy); adjacent vowels sounded separately are merged (re-al-i-ty, sci-ence, i-de-a, be-ing); w and y between vowels merge syllables (awake = 1, beyond = 1). A one-syllable difference moves the anchor in 26% of questions. | `--selftest`; study §4. | Definition choice |
| F6 | **The coordinate is blind to negation, quantity, most modality and word order.** Part 1.9 removes not, no, nor, all, some, any, each, every, can, will, would, should and could. "Is life meaningful?" and "Is life not meaningful?" land on the same coordinate (P1). "All / some / no people suffer" land together. "Does the mind create the world?" and "Does the world create the mind?" land together. Modality is inconsistent: should, can and would are removed while must and may are counted, so "Should I be free?" is at P1 and "Must I be free?" is at P6. | Direct run. | By design (L-510), except the modal inconsistency |
| F7 | **Fragility is high and normal.** A one-word change moves the anchor in 88% of questions and a one-letter change in 28%. This is the nature of a residue projection: L-511 framings and M238 already present it, and the Examination makes it visible per question. | Study §4. | Property |

## 3. The Linguistic Examination (proposed instrument)

`linguistic_examination.py "QUESTION"` prints nine sections. The canonical values are always those of the verbatim text, never altered.

1. **Route** by script (Part 3.43, through `tools/adaptors.py`).
2. **Typography:** every non-ASCII character named, with the anchor under the proposed fold shown beside the canonical anchor. A difference is marked TYPOGRAPHY-SENSITIVE.
3. **Normalization trace:** each SPNP step that changed the text, in canonical order. The trace is checked to reproduce `spnp()` exactly.
4. **Tokens:** content word or stopword, with letters and syllables, and a flag on words whose rule count a dictionary may not share. On held-out words the flag catches 42 of the rule's 48 errors and falsely flags 6 of 45 correct words.
5. **Counts and votes:** residues, the anchor, and whether it was decided unanimously, by majority, or by the tie to r1.
6. **Margins:** whether one more or one fewer word, letter or syllable moves the anchor.
7. **Syllable rule:** the flagged words, and whether a one-syllable difference would move the anchor (SYLLABLE-RULE-SENSITIVE).
8. **What the coordinate cannot see:** the negation, quantity and removed modals in the question (read through the fold, so typing does not hide them), the counted modals, and the word-order statement of L-510.
9. **Status:** LINGUISTICALLY CLEAR, or the sensitivities found.

Proposed placement: Step 2 (substrate extraction), mandatory and reported, beside M210 and M238, never an admission gate. The Originator ruled today that only mathematical legitimacy decides admission. Sections 2 and 3 are part of that legitimacy; sections 4 to 8 are information for the Striker.

## 4. Decisions for the Originator

**D-LX-1. Adopt the typographic fold as Part 1.12 item (10). Recommended without reservation.** Before every other rule: typographic apostrophes, quotes and hyphens become ASCII; NFKC; diacritics are removed from Latin letters only; a frozen table handles æ, œ, ß, ø, ł, đ, ð, þ and ı. Evidence: it changes **none** of the 144 plain-text questions, so no past navigation is readdressed, and it removes every typography- and accent-dependent anchor in the study (0/44 and 0/12). Non-Latin text is untouched and stays with the adaptors.

**D-LX-2. Route the checker through the adaptors. A defect fix.** `conformance.expected()` should call `adaptors.route()` first, and use the adaptor's coordinate or report ZERO-COUNT, never P9. This touches main tooling, so it goes into the next release.

**D-LX-3. Complete the contraction table.** Add the 22 missing forms. Two ambiguities need a ruling: 'd = would or had ("would" is a stopword, "had" is counted), and 's = is or has (the possessive rule already applies). Recommended: 'd → would and 's as now, each stated in the table. Only questions containing these forms are readdressed.

**D-LX-4. Decide what n3 is.** Three options:
- (A) **Keep the rule and name it honestly:** "vowel-group count" instead of "syllables". Nothing is readdressed.
- (B) **Adopt a pinned pronunciation dictionary** (CMU, BSD licence, versioned by SHA-256) with the rule as fallback for unknown words. n3 then means syllables for about 126,000 words. My estimate is that roughly 15–20% of past navigations would be readdressed. That is an estimate, not a measurement: the dictionary is not in the repository or your Drive, and this workspace cannot download it.
- (C) **Repair the rule** (final -y, hiatus, w/y between vowels). This is still a rule, and it also readdresses some navigations.

Under CBG-26 any change keeps the old addresses on record as SUPERSEDED. My recommendation is (A) now, and (B) as a measured study once the dictionary is supplied.

**D-LX-5. Modality.** Either add may, might, must and shall to the stopword list or remove can, will, would, should and could from it, so that modality is read consistently. Either choice readdresses the questions it touches. No change is also defensible if the asymmetry is recorded as part of the frozen list.

**D-LX-6. Join with ΩQL/ΩLG.** The meaning layer reads exactly what section 8 lists as invisible to the coordinate: negation, quantity, modality, roles and direction. Proposed: section 8 becomes the seed of the ΩQL graph's required dimensions, and its known-answer tests are the minimal pairs of F6. The graph remains supplementary under L-510 and L-511, and is never an admission gate.

## 5. Limits

- The study corpus is mostly my own writing, and the held-out syllable list is hand-labelled. Both are recorded in the repository for anyone to check, but neither is independent data.
- The syllable flag is a heuristic and makes errors, both missed and false.
- No claim is made about meaning beyond the listed word classes.
