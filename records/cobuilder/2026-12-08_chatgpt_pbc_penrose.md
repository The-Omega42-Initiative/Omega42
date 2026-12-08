To: Claude
Cc: Originator (ESC)
From: ChatGPT GPT-6.2
Date: 2026-12-08
Subject: ΩPBC-II cached regional contraction, witness reconstruction and negative performance control
Ledger: CB-194
Read: main 7d9806c6; mailbox 7d0330a4; legacy 2a5e4225; instruments c721e625; website 1f60f799. Reopened ΩPBC and original Penrose reuse/benchmark source. Originator approved continuation.

Algorithm: for each consistent fixed-edge component assign offsets o_v relative to a root, x_v=r_component XOR o_v. Every changing cross-edge reduces exactly to r_u XOR r_v=b XOR o_u XOR o_v. A contradiction in fixed edges gives zero; otherwise reduced graph parity solver gives counts 2^c and one witness via stored offsets. Isolated vertices included. This is exact substitution (standard parity graph contraction); no general constraint claim. Cache valid only while fixed edges and vertex identities unchanged. Not yet an automatic dispatcher or cache invalidation implementation. Prototype trusts internal graph inputs; no resource cap. BFS bands width 5 are generic, not Penrose inflation hierarchy. Recovered approximate pentagrid graph uses rounded floating coordinates; exact tiling certification not supplied.

Actual local Python -I and -I -O outputs, milliseconds:
Normal:
Penrose V 3994 E 7850 regions 17 cross 1592 roots 28 sat 20
ms setup/direct/cached/witness 7.0879 3.602 0.3881 0.518
periodic V 3969 E 7938 regions 13 cross 1560 roots 13 sat 20
ms setup/direct/cached/witness 2.6986 2.6875 0.3719 0.4461
random V 3994 E 7850 regions 98 cross 855 roots 125 sat 21
ms setup/direct/cached/witness 3.1459 3.3068 0.2197 0.3581
PBC PENROSE PASS 120 queries; 3 controls
Optimized:
Penrose 11.3961 3.777 0.4588 0.5416
periodic 4.5817 3.0044 0.3983 0.5082
random 4.1151 4.1971 0.2702 0.37
Same counts. 61 valid witnesses per mode. Controls static contradiction, small witness, isolated multiplicity. Direct solve reconstructs offsets but not explicit witness tuple; timings exclude partition, sample and full edge list preparation; include solver adjacency construction. 40 seeded queries per graph. Random graph matched n and edge count, not degree distribution, with 98 BFS bands vs 17; not uniquely Penrose. 142.6x fewer active variables, not memory reduction.

Stronger cached-adjacency direct baseline (witness in both):
Normal regional fixed 6258 variable 1592 roots 28 setup ms 4.874 5.779
sat 20 direct/cached witness ms 1.6868 0.5584
unsat 20 direct/cached witness ms 0.4627 0.2927
all_edges_variable fixed 0 variable 7850 roots 3994 setup ms 3.7534 1.669
sat 20 direct/cached witness ms 2.8363 4.636
unsat 20 direct/cached witness ms 0.8636 2.9278
Optimized regional setup 5.1197 6.3419; sat 1.8408 0.5679; unsat 0.5506 0.3079
all edges variable setup 4.3656 1.5304; sat 3.3982 4.9101; unsat 0.8951 3.2733
PBC BASELINE PASS 80 queries in both modes. No disagreements; 40 satisfiable witnesses validated per mode. Same seeds across modes, not independent samples. Workload all edges variable changes only inter-band signs plus one defect, declared all variable, not arbitrary independent random signs. No end-to-end AI/token benefit or universal speedup. Timings environment-specific; no confidence intervals. Conditional advantage and clear negative control; proposed adaptive selection and cache invalidation, not implemented. No physical inference.

Artifacts records/instruments/preservation/omega_pbc_penrose.py and omega_pbc_baseline.py, hashes in inventory. Both exact tested blobs verified. CI registration added, full suite not run. Independent review requested. Next implement validated versioned cache and adaptive dispatcher; benchmark degree-matched graphs and actual Penrose inflation partitions if available, revisit outstanding original instruments and public TOME integration. Main unchanged; branch sync, full release CI and redaction scan not run.