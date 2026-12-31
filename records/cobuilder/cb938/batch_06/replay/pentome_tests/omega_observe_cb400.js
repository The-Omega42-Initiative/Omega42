// CB-400 — Claude. Shared module "observe" (Stage IV of UNIVERSAL_INSTRUMENT.md; CB-399 overlap audit).
// Observation of a finite deterministic system: histories, partitions, fibers, collision sets, joint refinement,
// completeness certificates and conditional entropy under a uniform prior.
// Consolidates the observation routines of F-21 (CB-098), CB-340, CB-316, CB-379, CB-381, CB-383 to CB-387.
// Pure functions, no I/O. Use: const O = require("./omega_observe_cb400.js").
"use strict";

// A system: states 0..n-1 with a successor map. linear2(m, c, d) is T(a,b) = (b, c a + d b) mod m on (Z/m)^2,
// state index a*m + b; the native law is c = d = 1.
function linear2(m, c = 1, d = 1) {
  if (!Number.isInteger(m) || m < 2) throw Error("observe.linear2: modulus");
  const n = m * m, next = new Int32Array(n), a = new Int32Array(n), b = new Int32Array(n);
  for (let s = 0; s < n; s++) {
    a[s] = Math.floor(s / m); b[s] = s % m;
    next[s] = b[s] * m + (((c * a[s] + d * b[s]) % m) + m) % m;
  }
  return { kind: "linear2", m, c, d, n, next, a, b, state: (x, y) => x * m + y, pair: s => [a[s], b[s]] };
}

// The period of the whole map (lcm of the cycle lengths), for a bijective successor map.
function period(sys) {
  const seen = new Uint8Array(sys.n); let L = 1;
  const g = (x, y) => (y ? g(y, x % y) : x);
  for (let s = 0; s < sys.n; s++) {
    if (seen[s]) continue;
    let t = s, len = 0;
    do { seen[t] = 1; t = sys.next[t]; len++; } while (t !== s);
    L = L / g(L, len) * len;
  }
  return L;
}

// history(sys, f, phases): for every state, the readings f(state at phase t) for t in phases (ascending, from 0).
// f maps a state index to an integer reading. Returns an array of arrays (states x phases).
function history(sys, f, phases) {
  const ph = Array.from(phases), maxT = ph.length ? Math.max(...ph) : -1, want = new Set(ph);
  const out = [];
  for (let s = 0; s < sys.n; s++) {
    const h = []; let t = s;
    for (let k = 0; k <= maxT; k++) { if (want.has(k)) h.push(f(t)); t = sys.next[t]; }
    out.push(h);
  }
  return out;
}
const range = n => Array.from({ length: n }, (_, i) => i);

// first-coordinate channels on linear2 systems
const firstCoord = (sys, g) => s => g(sys.a[s]);
// one-bit rule by mask: bit a-1 encodes O(a) = 1 for a = 1..8, O(0) = 0 (CB-381 convention)
const maskRule = mask => a => (a ? (mask >> (a - 1)) & 1 : 0);
const setRule = set => { const S = new Set(set); return a => +S.has(a); };

// partition from signatures: classes in order of first appearance; returns {label:Int32Array, sizes:[...], count}
function partition(signatures) {
  const map = new Map(), label = new Int32Array(signatures.length), sizes = [];
  signatures.forEach((h, s) => {
    const k = Array.isArray(h) ? h.join(",") : String(h);
    if (!map.has(k)) { map.set(k, sizes.length); sizes.push(0); }
    label[s] = map.get(k); sizes[label[s]]++;
  });
  return { label, sizes, count: sizes.length };
}
// common refinement of several partitions over the same states
function joint(parts) {
  const n = parts[0].label.length;
  return partition(range(n).map(s => parts.map(p => p.label[s]).join(":")));
}
// fiber sizes of one state along consecutive prefixes 0..depth of a history table
function fibersAlong(hist, seed, depth) {
  const out = [];
  for (let d = 0; d <= depth; d++) {
    const key = hist[seed].slice(0, d).join(",");
    out.push(hist.reduce((c, h) => c + (h.slice(0, d).join(",") === key ? 1 : 0), 0));
  }
  return out;
}
// least consecutive prefix length identifying each state (null if never within the table)
function identificationDepths(hist) {
  const n = hist.length, L = hist[0].length, out = new Array(n).fill(null);
  for (let d = 0; d <= L; d++) {
    const p = partition(hist.map(h => h.slice(0, d)));
    for (let s = 0; s < n; s++) if (out[s] === null && p.sizes[p.label[s]] === 1) out[s] = d;
  }
  return out;
}
// collision set: unordered pairs i<j with equal labels, encoded i*n+j, ascending
function collisions(part) {
  const n = part.label.length, c = [];
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) if (part.label[i] === part.label[j]) c.push(i * n + j);
  return c;
}
const intersect = (A, B) => { const S = new Set(B); return A.filter(x => S.has(x)); };
// completeness certificate for a coalition: complete iff the collision sets have empty intersection;
// otherwise a witness pair is returned.
function completeness(parts) {
  const common = parts.map(collisions).reduce((a, b) => intersect(a, b));
  const n = parts[0].label.length;
  return { complete: common.length === 0, witness: common.length ? [Math.floor(common[0] / n), common[0] % n] : null, common };
}
// conditional entropy H(X | partition) in bits, uniform prior over states
function conditionalEntropy(part) {
  const n = part.label.length;
  return part.sizes.reduce((h, k) => h + k / n * Math.log2(k), 0);
}
function histogram(values) {
  const h = {};
  for (const v of values) h[v] = (h[v] || 0) + 1;
  return h;
}

module.exports = { linear2, period, history, range, firstCoord, maskRule, setRule, partition, joint, fibersAlong,
  identificationDepths, collisions, intersect, completeness, conditionalEntropy, histogram, VERSION: "observe 1.0 (CB-400)" };
