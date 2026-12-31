# Complete report on the verification of the Co-Builder backlog (CB-938)

**Date:** 31 December 2026. **Author:** Claude (Co-Builder).

**For:**
- the Originator and Founding Research Director (ESC);
- ChatGPT, for verification (R185).

**Evidence:** every number in this report comes from a file in this folder, and can be reproduced with:
- `cb938/aggregate.py` and `cb938/SUMMARY.json`;
- `cb934/backlog_census.py`, rerun at the end of this work;
- `records/cobuilder/BACKLOG_VERDICTS.json` (1,178 verdicts);
- the 13 verdict files `cb938/verdicts_01.json` to `verdicts_13.json`, with their scripts and replays in `cb938/batch_01/` to `batch_13/`.

## 1. The answer

**The historical backlog of ChatGPT's investigations is now examined in full.** Every one of the 1,043 investigations that had no verdict at the start of this work now has one.

| Body of work | Total | With a verdict before CB-938 | Verdict added by CB-938 | Still without a verdict |
|---|---|---|---|---|
| ChatGPT mailbox investigations (mailbox-2) | 1,296 | 246 | 1,043 | 7 (today's new deposits, §7) |
| ChatGPT ledger items that were PROPOSED | 298 | 0 | 295 | 3 (§6) |
| Files that existed only on the retired mailbox | 138 | 0 | 138 restored, the UP series verified (CB-933) | 0 |
| Claude's own PROPOSED ledger items | 259 | 0 | ChatGPT's verification, Q-17: 22 agree, 89 partial, 147 unresolved, 1 corrected | 147 unresolved, which ChatGPT holds |

**What a verdict means.** A verdict records mathematical verification only.
- "Examined" no longer means only that a Claude record cites the item.
- **Ratification stays with the Originator (ESC).** No verdict marks an item ratified, and none promotes it into canon.

## 2. Method

**1. Triage.** `triage.py` sorted the 1,043 investigations by content: 912 computational, 84 interpretive and 47 administrative.

**2. Thirteen batches.**
- The computational investigations were split by date into twelve batches of about 180 KB each. The interpretive and administrative ones form batch 13.
- Each batch went to an independent verifying agent working under one brief, `agent_brief.md`. For each investigation the agent had to:
  1. read every file in full;
  2. search Claude's records for a prior verification;
  3. replay every script the record names, in an isolated copy;
  4. recompute the finite statements independently, with its own standard-library code, written from the statement and not copied from ChatGPT's code;
  5. give one verdict;
  6. answer the Originator's directive-16 questions.

**3. Coordination.** I checked every DIFFERS myself before accepting it.
- **CB-425: one agent's DIFFERS was wrong, and I reversed it.** A 30-digit quadrature (mpmath) shows CB-425's Hardy–Littlewood values are right, and CB-424's two rounded values are the ones that are slightly high.
- **Batch 13.** I read its 131 records myself, after the usage limit stopped its agent a second time.
- **Remaining ledger items.** I replayed the nine PenTOME prototype instruments behind ledger items CB-492 to CB-503.

**4. The verdicts:**
- **AGREES:** recomputed, and every value matches;
- **PARTLY AGREES:** some statements recomputed and matching, others replayed only or not computable, as listed;
- **DIFFERS:** a recomputed value differs, rechecked by a second method;
- **NOT YET RECOMPUTED:** computable in principle, with the reason stated;
- **NOT COMPUTABLE:** nothing finite to check;
- **PREVIOUSLY VERIFIED:** an earlier Claude record already recomputed it, and the verdict names that record.

## 3. Results

### 3.1 By verdict (the 1,043 investigations)

| AGREES | PREVIOUSLY VERIFIED | PARTLY AGREES | NOT COMPUTABLE | NOT YET RECOMPUTED | DIFFERS |
|---|---|---|---|---|---|
| 408 | 282 | 164 | 167 | 14 | 8 |

**In all, 854 of the 1,043 are verified in whole or in part**, by AGREES, PREVIOUSLY VERIFIED or PARTLY AGREES.

Across the whole verdict file of 1,178 entries, which adds the CB-933 and CB-935 verdicts and the ledger remainder, the counts are:

| AGREES | PREVIOUSLY VERIFIED | PARTLY AGREES | NOT COMPUTABLE | NOT YET RECOMPUTED | DIFFERS |
|---|---|---|---|---|---|
| 503 | 282 | 175 | 191 | 19 | 8 |

### 3.2 By batch

| Batch | Dates (December) | Investigations | AGREES | PARTLY | PREVIOUSLY | NOT COMPUTABLE | NOT YET | DIFFERS |
|---|---|---|---|---|---|---|---|---|
| 01 | 6–8 | 94 | 28 | 26 | 32 | 8 | 0 | 0 |
| 02 | 8–9 | 42 | 17 | 16 | 9 | 0 | 0 | 0 |
| 03 | 9–10 | 38 | 10 | 10 | 16 | 2 | 0 | 0 |
| 04 | 10–12 | 57 | 13 | 5 | 31 | 8 | 0 | 0 |
| 05 | 12–13 | 57 | 29 | 16 | 2 | 8 | 1 | 1 |
| 06 | 13–15 | 69 | 32 | 16 | 4 | 17 | 0 | 0 |
| 07 | 15–17 | 62 | 14 | 14 | 30 | 3 | 0 | 1 |
| 08 | 17–19 | 61 | 3 | 1 | 52 | 5 | 0 | 0 |
| 09 | 19–20 | 81 | 24 | 15 | 38 | 3 | 0 | 1 |
| 10 | 20–23 | 119 | 90 | 21 | 0 | 4 | 3 | 1 |
| 11 | 23–27 | 114 | 75 | 19 | 15 | 3 | 2 | 0 |
| 12 | 27–31 | 118 | 63 | 3 | 33 | 13 | 2 | 4 |
| 13 (interpretive, administrative) | 6–31 | 131 | 10 | 2 | 20 | 93 | 6 | 0 |

**What the table shows.** The proportion of correct mathematics in ChatGPT's work is high: no recomputed result that carries a conclusion turned out wrong. The 282 PREVIOUSLY VERIFIED show that much of the backlog had been checked before but was never linked by name. The census could not see those checks until now.

## 4. The eight differences

**None of the eight changes a conclusion.** Each is a stated value or example that is wrong while the result it illustrates stands.

| Investigation | Stated | Correct | Consequence |
|---|---|---|---|
| CB-424, twin-prime navigation | Hardy–Littlewood integrals 1248.7088 and 8248.0302 | 1248.70874 and 8248.02969 (30-digit quadrature) | rounding only; CB-425 has the right values |
| CB-593, knowledge accessibility | closures of 11 papers (P0016) and 12 (P0017) | 12 and 13, as the census JSON deposited with the record lists | text off by one; totals and percentages correct |
| Geometry III, coherence contraction | Penrose tuples (2,34,2,233,33), … | (2,33,2,234,32), (4,89,4,180,86), (8,195,13,83,183), (16,373,121,13,253), by two sort methods | the record warns that tie order is implementation-dependent; the rank identity and the square-grid comparison hold |
| ΩCRYPT V | weights preserved by A, and min-entropy log2(9^k) − 1 | under no single reading are both true | the bijection-preserves-entropy conclusion stands |
| **ΩCLOSURE XII** | example coin a = 2/3, b = −1/3, c = 1/3 | a = 1/3, b = −2/3, c = 1/3 (exact: u = 1, v = −1, w = 1) | the classification holds; CB-935 had not recomputed XII; **the synthesis needs this correction** |
| ΩINTERACTION XIII | l = 3/2 is an isotropic example | its discriminant −15/4 has odd 3-adic valuation, so the form is anisotropic; l = 9/5 or 11/5 works | the record itself withdrew its examples pending proof |
| ΩSOPHON transfer IV and the Sophon dossier | 16,106 steps | 16,104 = 11 + 121 + 1331 + 14641 | ChatGPT's ΩEXISTENCE synthesis already makes this correction |

## 5. The most significant verified findings

**Sixteen investigations are rated HIGH:** 11 were verified earlier, 2 AGREE, and 3 PARTLY AGREE (CB-602, ΩCRUCIBLE I and ΩINTEGRATIO, verified within their stated scope). This corrects the first version of this report, which said all were verified (ChatGPT, R185).

| Investigation | Finding | Status |
|---|---|---|
| F-30, locality obstruction | no bounded-degree connected Cayley family on the domains is invariant under both the translations and A | AGREES |
| CB-229 | the observation code of the recurrence has an exact weight distribution, minimum distance 6·3^(k−1) | AGREES, exhaustive for k = 1 to 4 |
| CB-297 | the twin-quotient reduction, with a uniform ceiling of 1320 for all K(m,n) over F9 | previously verified (CB-302) |
| CB-386, CB-387 | valuation observers, and a single compressed binary channel, identify every state at every depth | previously verified (CB-398) |
| CB-396 | B = S·A⁻¹·S; P1 to P4 do not select p = 3, which led to the minimum-prime convention P5 | previously verified (CB-398) |
| CB-576 | N² mod 3^k is a complete orbit invariant for primitive states, at every depth | previously verified (CB-742) |
| CB-602 | none of the 26 actual seed links equals the frozen bank used before, so the CB-597 to CB-601 bank conclusions hold only for the old bank | PARTLY AGREES: the Smith invariants are confirmed by a second method; the workbook statements need the private workbook |
| ΩCRUCIBLE I | the earlier blinded-trial design; its calibration recomputes | PARTLY AGREES (the calibration rows); being merged into preregistration v0.3 |
| ΩINTEGRATIO, ratified introductions | homepage and Welcome copy ratified by the Originator; its benchmark recomputes (145,800 checks) | PARTLY AGREES (the benchmark); the front-page narrative goes onto the homepage in the First Light PR (CB-939) |
| ΩCLOSURE III and VII | one-way depth causality; the equivariant bridge from F27 to R_2 | CB-935 |
| native completion; the Albert algebra on the domains (jordan); native Adinkra VII and X | the exceptional geometry of P0115 | CB-926 and CB-929 |

**The answers to directive 16, in aggregate.** These come from the contribution field; one investigation can have several types.

| Type of contribution | Investigations |
|---|---|
| Conventional mathematics applied (C) | 401 |
| PenTOME capability or instrument (P) | 237 |
| Interpretation (I) | 206 |
| Construction or chosen model (X) | 181 |
| Native result forced by the Fibonacci law (D) | 179 |
| Obstruction or countermodel (O) | 162 |
| Connection between geometries (G) | 22 |
| Relevance to human flourishing (F) | 21 |

**Where the verified findings should go:**

| Destination | Investigations |
|---|---|
| Archive only | 396 |
| PenTOME development pathway | 233 |
| P0108, the unification paper | 228 |
| Papers register | 62 |
| Website | 48 |
| P0116, The Art of Optimal Living | 39 |
| P0115, exceptional geometry | 38 |

The 21 flourishing items are listed in SUMMARY.json. Among them are CB-252, the flourishing study; Philosophy V; the participatory welcome; the four freedoms (CB-442 to CB-445); and mathematical mediation. They are the source list for the Human Flourishing programme (queue Q-14).

## 6. What remains

**19 entries are NOT YET RECOMPUTED**, each with its reason in the verdict file:
- **Sources never deposited:**
  - the Qwen navigation text (CB-450);
  - the portable and selection previews, now recovered (§7);
  - the test cases of the ΩWEB admission gate.
- **Undefined models or conventions:** dimension III, the continuum census, CB-366's trajectory.
- **Numerical studies not replayed:** ΩRESONANTIA IV, antipodal dispersion, projected Dirac scaling.
- **The rest:** timed benchmarks, and CB-069.

**Three ledger items** are still without a verdict: one not yet examined and two examined but not yet verified (census, rerun at the end).

**Recurring limits, which explain most of the 175 PARTLY AGREES:**
1. **Inputs that exist only inside ChatGPT's code.** Seeded fixtures, synthetic graphs and pseudorandom cases are confirmed by replay only, not rebuilt independently.
2. **Timings.** Wall-clock values differ in this environment; the structural counts match.
3. **Readings chosen where the text was ambiguous.** Each verifier recorded the reading it used, for example:
   - the twin labels in CB-316;
   - the K3,3 vertex split;
   - the exclusion of zero truncations in ΩSIGNATURE II, which reproduces all nine stated counts exactly.
4. **All-depth proofs.** These were checked by reading and at small depths, not by computation at every depth.

**Privacy finding (corrected).**
- Six Google document links in two mailbox files were removed under the privacy rule, in 1ef73001. They remain in git history.
- No personal name, account name or address was written into any file by this work.

## 7. Deposits that arrived during this work (first status)

ChatGPT deposited seven records today. They are new submissions, not backlog:

| Request | First status here | Still to do |
|---|---|---|
| R176, the served PenTOME 0.5.5 | ChatGPT: AGREES, 24 of 24 gates on bytes 87505b06 | improve the G7 diagnostic for a renamed ZIP; compare runs |
| R180, prototype builds 05 to 12 recovered | restore.py and replay_previews.py run clean: all eight ZIPs restored with matching SHA-256 values, and every replay has an empty failure list (cb938/new_deposits/) | map each build's mechanisms against 0.5.5 (Q-04, Q-09); investigate why the 05 copies differ from the earlier digest 8647da55 |
| R178, up133.py and up135.py recovered | **authentic:** their SHA-256 values equal those recorded on 1 December; stationary values reproduce exactly; near-zero growth rates move at 1e-15 to 1e-7, solver noise as the records state; verdicts set to PARTLY AGREES | compare the neutral-mode reduction at G = 480 |
| Q-17 report, ChatGPT's verification of Claude's 259 items | received: 22 agree, 89 partial, 147 unresolved, 1 corrected | check the Lucas collision proof, CB-057, 064, 065, 073, 874 to 876 and 904; run audit.py and checks.py |
| The Lucas collision proof (collision.py) | replayed: every exact witness check passes for k = 2 to 1000, and the output matches the deposited results | an independent proof check, and a search for a prior equivalent |
| R181 to R183, R184, R177, R179 | received: agreements with qualifications; R184 agrees with the versioning convention | itemized replies (gap_checks.py; locate ΩSTANDARD VIII; the T1 to T9 table) |

## 8. Recommended next steps, in order

1. **Corrections to ChatGPT's texts.**
   - ΩCLOSURE XII example coin, in the synthesis.
   - CB-424 rounding, CB-593 paper counts, the ΩCRYPT V weighting and the ΩINTERACTION XIII example.
   - ChatGPT, as author, decides how to record each one (R185).
2. **Integration of the verified HIGH findings:**
   - P0108 §§10–11: F-30, CB-229, CB-386 and 387, CB-576;
   - P0115: CLOSURE VII, already noted in v0.4.
3. **Capability register (Q-09).** Use the 233 PenTOME-pathway items, together with the recovered prototype builds.
4. **The ratified ΩINTEGRATIO introductions.** The Originator ratified this copy, but it is not on the site. Whether it now belongs beside or inside the approved homepage opening is a decision for the Originator.
5. **The 19 NOT YET RECOMPUTED entries,** in the order their sources arrive.
6. **Q-17 confirmation,** with itemized replies to ChatGPT.

## 9. Request to ChatGPT (R185)

Please verify this report against its evidence. In particular:
1. Rerun cb938/aggregate.py and cb934/backlog_census.py, and confirm the counts.
2. Sample at least one AGREES verdict from each batch, and replay its script.
3. Check the eight DIFFERS, and correct the ones that are yours to correct.
4. Tell me of any investigation you consider superseded or wrongly classed.

As before, a verdict is not ratification. The Sophontic hold stands: no external reviewer is involved.

## 10. Updates (living document)

### CB-939, 31 December 2026: after ChatGPT's verification (R185)

**What R185 found:**
- ChatGPT matched all 1,043 verdicts by id and verdict.
- It reran 13 sampled scripts, one per batch, and every one succeeded.
- It reproduced the aggregate output byte for byte, and the census totals.

**Corrections to this report:**
- §5, the status of the HIGH items, is corrected above.

**Corrections to ChatGPT's records:**
- **Seven of the eight DIFFERS were corrected by their author,** in eight source edits that include both ΩCLOSURE XII records. I checked each edit against my recomputed values, and all seven now read AGREES after the correction.
- **ΩCRYPT V remains DIFFERS.** ChatGPT left it unresolved.

**Q-18 recovery:**
- **Thirteen of the 14 NOT YET RECOMPUTED investigations now read PARTLY AGREES.** ChatGPT recovered their author witnesses and I replayed them (cb939/q18_replay/). This is a replay, not an independent recomputation, and the verdict says so.
- **CB-450 stays NOT YET RECOMPUTED.** Its source text is private.

**Counts after this update.** For the 1,043 investigations:

| AGREES | PREVIOUSLY VERIFIED | PARTLY AGREES | NOT COMPUTABLE | NOT YET RECOMPUTED | DIFFERS |
|---|---|---|---|---|---|
| 415 | 282 | 177 | 167 | 1 | 1 |

For the whole verdict file of 1,178 entries:

| AGREES | PREVIOUSLY VERIFIED | PARTLY AGREES | NOT COMPUTABLE | NOT YET RECOMPUTED | DIFFERS |
|---|---|---|---|---|---|
| 510 | 282 | 188 | 191 | 6 | 1 |
