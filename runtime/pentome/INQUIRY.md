# PenTOME 0.5.10 development · Testing an explanation

From the engine folder run `python3 -I pentome/evaluate.py selftest`. Expect READY_SCOPED_EXTERNAL_EVALUATION. Then run `python3 -I pentome/evaluate.py inquiry < request.json`. Substitute receipt for inquiry to bind a result to its inputs. The unified Navigator command `python3 -I navigator.py inquiry request.json` returns all three fields for `python3 -I engine/pentome/evaluate.py replay` on standard input.

Use the requested task only when the supplied observations match its assumptions. EXECUTED means the calculation ran. Check result.status and any acceptance flag before using the output. A replay checks reproducibility. It cannot establish that a user supplied all relevant possibilities.

## Ask for the missing reading

```json
{"op":"inquiry","params":{"task":"schedule","seed":[1,6],"marks":[6,7,4,2,6,8,5,4,0],"scope":"units","faults":0,"budget":3,"answers":[]}}
```

Transition j applies uⱼ times (b,a+b) modulo nine. The input includes 1..9 trusted first marks from ticks 1 onward. Units permits arbitrary unit multipliers. Switch permits one constant unit or its negation after an even positive number of steps. Unit products multiply ordinary Fibonacci marks. A zero hides every product. A mark divisible by three hides some. The phase request selects an ordinary mark equal to one to recover the hidden product. Output layers record the simplest remaining explanation. Counts describe the opening record. Use units to audit possibilities outside the switch family.

For request reading, repeat the schedule from next_seed to next_tick, append [tick,[a,b],observed_mark] to answers and rerun. Keep the same inputs and include the whole transcript. No experiment is performed by this command. For a simulated switch after step eight the completed answers are [[1,[3,1],1],[5,[4,5],1],[9,[5,7],8]]. The returned law is eight ones followed by eight. Budget counts reference readings, at most 19. Faults 1 permits one bad reference answer across the transcript, including repeats. Only use repeatable copies. An exhausted budget or incompatible evidence leaves the law unsettled.

## Check four simultaneous witnesses

```json
{"op":"inquiry","params":{"task":"panel","depth":2,"rows":[[8],[7],[3],[1]]}}
```

Use depth 1..8 and up to 256 post-step marks per row. Four starting pairs come from phases 0 through 3 of the (2,5) Fibonacci orbit modulo 3^depth. All use the same sequence of unit multipliers. Three ordinary marks per tick are invertible. A majority recovers the product if at most one whole row is unreliable. The example identifies multiplier 1 and disagreement in row zero. Multiple coordinated failures can mislead this check.

## Choose an observation and challenge the table

```json
{"op":"inquiry","params":{"task":"plan","target":"1541241488","columns":["2010120120","0011122002","1001021222","0022121001","1211211122"],"additional":[]}}
```

One position per possible world. Supply five ternary columns A through E, additional rows as strings YABCDE and at most 4096 worlds. P means a passive strategy exists with at most two adaptive readings, I needs access to E, N has no guarantee under this budget, KNOWN needs no observation. Follow a policy by choosing a letter, looking up its reply and following the next letter if needed. A digit leaf is the target. The example requires C first. Add "420101" to additional and two indistinguishable worlds defeat every plan. Never assume that an unlisted world cannot exist.

## Synthesize a finite rule and try to refute it

The step is stipulated to be (b,f(a,b)) on digits 0..8. Input values must be the 81 exact second outputs indexed by 9a+b. The following Python builds a reproducible example.

```python
import json
values = [(a+b+3*a*a*b+2*b**3)%9 for a in range(9) for b in range(9)]
print(json.dumps({"op":"inquiry","params":{"task":"invent","values":values}}))
```

Start from the Fibonacci step. Each disagreement on the 21 points a+b ≤ 5 generates a correction c times binom(a,i) binom(b,j) on canonical digits. At point (i,j) the multiplier is one and all earlier points are unaffected. Freeze the rule, then check all 60 remaining entries. Errors list [a,b,predicted,observed]. A failed rule stays refuted. The calculation reports whether the supplied transition is reversible separately from the fit.

To use a discovery, change task to apply and include "seed":[2,5] and "steps":24. The engine checks the table afresh and only generates a trajectory for an accepted rule. The limit is 256 steps. The returned trajectory includes the initial pair. No supplied code executes and no generated rule becomes a global law. Neither this finite test nor a correct fit implies performance on other worlds or general AI reasoning gains.
