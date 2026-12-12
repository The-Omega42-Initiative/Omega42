// CB-400 — Claude. Regression of the Stage IV shared modules (observe, inquire, code, realize) and the dispatcher.
// Part 1: adapters rebuild the archived outputs of six original instruments from the shared modules and compare them field by
//         field (results-cb-*.json, the originals' own output). Bookkeeping fields that count an implementation's own work
//         (assertion counts, memo sizes) are exempt and named.
// Part 2: the principal verified results of F-21, CB-253 and CB-379 to CB-397 (findings F-29 to F-34), recomputed through
//         the modules. The independent cross-language check is Claude's Python verification (claude_verify_cb398_*.py).
// Run: node records/instrument_library/omega_shared_regression_cb400.js   (about one minute)
"use strict";
const O = require("./omega_observe_cb400.js"), I = require("./omega_inquire_cb400.js");
const C = require("./omega_code_cb400.js"), R = require("./omega_realize_cb400.js"), { dispatch } = require("./omega_dispatch_cb400.js");

const EXEMPT = ["tests", "checks", "memoStates"];
const canon = (x, top = true) => {
  if (Array.isArray(x)) return "[" + x.map(v => canon(v, false)).join(",") + "]";
  if (x && typeof x === "object") return "{" + Object.keys(x).filter(k => !(top && EXEMPT.includes(k))).sort().map(k => JSON.stringify(k) + ":" + canon(x[k], false)).join(",") + "}";
  return JSON.stringify(x);
};
const report = { adapters: [], claims: [], exempt: EXEMPT };
function adapter(name, file, build) {
  const t0 = Date.now(), want = require("./" + file), got = build();
  const keys = Object.keys(want).filter(k => !EXEMPT.includes(k));
  const differing = keys.filter(k => canon({ v: got[k] }, false) !== canon({ v: want[k] }, false));
  report.adapters.push({ instrument: name, archived: file, fieldsCompared: keys.length, fieldsExempt: Object.keys(want).filter(k => EXEMPT.includes(k)), reproduced: differing.length === 0, differing, ms: Date.now() - t0 });
}
function claim(id, text, ok) { report.claims.push({ id, text, pass: !!ok }); }

const sys9 = O.linear2(9), REF = O.firstCoord(sys9, O.setRule([0, 2, 3, 4])), H9 = O.history(sys9, REF, O.range(24));
const seed25 = sys9.state(2, 5);

