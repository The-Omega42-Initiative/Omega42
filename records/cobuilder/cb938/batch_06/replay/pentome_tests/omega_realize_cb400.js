// CB-400 — Claude. Shared module "realize" (Stage IV of UNIVERSAL_INSTRUMENT.md; CB-399 overlap audit).
// Identification and representation: Hankel rank and minimal recurrences over F_p (by enumeration and by Berlekamp-Massey),
// the reversible two-coordinate laws over F_3 with their polynomial form, orbit census and Pareto frontier,
// transition-query identification, and 2x2 matrices modulo m with orders and trace classes (Cayley-Hamilton).
// Consolidates CB-392 to CB-397 and the CB-399 trace-class proof. New to the library (CB-399 audit).
// Pure functions, no I/O. Use: const R = require("./omega_realize_cb400.js").
"use strict";
const { rankModP, mod } = require("./omega_code_cb400.js");

// Hankel matrices: finite n x n from y[0..2n-2], and cyclic L x L for a periodic sequence of period L
const hankelRank = (y, n, p) => rankModP(Array.from({ length: n }, (_, i) => Array.from({ length: n }, (_, j) => y[i + j])), p);
const cyclicHankelRank = (y, p) => (y.some(v => v) ? rankModP(y.map((_, i) => y.map((_, j) => y[(i + j) % y.length])), p) : 0);

// recurrence y_t = c_1 y_(t-1) + ... + c_r y_(t-r) (mod p)
const satisfies = (y, c, p) => { for (let t = c.length; t < y.length; t++) { let s = 0; for (let i = 0; i < c.length; i++) s += c[i] * y[t - 1 - i]; if (mod(s, p) !== y[t]) return false; } return true; };
function* vectors(r, p) { const v = new Array(r).fill(0); const tot = p ** r; for (let i = 0; i < tot; i++) { let x = i; for (let j = r - 1; j >= 0; j--) { v[j] = x % p; x = Math.floor(x / p); } yield v.slice(); } }
// all minimal-order fits of a prefix, orders 0..maxOrder, coefficient vectors in lexicographic order
function minimalFits(y, maxOrder, p) {
  if (!y.some(v => v)) return { order: 0, fits: [[]] };
  for (let r = 1; r <= maxOrder; r++) { const fits = []; for (const c of vectors(r, p)) if (satisfies(y, c, p)) fits.push(c); if (fits.length) return { order: r, fits }; }
  return { order: null, fits: [] };
}
const extend = (init, c, L, p) => { const y = init.slice(); while (y.length < L) { let s = 0; for (let i = 0; i < c.length; i++) s += c[i] * y[y.length - 1 - i]; y.push(mod(s, p)); } return y; };
// Berlekamp-Massey over a prime field: the linear complexity of y
function berlekampMassey(y, p) {
  const inv = a => { for (let x = 1; x < p; x++) if ((a * x) % p === 1) return x; return 0; };
  let C = [1], B = [1], L = 0, m = 1, b = 1;
  for (let n = 0; n < y.length; n++) {
    let d = y[n]; for (let i = 1; i <= L; i++) d = mod(d + (C[i] || 0) * y[n - i], p);
    if (d === 0) { m++; continue; }
    const T = C.slice(), coef = mod(d * inv(b), p);
    while (C.length < B.length + m) C.push(0);
    for (let i = 0; i < B.length; i++) C[i + m] = mod(C[i + m] - coef * B[i], p);
    if (2 * L <= n) { L = n + 1 - L; B = T; b = d; m = 1; } else m++;
  }
  return L;
}

