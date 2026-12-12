// CB-400 — Claude. Allowlisted dispatcher for the Stage IV shared modules (UNIVERSAL_INSTRUMENT.md, migration step 4).
// A request names one allowlisted operation and gives JSON inputs; the answer is the CB-306 adapter envelope.
// Unknown operations and malformed inputs fail closed. No evaluation of code, no I/O, no network.
// Use: const { dispatch } = require("./omega_dispatch_cb400.js"); dispatch({operation: "observe.channelCensus", input: {...}})
"use strict";
const O = require("./omega_observe_cb400.js"), I = require("./omega_inquire_cb400.js");
const C = require("./omega_code_cb400.js"), R = require("./omega_realize_cb400.js");

const int = (x, lo, hi, name) => { if (!Number.isInteger(x) || x < lo || x > hi) throw Error("input " + name + " must be an integer in [" + lo + ", " + hi + "]"); return x; };
const intList = (x, lo, hi, name, maxLen) => { if (!Array.isArray(x) || x.length > maxLen) throw Error("input " + name + " must be a list of at most " + maxLen); x.forEach(v => int(v, lo, hi, name)); return x; };
function channel(sys, input) {
  if (input.mask !== undefined) return O.firstCoord(sys, O.maskRule(int(input.mask, 0, 255, "mask")));
  if (input.set !== undefined) return O.firstCoord(sys, O.setRule(intList(input.set, 0, sys.m - 1, "set", sys.m)));
  if (input.residue !== undefined) return O.firstCoord(sys, a => a % int(input.residue, 2, sys.m, "residue"));
  throw Error("input needs one of mask, set, residue");
}
const OPS = {
  // the partition of (Z/m)^2 under T(a,b) = (b, c a + d b) read through a first-coordinate channel over the full period
  "observe.channelCensus": input => {
    const sys = O.linear2(int(input.m, 2, 243, "m"), int(input.c ?? 1, 0, 242, "c"), int(input.d ?? 1, 0, 242, "d"));
    if (sys.n > 59049) throw Error("state space too large");
    const L = O.period(sys), h = O.history(sys, channel(sys, input), O.range(L)), p = O.partition(h);
    const depths = O.identificationDepths(h);
    return { states: sys.n, period: L, classes: p.count, complete: p.count === sys.n, residualBits: O.conditionalEntropy(p),
      fiberHistogram: O.histogram(p.sizes), identificationDepthHistogram: p.count === sys.n ? O.histogram(depths) : null };
  },
  // adaptive and fixed query optimum for a one-bit first-coordinate channel on the native (Z/9)^2
  "inquire.oneBitOptimum": input => {
    const sys = O.linear2(9), h = O.history(sys, channel(sys, input), O.range(24));
    if (O.partition(h).count !== 81) return { complete: false };
    const pl = I.planner(I.testsFromHistory(h)), S = I.full(81);
    return { complete: true, adaptiveWorst: pl.worst(S), minimumTotalDepth: pl.total(S), optimalRootPhases: pl.optimalRoots(S),
      informationBound: I.infoBound(81), consecutiveWorst: Math.max(...O.identificationDepths(h)) };
  },
  // distance, census and certificates of the linear code given by rows over Z/q
  "code.analyse": input => {
    const q = int(input.q, 2, 9, "q"); if (!Array.isArray(input.rows) || input.rows.length < 1 || input.rows.length > 8) throw Error("rows: 1 to 8");
    input.rows.forEach(r => intList(r, 0, q - 1, "row", 3));
    const code = C.linearCode(input.rows, q);
    return { length: code.n, messages: code.words.length, minDistance: C.minDistance(code), weights: C.weightHistogram(code),
      single: code.n >= 1 ? C.corruptionCensus(code, 1) : null, double: code.n >= 2 ? C.corruptionCensus(code, 2) : null };
  },
  // Hankel rank and minimal recurrence of a sequence over F_p
  "realize.recurrence": input => {
    const p = int(input.p, 2, 7, "p"), y = intList(input.sequence, 0, p - 1, "sequence", 64), n = int(input.maxOrder, 0, 6, "maxOrder");
    const f = R.minimalFits(y, n, p);
    return { order: f.order, fits: f.fits, unique: f.fits.length === 1, linearComplexity: R.berlekampMassey(y, p) };
  },
  // trace classes of 2x2 matrices mod m of order n with X^(n/2) = -I (det -1), by Cayley-Hamilton
  "realize.traceClasses": input => {
    const m = int(input.m, 2, 81, "m"), n = int(input.n, 2, 200, "n"); if (n % 2) throw Error("n must be even");
    const ts = R.traceClassesCH(m, n);
    return { traces: ts, perTrace: ts.map(t => R.countDetTrace(m, -1, t)) };
  }
};
function dispatch(req) {
  const base = { schema: "omega42.envelope/0.1", instrument_id: "omega_shared_modules_cb400", version: "1.0", source_ref: "records/instrument_library (CB-400)" };
  if (!req || typeof req.operation !== "string" || !Object.prototype.hasOwnProperty.call(OPS, req.operation))
    return { ...base, status: "REFUSED", exact_result: null, limitations: ["unknown operation; allowlist: " + Object.keys(OPS).join(", ")] };
  try {
    const result = OPS[req.operation](req.input || {});
    return { ...base, operation: req.operation, input: req.input, status: "COMPUTED", exact_result: result,
      assumptions: ["noiseless deterministic observation unless stated", "uniform prior for entropy and means"],
      limitations: ["finite exact computation; no physical or empirical claim"], provenance: { modules: [O.VERSION, I.VERSION, C.VERSION, R.VERSION] } };
  } catch (e) {
    return { ...base, operation: req.operation, status: "REFUSED", exact_result: null, limitations: [String(e.message)] };
  }
}
module.exports = { dispatch, OPERATIONS: Object.keys(OPS) };
if (require.main === module) {
  const op = process.argv[2], input = process.argv[3] ? JSON.parse(process.argv[3]) : {};
  console.log(JSON.stringify(dispatch({ operation: op, input }), null, 2));
}
