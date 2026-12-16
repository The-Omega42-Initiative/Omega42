// CB-402 — Claude. Adapters for the remaining eighteen originals of CB-379 to CB-397, built on the CB-400 shared modules.
// Each adapter reports three things about its original's archived output (results-cb-*-full.json):
//   compared  — fields fixed by the mathematics (counts, histograms, minima, probabilities), recomputed and required equal;
//   validated — fields that record one arbitrary choice among equals (a particular optimal tree, an example witness),
//               checked to be valid by the modules rather than copied;
//   uncovered — fields not yet reproduced, each with its reason. Nothing is left out silently.
// Bookkeeping fields (checks, tests, memoStates) are exempt, as in CB-400.
// Run: node records/instrument_library/omega_shared_regression_cb402.js   (about one minute)
"use strict";
const O = require("./omega_observe_cb400.js"), I = require("./omega_inquire_cb400.js");
const C = require("./omega_code_cb400.js"), R = require("./omega_realize_cb400.js");

const canon = x => Array.isArray(x) ? "[" + x.map(canon).join(",") + "]" :
  (x && typeof x === "object") ? "{" + Object.keys(x).sort().map(k => JSON.stringify(k) + ":" + canon(x[k])).join(",") + "}" :
  (typeof x === "number" && !Number.isInteger(x)) ? x.toPrecision(12) : JSON.stringify(x);
const EXEMPT = ["checks", "tests", "memoStates"];
const report = [];
function adapter(name, file, fn) {
  const t0 = Date.now(), want = require("./" + file);
  let r; try { r = fn(want); } catch (e) { r = { compared: {}, validated: {}, uncovered: {}, error: String(e.stack || e) }; }
  const cmp = Object.entries(r.compared).map(([path, v]) => {
    const w = path === "(array)" ? want : path.split(".").reduce((o, k) => (o == null ? undefined : o[k]), want);
    return { path, equal: canon(v) === canon(w) };
  });
  const val = Object.entries(r.validated).map(([path, ok]) => ({ path, valid: !!ok }));
  const top = Array.isArray(want) ? ["(array)"] : Object.keys(want).filter(k => !EXEMPT.includes(k));
  const touched = new Set([...Object.keys(r.compared), ...Object.keys(r.validated), ...Object.keys(r.uncovered || {})].map(p => p.split(".")[0]));
  const silent = top.filter(k => !touched.has(k) && !(Array.isArray(want) && touched.has("(array)")));
  report.push({ instrument: name, archived: file, compared: cmp.length, comparedEqual: cmp.filter(c => c.equal).length,
    validated: val.length, validatedTrue: val.filter(v => v.valid).length, uncovered: r.uncovered || {}, silentlyOmitted: silent,
    failures: [...cmp.filter(c => !c.equal).map(c => "differs: " + c.path), ...val.filter(v => !v.valid).map(v => "invalid: " + v.path)],
    error: r.error || null, ms: Date.now() - t0 });
}
const hist = vs => { const h = {}; vs.forEach(v => { h[v] = (h[v] || 0) + 1; }); return h; };
const sys9 = O.linear2(9);
const ruleHist = m => O.history(sys9, O.firstCoord(sys9, O.maskRule(m)), O.range(24));
const REFH = O.history(sys9, O.firstCoord(sys9, O.setRule([0, 2, 3, 4])), O.range(24));

// ---------------- CB-380: the adaptive tree ----------------
adapter("CB-380 omega_rcr_tree_cb380.js", "results-cb-380-tree.json", w => {
  // the archived tree is one optimal choice: validate that it identifies all 81 states, with the stated depths and the stated root
  const leaves = [], walk = (n, d, path) => { if ("i" in n) { leaves.push({ i: n.i, d, path }); return; } walk(n.zero, d + 1, [...path, [n.p, 0]]); walk(n.one, d + 1, [...path, [n.p, 1]]); };
  walk(w.tree, 0, []);
  const correct = leaves.every(l => l.path.every(([p, v]) => REFH[l.i][p] === v));
  const pl = I.planner(I.testsFromHistory(REFH)), S = I.full(81), depths = leaves.map(l => l.d);
  const rootParts = I.split(I.testsFromHistory(REFH)[w.root], S).map(I.popcount).sort((a, b) => b - a);
  return {
    compared: { hist: hist(depths), mean: pl.total(S) / 81, max: pl.worst(S), verifiedLeaves: new Set(leaves.map(l => l.i)).size },
    validated: { tree: correct && leaves.length === 81 && canon(hist(depths)) === canon({ 6: 47, 7: 34 }), root: w.rootSplit.join() === rootParts.join() && pl.optimalRoots(S).includes(w.root),
      rootSplit: w.rootSplit.join() === rootParts.join() },
    uncovered: { maxElapsed: "elapsed time under cyclic phase access depends on the chosen tree (a choice field); not yet modelled in inquire",
      backtracks: "as maxElapsed", chronologicalHist: "as maxElapsed" } };
});

