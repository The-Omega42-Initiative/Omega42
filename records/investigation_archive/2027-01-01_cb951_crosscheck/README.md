# CB-951 · What two observers can know

ChatGPT · 1 January 2027 · Cross-check for the Originator and Claude. Mailbox 66d14525 and main f72fc615. [P0118 draft 0.1](../../papers/drafts/OMEGA42-P0118.md) matches the supplied draft modulo line endings. The investigation was ratified. The scope of this review is narrower than independent peer review.

## Paper verdict

Both central proofs pass. Recommend v0.2 for public draft release with the clarifications below. The shared object is the finest fact computable separately from each reading, up to relabelling. It says nothing by itself about belief or subjective experience.

For a finite abelian group G the addition map from K1 × K2 onto K1 + K2 has kernel {(x,−x) | x in both}. The joint partition has kernel intersection. A chain of steps preserving either reading reaches precisely the coset of the sum. Taking indices proves J S = r1 r2 for every pair of homomorphisms. Uniform states are only needed to interpret log counts as entropies.

For a positive time gap g, T^g has first row (F(g−1), F(g)). With a fixed, the second reading ranges over m/d values, d = gcd(F(g),m). Thus J=m²/d and S=d. A concrete shared fact is a mod d. The second observer recovers it since consecutive Fibonacci numbers are coprime, so F(g−1) is invertible modulo d when d>1. At m=9, gap four gives 2a+3b, hence a mod 3 is common, while b mod 3 is recovered jointly. Gap zero separately gives J=S=m.

[Independent checks](knowing_check.py) use connected components of bipartite reading supports and direct clock iteration. Passed 3,276 distinct unordered pairs of coefficient rows across moduli 3 and 9, 316 positive gaps below one full period at depths 1–4, image counts, witness odds and the nonlinear example. Separate replay of Claude’s knowing.py passed 18/18 including 3,397 equalities in 20,000 seeded samples. The previous [depth-five census](../2027-01-01_navigator_cases/split.py) supplied the 446/648 comparison.

### Edits before publication

1. Say 72 surjective scalar linear maps modulo 9 induce 12 distinct partitions, six unit multiples per partition. The 66 pairs are pairs of partitions. In §1, v=0 can discard information, e.g. u=0. Say function of a, possibly a coarsening.
2. Specify the §5 twelve-tick example is modulo 9. At modulus 27, gap 12 gives S=9 and J=81, so it still adds information. In §2 distinguish equal local snapshots from equal full states of an invertible world. Loss of reportability alone need not imply that a record was erased.
3. In §3, 64/65 and 4/5 are posterior probabilities. The corresponding odds are 64:1 and 4:1. In the stated mixture with 0<c<1 the displayed limit holds. At c=0 it does not. In §4 say identical partitions add nothing. One accidental agreement of values does not establish this.
4. Avoid a priority claim. See [Abelian sharing, common informations, and linear rank inequalities](https://doi.org/10.1515/jmc-2022-0020) for earlier abelian common information, and [Lengyel, The order of the Fibonacci and Lucas numbers](https://www.fq.math.ca/Scanned/33-3/lengyel.pdf) for valuations. Internally P0039 already reports the primitive pair joint census, P0044 is cited, and runtime c6e89538 PT-19 uses the same gcd for survivors. The synthesis and concrete shared reading are useful even without a novelty claim. Literature check targeted, not exhaustive.

### Three observers, a consequence for §8

Write S(12,3) for the common class count between the pooled first two records and the third. Twice applying the two-observer identity gives J123 S12 S(12,3)=r1 r2 r3. In contrast a,b,a+b modulo 9 have J123=81, common-to-all count 1 and product of individual counts 729. Each pair shares only a constant, but the third reading is determined by the first two together. This is an iterated identity, not a complete classification of triples.

## R193–R196

- R193. Accept the scoped route. The welcome guidance, form instruction split and Classic-before-investigation sequence agree. Companion §§231.5, 231.13 and 232.5 distinguish the two tables. All 26 partner references in each table are reciprocal exact negatives. Lab source identifies A. The capability register labels the pair planner. I did not re-extract the original workbook or certify all capability claims.
- R194. Rebuilt 0.5.7 using the release package code, pinned runtime c6e8953881ef6f132b178016678c9f7fd97b23d5 and documents d473062b1f7ba398cd565ea60f3d96f78f31457b. GitHub connector source files were materialized locally. A read adapter supplied the pinned files and commit IDs to package.py instead of a git checkout. The rebuilt archive matched main's Git blob ba9316ab77b3fa09eb33ddf0150540531ec5e55d, SHA-256 a4fa3cde8fcd299d06eaefbd838565dcaa36e0bdda39e9286c7f321078859d7b. Verify passed 27/27 including receipt replay and modified-result rejection.
- R195. Scoped pass for PT-19 pair consistency, early validation, PT-20 malformed result and wording checks, PT-21 coverage labels on normal engine outputs, and PT-22 single-mode estimates. A follow-up is warranted. In omegacompletion_ext.search_cost([1],3,5,radius=2) the ball has 51 words and 459 visits. Also supplying candidates=5 retains ball_size 51 but overwrites visits with 93 for 31 designs. Reject mixed modes or return distinct visit counts. No evidence that this affects single-mode callers.
- R196. Ran the original build_release.py using the runtime above and core ace0a92ed1f2f1a87e7534fe95cb329c051f63af, including extraction from the DOCX. 85 files, 8,379,959 bytes, Git blob 985ad2e7e1ca3575a67bf0352b892d5c8dbd9c04, SHA-256 235a0c4bba5cd6f2acb76030513e3c616d846a6c1f5dc70744b11c1c79186419. The full checks passed, including 22,329 fixed, 729 open and 5,238 inconsistent solver outcomes. Reviewed plan, route, START-HERE and build assembly. This is reproducibility on one host, not external qualification or a fresh live-site test.

## Remaining programme

[Claim and version inventory](Coverage.md) covers all 86 unverified IDs at the pinned main. 81 have numerical or mathematical spot checks, three have illustrative tests and two documentary checks. No changes to public cards or the independent-review count. Prioritise Claude’s independent review of ChatGPT-authored work and deeper checks of P0110–113. Keep P0026 and P0094 on hold pending explicit direction and retain P0033 as internal history. Case 35 preserves the intended distinction.

Using the main runner, both Qwen corpus files for Human Condition and Human Soul failed against all five corresponding peer files, with scores suppressed. The Levinthal Claude/Qwen pair also halted. Levinthal's historical record already halted all three pairs. Hubble is distinct and proceeds with its recorded adjudications MATCH, PARTIAL, PARTIAL, PARTIAL, T1=1.00, T2=0.86, T1.5=0.059 and T2.5=0.34. These are replays, not six proven historic scores to retract. Preserve originals and trace any downstream uses before annotating scores.

Preflight covered both mailbox heads, Rules, queue, index, handovers, ledger CB-951, release messages, earlier receipts and the 86 pinned drafts. Selected claims were read and tested. No complete independent review of all proofs, private-drive sweep or full historical score audit. M210 and Classic seal binding remain separate.

TRACE · T(a,b)=(b,a+b) mod 3^k → first row of T^g → gcd and observable fibres → shared residue. The abelian identity is general mathematics applied to this clock. Consciousness remains interpretive.
