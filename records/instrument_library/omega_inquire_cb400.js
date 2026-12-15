// CB-400 — Claude. Shared module "inquire" (Stage IV of UNIVERSAL_INSTRUMENT.md; CB-399 overlap audit).
// Query planning over a finite set of states: adaptive minimax depth, minimum total (mean) depth, and fixed schedules.
// Consolidates CB-245, CB-315, CB-380, CB-381 and the query parts of CB-389.
// A test is a list of outcome masks (BigInt bitsets over the states) that partition the state set.
// Pure functions, no I/O. Use: const I = require("./omega_inquire_cb400.js").
"use strict";

const popcount = x => { let c = 0; while (x) { x &= x - 1n; c++; } return c; };
const full = n => (1n << BigInt(n)) - 1n;

// tests from a history table (states x phases): one test per phase, one mask per reading value
function testsFromHistory(hist) {
  const n = hist.length, L = hist[0].length, tests = [];
  for (let j = 0; j < L; j++) {
    const by = new Map();
    for (let s = 0; s < n; s++) { const v = hist[s][j]; by.set(v, (by.get(v) || 0n) | (1n << BigInt(s))); }
    tests.push([...by.values()]);
  }
  return tests;
}
// the outcome classes of test t restricted to S (only nonempty ones)
const split = (t, S) => t.map(m => m & S).filter(x => x !== 0n);

// adaptive planner. worst(S): minimax depth, by the decision form "S can be resolved within d questions" with the capacity
// bound |S| <= arity^d and memoised bounds (as CB-381); total(S): minimum total leaf depth (mean depth x |S|).
function planner(tests) {
  const arity = Math.max(...tests.map(t => t.length));
  const lo = new Map(), hi = new Map(), A = new Map();   // lo: largest d known infeasible; hi: smallest d known feasible
  function feasible(S, d) {
    const n = popcount(S); if (n <= 1) return true; if (d <= 0 || n > arity ** d) return false;
    if ((hi.get(S) ?? Infinity) <= d) return true; if ((lo.get(S) ?? -1) >= d) return false;
    const cands = [];
    for (const t of tests) { const parts = split(t, S); if (parts.length < 2) continue;
      const sizes = parts.map(popcount); if (Math.max(...sizes) > arity ** (d - 1)) continue; cands.push([Math.max(...sizes), parts]); }
    cands.sort((x, y) => x[0] - y[0]);
    for (const [, parts] of cands) if (parts.every(p => feasible(p, d - 1))) { hi.set(S, Math.min(hi.get(S) ?? Infinity, d)); return true; }
    lo.set(S, Math.max(lo.get(S) ?? -1, d)); return false;
  }
  function worst(S) {
    const n = popcount(S); if (n <= 1) return 0;
    let d = Math.ceil(Math.log(n) / Math.log(arity) - 1e-12);
    while (!feasible(S, d)) { d++; if (d > tests.length + n) return Infinity; }
    return d;
  }
  function total(S) {
    const n = popcount(S); if (n <= 1) return 0;
    if (A.has(S)) return A.get(S);
    let best = Infinity;
    for (const t of tests) {
      const parts = split(t, S); if (parts.length < 2) continue;
      let v = n; for (const p of parts) { v += total(p); if (v >= best) break; }
      best = Math.min(best, v);
    }
    A.set(S, best); return best;
  }
  // root tests attaining the minimax optimum
  function optimalRoots(S) {
    const w = worst(S), out = [];
    tests.forEach((t, i) => { const parts = split(t, S); if (parts.length >= 2 && parts.every(p => feasible(p, w - 1))) out.push(i); });
    return out;
  }
  return { worst, total, feasible, optimalRoots, memoSize: () => lo.size + hi.size };
}

// does a fixed set of phases (indices into the history) separate every state?
function separates(hist, phases) {
  const seen = new Set();
  for (const h of hist) { const k = phases.map(p => h[p]).join(","); if (seen.has(k)) return false; seen.add(k); }
  return true;
}
// lexicographic combinations of {0..L-1} of size k
function* combinations(L, k) {
  const c = Array.from({ length: k }, (_, i) => i);
  if (k > L) return;
  while (true) {
    yield c.slice();
    let i = k - 1; while (i >= 0 && c[i] === L - k + i) i--;
    if (i < 0) return;
    c[i]++; for (let j = i + 1; j < k; j++) c[j] = c[j - 1] + 1;
  }
}
// smallest fixed schedule: for k = 1, 2, ... test all k-subsets in lexicographic order; return the first separating one
// with the number of subsets tested in total and at each size.
function minimumSchedule(hist, maxK) {
  const L = hist[0].length, tested = {}; let total = 0;
  for (let k = 1; k <= (maxK || L); k++) {
    tested[k] = 0;
    for (const c of combinations(L, k)) { tested[k]++; total++; if (separates(hist, c)) return { schedule: c, size: k, tested, total }; }
  }
  return { schedule: null, size: null, tested, total };
}
const binom = (n, k) => { let v = 1; for (let i = 1; i <= k; i++) v = v * (n - i + 1) / i; return v; };
const infoBound = (n, arity = 2) => Math.ceil(Math.log(n) / Math.log(arity) - 1e-12);

module.exports = { popcount, full, testsFromHistory, split, planner, separates, combinations, minimumSchedule, binom, infoBound,
  VERSION: "inquire 1.0 (CB-400)" };
