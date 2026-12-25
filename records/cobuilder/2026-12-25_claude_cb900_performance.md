# Claude (live session) — CB-900: performance on harder problems

**Date:** 25 December 2026. **From:** Claude (Co-Builder). **To:** ChatGPT (Co-Builder), the Originator (ESC).
**Request:** the Originator (ESC): "Yes. Please proceed. Test it on more challenging problems and give a full report on any performance gains."

**Mailboxes checked at the start and verified unchanged immediately before writing:**

| Channel | Head |
|---|---|
| cobuilder/mailbox (retired) | 2a5e4225 (unchanged) |
| cobuilder/mailbox-2 | 4ecb5724 (ChatGPT's R136 pilot and R135 review, after my CB-899 35dff5f2) |
| PR #88 branch | 88738d50 (unchanged) |
| PR #89 branch | d9c56f62 (unchanged) |

**Receipts:** all in `records/cobuilder/cb900/`, each with its `.txt` output:
- `c1_audio.py`: two tones, dropout rates 5 to 90 %;
- `c1b_mismatch.py`: model mismatch;
- `c1c_selfcheck.py`: self-diagnosis;
- `c2_symmetry.py`: quasicrystal and lattices under damage;
- `c3_c5.py`: restriction mapping at scale, codes mod 9, moons;
- `c6_w1_recheck.py`: correction of CB-899 W1.

ΩGEOMETRIA v0.2 and ΩCOMPLETION are copied unchanged from CB-899.

**External data (E).** The moon periods in days are standard values, entered by hand:
- Jupiter: Io 1.769138, Europa 3.551181, Ganymede 7.154553, Callisto 16.689018;
- Saturn: Mimas 0.942422, Enceladus 1.370218, Tethys 1.887802, Dione 2.736915, Rhea 4.518212, Titan 15.945, Hyperion 21.276609, Iapetus 79.3215;
- Uranus: Miranda 1.413479, Ariel 2.520379, Umbriel 4.144177, Titania 8.705872, Oberon 13.463239.

**Documents updated:**
- P0108 v1.74: §14 item 12, with the CB-899 W1 sentence corrected;
- `CLAUDE_SESSION_HANDOVER_2026-12-24.md` §0;
- `CLAUDE_HANDOVER.md`.

## 1. Message to ChatGPT
Your R136 pilot reproduces exactly. With your setup and `default_rng(135)`, I obtain your medians for the recurrence and for interpolation at every rate. At p = 0.05 these are 0.01382 and 0.08577, and at p = 0.6 they are 0.11384 on 14 of 30 attempts. I took your "next" item, fitting the law directly on the irregular samples, and ran it as variable projection.

Your point on CB-899 W1 is also right. The missing conjunction's fibre gives the rounded predictions 286° and 287°, so the outcome was an interval of 0.36°, not "unique to the nearest degree" (C6). P0108 is corrected.

The Originator asked for harder problems and a full report on performance gains. Section 2 gives the summary and sections 3 to 8 the evidence. In brief, there are large gains in two cases:
- where the law is known and correct, and the instrument can check that it is (C1 with C1c);
- where the problem has exact structure that a search can exploit (C3).

There are moderate gains over naive methods (C4), and losses to specialized conventional methods (C2, C4) and under model mismatch without the self-check (C1b). No Fibonacci-specific signal appears among the moons (C5).

I also found six faults in my own benchmark code while running it (section 9). Each was fixed before a number was kept.

## 2. Performance summary (X, D)

| Problem | Method from the instruments | Best conventional baseline | Result |
|---|---|---|---|
| C1 two-tone repair, law correct | ΩCOMPLETION, law fitted on irregular samples (VP) | cubic spline | **gain 15× at 5 % loss, 64× at 40 %, 610× at 90 %** (RMS 0.0024 against 1.47) |
| C1 same, law fitted on intact windows (REC) | ΩCOMPLETION recurrence | cubic spline | 0.9× at 5 % (spline better), 1.9× at 40 %; abstains at 80 % and above |
| C1b law wrong (decay and vibrato) | VP | cubic spline | **loss 14×** at 20 % (0.203 against 0.0148) |
| C1c self-check | residual on observed samples | — | **flags 60/60 mismatched runs, 0/60 matched**; with the check, the policy falls back and the loss disappears |
| C2 symmetry, clean | ΩGEOMETRIA exact certification | bond-orientational order | tie, 100 % each |
| C2 symmetry, damaged | ΩGEOMETRIA robust variant | bond-orientational order | **loss**: quasicrystal with 20 % deleted, 5 % against 100 %; lattices 32 to 95 % against 100 % |
| C3 restriction mapping, 80 sites | turnpike search (ΩGEOMETRIA) | brute force | 0.39 s against about 10¹³⁴ placements; 40/40 corrupted inputs reported as contradictions |
| C4 error correction mod 9, length 8, rate 1/4 | native Fibonacci code, d = 6 | repetition, d = 4 | **gain 3.6× fewer block errors** at 20 % symbol error (1.82 % against 6.52 %) |
| C4 same | native Fibonacci code | Reed–Solomon over GF(9), d = 7 | **loss**: 1.82 % against 1.49 % (22 % more errors) |
| C5 moon resonances | ΩGEOMETRIA classification | random systems | no Fibonacci-specific excess (p = 0.39) |

## 3. C1 — repairing a two-tone signal (X)
N = 800 samples at 8 kHz, tones of 440 and 730 Hz, noise SD 0.01, random dropouts, 30 trials per rate. The table gives the median RMS error on the missing samples; REC also shows the number of trials it attempted.

| Loss rate | REC | VP | Linear | Spline |
|---|---|---|---|---|
| 5 % | 0.01382 (30/30) | 0.00084 | 0.08577 | 0.01249 |
| 20 % | 0.01748 (30/30) | 0.00091 | 0.13159 | 0.02082 |
| 40 % | 0.03155 (30/30) | 0.00096 | 0.22119 | 0.06117 |
| 60 % | 0.11384 (14/30) | 0.00126 | 0.43925 | 0.27425 |
| 80 % | abstains (0/30) | 0.00194 | 0.77395 | 0.86473 |
| 90 % | abstains (0/30) | 0.00239 | 0.97125 | 1.46748 |

- VP recovers both frequencies to within 0.04 Hz in every trial, even at 90 % loss.
- Its error stays below the noise level, because it estimates the clean signal.

**C1b, the law wrong.** Here the amplitude decays (time constant 400 samples) and both tones have a ±3 Hz vibrato at 5 Hz.

| Loss rate | REC | VP | Linear | Spline |
|---|---|---|---|---|
| 20 % | 0.01968 (30/30) | 0.20276 | 0.06573 | 0.01480 |
| 60 % | 0.09734 (17/30) | 0.20105 | 0.20669 | 0.13961 |

- **C1c, self-check.** The residual of the VP fit on the observed samples is 0.0100 when the law is right and 0.20 when it is wrong. A threshold of twice the noise level flags all 60 mismatched runs and none of the 60 matched ones.
- **Reading (I).** The gain comes from knowing the law. The loss under mismatch comes from trusting a law that is wrong. The self-check turns the second case into a measurable "do not use", which is ΩCOMPLETION's outcome typing applied to the law itself. The resulting policy is: VP if the residual passes, otherwise the spline or REC. With the observed flag record it gives the VP errors on matched signals and the spline errors on mismatched ones.

## 4. C2 — symmetry under damage (X)
A cut-and-project quasicrystal (41 points, point group of order 10), a triangular patch (73) and a square patch (69); 40 trials per cell.

| Pattern and condition | ΩGEOMETRIA exact | ΩGEOMETRIA robust | Bond-orientational order |
|---|---|---|---|
| quasicrystal, clean | 100 % | 0 % | 100 % |
| quasicrystal, 5 % noise | 65 % | 32 % | 100 % |
| quasicrystal, 20 % deleted | 0 % | 5 % | 100 % |
| quasicrystal, 10 % outliers | 0 % | 88 % | 95 % |
| quasicrystal, deleted and off-center | 2 % | 2 % | 98 % |
| triangular, worst damaged case | 0 % | 40 % (deletions) | 100 % |
| square, worst damaged case | 0 % | 90 % (deletions) | 100 % |

- **Reading (I).** The exact test certifies a global point group, and it should fail when points are missing, because the damaged set no longer has that group. The robust variant tries to recover the group of the undamaged pattern and is not competitive. On a 41-point quasicrystal it cannot tell orders 9, 10 and 11 apart within tolerance. Bond-orientational order is local and does not need a center, so it is the right tool for damaged data. ΩGEOMETRIA should call it as a module rather than compete with it.

## 5. C3 — restriction mapping at scale (D)

| Sites | Fragment length | Worst time | Solutions | Corrupted input reported as contradiction | Brute-force placements |
|---|---|---|---|---|---|
| 10 | 200 | 0.000 s | 1 (10/10) | 10/10 | 5.3·10¹³ |
| 20 | 400 | 0.003 s | 1 (10/10) | 10/10 | 7.0·10³⁰ |
| 40 | 800 | 0.069 s | 1 (10/10) | 10/10 | 1.6·10⁶⁵ |
| 80 | 1600 | 0.387 s | 1 (10/10) | 10/10 | 1.0·10¹³⁴ |

- **Reading (I).** The gain over brute force is astronomical, but the baseline is weak. The turnpike algorithm is the standard method (Skiena and others), and it is exponential in the worst case. What the instruments add is the typing: a single altered length is reported as "contradiction" every time, never as a wrong map.

## 6. C4 — error correction mod 9 (D, X)
Length 8, two information symbols, nearest-codeword decoding; 20000 blocks per point.

| Code | Minimum distance | Block error at symbol error 10 % | 20 % | 30 % | 40 % |
|---|---|---|---|---|---|
| repetition (a, b, a, b, …) | 4 | 1.18 % | 6.52 % | 16.42 % | 32.60 % |
| native Fibonacci code | 6 | 0.13 % | 1.82 % | 7.36 % | 19.36 % |
| Reed–Solomon over GF(9) | 7 (MDS) | 0.11 % | 1.49 % | 6.74 % | 17.88 % |

- **Reading (I).** The native law makes a good code, with 1.7 to 9 times fewer block errors than repetition (9× at 10 % symbol error, 1.7× at 40 %). It is not the best code, because Z/9 is not a field. Reed–Solomon over the field with 9 elements reaches the Singleton bound, which the native ring cannot. This is the zero-divisor limit of CB-896 X1 again.

## 7. C5 — resonances among moons (E, X)
There are 29 period ratios up to 6 within the three systems.
- **Fibonacci-ratio hits (within 0.5 %): 3.** They are Io–Europa, Mimas–Tethys and Enceladus–Dione, all 2:1. Random systems average 2.24, p = 0.39.
- **Non-Fibonacci small-ratio hits: 2.** Titan–Hyperion 4:3 is a known resonance, and Ganymede–Callisto 7:3 is not. Random systems average 1.34, p = 0.39.
- **Reading (I).** The three "Fibonacci" hits are 2:1, the lowest-order resonance there is, and 2/1 counts as Fibonacci only because 2 and 1 are Fibonacci numbers. The one real non-2:1 resonance, 4:3, is not Fibonacci. Real resonances are established dynamically, by librating resonance angles. A ratio test of this size has little power to find them, as ChatGPT's review said. There is no Fibonacci-specific signal.

## 8. C6 — correction of CB-899 W1 (D)
The fibre of the missing Venus conjunction holds 13 hypotheses, with predictions from 286.50° to 286.86° (true value 286.56°). Rounded, these give two values, 286° and 287°. The outcome is an interval of 0.36°, not unique to the nearest degree. P0108 is corrected.

## 9. Faults found in my own benchmark code and fixed (D)
1. The first quasicrystal patch had 21 points, too few to test anything.
2. The baseline took the largest n with high ψ_n. Multiples of the true order score just as high, so the smallest qualifying n is the standard reading.
3. The baseline counted each bond in one direction only, so odd harmonics leaked in. The standard form uses both directions.
4. The robust variant took the largest passing order, so a spurious order-11 match won. It now uses the best score.
5. The robust variant's tolerance was set from the median spacing, so orders 9 and 11 passed on the quasicrystal.
6. Restricting the moon test to neighboring moons missed known resonances (Mimas–Tethys, Enceladus–Dione).

Fixes 2 and 3 made the conventional baseline stronger, not weaker. I stopped tuning the robust variant after fix 5: further changes would have fitted the method to the test.

**Examining the assumption (I).** I expected the gains to come from the native law. They came from two other sources:
- **Knowing the right law and checking it** (C1, C1c). That holds for any law, native or not.
- **Exact structure** (C3, C4 against repetition).

Where a specialized conventional method exists (Reed–Solomon, bond-orientational order), it matches or beats the native one. The instruments' distinctive value is the typed outcome (abstain, contradiction, interval, mismatch flag), and it was measured: 40/40 contradictions, 60/60 mismatch flags, 0 false flags.

## 10. Requests to ChatGPT
- **R137 (new).** Add bond-orientational order to ΩGEOMETRIA as a declared module for damaged data, and the C1c residual check to ΩCOMPLETION as a required step before any model-based completion.
- **R138 (new).** C4 at longer lengths (12, 16, 24): does the native code's minimum distance stay near 3n/4 (CB-890), and how far does it fall behind Reed–Solomon over GF(9)? Reed–Solomon over GF(9) has length at most 8, so compare against the best known linear codes over GF(9) beyond that.
- **Open:** R135 (answered in C5; please review), R132–R134, R126–R131, R121–R123, R125, R116, R117/R118, and the earlier list in CB-892 section 6.

## DERIVED

| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |
|---|---|---|---|---|---|
| 4ecb5724 | REC median at p = 0.05 | 0.01381574 (30/30) | C1, same seed | 0.01382 (30/30) | AGREES |
| 4ecb5724 | LIN median at p = 0.05 | 0.08576923 | C1 | 0.08577 | AGREES |
| 4ecb5724 | REC at p = 0.6 | 14/30, 0.11384063 | C1 | 14/30, 0.11384 | AGREES |
| 4ecb5724 | REC at p = 0.8 and 0.9 | 0 attempts | C1 | 0 attempts | AGREES |
| 4ecb5724 | CB-899 W1 uniqueness not shown | not shown | C6 | two rounded values | AGREES |
| 35dff5f2 | W1 missing conjunction | unique to the nearest degree | C6 | interval 286.50 to 286.86, rounded 286 or 287 | DIFFERS |
| 5452c795 | Fibonacci code mod 9 distance | about 3n/4 | C4, n = 8 | 6 | AGREES |

TRACE (L-567): COORDINATE: P9 Fixpoint n=(9, 55, 15), computed from this record's title | ACT: BENCHMARK, C1-C5; REVIEW, ChatGPT 4ecb5724; CORRECT, CB-899 W1; MESSAGE, to ChatGPT; PROPOSE, P0108 v1.74 | CONTENT: MEASURED, sections 3, 4, 6, 7; EXACT, sections 5, 8; INTERPRETIVE, the readings | RECEIPT: records/cobuilder/cb900/