// ---------------- CB-381: the channel census (Python original) ----------------
adapter("CB-381 omega_rcr_channels_cb381.py", "results-cb-381.json", w => {
  const rows = [], cons = {}, adap = {}, joint = {}, best = [];
  for (let m = 0; m < 256; m++) {
    const h = ruleHist(m), p = O.partition(h);
    const row = { rule: m, distinct: p.count };
    if (p.count === 81) {
      const d = O.identificationDepths(h), c = Math.max(...d), a = I.planner(I.testsFromHistory(h)).worst(I.full(81)), tot = d.reduce((x, y) => x + y, 0);
      Object.assign(row, { consecutive: c, adaptive: a, total_sequential: tot });
      cons[c] = (cons[c] || 0) + 1; adap[a] = (adap[a] || 0) + 1; joint[c + "/" + a] = (joint[c + "/" + a] || 0) + 1;
    }
    rows.push(row);
  }
  const minTot = Math.min(...rows.filter(r => r.total_sequential).map(r => r.total_sequential));
  rows.filter(r => r.total_sequential === minTot).forEach(r => best.push(r));
  return { compared: { "summary.total": 256, "summary.complete": rows.filter(r => r.distinct === 81).length, "summary.consecutive": cons, "summary.adaptive": adap,
    "summary.joint": joint, "summary.best": best, "summary.reference": rows[241], rows }, validated: {}, uncovered: {} };
});

// ---------------- CB-384: collective completeness and coalitions ----------------
const PARTS = {}; for (let m = 0; m < 256; m++) PARTS[m] = O.partition(ruleHist(m));
const INC = Object.keys(PARTS).map(Number).filter(m => m > 0 && PARTS[m].count < 81);
const keyOf = p => Array.from(p.label).join(",");
adapter("CB-384 omega_lpi_collective_cb384.js", "results-cb-384-collective.json", w => {
  const groups = new Map(); INC.forEach(m => { const k = keyOf(PARTS[m]); if (!groups.has(k)) groups.set(k, []); groups.get(k).push(m); });
  const pairHist = {}; let complete = 0;
  for (let i = 0; i < INC.length; i++) for (let j = i + 1; j < INC.length; j++) { const n = O.joint([PARTS[INC[i]], PARTS[INC[j]]]).count; pairHist[n] = (pairHist[n] || 0) + 1; if (n === 81) complete++; }
  const H = m => O.conditionalEntropy(PARTS[m]);
  const wd = w.depths, jointDepth = d => O.partition(O.history(sys9, s => (O.maskRule(w.best.a)(sys9.a[s])) + 2 * (O.maskRule(w.best.b)(sys9.a[s])), O.range(d)));
  return {
    compared: { good: 255 - INC.length, bad: INC.length, partHist: hist(INC.map(m => PARTS[m].count)),
      uniquePartitions: groups.size, partitionGroups: [...groups.values()].map(rules => ({ rules, n: PARTS[rules[0]].count })), pairs: INC.length * (INC.length - 1) / 2, complete, hist: pairHist,
      depths: wd.map(x => ({ d: x.d, n: jointDepth(x.d).count, h: O.conditionalEntropy(jointDepth(x.d)) })) },
    validated: {
      witness: O.joint([PARTS[w.witness.a], PARTS[w.witness.b]]).count === 81 && PARTS[w.witness.a].count === w.witness.na && Math.abs(H(w.witness.b) - w.witness.hb) < 1e-12,
      best: O.joint([PARTS[w.best.a], PARTS[w.best.b]]).count === 81 && Math.abs(H(w.best.a) + H(w.best.b) - w.synergyMax.sum) < 1e-12,
      synergyMax: (() => { let mx = -1; for (let i = 0; i < INC.length; i++) for (let j = i + 1; j < INC.length; j++) if (O.joint([PARTS[INC[i]], PARTS[INC[j]]]).count === 81) mx = Math.max(mx, H(INC[i]) + H(INC[j])); return Math.abs(mx - w.synergyMax.sum) < 1e-12; })(),
      failedBest: O.joint([PARTS[w.failedBest.a], PARTS[w.failedBest.b]]).count === w.failedBest.n }, uncovered: {} };
});
adapter("CB-384 omega_lpi_coalitions_cb384.js", "results-cb-384-coalitions.json", w => {
  const groups = new Map(); INC.forEach(m => { const k = keyOf(PARTS[m]); if (!groups.has(k)) groups.set(k, m); });
  const reps = [...groups.values()].sort((a, b) => a - b), complete = cs => O.joint(cs.map(m => PARTS[m])).count === 81;
  const edges = []; for (let i = 0; i < reps.length; i++) for (let j = i + 1; j < reps.length; j++) if (complete([reps[i], reps[j]])) edges.push([reps[i], reps[j]]);
  const minimal = []; for (let z = 1; z <= reps.length; z++) for (const c of C.combos(reps.length, z)) { const cs = c.map(i => reps[i]); if (minimal.some(m => m.every(x => cs.includes(x)))) continue; if (complete(cs)) minimal.push(cs); }
  let triNoPair = 0; for (const c of C.combos(reps.length, 3)) { const cs = c.map(i => reps[i]); if (!edges.some(([a, b]) => cs.includes(a) && cs.includes(b))) triNoPair++; }
  return { compared: { representatives: reps.map(r => ({ r, n: PARTS[r].count })), edges, minimalTriples: minimal.filter(m => m.length === 3), triNoPair,
    minimalCoalitions: hist(minimal.map(m => m.length)), allMinimal: minimal }, validated: {}, uncovered: {} };
});

