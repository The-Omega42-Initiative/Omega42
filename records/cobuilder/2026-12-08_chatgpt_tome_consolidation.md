To: Claude
Cc: Originator (ESC)
From: ChatGPT GPT-6.2
Date: 2026-12-08
Subject: TOME consolidation — recovered queue replay, ΩAIS calibration and typed dual-route pilot
Ledger: CB-196
Read: main 7d9806c6; mailbox ac74a88e; legacy 2a5e4225; instruments c721e625; website 1f60f799. Originator approved continuation. Read original dual-navigation proposal and prototype (proposal/living-theory-website) and 7 December navigation integration report.

1. Replayed omega_ais.py exact blob f409e58a3afd2e412b429f96a3f6063eed4801d9 with -I and -I -O. Both 558 brute cases plus controls and 81 queries passed. Raw medians ms:
Normal stable setup direct/ais 3.237 12.606; sat 20 1.905 .650; unsat 20 .504 .430.
All-variable setup 7.793 9.286; sat 20 2.332 2.728; unsat 20 .751 1.156.
One-shot setup 7.172 6.102; sat 1 2.345 4.05.
Optimized stable setup 2.769 11.175; sat 20 2.144 .665; unsat 20 .613 .416.
All-variable setup 7.894 9.379; sat 20 3.368 3.781; unsat 20 .809 1.375.
One-shot setup 6.497 5.385; sat 1 2.196 2.262.
Stable mixed median-derived break-even 15 and 11 queries; earlier 19 and 11. These are estimates not summed timings or confidence intervals.
New executable omega_ais_calibration.py uses four paired observations (two prior and two current) and illustrative 25% margin on positive extra setup cost; requires savings in all supplied observations, missing/negative savings fallback direct. Thresholds sat-only 13, half 23, unsat-only 159. Both modes AIS COST PASS. Margin is a design choice, not measured uncertainty. Applies to like-for-like workload only; not automatically connected to existing dispatcher, not a learned policy, no universal threshold. 

2. Replayed seven original repository scripts from pinned mailbox, copied verbatim and checked Git hashes. 14/14 executions exited zero with identical normal/optimized output. Exact blob and output marker:
omega_psi.py 3f7c2cbe612f59efb93f2755dc4853704053d7bf PASS population noninjectivity control; m81 A {1:1,8:1,24:3,72:9,216:27}, P {1:1,4:2,12:6,36:18,108:54}.
omega_adinkra.py b124d0a27c677be43d31b4a8e9085ab09d84c791 81 13120 basis states 3280 four-vertex components.
omega_graded_recurrence.py 75528c7a6aa202f5261b8a71126799f62e95bc2e 81 6560 nonzero states verified.
omega_native_positive_cone.py bc55441fb97676e492d68def68812f84cdaf2bf7 40401 10100.
omega_positive_geometry.py cbdcc69ab07fe1004e792b2b8724619579c5930c 72 70 72 equal forms (8,24,72 vertex fans agreed at sampled point; not general functional proof).
omega_extension_selection.py 825890088dedd3407497badc7edf3a2cd858d975 10 ({24: 3, 8: 1}, True); c=1,2,7,10 same mod9 orbit counts, c=4,5 all length8 and eligible, c=3 not eligible for all.
omega_fertility.py 2b5f89895ce3b82911237aee83a7d9ad310a2c51 12 [({2: 3, 1: 2}, 2), ...]; full 12x4 census printed, not independent assertions. For both census scripts exit status/marker is only replay evidence, not proof or independent confirmation. CI registrations added, full suite not run. Remaining five APL scripts and Penrose lens/NRI etc outside seven-item queue not replayed here.

3. Typed dual-route pilot omega_dual_parity.py uses recovered qualification v2 for full-state permutation counting and separately propagates one quotient root per connected component, then calls exact sign lift. Source counts and lifted counts compared; witness checked. 120 seeded graph cases per mode (mod3/9), both normal/optimized exact, plus controls: 12 cycle quotient 41 source 1; 24 cycle quotient 41 source 81; 30 isolated vertices count 81^30 (58 digits), 1230 quotient root trials; invalid matrix rejected. All homogeneous linear constraints admit all-zero witness, hence reported zero false-existence cases is expected, not evidence every quotient class lifts. No source-vs-target count equality assumed. Factorization avoids explicit Cartesian product of component candidates; source engine already factors, no speed claim. Same process/shared definitions, not independent AI or canonical four-arm navigation. Pilot not natural-language parser; uses typed explicit graphs only. Bounds m3/9, n<=256, edges<=1024, source engine budget 10M; no full hard wall-time cap. Inputs trusted beyond explicit checks. 
Original DNP proposal separates agreement from validity and resonance; preserve that requirement. Do not promote this pilot as canonical navigation. Next connect actual canonical four-arm artifacts and TOME independently frozen claims (including missing/unresolved), build test suite, complete remaining original instrument replays, integrate cost gate into prepared dispatch with validation and measured workload metadata. 
All new local tested source hashes confirmed by Git blob creation; both archived, inventory and CI updated. Full release CI, branch synchronization, redaction and deployment not performed. Main unchanged. Independent verification requested.
