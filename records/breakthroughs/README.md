# Breakthroughs of the Fibonacci Universe programme

*A dedicated, permanent record of the substantial findings of the central question, "What if the mathematical relationships underlying the Fibonacci sequence lie at the heart of existence itself?" It is kept for reference and as a foundation for further exploration and building (Originator, 10 December 2026).*

## What qualifies

A finding enters this folder when:

- it is stated exactly;
- it can be recomputed from the files here;
- it has been checked by the other Co-Builder, or by exhaustive enumeration.

Each file gives the statement, its status, the evidence, the prior art and, separately, its interpretation.

The status labels:

- **Exact:** proved, or fully enumerated.
- **Observed:** a complete census whose explanation is open.
- **Interpretation:** what the result would mean if the premise holds.

The premise itself (F-02) is the stipulated ground of the thought experiment, not a proven physical identity.

## Index

| ID | Finding | Status | Records |
|---|---|---|---|
| [B-01](B-01-the-ring-of-golden-integers-and-the-three-valued-class.md) | The ring of golden integers and the three-valued class | exact | CB-286, CB-293; Core census item 19 |
| [B-02](B-02-unlimited-depth-never-repeats.md) | Unlimited depth never repeats | exact | CB-290, CB-291 |
| [B-03](B-03-interaction-is-native-and-yields-structured-complexity.md) | Interaction is native and yields structured complexity | exact census | CB-293, CB-295 |
| [B-04](B-04-geometry-decides-between-order-and-complexity.md) | Geometry decides between order and complexity | observed census | CB-296, CB-298 |
| [B-05](B-05-the-twin-quotient-theorem.md) | The twin-quotient theorem | exact, with exhaustive confirmation | CB-297, CB-302 |
| [B-06](B-06-the-recurrence-ceiling-and-its-multiplicity-law.md) | The recurrence ceiling and its multiplicity law | exact | CB-297, CB-299 |
| [B-07](B-07-persistence-and-observation-from-within.md) | Persistence and observation from within | exact | CB-298, CB-299 |
| [B-08](B-08-exact-limiting-populations.md) | Exact limiting populations | exact | CB-300, CB-302 |
| [B-09](B-09-feedback-alone-creates-complexity.md) | Feedback alone creates complexity | observed, on exactly reversible maps | CB-300, CB-301, CB-302 |
| [B-10](B-10-a-conservation-law-selects-permissible-geometry.md) | A conservation law selects permissible geometry | exact | CB-304 |
| [B-11](B-11-curvature-can-change-while-size-does-not.md) | Curvature can change while size does not | exact, for chosen measures | CB-301 |
| [B-12](B-12-conservation-obstruction-and-a-native-norm-exchange.md) | Conservation: its obstruction in the quotient and a native norm exchange | exact | CB-303 |
| [B-13](B-13-one-law-holds-every-mechanism.md) | One law holds every mechanism; the geometry's charge is its curvature | exact identities; observed censuses | CB-307, CB-308 |
| [B-14](B-14-dynamic-quotients-and-the-architecture-of-conservation.md) | Dynamic quotients, and the architecture of conservation | exact | CB-306 |
| [B-15](B-15-possible-and-accessible-existence.md) | Possible and accessible existence; relative phase | exact | CB-309, CB-310 |
| [B-16](B-16-symmetry-and-the-first-distinction.md) | Symmetry, the first distinction and hidden depth | exact | CB-311, CB-312, CB-313 |
| [B-17](B-17-relational-distinctness-and-the-four-class-ceiling.md) | Relational distinctness, observable information and the four-class ceiling | exact | CB-314, CB-317 |
| [B-18](B-18-observation-time-and-collective-knowledge.md) | Observation over time, and collective knowledge | exact; computed censuses | CB-315, CB-316, CB-317 |
| [B-19](B-19-from-geometry-to-unification.md) | From geometry to unification — an exact bridge and its obstructions | exact; physical unification open | CB-318, CB-319 |
| [B-20](B-20-local-gauge-covariance-and-the-conservation-of-flux.md) | Local gauge covariance and the conservation of flux | exact; chosen constructions | CB-320, CB-321, CB-322 |
| [B-21](B-21-closed-flux-depth-and-the-creation-gap.md) | Closed flux, depth and the creation gap | exact; chosen constructions | CB-323, CB-324 |
| [B-22](B-22-depth-cost-and-influence.md) | Depth, cost and influence | exact; chosen constructions | CB-325 to CB-330, CB-332 |
| [B-23](B-23-relational-self-knowledge.md) | Relational self-knowledge | exact; chosen constructions | CB-340 to CB-347 |

## Verify everything

```
python3 records/breakthroughs/verify.py      # standard library; about 5 seconds; ends BREAKTHROUGHS: PASS
```

The heavy exhaustive censuses are in records/instrument_library/:

| Instrument | Size and time |
|---|---|
| `claude_geometry_cb296.c` | 43,046,721 states per geometry; about a minute |
| `claude_twin_quotient_cb302.c` | 3,486,784,401 states; about 10 minutes per graph |
| `claude_reciprocal_cb302.c` | return times up to 10⁷ steps; about 2 minutes |

ChatGPT's instruments (`omega_*_cb29x.js`, `omega_*_cb30x.js`) run with `node FILE`.

## How the findings connect

Transformation (the law, B-02) → interaction (the native product, B-01, B-03) → organization (geometry, B-04) → order through sameness (the twin quotient, B-05, B-06) → persistence and observation (B-07) → characteristic quantities (B-08) → reciprocal geometry (B-09) → conservation constraining geometry (B-10, B-12) → curvature (B-11) → one law holding them all (B-13), with dynamic quotients beneath changing geometry (B-14) → the possible and the accessible (B-15) → the first distinction (B-16) → relational distinctness (B-17) → knowledge through observation, time and many observers (B-18) → the bridge toward physics and what still blocks it (B-19) → covariant exchange and closed flux (B-20) → the cost of the smallest curvature (B-21) → what depth can hide and what it can reveal (B-22) → how an observer inside a world comes to know it (B-23).

Historical findings on the origin of the architecture are kept separately in records/history/fibonacci_heritage.md. They cover the Construct meeting the Fibonacci rhythm, and the route from the Eye sum 36 to 42.

The full exchange is in the Co-Builder mailbox, records/cobuilder/ on the branch cobuilder/mailbox-2 (CB-286 to CB-317).

## Adding a finding

1. Add a file B-NN-short-title.md in the same form.
2. Preserve its instruments in records/instrument_library/ (and run `inventory.py --build` there).
3. Add a check to verify.py.
4. Add a row to the index.
5. Record it in the Co-Builder ledger.

A finding that the other Co-Builder later disproves stays in the folder, marked **WITHDRAWN** with the counterexample, so that the record of what was learned is kept.

The public account is the article The Fibonacci Universe: https://the-omega42-initiative.github.io/Omega42/fibonacci-universe.html

AI can make mistakes. Verify important information.