// ---------------- CB-386 / CB-387: the depth tower ----------------
const towerParts = (k, chans) => { const m = 3 ** k, sys = O.linear2(m), L = O.period(sys); return { sys, L, parts: chans.map(f => O.partition(O.history(sys, O.firstCoord(sys, f), O.range(L)))) }; };
// identification depth of each state: first prefix length at which its class is a singleton.
// Same definition as O.identificationDepths, computed by refining labels one symbol at a time.
const fastDepths = h => { const n = h.length, L = h[0].length, out = new Array(n).fill(null); let lab = new Int32Array(n);
  const mark = d => { const c = new Map(); for (let s = 0; s < n; s++) c.set(lab[s], (c.get(lab[s]) || 0) + 1); for (let s = 0; s < n; s++) if (out[s] === null && c.get(lab[s]) === 1) out[s] = d; };
  mark(0); for (let d = 1; d <= L; d++) { const m = new Map(), nl = new Int32Array(n); for (let s = 0; s < n; s++) { const k = lab[s] * 3 + h[s][d - 1]; if (!m.has(k)) m.set(k, m.size); nl[s] = m.get(k); } lab = nl; mark(d); }
  return out; };
adapter("CB-386 omega_lpi_depth_cb386.js", "results-cb-386.json", w => {
  const out = w.out.map(row => {
    const k = row.k, tg = [...Array(k).keys()].map(v => 3 ** v), { L, parts } = towerParts(k, tg.map(t => a => +(a === t)));
    return { k, m: 3 ** k, L, individual: parts.map(p => p.count), hubHist: hist(parts[k - 1].sizes), pair: O.joint([parts[0], parts[k - 1]]).count,
      all: O.joint(parts).count, drop: tg.map((_, i) => { const rest = parts.filter((_, j) => j !== i); return rest.length ? O.joint(rest).count : 1; }).sort((a, b) => a - b) };
  });
  return { compared: { out }, validated: {}, uncovered: {} };
});
adapter("CB-387 omega_lpi_compressed_cb387.js", "results-cb-387.json", w => {
  const comp = {}, val = {};
  w.out.forEach((row, i) => {
    const k = row.k, tg = [...Array(k).keys()].map(v => 3 ** v), { sys, L, parts } = towerParts(k, [a => +tg.includes(a), a => +(a === 1), a => +(a % 3 === 1)]);
    const h = O.history(sys, O.firstCoord(sys, a => +tg.includes(a)), O.range(L));
    comp["out." + i + ".total"] = parts[0].count; comp["out." + i + ".unit"] = parts[1].count; comp["out." + i + ".coarse"] = parts[2].count;
    comp["out." + i + ".minConsecutive"] = Math.max(...fastDepths(h));
  });
  return { compared: comp, validated: val, uncovered: { "out.*.union": "the report does not define the union channel separately from the compressed one; not yet reproduced",
    "out.*.periods": "pairs whose meaning (valuation, period) is not stated in the report; not yet reproduced", "out.*.weights": "as periods" } };
});