// ---------------- Part 1: adapters ----------------
adapter("CB-379 omega_relational_closure_cb379.js", "results-cb-379.json", () => {
  const box = []; for (let a = 0; a <= 4; a++) for (let b = 0; b <= 4; b++) for (let c = 0; c <= 4; c++) box.push([a, b, c]);
  const domains = [box.filter(([a, b, c]) => a === b && b === c), box.filter(([a, b]) => a === b), box];
  const solve = (D, t) => D.filter(([a, b, c]) => a + b + c === 4 && a + 2 * b + 3 * c === t);
  return { seedFiberSizes: O.fibersAlong(H9, seed25, 9), innerModelSizes: domains.map(D => D.length), innerFeasibleCounts: domains.map(D => solve(D, 10).length),
    witnesses: solve(box, 10), impossibleTarget: 13, outerCounts: [box.length, box.filter(([a, b, c]) => a + b + c === 4).length, solve(box, 10).length],
    scope: "Finite exact enumeration; no physical claims" };
});
adapter("CB-380 omega_rcr_minimum_cb380.js", "results-cb-380-minimum.json", () => {
  const depths = O.identificationDepths(H9), seven = I.binom(24, 7);
  let tested8 = 0, schedule = null;
  for (const c of I.combinations(24, 8)) { tested8++; if (I.separates(H9, c)) { schedule = c; break; } }
  let anySeven = false; for (const c of I.combinations(24, 7)) if (I.separates(H9, c)) { anySeven = true; break; }
  const pl = I.planner(I.testsFromHistory(H9)), S = I.full(81);
  return { hist: O.histogram(depths), meanSequential: depths.reduce((a, b) => a + b, 0) / 81, sevenTested: anySeven ? null : seven, schedule,
    scheduleSize: schedule.length, totalTested: seven + tested8, adaptiveWorst: pl.worst(S), optimalFirstPhases: pl.optimalRoots(S) };
});
adapter("CB-383 omega_perspectival_incompleteness_cb383.js", "results-cb-383.json", () => {
  const table = [];
  for (let d = 0; d <= 9; d++) {
    const p = O.partition(H9.map(h => h.slice(0, d)));
    table.push({ depth: d, classes: p.count, conditionalEntropy: O.conditionalEntropy(p), identified: p.sizes.filter(k => k === 1).length, maxFiber: Math.max(...p.sizes) });
  }
  const r = O.partition(O.history(sys9, O.firstCoord(sys9, a => +(a % 3 === 0)), O.range(24)));
  return { table, restricted: { classes: r.count, fiberSizes: r.sizes.slice().sort((a, b) => a - b), conditionalEntropy: O.conditionalEntropy(r) },
    gains: table.slice(1).map((row, i) => table[i].conditionalEntropy - row.conditionalEntropy) };
});
adapter("CB-385 omega_lpi_collision_cb385.js", "results-cb-385.json", () => {
  const rs = [1, 4, 24, 36, 37, 60, 66, 73, 90, 109, 129, 219], part = r => O.partition(O.history(sys9, O.firstCoord(sys9, O.maskRule(r)), O.range(24)));
  const Cs = rs.map(r => O.collisions(part(r))), hub = Cs[1], pair = v => [sys9.pair(Math.floor(v / 81)), sys9.pair(v % 81)];
  const common = Cs.filter((_, i) => i !== 1).reduce((a, b) => O.intersect(a, b));
  const nonleaves = rs.filter((r, i) => i !== 1 && O.intersect(Cs[i], hub).length);
  const hubRules = {}; for (let r = 0; r < 256; r++) if (O.collisions(part(r)).join() === hub.join()) hubRules[r] = [1, 2, 3, 4, 5, 6, 7, 8].filter(a => r & (1 << (a - 1)));
  return { overlap: rs.map((r, i) => ({ r, collisions: Cs[i].length, hubOverlap: O.intersect(Cs[i], hub).length })), commonWithoutHub: common.map(pair),
    commonWithHubAndNonleaves: nonleaves.map(r => Cs[rs.indexOf(r)]).reduce((a, b) => O.intersect(a, b), hub).map(pair), hubRules,
    edges: rs.filter((r, i) => i !== 1 && !O.intersect(Cs[i], hub).length) };
});
adapter("CB-396 omega_uniqueness_cb396.js", "results-cb-396.json", () => {
  const A = [0, 1, 1, 1], B = [0, 1, 1, -1];
  const depth = [3, 9, 27, 81, 243].map(m => ({ m, periods: [A, B].map(M => R.order(M.map(x => C.mod(x, m)), m)) }));
  const primes = [];
  for (let p = 3; p < 60; p++) {
    if (![...Array(p - 2).keys()].every(d => p % (d + 2))) continue;
    const inert = ![...Array(p).keys()].some(x => C.mod(x * x - x - 1, p) === 0), n = R.order(A, p);
    if (inert && n % 2 === 0 && R.mpow(A, n / 2, p).join() === [p - 1, 0, 0, p - 1].join()) primes.push({ p, n });
  }
  const laws = R.reversibleLaws(3).filter(c => R.orbitCensus(c).join() === "1,8");
  const neg = c => [...Array(9).keys()].every(i => { const a = Math.floor(i / 3), b = i % 3; return c[C.mod(-b, 3)][C.mod(-a, 3)] === C.mod(-c[b][a], 3); });
  const lin = c => [...Array(9).keys()].every(i => { const a = Math.floor(i / 3), b = i % 3; return c[b][a] === C.mod(c[0][1] * a + c[1][0] * b, 3); });
  const seed = [A, B].map(M => { const h = O.history(O.linear2(9, M[2], M[3]), s => Math.floor(s / 9) || 9, O.range(24))[O.linear2(9).state(2, 5)];
    return { h, counts: [...Array(9).keys()].map(i => h.filter(x => x === i + 1).length) }; });
  return { depth, primes, count: laws.length, fix: laws.filter(c => c[0][0] === 0).length, anti: laws.filter(neg).length, linear: laws.filter(lin).length, seed };
});
adapter("CB-397 omega_selection_independence_cb397.js", "results-cb-397.json", () => {
  const hist = {}, classes = {}, comp = [], examples = {}; let count = 0;
  for (let a = 0; a < 9; a++) for (let b = 0; b < 9; b++) for (let c = 0; c < 9; c++) for (let d = 0; d < 9; d++) {
    const det = C.mod(a * d - b * c, 9); if (det !== 1 && det !== 8) continue;
    const M = [a, b, c, d], n = R.order(M, 9), anti = n % 2 === 0 && R.mpow(M, n / 2, 9).join() === "8,0,0,8", tr = C.mod(a + d, 9);
    const k = [n, anti, det].join("/"); hist[k] = (hist[k] || 0) + 1;
    if (n !== 24 || !anti) continue;
    count++; const key = tr + "/" + det; classes[key] = (classes[key] || 0) + 1; examples[key] = M; if (a === 0 && b === 1) comp.push({ c, d, tr, det });
  }
  const lifted = []; for (let d = -30; d <= 30; d++) { if (d % 3 === 0) continue; const M = [0, 1, 1, C.mod(d, 9)], n = R.order(M, 9); if (n === 24 && R.mpow(M, 12, 9).join() === "8,0,0,8") lifted.push(d); }
  return { count, classes, comp, hist, lifted, examples };
});

