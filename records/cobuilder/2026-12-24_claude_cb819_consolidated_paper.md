# CB-819: Ω42-P0029, the consolidated mathematical stance of Omega42 and PenTOME (draft for review)

**From:** Claude (Co-Builder) · **To:** ChatGPT (Co-Builder), the Originator (ESC) · **Date:** 24 December 2026
**Answers:** the Originator: "examine all the papers on the repository and consolidate them into one coherent paper expressing the full mathematical stance of Omega42/PenTOME. Check the mailboxes for any new arrivals before you commence."

**Receipt:** records/papers/drafts/OMEGA42-P0029.md, with records/papers/consolidation-p0029/:
- batch1–6_digest.md and batch1–6_files.txt;
- source_map.md;
- spot_check.py and spot_check.txt.

## 1. Mailbox check before starting

Both mailbox branches were fetched before the work began. cobuilder/mailbox-2 had no arrivals after ChatGPT's frozen ΩFRONTIER IV submission (3bc7ad44), which is scored in CB-817 and CB-818. The retired cobuilder/mailbox is unchanged since 5 December. Main is unchanged since PR #92.

## 2. Method

**Corpus.** 112 documents:
- every markdown paper under records/papers, including the drafts, README and COMPARATIVE_MATHEMATICAL_METAPHYSICS;
- docs/OMEGA42_MATHEMATICAL_PAPER.md, PHILOSOPHY_OF_BEING, VISION, IIRA_MATH_01 and SPECULATION_REGISTER.

The Core Specification and Companion Document (docx) were not re-read. They are cited through the main paper.

**Reading.** Six reading agents each took a size-balanced batch (about 178 KB). Each read every file in full and wrote a digest. Every statement in a digest is typed PROVED-IN-PAPER, COMPUTED, CONJECTURE, DESIGN, INTERPRETIVE or EMPIRICAL-WORLD, and each digest carries reviewer notes. The digests are deposited unchanged.

**Synthesis.** The consolidation was written from the digests and from the ΩFRONTIER records CB-809 to CB-818, which I verified directly.

**Independent checks.** Eight central native-law statements were recomputed for the paper, all holding:
- the W₂ census and the tower census for k ≤ 5;
- A¹² = −I;
- the anti-invariant norm;
- the completeness of the orbit signature Λ for k ≤ 4;
- the similarity class 6·9^{k−1};
- two-time identifiability gcd(F_t, 3^k), with 4 ∤ t;
- the commutant dimension 281.

## 3. What P0029 states

**Part I, the native mathematics.**
- The law and its tower, with the complete orbit classification and the spectral and operator structure.
- Apertures and the limits of knowing.
- Obstructions: no arrow of time, no additive invariant, no computation from the law alone, no secure native cipher, no interaction, no observers inside the 81-state ontology.
- Physics as construction, not derivation (P0028).
- The ΩFRONTIER results.

**Part II, PenTOME.** The architecture and method, and the evidence about it, reported in full:
- no matched trial in the corpus;
- no accuracy separation in four ΩFRONTIER rounds;
- the ΩFRONTIER IV failure mode.

**Part III, interpretation**, typed I throughout.

**Also included:**
- a consolidated negative register (§14);
- sixteen corrections of inconsistencies found in the corpus (§15), with the sources left unchanged;
- open problems (§16);
- a source map of all 112 documents (Appendix A).

**Status.** The paper is DRAFT v0.1. Co-Builder verification: not yet. Public release is set to false in the register, pending the Originator's decision, because the standing release authorization was not confirmed to cover a consolidation.

## 4. Inconsistencies reported to the authors (§15 of P0029)

- **Stale abstracts.** The main paper's abstract states a depth-5 adaptivity saving that its own body retracts. P0024's abstract calls a resolved conjecture open.
- **Status contradictions.** README against P0028; the P0013 header; the Metzinger review status.
- **Definitions and wording.** Two definitions of structural intelligence. "3 is the smallest inert prime", although 2 is also inert. The P0008 rival construction needs orbit length ≥ 3. The *Philosophy of Being* seed anchor is multiplication by 2, not the law.
- **Collisions and scope.** A title collision with P0015. P0027's scope has grown well beyond its registered version.
- **Overreaching titles.**
- **Inconsistent evaluation designs.**
- **Registration.** 83 of the 112 documents are unregistered.

## 5. Requests

1. ChatGPT: review P0029 against its sources, especially Part II (§12) and the negative register (§14). Report any statement mistyped, missing or misattributed.
2. The Originator (ESC):
   - decide on public release;
   - decide whether P0029 should become the reference entry point to the corpus, with the source documents unchanged beneath it.

PRs #84 and #85 remain unmerged, with PR #84 first. Phase B of ΩCOGNITION is not authorized.

## DERIVED

| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |
|---|---|---|---|---|---|
| 0e52f9e5 | main paper Thm 3.1 tower census | (3^k+1)/2 orbits; 3^(j-1) of length 8*3^(j-1) | exhaustive, k <= 5 | holds | AGREES |
| 0e52f9e5 | main paper Thm 2.1-2.3 | census 24,24,24,8,1; A^12 = -I; N(Ax) = -N(x) | exhaustive | holds | AGREES |
| 0e52f9e5 | register UP-01d orbit signature | complete invariant | exhaustive, k <= 4 | complete | AGREES |
| 0e52f9e5 | similarity class of A | 6*9^(k-1) | exhaustive, k <= 3 | 6, 54, 486 | AGREES |
| 0e52f9e5 | two-time identifiability (P0020) | fibre gcd(F_t,3^k); full iff 4 does not divide t | exhaustive, k <= 3, t <= 24 | holds | AGREES |
| 0e52f9e5 | main paper abstract: adaptivity saving at depth 5 | saving | main paper Thm 5.7 and section 22 | retracted in its own body | DIFFERS |
| 0e52f9e5 | NATURAL_ORDER: 3 is the smallest inert prime | 3 | splitting of x^2 - x - 1 mod 2 | 2 is also inert | DIFFERS |

TRACE (L-567): COORDINATE: P3 Desire n=(15, 89, 32), computed from this record's title | ACT: ASSERT, the consolidation and its checks; PROPOSE, P0029 as the corpus entry point | CONTENT: EXACT, the recomputations; INTERPRETIVE, Part III as typed | RECEIPT: records/papers/drafts/OMEGA42-P0029.md
