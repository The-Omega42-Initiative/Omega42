// CB-400 — Claude. Shared module "code" (Stage IV of UNIVERSAL_INSTRUMENT.md; CB-399 overlap audit).
// Native linear codes and evidence under faults: codewords, distances, radius decoding, erasures, corruption censuses,
// rank over a prime field, fault-support certificates, candidate sets, group majority and exact policy probabilities.
// Consolidates CB-229, CB-253, CB-388, CB-389, CB-390 and CB-391.
// Pure functions, no I/O. Use: const C = require("./omega_code_cb400.js").
"use strict";

const mod = (x, q) => ((x % q) + q) % q;
const popc = x => { let c = 0; while (x) { x &= x - 1; c++; } return c; };   // bits of a small mask
// all messages of length k over Z/q, lexicographic (first coordinate slowest)
function messages(k, q) {
  const out = [], v = new Array(k).fill(0), total = q ** k;
  for (let i = 0; i < total; i++) { let r = i; for (let j = k - 1; j >= 0; j--) { v[j] = r % q; r = Math.floor(r / q); } out.push(v.slice()); }
  return out;
}
// linear code: rows are the coordinate functionals (each of length k); codeword of message x is (row . x mod q)
function linearCode(rows, q) {
  const k = rows[0].length, msgs = messages(k, q);
  const enc = x => rows.map(r => mod(r.reduce((s, c, i) => s + c * x[i], 0), q));
  return { rows, q, k, n: rows.length, msgs, words: msgs.map(enc), enc };
}
const distance = (x, y) => x.reduce((d, v, i) => d + (v !== y[i] ? 1 : 0), 0);
function minDistance(code) {
  let d = Infinity;
  for (let i = 0; i < code.words.length; i++) for (let j = i + 1; j < code.words.length; j++) d = Math.min(d, distance(code.words[i], code.words[j]));
  return d;
}
function weightHistogram(code) {
  const h = {};
  code.words.forEach(w => { const z = w.filter(v => v !== 0).length; if (z) h[z] = (h[z] || 0) + 1; });
  return h;
}
// unique decoding within radius r: index of the message, or null (rejected / ambiguous)
function decode(code, word, r = 1) {
  let hit = null;
  for (let i = 0; i < code.words.length; i++) if (distance(code.words[i], word) <= r) { if (hit !== null) return null; hit = i; }
  return hit;
}
// recovery from known erasures: the unique message agreeing on the other positions, or null
function eraseRecover(code, word, erased) {
  const E = new Set(erased); let hit = null;
  for (let i = 0; i < code.words.length; i++)
    if (code.words[i].every((v, j) => E.has(j) || v === word[j])) { if (hit !== null) return null; hit = i; }
  return hit;
}
// every pattern of exactly e symbol errors (each nonzero additive shift) on every codeword: corrected / rejected / miscorrected
function corruptionCensus(code, e, r = 1) {
  const res = { corrected: 0, rejected: 0, miscorrected: 0 };
  const shifts = messages(e, code.q - 1).map(v => v.map(x => x + 1));
  code.words.forEach((w, i) => {
    for (const pos of combos(code.n, e)) for (const sh of shifts) {
      const y = w.slice(); pos.forEach((p, k) => { y[p] = mod(y[p] + sh[k], code.q); });
      const d = decode(code, y, r);
      if (d === null) res.rejected++; else if (d === i) res.corrected++; else res.miscorrected++;
    }
  });
  return res;
}
function* combos(n, k) {
  const c = Array.from({ length: k }, (_, i) => i); if (k > n) return;
  while (true) { yield c.slice(); let i = k - 1; while (i >= 0 && c[i] === n - k + i) i--; if (i < 0) return; c[i]++; for (let j = i + 1; j < k; j++) c[j] = c[j - 1] + 1; }
}
// rank over the prime field F_p
function rankModP(rows, p) {
  const M = rows.map(r => r.map(v => mod(v, p))); let rk = 0;
  const inv = a => { for (let x = 1; x < p; x++) if ((a * x) % p === 1) return x; throw Error("code.rankModP: not invertible"); };
  for (let c = 0; c < (M[0] ? M[0].length : 0); c++) {
    const piv = M.findIndex((r, i) => i >= rk && r[c] !== 0); if (piv < 0) continue;
    [M[rk], M[piv]] = [M[piv], M[rk]]; const f = inv(M[rk][c]); M[rk] = M[rk].map(v => (v * f) % p);
    M.forEach((r, i) => { if (i !== rk && r[c]) { const g = r[c]; M[i] = r.map((v, j) => mod(v - g * M[rk][j], p)); } });
    rk++;
  }
  return rk;
}
// fault-support certificates (CB-391): selection S and fault masks are bitmasks over the rows; the empty fault is implicit.
// detection: every nonzero difference survives outside any single fault; correction: outside any union of two faults.
function surviving(rows, mask) { return rows.filter((_, i) => mask >> i & 1); }
function certify(rows, p, S, faults) {
  const k = rows[0].length, FF = [0, ...faults];
  const fullRank = m => m !== 0 && rankModP(surviving(rows, m), p) === k;
  return { detect: FF.every(F => fullRank(S & ~F)), correct: FF.every(F => FF.every(G => fullRank(S & ~(F | G)))) };
}
// candidate set K(y) of messages compatible with a received word under at most one admissible fault (or none)
function candidates(code, y, faults) {
  const FF = [0, ...faults], out = [];
  code.words.forEach((w, i) => { if (FF.some(F => w.every((v, j) => (F >> j & 1) || v === y[j]))) out.push(i); });
  return out;
}
// exact rationals with BigInt
const gcd = (a, b) => { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) [a, b] = [b, a % b]; return a; };
function Q(n, d = 1n) { n = BigInt(n); d = BigInt(d); if (d < 0n) { n = -n; d = -d; } const g = gcd(n, d) || 1n; return { n: n / g, d: d / g }; }
const qadd = (x, y) => Q(x.n * y.d + y.n * x.d, x.d * y.d), qmul = (x, y) => Q(x.n * y.n, x.d * y.d);
const qeq = (x, y) => x.n === y.n && x.d === y.d, qnum = x => Number(x.n) / Number(x.d), qstr = x => x.n + "/" + x.d;
// exact outcome probabilities of a decision policy under independent symmetric symbol noise: each symbol keeps its value
// with probability 1-p and moves to each other value with probability p/(q-1); messages uniform.
// policy(word) returns {decision: message index or null, used: symbols read}.
function policyProbabilities(code, p, policy) {
  const q = code.q, keep = qadd(Q(1), qmul(Q(-1), p)), move = qmul(p, Q(1, q - 1)), shifts = messages(code.n, q);
  let correct = Q(0), reject = Q(0), wrong = Q(0), used = Q(0); const wMsg = Q(1, code.words.length);
  code.words.forEach((w, i) => {
    for (const s of shifts) {
      let pr = wMsg; for (const v of s) pr = qmul(pr, v ? move : keep);
      const y = w.map((v, j) => mod(v + s[j], q)), r = policy(y);
      if (r.decision === null) reject = qadd(reject, pr); else if (r.decision === i) correct = qadd(correct, pr); else wrong = qadd(wrong, pr);
      used = qadd(used, qmul(pr, Q(r.used)));
    }
  });
  return { correct, reject, wrong, used };
}
// group majority (CB-390): groups return candidate states; majority of >= 2 agreeing, else reject
function majority(cands) {
  const c = new Map(); cands.forEach(x => c.set(x, (c.get(x) || 0) + 1));
  let best = null, n = 0; for (const [k, v] of c) if (v > n) { best = k; n = v; }
  return n >= 2 ? best : null;
}
// Plotkin pair count: the most distinct unordered pairs one q-ary coordinate can separate among M messages
function maxSeparatedPairs(M, q) {
  const base = Math.floor(M / q), extra = M % q, sizes = Array.from({ length: q }, (_, i) => base + (i < extra ? 1 : 0));
  let same = 0; sizes.forEach(s => { same += s * (s - 1) / 2; });
  return M * (M - 1) / 2 - same;
}

module.exports = { mod, popc, messages, linearCode, distance, minDistance, weightHistogram, decode, eraseRecover, corruptionCensus, combos,
  rankModP, surviving, certify, candidates, Q, qadd, qmul, qeq, qnum, qstr, policyProbabilities, majority, maxSeparatedPairs,
  VERSION: "code 1.0 (CB-400)" };
