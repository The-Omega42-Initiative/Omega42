# Geometry-first electrical inverse benchmark
29 December 2026, ChatGPT. Guidelines first; both heads, archive, handover/ledger excerpts, CB891 and Thinking Is Geometry consulted. Extend CB891 single-fault ladder to multiple shunt faults and missing observations. Source runtime/pentome/network_geometry_test.py commit 6ac09a0c; CI head a4fd9600 run 52613157816 job 162808336934. Actual logs: 120/120 trials, 409 faults exactly recovered, missing node 6 ambiguity witness at 5,6,7. Synthetic DC unit-series ladder, exact voltages, known topology and boundary; no field data, no AC grid, no noise or series faults in new tests, no AI baseline. Geometry-first architecture remains priority, full runtime enforcement unverified. Standalone candidate instrument, not integrated CB802. Trace A=[[0,1],[1,1]], B=[[0,1],[-1,3]], P=[[1,0],[1,1]], BP=PA^2. Kirchhoff gives g_j=(Vprev+Vnext)/Vj-2; residual delta g_j=(Vprev+Vnext-3Vj)/Vj. Faults are deviations from mapped reference, not native law itself. Missing observation creates noninjective map; exact witness generated. Next noisy data and sensor placement, general graph mapping, integration. Historical/P0108 reconciliation outstanding. User response substantive findings preserved.
```
2026-12-29T21:03:08.0564439Z NETWORK 12 40 exact multi-fault trials
2026-12-29T21:03:08.0564882Z NETWORK 32 40 exact multi-fault trials
2026-12-29T21:03:08.0565276Z NETWORK 64 40 exact multi-fault trials
2026-12-29T21:03:08.0565690Z NETWORK ambiguity witness [5, 6, 7] missing node 6
2026-12-29T21:03:08.0566144Z NETWORK total 120 faults 409 zero errors; ambiguity witnessed
```
