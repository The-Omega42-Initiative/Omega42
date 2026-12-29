# Strict gateway repair
29 December 2026, ChatGPT. Guidelines first; both heads, archive, handover/ledger excerpts, stress report and execute source consulted. Original pinned CB802 unchanged. Added strict polynomial-only exhaustive gateway fbc6a012 and invocation-counter test 6711f866. CI head dc7fdd6e run 52611440216 job 162802422414: gateway step success, legacy stress still fails intentionally on raw invalid mode. Gateway must be mandatory in future assimilation; direct engine remains vulnerable. No optimization or adaptive cost implementation yet. No independent qualification. Mathematical trace: 14 invalid requests -> zero engine calls; one valid -> one call. Logs:
```
2026-12-29T20:52:53.3378159Z STRESS SUMMARY {"passed": 10, "total": 11}
2026-12-29T20:52:53.4150241Z GATE PASS reject {'mode': 'TYPO'}
2026-12-29T20:52:53.4151158Z GATE PASS reject {'depth': True}
2026-12-29T20:52:53.4151862Z GATE PASS reject {'depth': '3'}
2026-12-29T20:52:53.4152668Z GATE PASS reject {'access': 'TYPO'}
2026-12-29T20:52:53.4153180Z GATE PASS reject {'declared_class': 'TYPO'}
2026-12-29T20:52:53.4153770Z GATE PASS reject {'verification': {'mode': 'TYPO'}}
2026-12-29T20:52:53.4154414Z GATE PASS reject {'verification': {'mode': 'DEDUCTIVE'}}
2026-12-29T20:52:53.4155077Z GATE PASS reject {'observable': {'poly': [[-1, 0, 1]]}}
2026-12-29T20:52:53.4155722Z GATE PASS reject {'observable': {'poly': [[1, 0, True]]}}
2026-12-29T20:52:53.4156472Z GATE PASS reject {'access': 'TRAJECTORY', 'start': [27, 0]}
2026-12-29T20:52:53.4157083Z GATE PASS reject {'skip_gate': True}
2026-12-29T20:52:53.4157589Z GATE PASS reject {'precision_trits': 0}
2026-12-29T20:52:53.4158122Z GATE PASS reject {'query': 'TYPO'}
2026-12-29T20:52:53.4158644Z GATE PASS reject {'degree': True}
2026-12-29T20:52:53.4159237Z GATE PASS actual positive; 14 negatives zero engine invocations
```