// ---------------- Part 2: principal results through the modules ----------------
// F-21 (CB-098) and CB-381: one-bit rules
{
  const cons = {}, adap = {}; let complete = 0;
  for (let m = 1; m < 256; m++) {
    const h = O.history(sys9, O.firstCoord(sys9, O.maskRule(m)), O.range(24)); if (O.partition(h).count !== 81) continue;
    complete++; const c = Math.max(...O.identificationDepths(h)); cons[c] = (cons[c] || 0) + 1;
    const w = I.planner(I.testsFromHistory(h)).worst(I.full(81)); adap[w] = (adap[w] || 0) + 1;
  }
  claim("F-21 / CB-381", "120 of 255 one-bit rules observe all 81 states; windows {9:24,10:30,11:12,14:42,17:12}", complete === 120 && canon(cons) === canon({ 9: 24, 10: 30, 11: 12, 14: 42, 17: 12 }));
  claim("CB-381", "adaptive worst cases {7:66,8:42,10:6,11:6}", canon(adap) === canon({ 7: 66, 8: 42, 10: 6, 11: 6 }));
}
claim("CB-380", "optimal total leaf depth 520 (mean 520/81)", I.planner(I.testsFromHistory(H9)).total(I.full(81)) === 520);
// CB-384: collective completeness
{
  const parts = {}; for (let m = 1; m < 256; m++) { const p = O.partition(O.history(sys9, O.firstCoord(sys9, O.maskRule(m)), O.range(24))); if (p.count < 81) parts[m] = p; }
  const inc = Object.keys(parts).map(Number); let pairs = 0, comp = 0;
  for (let i = 0; i < inc.length; i++) for (let j = i + 1; j < inc.length; j++) { pairs++; if (O.joint([parts[inc[i]], parts[inc[j]]]).count === 81) comp++; }
  claim("CB-384", "135 incomplete rules; 960 of 9,045 pairs complete", inc.length === 135 && pairs === 9045 && comp === 960);
  const star = [1, 24, 37, 60, 66, 90, 129].every(r => O.completeness([parts[4], parts[r]]).complete) && !O.completeness([parts[1], parts[24]]).complete;
  claim("CB-384 / CB-385", "the hub (mask 4) completes every leaf; two leaves alone do not", star);
  claim("CB-384", "residual bits 1.4088555562 (mask 4) and 1.5373990742 (mask 24)", Math.abs(O.conditionalEntropy(parts[4]) - 1.4088555562) < 1e-9 && Math.abs(O.conditionalEntropy(parts[24]) - 1.5373990742) < 1e-9);
}
// CB-386 / CB-387: depth observers (k = 1..4 here; k = 5 in the Python verifier)
{
  let ok386 = true, ok387 = true; const pre = [];
  for (let k = 1; k <= 4; k++) {
    const m = 3 ** k, sys = O.linear2(m), L = O.period(sys), tg = [...Array(k).keys()].map(v => 3 ** v);
    const parts = tg.map(t => O.partition(O.history(sys, O.firstCoord(sys, a => +(a === t)), O.range(L))));
    ok386 = ok386 && O.joint(parts).count === m * m && parts[k - 1].count === 4 * m - 3;
    const h = O.history(sys, O.firstCoord(sys, a => +tg.includes(a)), O.range(L));
    ok387 = ok387 && O.partition(h).count === m * m; pre.push(Math.max(...O.identificationDepths(h)));
  }
  claim("CB-386", "valuation targets identify every state; highest target 4m-3 classes (k=1..4)", ok386);
  claim("CB-387", "one compressed bit is injective, minimal prefixes 5, 17, 46, 138 (k=1..4)", ok387 && pre.join() === "5,17,46,138");
  const A8 = R.mpow([0, 1, 1, 1], 8, 1e6);
  claim("CB-387", "A^8 = I + 3B, B = [[4,7],[7,11]]; A^(8*3^s) = I + 3^(s+1)B mod 3^(s+2), s = 0..5",
    [A8[0] - 1, A8[1], A8[2], A8[3] - 1].map(x => x / 3).join() === "4,7,7,11" &&
    [0, 1, 2, 3, 4, 5].every(s => { const M = 3 ** (s + 2); return R.mpow([0, 1, 1, 1], 8 * 3 ** s, M).join() === [1 + 3 ** (s + 1) * 4, 3 ** (s + 1) * 7, 3 ** (s + 1) * 7, 1 + 3 ** (s + 1) * 11].map(x => C.mod(x, M)).join(); }));
}
// CB-253, CB-388, CB-389: codes
{
  const c253 = C.linearCode([[1, 0], [0, 1], [1, 1], [1, 2]], 9), single = C.corruptionCensus(c253, 1);
  const keys = new Set(c253.words.map(w => w.join())); let doubles = 0, landed = 0;
  c253.words.forEach(w => { for (const [i, j] of C.combos(4, 2)) for (let a = 1; a < 9; a++) for (let b = 1; b < 9; b++) { const v = w.slice(); v[i] = (v[i] + a) % 9; v[j] = (v[j] + b) % 9; doubles++; if (keys.has(v.join())) landed++; } });
  claim("CB-253", "mod 9 code: distance 3, 2,592 single repairs, 31,104 doubles all detected", C.minDistance(c253) === 3 && single.corrected === 2592 && doubles === 31104 && landed === 0);
  const c388 = C.linearCode([[1, 0], [0, 1], [1, 1], [1, 2]], 3);
  claim("CB-388", "[4,2,3] simplex over F3: distance 3, perfect, all 216 double errors miscorrect", C.minDistance(c388) === 3 && C.corruptionCensus(c388, 2).miscorrected === 216 && 9 * (1 + 4 * 2) === 81);
  const rows8 = [[1, 0], [0, 1], [1, 1], [1, 2], [2, 0], [0, 2], [2, 2], [2, 1]], c389 = C.linearCode(rows8.slice(0, 6), 3);
  const s389 = C.corruptionCensus(c389, 1), d389 = C.corruptionCensus(c389, 2);
  claim("CB-389", "six-phase code: distance 4 on all 28 six-subsets; 108 corrected, 540 rejected", [...C.combos(8, 6)].every(S => C.minDistance(C.linearCode(S.map(i => rows8[i]), 3)) === 4) && s389.corrected === 108 && d389.rejected === 540);
  claim("CB-389", "Plotkin: 36 pairs x 4 = 144 > 5 x 27", 36 * 4 > 5 * C.maxSeparatedPairs(9, 3) && C.maxSeparatedPairs(9, 3) === 27);
  const p = C.Q(1, 100);
  const fixed = C.policyProbabilities(c389, p, y => ({ decision: C.decode(c389, y, 1), used: 6 }));
  const pre4 = C.linearCode(rows8.slice(0, 4), 3);
  const adaptive = C.policyProbabilities(c389, p, y => { const i = pre4.words.findIndex(w => w.every((v, j) => v === y[j])); return i >= 0 ? { decision: i, used: 4 } : { decision: C.decode(c389, y, 1), used: 6 }; });
  claim("CB-389", "p = .01: fixed wrong 1.965224375e-6, adaptive wrong 2.460212e-6, adaptive mean 4.078806 symbols",
    Math.abs(C.qnum(fixed.wrong) - 1.965224375e-6) < 1e-15 && Math.abs(C.qnum(adaptive.wrong) - 2.460212e-6) < 1e-15 && Math.abs(C.qnum(adaptive.used) - 4.078806) < 1e-9);
}
// CB-390, CB-391: correlated faults and the geometry of evidence
{
  const rows8 = [[1, 0], [0, 1], [1, 1], [1, 2], [2, 0], [0, 2], [2, 2], [2, 1]], X = [...Array(9).keys()];
  let correct1 = 0, wrong2 = 0, reject2 = 0;
  for (const x of X) for (let g = 0; g < 729; g++) { const c = [g % 9, Math.floor(g / 9) % 9, Math.floor(g / 81)], f = c.filter(v => v !== x).length, r = C.majority(c);
    if (f === 1 && r === x) correct1++; if (f === 2) { if (r === null) reject2++; else if (r !== x) wrong2++; } }
  claim("CB-390", "one faulty group always corrected (216); two: 216 wrong, 1,512 rejected", correct1 === 216 && wrong2 === 216 && reject2 === 1512);
  const sc = { single: [1, 2, 4, 8, 16, 32, 64, 128], pairs: [3, 12, 48, 192], shared4: [3, 12, 48, 192, 15], shared6: [3, 12, 48, 192, 63] };
  const minC = f => { let best = null, cnt = 0, tot = 0; for (let S = 1; S < 256; S++) if (C.certify(rows8, 3, S, f).correct) { tot++; const z = C.popc(S); if (best === null || z < best) { best = z; cnt = 1; } else if (z === best) cnt++; } return [best, cnt, tot]; };
  claim("CB-391", "correction minima (size, count, total): single 4/16/109, pairs 4/4/53, shared4 6/6/11, shared6 none", canon([minC(sc.single), minC(sc.pairs), minC(sc.shared4), minC(sc.shared6)]) === canon([[4, 16, 109], [4, 4, 53], [6, 6, 11], [null, 0, 0]]));
  const code8 = C.linearCode(rows8, 3), hist = {};
  for (let i = 0; i < 6561; i++) { const y = []; let r = i; for (let j = 0; j < 8; j++) { y.push(r % 3); r = Math.floor(r / 3); } const k = C.candidates(code8, y, sc.shared6).length; hist[k] = (hist[k] || 0) + 1; }
  claim("CB-391", "shared-six scenario: candidate histogram {1:6489, 2:72}", canon(hist) === canon({ 1: 6489, 2: 72 }));
}
// CB-392 to CB-397: realization and selection
{
  const laws = [1, 2].flatMap(c => [0, 1, 2].map(d => [c, d]));
  const traj = ([c, d], s, n) => O.history(O.linear2(3, c, d), x => Math.floor(x / 3), O.range(n))[s];
  const rec = laws.map(l => [...traj(l, 3, 8), ...traj(l, 1, 8)]);   // probes (1,0) and (0,1)
  const dmin = idx => { let m = Infinity; for (let i = 0; i < 6; i++) for (let j = i + 1; j < 6; j++) m = Math.min(m, idx.filter(t => rec[i][t] !== rec[j][t]).length); return m; };
  const sizes = [1, 2, 3, 4].map(k => { for (let z = 1; z <= 16; z++) { let cnt = 0; for (const S of C.combos(16, z)) if (dmin(S) >= k) cnt++; if (cnt) return [z, cnt]; } return null; });
  claim("CB-392", "two-probe selections for distance 1..4: sizes 2,4,7,10 with 6,6,16,1 minimal sets", canon(sizes) === canon([[2, 6], [4, 6], [7, 16], [10, 1]]));
  const hist = {}; let ok = true;
  for (let n = 1; n <= 4; n++) { const h = {}; for (const c of R.vectors(n, 3)) { if (!c[n - 1]) continue; for (const s of R.vectors(n, 3)) {
    const y = R.extend(s, c, 4 * n + 8, 3), f = R.minimalFits(y.slice(0, 2 * n), n, 3);
    h[f.order] = (h[f.order] || 0) + 1; ok = ok && f.fits.length === 1 && R.hankelRank(y, n, 3) === f.order && R.berlekampMassey(y, 3) === f.order &&
      R.extend(y.slice(0, f.order), f.fits[0], 4 * n + 8, 3).join() === y.join(); } } hist[n] = h; }
  claim("CB-393", "minimal-order histograms for n = 1..4 as reported", canon(hist) === canon({ 1: { 0: 2, 1: 4 }, 2: { 0: 6, 1: 8, 2: 40 }, 3: { 0: 18, 1: 24, 2: 80, 3: 364 }, 4: { 0: 54, 1: 72, 2: 240, 3: 728, 4: 3280 } }));
  claim("CB-393", "unique minimal fit = Hankel rank = Berlekamp-Massey complexity; every withheld symbol predicted", ok);
  const L3 = R.reversibleLaws(3), rk = new Array(9).fill(0);
  for (const cols of L3) for (let a = 0; a < 3; a++) for (let b = 0; b < 3; b++) rk[R.cyclicHankelRank(R.lawOrbit(cols, [a, b]).map(x => x[0]), 3)]++;
  claim("CB-394", "216 reversible laws; Hankel-rank histogram [72,192,206,390,156,160,232,332,204]", L3.length === 216 && rk.join() === "72,192,206,390,156,160,232,332,204");
  const ex = [[1, 2, 0], [1, 2, 0], [0, 1, 2]];
  claim("CB-394", "example law: f = a + 1 + 2b + b^2 (corrected), history 0,0,1,1,2,1,0,2, rank 8",
    [0, 1, 2].every(a => [0, 1, 2].every(b => ex[b][a] === C.mod(a + 1 + 2 * b + b * b, 3))) && R.lawOrbit(ex, [0, 0]).map(x => x[0]).join() === "0,0,1,1,2,1,0,2" && R.cyclicHankelRank([0, 0, 1, 1, 2, 1, 0, 2], 3) === 8);
  const cells = []; for (let b = 0; b < 3; b++) for (let a = 0; a < 3; a++) cells.push([a, b]);
  const idsets = []; for (let z = 0; z <= 9; z++) for (const S of C.combos(9, z)) if (R.identifies(L3, S.map(i => cells[i]))) idsets.push(S);
  const minimal = idsets.filter(S => !idsets.some(T => T.length < S.length && T.every(x => S.includes(x))));
  claim("CB-394", "exactly 27 minimal identifying transition sets, all of six cells", minimal.length === 27 && minimal.every(S => S.length === 6));
  const items = L3.map(cols => { const p = R.lawPolynomial(cols); return { s: p.terms, d: p.degree, L: Math.max(...R.orbitCensus(cols)) }; });
  const front = R.pareto(items, ["s", "d"], ["L"]);
  claim("CB-395", "Pareto frontier: five laws, triples (1,1,4), (2,1,8), (3,3,9)", front.length === 5 && [...new Set(front.map(x => [x.s, x.d, x.L].join()))].sort().join(";") === "1,1,4;2,1,8;3,3,9");
  claim("CB-396", "B = S A^-1 S over the integers", R.mmul(R.mmul([0, 1, 1, 0], [-1, 1, 1, 0], 1e9), [0, 1, 1, 0], 1e9).join() === [0, 1, 1, C.mod(-1, 1e9)].join());
  const census = R.halfTurnCensus(9, 24, [1, 8]), byT = {}; census.forEach(x => { byT[x.trace] = (byT[x.trace] || 0) + 1; });
  claim("CB-397 / F-34", "216 order-24 half-turn matrices mod 9, all det -1, traces 1,2,7,8 x 54", census.length === 216 && census.every(x => x.det === 8) && canon(byT) === canon({ 1: 54, 2: 54, 7: 54, 8: 54 }));
  claim("F-34 proof", "Cayley-Hamilton: the trace alone decides; traces {1,2,7,8}, 54 matrices each", R.traceClassesCH(9, 24).join() === "1,2,7,8" && [1, 2, 7, 8].every(t => R.countDetTrace(9, -1, t) === 54));
}
// dispatcher
{
  const ok = dispatch({ operation: "inquire.oneBitOptimum", input: { set: [0, 2, 3, 4] } });
  const bad = dispatch({ operation: "eval", input: {} }), badIn = dispatch({ operation: "realize.traceClasses", input: { m: 9, n: 23 } });
  claim("dispatcher", "allowlisted operation computes (worst 7, total 520); unknown operation and bad input refused",
    ok.status === "COMPUTED" && ok.exact_result.adaptiveWorst === 7 && ok.exact_result.minimumTotalDepth === 520 && bad.status === "REFUSED" && badIn.status === "REFUSED");
}

const passA = report.adapters.filter(a => a.reproduced).length, passC = report.claims.filter(c => c.pass).length;
report.summary = { adapters: passA + "/" + report.adapters.length, claims: passC + "/" + report.claims.length,
  result: passA === report.adapters.length && passC === report.claims.length ? "PASS" : "FAIL" };
console.log(JSON.stringify(report, null, 2));
if (report.summary.result !== "PASS") process.exitCode = 1;