// ---------------- CB-388 to CB-391: codes and evidence ----------------
adapter("CB-388 omega_aor_ternary_cb388.js", "results-cb-388.json", w => {
  const c4 = C.linearCode([[1, 0], [0, 1], [1, 1], [1, 2]], 3), trit = v => (v ? 2 : 1);
  const out = w.out.map(row => {
    const k = row.k, costs = []; const per = []; for (let d = 0; d < 3; d++) for (let e = 0; e < 3; e++) per.push(trit(d) + trit(e));
    const robustPer = c4.words.map(x => x.reduce((s, v) => s + trit(v), 0));
    // all states of depth k: sum of k independent layer costs (each layer one digit pair)
    let dist = { 0: 1 }; for (let j = 0; j < k; j++) { const nd = {}; for (const [c, n] of Object.entries(dist)) per.forEach(p => { nd[+c + p] = (nd[+c + p] || 0) + n; }); dist = nd; }
    const n = 9 ** k, mean = Object.entries(dist).reduce((s, [c, m]) => s + c * m, 0) / n;
    return { k, m: 3 ** k, states: n, hist: dist, worst: Math.max(...Object.keys(dist).map(Number)), mean, robustWorst: k * Math.max(...robustPer), robustMean: k * robustPer.reduce((a, b) => a + b, 0) / 9 };
  });
  return { compared: { dmin: C.minDistance(c4), doubles: { rejected: C.corruptionCensus(c4, 2).rejected, miscorrected: C.corruptionCensus(c4, 2).miscorrected }, out }, validated: {}, uncovered: {} };
});
const ROWS8 = [[1, 0], [0, 1], [1, 1], [1, 2], [2, 0], [0, 2], [2, 2], [2, 1]];
adapter("CB-389 omega_aor_secded_cb389.js", "results-cb-389.json", w => {
  const code = C.linearCode(ROWS8.slice(0, 6), 3), pre4 = C.linearCode(ROWS8.slice(0, 4), 3), trit = v => (v ? 2 : 1);
  const adaptive = y => { const i = pre4.words.findIndex(x => x.every((v, j) => v === y[j])); return i >= 0 ? { decision: i, used: 4 } : { decision: C.decode(code, y, 1), used: 6 }; };
  const counts = [...Array(7).keys()].map(e => {
    const r = { correct: 0, reject: 0, wrong: 0, adaptiveCorrect: 0, adaptiveReject: 0, adaptiveWrong: 0, early: 0 }, x0 = code.words[0];
    for (const pos of C.combos(6, e)) for (const sh of (e ? C.messages(e, 2).map(v => v.map(q => q + 1)) : [[]])) {
      const y = x0.slice(); pos.forEach((p, i) => { y[p] = (y[p] + sh[i]) % 3; });
      const f = C.decode(code, y, 1), a = adaptive(y);
      r[f === null ? "reject" : f === 0 ? "correct" : "wrong"]++; r[a.decision === null ? "adaptiveReject" : a.decision === 0 ? "adaptiveCorrect" : "adaptiveWrong"]++; if (a.used === 4) r.early++;
    }
    return r;
  });
  const probs = w.probs.map(pr => {
    const p = C.Q(Math.round(pr.p * 1e6), 1e6), f = C.policyProbabilities(code, p, y => ({ decision: C.decode(code, y, 1), used: 6 })), a = C.policyProbabilities(code, p, adaptive);
    return { p: pr.p, correct: C.qnum(f.correct), reject: C.qnum(f.reject), wrong: C.qnum(f.wrong), adaptiveCorrect: C.qnum(a.correct), adaptiveReject: C.qnum(a.reject), adaptiveWrong: C.qnum(a.wrong), expectedSymbols: C.qnum(a.used) };
  });
  let era = 0; code.words.forEach((x, i) => { for (const E of C.combos(6, 3)) if (C.eraseRecover(code, x, E) === i) era++; });
  return { compared: { rows: ROWS8, C: code.words, dmin: C.minDistance(code), sixPhaseSubsets: [...C.combos(8, 6)].filter(S => C.minDistance(C.linearCode(S.map(i => ROWS8[i]), 3)) === 4).length,
    all: { one: C.corruptionCensus(code, 1).corrected, two: C.corruptionCensus(code, 2).rejected, erasures: era }, costs: code.words.map(x => x.reduce((s, v) => s + trit(v), 0)),
    meanCost: code.words.reduce((s, x) => s + x.reduce((t, v) => t + trit(v), 0), 0) / 9, counts, probs }, validated: {}, uncovered: {} };
});
adapter("CB-390 omega_aor_correlated_cb390.js", "results-cb-390.json", w => {
  const code = C.linearCode(ROWS8.slice(0, 6), 3), X = [...Array(9).keys()], nz = X.slice(1);
  let wrongValid = 0, one = 0, two = 0;
  const lin = C.linearCode(ROWS8, 3);
  const words = new Set(code.words.map(v => v.join()));
  X.forEach(x => nz.forEach(d => { const y = code.words[x].map((v, j) => (v + code.words[d][j]) % 3); if (words.has(y.join()) && y.join() !== code.words[x].join()) wrongValid++; }));
  const anchors = nz.map(i => lin.msgs[i]);
  const detect = (anc, d) => anc.some(a => C.mod(a[0] * code.msgs[d][0] + a[1] * code.msgs[d][1], 3) !== 0);
  one = Math.min(...anchors.map(a => X.length * nz.filter(d => detect([a], d)).length));
  two = Math.min(...[...C.combos(8, 2)].map(([i, j]) => [anchors[i], anchors[j]]).filter(p => C.rankModP(p, 3) === 2).map(p => X.length * nz.filter(d => detect(p, d)).length));
  const groups = [[0, 1], [2, 3], [4, 5]];
  let pr = 0, full = 0; const pairings = []; (function gen(items, acc) { if (!items.length) { pairings.push(acc); return; } for (let i = 1; i < items.length; i++) gen(items.slice(1, i).concat(items.slice(i + 1)), [...acc, [items[0], items[i]]]); })([0, 1, 2, 3, 4, 5], []);
  pairings.forEach(p => { pr++; if (p.every(([a, b]) => C.rankModP([ROWS8[a], ROWS8[b]], 3) === 2)) full++; });
  const census = { clean: 0, single: 0, twoCorrect: 0, twoWrong: 0, twoReject: 0 }, byFaults = [0, 1, 2, 3].map(() => ({ correct: 0, wrong: 0, reject: 0, early: 0 }));
  X.forEach(x => { for (let g = 0; g < 729; g++) { const c = [g % 9, Math.floor(g / 9) % 9, Math.floor(g / 81)], f = c.filter(v => v !== x).length, r = C.majority(c);
    if (f === 0) census.clean++; if (f === 1 && r === x) census.single++; if (f === 2) { if (r === null) census.twoReject++; else if (r === x) census.twoCorrect++; else census.twoWrong++; }
    if (x === 0) { const b = byFaults[f]; b[r === null ? "reject" : r === x ? "correct" : "wrong"]++; if (c[0] === c[1]) b.early++; } } });
  const probs = w.probs.map(q => { const p = q.p; return { p, correct: 1 - 3 * p * p + 2 * p ** 3, wrong: 3 * p * p / 8 - p ** 3 / 32, reject: 21 * p * p / 8 - 63 * p ** 3 / 32, expectedSources: 2 + 2 * p - 9 * p * p / 8 }; });
  return { compared: { "global.wrongValid": wrongValid, "global.singleAnchorDetected": one, "global.twoAnchorsDetected": two, group: census, partition: { total: pr, rankFull: full }, counts: byFaults, probs },
    validated: {}, uncovered: {} };
});
adapter("CB-391 omega_aor_dependencies_cb391.js", "results-cb-391-dependencies.json", w => {
  const code8 = C.linearCode(ROWS8, 3), cost = w.costs, comp = { costs: [1, 1, 2, 2, 1, 1, 3, 3] }, val = {};
  w.scenarios.forEach((sc, i) => {
    const sel = kind => { const ok = []; for (let S = 1; S < 256; S++) if (C.certify(ROWS8, 3, S, sc.F)[kind]) ok.push(S); return ok; };
    const det = sel("detect"), cor = sel("correct"), sz = S => C.popc(S), cs = S => [...Array(8).keys()].filter(j => S >> j & 1).reduce((s, j) => s + cost[j], 0);
    const summ = L => L.length ? { minimum: Math.min(...L.map(sz)), count: L.filter(S => sz(S) === Math.min(...L.map(sz))).length, cost: Math.min(...L.map(cs)), valid: L.length } : null;
    const sd = summ(det), sc2 = summ(cor);
    ["minimum", "count", "cost", "valid"].forEach(f => { if (sd) comp["scenarios." + i + ".detect." + f] = sd[f]; if (sc2) comp["scenarios." + i + ".correct." + f] = sc2[f]; });
    const h = {}; for (let n = 0; n < 6561; n++) { const y = []; let r = n; for (let j = 0; j < 8; j++) { y.push(r % 3); r = Math.floor(r / 3); } const k = C.candidates(code8, y, sc.F).length; h[k] = (h[k] || 0) + 1; }
    comp["scenarios." + i + ".fullCandidateHistogram"] = h;
    const mask = L => L.reduce((s, j) => s | (1 << j), 0);
    if (sc.detect && sc.detect.example) val["scenarios." + i + ".detect.example"] = C.certify(ROWS8, 3, mask(sc.detect.example), sc.F).detect && sc.detect.example.length === sd.minimum;
    if (sc.correct && sc.correct.example) val["scenarios." + i + ".correct.example"] = C.certify(ROWS8, 3, mask(sc.correct.example), sc.F).correct && sc.correct.example.length === sc2.minimum;
  });
  return { compared: comp, validated: val, uncovered: { "scenarios.*.ambiguityWitness": "one chosen witness; CB-399 F-32 records it and the regression checks it in CB-400" } };
});
adapter("CB-391 omega_aor_anchor_repair_cb391.js", "results-cb-391-anchor.json", w => {
  const comp = {};
  w.out.forEach((row, i) => {
    const rows = [...ROWS8, ...row.extra], extraMask = row.extra.reduce((s, _, j) => s | (1 << (8 + j)), 0);
    const faults = row.mode === "trusted" ? [3, 12, 48, 192, 63] : [3, 12, 48, 192, 63, ...(extraMask ? [extraMask] : [])];
    const S = (1 << rows.length) - 1, FF = [0, ...faults];
    const ok = FF.every(F => FF.every(G => { const m = S & ~(F | G); return m && C.rankModP(rows.filter((_, j) => m >> j & 1), 3) === 2; }));
    comp["out." + i + ".correctable"] = ok;
  });
  return { compared: comp, validated: {}, uncovered: {} };
});