// reversible laws T_f(a,b) = (b, f(a,b)) over F_3: f(.,b) a permutation for each b; cols[b][a] = f(a,b)
function reversibleLaws(q = 3) {
  const perms = [], gen = (a, rest) => { if (!rest.length) { perms.push(a); return; } rest.forEach((x, i) => gen([...a, x], rest.filter((_, j) => j !== i))); };
  gen([], Array.from({ length: q }, (_, i) => i));
  const laws = []; const rec = (cols) => { if (cols.length === q) { laws.push(cols); return; } perms.forEach(pm => rec([...cols, pm])); };
  rec([]); return laws;
}
function lawOrbit(cols, s) { const o = []; let [a, b] = s; do { o.push([a, b]); [a, b] = [b, cols[b][a]]; } while (a !== s[0] || b !== s[1]); return o; }
function orbitCensus(cols, q = 3) {
  const seen = new Set(), lens = [];
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) { if (seen.has(a * q + b)) continue; const o = lawOrbit(cols, [a, b]); o.forEach(([x, y]) => seen.add(x * q + y)); lens.push(o.length); }
  return lens.sort((x, y) => x - y);
}
// f(a,b) = B(b) + a A(b) over F_3 with A, B of degree <= 2 in b: u = coefficients of a*b^i, v = of b^i
function lawPolynomial(cols) {
  const interp = vals => { for (const c of vectors(3, 3)) if ([0, 1, 2].every(b => mod(c[0] + c[1] * b + c[2] * b * b, 3) === vals[b])) return c; };
  const u = interp([0, 1, 2].map(b => mod(cols[b][1] - cols[b][0], 3))), v = interp([0, 1, 2].map(b => cols[b][0]));
  const terms = [...u, ...v].filter(x => x).length;
  const degree = Math.max(0, ...u.map((x, i) => (x ? i + 1 : 0)), ...v.map((x, i) => (x ? i : 0)));
  return { u, v, terms, degree };
}
// Pareto frontier: minimize each key of `low`, maximize each key of `high`
function pareto(items, low, high) {
  const dom = (x, y) => low.every(k => x[k] <= y[k]) && high.every(k => x[k] >= y[k]) && (low.some(k => x[k] < y[k]) || high.some(k => x[k] > y[k]));
  return items.filter(y => !items.some(x => dom(x, y)));
}
// direct transition queries: cells [a,b]; a set identifies the law within `laws` if their readings differ pairwise
function identifies(laws, cells) { const seen = new Set(); for (const c of laws) { const k = cells.map(([a, b]) => c[b][a]).join(","); if (seen.has(k)) return false; seen.add(k); } return true; }

// 2x2 matrices modulo m: [a,b,c,d] row-major
const mmul = (X, Y, m) => [mod(X[0] * Y[0] + X[1] * Y[2], m), mod(X[0] * Y[1] + X[1] * Y[3], m), mod(X[2] * Y[0] + X[3] * Y[2], m), mod(X[2] * Y[1] + X[3] * Y[3], m)];
const mpow = (X, e, m) => { let R = [1, 0, 0, 1], B = X; while (e) { if (e & 1) R = mmul(R, B, m); B = mmul(B, B, m); e >>= 1; } return R; };
const isI = (X, m) => X[0] === 1 % m && X[1] === 0 && X[2] === 0 && X[3] === 1 % m;
function order(X, m, cap = 10000) { let P = X; for (let t = 1; t <= cap; t++) { if (isI(P, m)) return t; P = mmul(P, X, m); } return null; }
// census of matrices with det in dets, order n and X^(n/2) = -I
function halfTurnCensus(m, n, dets) {
  const out = []; const negI = [mod(-1, m), 0, 0, mod(-1, m)];
  for (let a = 0; a < m; a++) for (let b = 0; b < m; b++) for (let c = 0; c < m; c++) for (let d = 0; d < m; d++) {
    const det = mod(a * d - b * c, m); if (!dets.includes(det)) continue;
    const X = [a, b, c, d]; if (order(X, m, n) !== n) continue;
    const H = mpow(X, n / 2, m); if (H.every((v, i) => v === negI[i])) out.push({ det, trace: mod(a + d, m) });
  }
  return out;
}
// Cayley-Hamilton for det -1: X^k = F_k(t) X + F_(k-1)(t) I with F_0 = 0, F_1 = 1, F_(k+1) = t F_k + F_(k-1)
const fibPoly = (k, t, m) => { let a = 0, b = 1; for (let i = 0; i < k; i++) [a, b] = [b, mod(t * b + a, m)]; return a; };
// traces t (det -1, X not scalar mod p) with X^(n/2) = -I and order exactly n (no proper divisor k of n gives X^k = I);
// the condition depends on the trace alone, by Cayley-Hamilton
function traceClassesCH(m, n) {
  const divs = []; for (let k = 1; k < n; k++) if (n % k === 0) divs.push(k);
  const isIdent = (k, t) => fibPoly(k, t, m) === 0 && fibPoly(k - 1, t, m) === 1 % m;
  const out = [];
  for (let t = 0; t < m; t++) {
    const half = fibPoly(n / 2, t, m) === 0 && fibPoly(n / 2 - 1, t, m) === mod(-1, m);
    if (half && !divs.some(k => isIdent(k, t))) out.push(t);
  }
  return out;
}
// number of matrices mod m with det delta and trace t
function countDetTrace(m, delta, t) { let n = 0; for (let a = 0; a < m; a++) for (let b = 0; b < m; b++) for (let c = 0; c < m; c++) if (mod(a * (t - a) - b * c, m) === mod(delta, m)) n++; return n; }

module.exports = { hankelRank, cyclicHankelRank, satisfies, vectors, minimalFits, extend, berlekampMassey, reversibleLaws, lawOrbit, orbitCensus,
  lawPolynomial, pareto, identifies, mmul, mpow, order, halfTurnCensus, fibPoly, traceClassesCH, countDetTrace, VERSION: "realize 1.0 (CB-400)" };