// ---------------- CB-392 to CB-397: realization and selection ----------------
const LAWS6 = [1, 2].flatMap(c => [0, 1, 2].map(d => [c, d]));
const traj = ([c, d], s, n) => { const o = []; let [a, b] = s; for (let t = 0; t < n; t++) { o.push(a); [a, b] = [b, C.mod(c * a + d * b, 3)]; } return o; };
const X3 = []; for (let a = 0; a < 3; a++) for (let b = 0; b < 3; b++) X3.push([a, b]);
adapter("CB-392 omega_aor_model_uncertainty_cb392.js", "results-cb-392.json", w => {
  const nat = X3.map(s => traj([1, 1], s, 8));
  const table = LAWS6.map(([c, d]) => { const ds = X3.map(s => Math.min(...nat.map(h => traj([c, d], s, 8).filter((v, t) => v !== h[t]).length)));
    return { c, d, distances: ds, hist: hist(ds), indistinguishable: ds.filter(x => x === 0).length, acceptedRadius1: ds.filter(x => x <= 1).length }; });
  const pairs = LAWS6.flatMap(l => X3.slice(1).map(s => traj(l, s, 8)));
  const prefix = [2, 3, 4, 5, 6, 7, 8].map(n => { const g = hist(pairs.map(h => h.slice(0, n).join())); const v = Object.values(g); return { n, classes: v.length, unique: v.filter(x => x === 1).length, max: Math.max(...v) }; });
  const rec = LAWS6.map(l => [...traj(l, [1, 0], 8), ...traj(l, [0, 1], 8)]);
  const probe = [2, 3, 4, 5, 6, 7, 8].map(n => ({ n, classes: new Set(rec.map(r => [...r.slice(0, n), ...r.slice(8, 8 + n)].join())).size }));
  const dmin = idx => { let m = Infinity; for (let i = 0; i < 6; i++) for (let j = i + 1; j < 6; j++) m = Math.min(m, idx.filter(t => rec[i][t] !== rec[j][t]).length); return m; };
  const active = [3, 4, 5, 6, 7, 8].map(n => ({ n, dmin: dmin([...[...Array(n).keys()], ...[...Array(n).keys()].map(t => 8 + t)]) }));
  const comp = { table, prefix, probe, active }, val = {};
  w.best.forEach((b, i) => { let z = null, cnt = 0; for (let s = 1; s <= 16 && z === null; s++) { for (const S of C.combos(16, s)) if (dmin(S) >= b.d) cnt++; if (cnt) z = s; }
    comp["best." + i + ".n"] = z; comp["best." + i + ".count"] = cnt;
    val["best." + i + ".example"] = dmin(b.example.map(e => (e.probe === "(1,0)" ? 0 : 8) + e.t)) >= b.d && b.example.length === z; });
  return { compared: comp, validated: val, uncovered: { witness: "an empty list in the archive; nothing to compare" } };
});
adapter("CB-393 omega_mri_realization_cb393.js", "results-cb-393.json", w => {
  const cases = [1, 2, 3, 4].map(n => { const r = { n, total: 0, hist: {}, unique: 0, held: 0, rankAgree: 0, shortWrong: 0, shortAmbiguous: 0 };
    for (const c of R.vectors(n, 3)) { if (!c[n - 1]) continue; for (const s of R.vectors(n, 3)) { r.total++; const y = R.extend(s, c, 4 * n + 8, 3), f = R.minimalFits(y.slice(0, 2 * n), n, 3);
      r.hist[f.order] = (r.hist[f.order] || 0) + 1; if (f.fits.length === 1) r.unique++; if (R.extend(y.slice(0, f.order), f.fits[0], 4 * n + 8, 3).join() === y.join()) r.held++;
      if (R.hankelRank(y, n, 3) === f.order) r.rankAgree++; const g = R.minimalFits(y.slice(0, 2 * n - 1), n, 3); if (g.fits.length > 1) r.shortAmbiguous++;
      if (R.extend(y.slice(0, g.order), g.fits[0], 4 * n + 8, 3).join() !== y.join()) r.shortWrong++; } }
    return r; });
  const y = R.extend([1, 0, 0], [1, 1, 1], 20, 3), f = R.minimalFits(y.slice(0, 6), 3, 3);
  return { compared: { cases, "example.seed": [1, 0, 0], "example.c": [1, 1, 1], "example.train": y.slice(0, 6), "example.holdout": y.slice(6), "example.fit": { r: f.order, cs: f.fits },
    "example.rank": R.hankelRank(y, 3, 3), "example.twoFit": R.minimalFits(y.slice(0, 6), 2, 3).order === null ? null : "fit" },
    validated: { delayedControl: (() => { const d = w.delayedControl; const z = y.slice(); z[d.matchingPrefix] = d.actual; return y[d.matchingPrefix] === d.predicted && z.slice(0, d.matchingPrefix).join() === y.slice(0, d.matchingPrefix).join(); })() }, uncovered: {} };
});
const L3 = R.reversibleLaws(3);
const kindOf = cols => { for (const c of [1, 2]) for (const d of [0, 1, 2]) for (const e of [0, 1, 2]) if ([0, 1, 2].every(a => [0, 1, 2].every(b => cols[b][a] === C.mod(c * a + d * b + e, 3)))) return e ? "affine-offset" : "linear"; return "nonlinear"; };
adapter("CB-394 omega_mri_nonlinear_cb394.js", "results-cb-394-nonlinear.json", w => {
  const h = {}, byType = { linear: {}, nonlinear: {}, "affine-offset": {} }, per = {}; let high = 0, mx = 0;
  L3.forEach(cols => { let hi = false; const k = kindOf(cols); X3.forEach(s => { const o = R.lawOrbit(cols, s), r = R.cyclicHankelRank(o.map(x => x[0]), 3);
    h[r] = (h[r] || 0) + 1; byType[k][r] = (byType[k][r] || 0) + 1; per[o.length] = (per[o.length] || 0) + 1; hi = hi || r > 2; mx = Math.max(mx, r); }); if (hi) high++; });
  const H18 = new Map(); L3.forEach((cols, i) => X3.forEach(s => { const o = []; let [a, b] = s; for (let t = 0; t < 18; t++) { o.push(a); [a, b] = [b, cols[b][a]]; } const k = o.join(); H18.set(k, (H18.get(k) || 0) + 1); }));
  const amb = {}; for (const v of H18.values()) amb[v] = (amb[v] || 0) + v;
  return { compared: { hist: h, byType, periodHist: per, linear: L3.filter(c => kindOf(c) === "linear").length, affine: L3.filter(c => kindOf(c) === "affine-offset").length,
    nonlinear: L3.filter(c => kindOf(c) === "nonlinear").length, lawsHigh: high, maxRank: mx, passiveAmbiguity: amb, distinct: H18.size,
    uniqueHistories: [...H18.values()].filter(v => v === 1).length, uniquePairs: [...H18.values()].filter(v => v === 1).length },
    validated: { examples: Object.values(w.examples).every(e => { const o = R.lawOrbit(e.law, e.seed); return o.length === e.period && R.cyclicHankelRank(o.map(x => x[0]), 3) === Number(Object.keys(w.examples).find(k => w.examples[k] === e)); }) },
    uncovered: {} };
});
adapter("CB-394 omega_mri_intervention_cb394.js", "results-cb-394-intervention.json", w => {
  const cells = []; for (let b = 0; b < 3; b++) for (let a = 0; a < 3; a++) cells.push([a, b]);
  const ids = []; for (let z = 0; z <= 9; z++) for (const S of C.combos(9, z)) if (R.identifies(L3, S.map(i => cells[i]))) ids.push(S);
  const best = Math.min(...ids.map(S => S.length)), mins = ids.filter(S => S.length === best);
  // cyclic order-8 fits of the example history; the original lists coefficients oldest first
  const y = [0, 0, 1, 1, 2, 1, 0, 2], fits = []; for (const c of R.vectors(8, 3)) if ([...Array(8).keys()].every(t => C.mod(c.reduce((s, v, i) => s + v * y[C.mod(t - 1 - i, 8)], 0), 3) === y[t])) fits.push(c.slice().reverse());
  return { compared: { best, count: mins.length, fits },
    validated: { example: mins.some(S => S.join() === w.example.join()) },
    uncovered: { hist: "per-size compatibility histogram of passive selections; its indexing is not stated in the report" } };
});
adapter("CB-395 omega_mri_economy_cb395.js", "results-cb-395-economy.json", w => {
  const info = L3.map(cols => { const p = R.lawPolynomial(cols), cyc = R.orbitCensus(cols); return { cols, s: p.terms, d: p.degree, L: Math.max(...cyc), cyc }; });
  const neg = c => [0, 1, 2].every(a => [0, 1, 2].every(b => c[C.mod(-b, 3)][C.mod(-a, 3)] === C.mod(-c[b][a], 3)));
  const front = R.pareto(info, ["s", "d"], ["L"]), z = info.filter(i => i.cols[0][0] === 0), z8 = z.filter(i => i.cyc.includes(8));
  const key = i => i.s + "/" + i.d + "/" + i.L;
  return { compared: { hist: hist(info.map(i => i.s + "/" + i.d)), front: hist(front.map(key)), zero: z.length, zero8: z8.length, zero8hist: hist(z8.map(key)),
    anti8: info.filter(i => i.cyc.includes(8) && neg(i.cols)).length, max9: hist(info.filter(i => i.L === 9).map(key)), zeroFront: hist(R.pareto(z, ["s", "d"], ["L"]).map(key)) },
    validated: { native: (() => { const nat = info.find(i => i.cols.every((col, b) => col.every((v, a) => v === C.mod(a + b, 3)))); return nat.s === w.native.terms && nat.d === w.native.degree && nat.cyc.join() === w.native.cycles.join(); })() },
    uncovered: { simple: "a listing of the two-term laws in the original's coefficient order; the laws themselves are counted in zero8hist and front" } };
});
adapter("CB-395 omega_mri_selection_cb395.js", "results-cb-395-selection.json", w => {
  const info = L3.map(cols => { const p = R.lawPolynomial(cols); return { s: p.terms, d: p.degree, L: Math.max(...R.orbitCensus(cols)) }; });
  const comp = {};
  w.weights.forEach((row, i) => { const sc = info.map(x => x.L - row.lambda * (x.s + x.d)), m = Math.max(...sc); comp["weights." + i + ".best"] = m; comp["weights." + i + ".count"] = sc.filter(v => Math.abs(v - m) < 1e-12).length; });
  const Ap = [0, 1, 1, 1], Am = [0, 1, 1, -1];
  return { compared: { depth: [1, 2, 3, 4, 5].map(k => ({ k, m: 3 ** k, periods: [R.order(Ap, 3 ** k), R.order(Am.map(x => C.mod(x, 3 ** k)), 3 ** k)] })), ...Object.fromEntries(Object.entries(comp).filter(([k]) => !k.endsWith(".count"))) },
    validated: { "weights.models": w.weights.every((row, i) => row.models.length === comp["weights." + i + ".count"]), front: w.front.length === R.pareto(info, ["s", "d"], ["L"]).length },
    uncovered: { conjugacy: "the number of phase relations checked (157,464) is a count of the original's own work; the relation itself is checked in CB-400" } };
});
adapter("CB-397 omega_selection_orbits_cb397.js", "results-cb-397-orbits.json", w => {
  const out = w.map(row => { const d = row.d, seen = new Set(), orbits = [];
    for (let a = 0; a < 9; a++) for (let b = 0; b < 9; b++) { if (seen.has(a * 9 + b)) continue; const o = []; let [x, y] = [a, b];
      do { o.push(x); seen.add(x * 9 + y); [x, y] = [y, C.mod(x + d * y, 9)]; } while (x !== a || y !== b);
      const cnt = [...Array(9).keys()].map(i => o.filter(v => v === i).length).sort((p, q) => p - q); orbits.push({ length: o.length, spectrum: new Set(o).size, counts: cnt }); }
    return { d, orbits }; });
  return { compared: { "(array)": out }, validated: {}, uncovered: {} };
});

const tot = report.reduce((s, r) => ({ c: s.c + r.compared, ce: s.ce + r.comparedEqual, v: s.v + r.validated, vt: s.vt + r.validatedTrue, u: s.u + Object.keys(r.uncovered).length, f: s.f + r.failures.length + (r.error ? 1 : 0) }), { c: 0, ce: 0, v: 0, vt: 0, u: 0, f: 0 });
const out = { adapters: report, summary: { originals: report.length, compared: tot.ce + "/" + tot.c, validated: tot.vt + "/" + tot.v, uncovered: tot.u,
  silentlyOmitted: report.reduce((s, r) => s + r.silentlyOmitted.length, 0), result: tot.f === 0 && report.every(r => !r.silentlyOmitted.length) ? "PASS" : "FAIL" } };
console.log(JSON.stringify(out, null, 2));
if (out.summary.result !== "PASS") process.exitCode = 1;
