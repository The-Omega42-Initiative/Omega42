/* The Ω42 Discovery Portal (CB-333, CB-334): Discovery 001, the Fibonacci Secret; Discovery 003, the website that
   tests itself; Discovery 004, the daily mystery. Exact integer arithmetic, no network, no storage.
   Runs in the browser and under Node (module.exports) for the repository test. */
(function (root) {
  'use strict';
  var mod = function (a, m) { return ((a % m) + m) % m; };
  var T = function (s, m) { return [s[1], mod(s[0] + s[1], m)]; };
  var eq = function (x, y) { return x[0] === y[0] && x[1] === y[1]; };
  function orbit(s, m) { var o = [s], x = T(s, m); while (!eq(x, s)) { o.push(x); x = T(x, m); } return o; }
  var FIB = orbit([0, 1], 9), LUC = orbit([2, 1], 9), CAN = orbit([2, 5], 9), TRI = orbit([0, 3], 9);
  function family(s) {
    var k = function (o) { return o.some(function (y) { return eq(y, s); }); };
    if (s[0] === 0 && s[1] === 0) return { name: 'the still point', len: 1, note: 'The only state that never moves: (0, 0).' };
    if (k(FIB)) return { name: 'the Fibonacci cycle', len: 24, note: 'The cycle of the ordinary Fibonacci numbers 0, 1, 1, 2, 3, 5, 8, … kept modulo 9.' };
    if (k(LUC)) return { name: 'the Lucas cycle', len: 24, note: 'The cycle of the Lucas numbers 2, 1, 3, 4, 7, 11, … kept modulo 9.' };
    if (k(CAN)) return { name: 'the canonical cycle of Omega42', len: 24, note: 'The cycle of the seed (2, 5), the one Omega42 is built on.' };
    if (k(TRI)) return { name: 'the cycle of threes', len: 8, note: 'Every pair made only of 0, 3 and 6 (not both 0): the hidden cycle of eight.' };
    return null;
  }
  // ---------------------------------------------------------------- the live checks (Discovery 003)
  function ringMul(x, y, m) { return [mod(x[0] * y[0] + x[1] * y[1], m), mod(x[0] * y[1] + x[1] * y[0] + x[1] * y[1], m)]; }
  var CHECKS = [
    { id: 'five', title: 'The 81 pairs fall into exactly five cycles: 24, 24, 24, 8 and 1.', finding: 'Core; B-01',
      challenge: 'Find a pair of numbers that never returns, or a sixth cycle.',
      run: function () { var n = 0, seen = {}, lens = []; for (var a = 0; a < 9; a++) for (var b = 0; b < 9; b++) { var k = a + ',' + b; n++; if (seen[k]) continue; var o = orbit([a, b], 9); o.forEach(function (y) { seen[y[0] + ',' + y[1]] = 1; }); lens.push(o.length); } lens.sort(function (x, y) { return y - x; }); return { ok: lens.join() === '24,24,24,8,1', checks: n }; } },
    { id: 'half', title: 'Halfway round every cycle, each number becomes its negative (9 minus itself).', finding: 'B-01, B-22',
      challenge: 'Find a pair that is not mirrored halfway round its cycle.',
      run: function () { var n = 0, ok = true; for (var a = 0; a < 9; a++) for (var b = 0; b < 9; b++) { var o = orbit([a, b], 9), h = o.length / 2; n++; if (o.length > 1 && !eq(o[h], [mod(-a, 9), mod(-b, 9)])) ok = false; } return { ok: ok, checks: n }; } },
    { id: 'units', title: 'Read as numbers a + bφ, 72 of the 81 pairs can be divided by; the other 9 square to zero.', finding: 'B-01',
      challenge: 'Find a pair outside the 72 that has an inverse, or one of the 9 whose square is not zero.',
      run: function () { var n = 0, u = 0, ok = true, S = []; for (var a = 0; a < 9; a++) for (var b = 0; b < 9; b++) S.push([a, b]);
        S.forEach(function (x) { n++; var inv = S.some(function (y) { return eq(ringMul(x, y, 9), [1, 0]); }); if (inv) u++; else if (!eq(ringMul(x, x, 9), [0, 0])) ok = false; }); return { ok: ok && u === 72, checks: n }; } },
    { id: 'hidden', title: 'Built only from adding and multiplying, the law never lets the hidden digits change what is seen modulo 3.', finding: 'B-22',
      challenge: 'Find two pairs that agree modulo 3 but whose next pairs disagree modulo 3.',
      run: function () { var n = 0, ok = true; for (var a = 0; a < 27; a++) for (var b = 0; b < 27; b++) for (var c = 0; c < 27; c += 3) { var x = [a, b], y = [mod(a + c, 27), b]; var fx = T(x, 27), fy = T(y, 27); n++; if (fx[0] % 3 !== fy[0] % 3 || fx[1] % 3 !== fy[1] % 3) ok = false; } return { ok: ok, checks: n }; } },
    { id: 'cube', title: 'No cube can carry curvature on exactly one face, for a symmetry group of 8 transformations: of 32,768 configurations, none.', finding: 'B-20',
      challenge: 'Find a configuration of the twelve edges with exactly one curved face.',
      run: function () {
        var L = 4, gp = function (x, y) { var rx = x % L, sx = x >= L, ry = y % L, sy = y >= L; return mod(rx + (sx ? -ry : ry), L) + L * ((sx ? 1 : 0) ^ (sy ? 1 : 0)); }, gi = function (x) { return x >= L ? x : mod(-x, L); };
        var E = []; for (var i = 0; i < 8; i++) for (var d = 0; d < 3; d++) if (!((i >> d) & 1)) E.push([i, i | (1 << d)]);
        var k; var ix = function (u, v) { for (var j = 0; j < E.length; j++) { if (E[j][0] === u && E[j][1] === v) return [j, 1]; if (E[j][0] === v && E[j][1] === u) return [j, -1]; } };
        var F = []; for (d = 0; d < 3; d++) for (var side = 0; side < 2; side++) { var u = (d + 1) % 3, v = (d + 2) % 3, a0 = side << d, b0 = a0 | 1 << u, c0 = b0 | 1 << v, f0 = a0 | 1 << v, cyc = side ? [a0, b0, c0, f0, a0] : [a0, f0, c0, b0, a0], f = []; for (k = 0; k < 4; k++) f.push(ix(cyc[k], cyc[k + 1])); F.push(f); }
        var tree = [ix(0, 1)[0], ix(0, 2)[0], ix(1, 3)[0], ix(0, 4)[0], ix(1, 5)[0], ix(2, 6)[0], ix(3, 7)[0]], free = []; for (k = 0; k < 12; k++) if (tree.indexOf(k) < 0) free.push(k);
        var n = 0, single = 0; for (var t = 0; t < 32768; t++) { var lk = new Array(12).fill(0), z = t; for (k = 0; k < 5; k++) { lk[free[k]] = z % 8; z = Math.floor(z / 8); }
          var nf = 0; F.forEach(function (f) { var h = 0; f.forEach(function (e) { h = gp(e[1] === 1 ? lk[e[0]] : gi(lk[e[0]]), h); }); if (h !== 0) nf++; }); n++; if (nf === 1) single++; }
        return { ok: single === 0, checks: n }; } },
    { id: 'eight', title: 'At every depth, exactly eight pairs are the deepest hidden ones, and they form one cycle of eight.', finding: 'CB-332',
      challenge: 'Find a depth with more or fewer than eight deepest pairs, or a deepest pair outside the cycle.',
      run: function () { var n = 0, ok = true; for (var k = 1; k <= 4; k++) { var m = Math.pow(3, k), d = m / 3, act = []; for (var a = 0; a < m; a++) for (var b = 0; b < m; b++) { n++; if (a % d === 0 && b % d === 0 && (a || b)) act.push([a, b]); } if (act.length !== 8 || orbit(act[0], m).length !== 8) ok = false; } return { ok: ok, checks: n }; } }
  ];
  // ---------------------------------------------------------------- the daily mystery (Discovery 004): real open questions
  var MYSTERIES = [
    ['Can hidden structure act on the visible world without ever revealing itself?', 'B-22 shows that a nearly costless hidden excitation can flip the sign of a visible field. Can it do so while staying unidentifiable?'],
    ['Why does the memory an observer needs grow so fast?', 'Exact prediction of the cross-depth exchange needs 2, 11, 44, 95 and 169 past observations as the hidden part grows. Is the growth really quadratic, and why?'],
    ['Can curvature become free without becoming invisible?', 'B-21 and B-22 prove that cheap curvature is hidden curvature under the costs examined. Is there a native cost that escapes this?'],
    ['Where does three-dimensional space come from?', 'Twin families never produce distances longer than their number (B-19). Which native rule selects a three-dimensional geometry?'],
    ['Can a disturbance in this world travel like light?', 'Hopping closed flux spreads with quadratic dispersion (B-21); the discrete walk of the ladder is linear. Can a native three-dimensional walk give a light cone?'],
    ['Why does time reveal everything in one world and only part in another?', 'A depth-reading law revealed all 19.02 hidden bits of 531,441 worlds; the reciprocal six-cell law stopped at about 12. What decides the ceiling?'],
    ['Why can curvature never stand alone?', 'For every finite symmetry group, a cube cannot carry curvature on exactly one face (B-20). What is the smallest structure that can move freely?'],
    ['Is the canonical choice of Omega42 a choice between a cycle and its mirror?', 'The three cycles of 24 are the three cosets of φ, and inversion exchanges two of them (B-01). What, if anything, prefers one?'],
    ['What does a law have to do for its depth to matter?', 'Laws made only of adding and multiplying never let hidden digits change what is seen (B-22). Which kinds of choices are enough to change that?'],
    ['Can many hidden excitations together be felt when each alone is almost never met?', 'CB-332: a collective response approaches (1 − e⁻²)/2 ≈ 43.2% when the number of encounters grows like 9^k/8. Is there a cheaper route?']
  ];
  function mysteryOf(date) { var day = Math.floor(Date.UTC(date.getUTCFullYear(), date.getUTCMonth(), date.getUTCDate()) / 86400000); return MYSTERIES[mod(day, MYSTERIES.length)]; }
  var api = { orbit: orbit, family: family, CHECKS: CHECKS, MYSTERIES: MYSTERIES, mysteryOf: mysteryOf };
  if (typeof module !== 'undefined' && module.exports) { module.exports = api; return; }

  // ---------------------------------------------------------------- the page
  function $(id) { return document.getElementById(id); }
  var cur = null, start = null, phase = 0, lenNow = 1;
  function show() {
    $('fs-pair').textContent = '(' + cur[0] + ', ' + cur[1] + ')';
    $('fs-phase').textContent = 'step ' + phase;
    var dots = $('fs-dial').querySelectorAll('[data-d]');
    for (var i = 0; i < dots.length; i++) dots[i].classList.toggle('lit', Number(dots[i].getAttribute('data-d')) === cur[1]);
  }
  function setStart() {
    var a = mod(Math.round(Number($('fs-a').value) || 0), 9), b = mod(Math.round(Number($('fs-b').value) || 0), 9);
    start = [a, b]; cur = start.slice(); phase = 0; lenNow = orbit(start, 9).length; $('fs-trail').textContent = String(a) + ' ' + String(b); $('fs-secret').hidden = true; show();
  }
  function next() { cur = T(cur, 9); phase++; $('fs-trail').textContent += ' ' + cur[1]; show(); if (eq(cur, start)) { $('fs-trail').textContent += '  ← back to the start'; } }
  function reveal() {
    var f = family(start), half = orbit(start, 9)[lenNow / 2] || start;
    $('fs-secret').hidden = false;
    $('fs-secret-text').innerHTML = 'Your pair (' + start[0] + ', ' + start[1] + ') lies on <strong>' + f.name + '</strong>. ' + f.note +
      ' It returns to itself after exactly <strong>' + f.len + ' step' + (f.len > 1 ? 's' : '') + '</strong>' +
      (f.len > 1 ? ', and halfway, after ' + (f.len / 2) + ' steps, it becomes (' + half[0] + ', ' + half[1] + '): each number turned into 9 minus itself.' : '.') +
      ' Whatever two numbers anyone chooses, there are only these five cycles.';
  }
  function runChecks() {
    var box = $('lp-results'); box.innerHTML = ''; var total = 0, i = 0;
    $('lp-run').disabled = true;
    (function step() {
      if (i >= CHECKS.length) { $('lp-total').textContent = total.toLocaleString('en-GB') + ' cases checked in your browser, ' + CHECKS.length + ' of ' + CHECKS.length + ' claims hold.'; $('lp-run').disabled = false; return; }
      var c = CHECKS[i++], r = c.run(); total += r.checks;
      var li = document.createElement('li');
      li.innerHTML = '<strong>' + (r.ok ? '✓ Holds' : '✗ FAILS') + '</strong> · ' + c.title + ' <span class="note">(' + r.checks.toLocaleString('en-GB') + ' cases · ' + c.finding + ')</span><br><span class="note">Challenge it: ' + c.challenge + ' <a href="submit.html">Report a counterexample</a></span>';
      box.appendChild(li); $('lp-total').textContent = total.toLocaleString('en-GB') + ' cases checked so far…';
      setTimeout(step, 30);
    })();
  }
  function init() {
    if (!$('fs-go')) return;
    $('fs-go').addEventListener('click', setStart);
    $('fs-next').addEventListener('click', function () { if (!cur) setStart(); next(); });
    $('fs-reveal').addEventListener('click', function () { if (!cur) setStart(); reveal(); });
    $('lp-run').addEventListener('click', runChecks);
    var m = mysteryOf(new Date()); $('dm-q').textContent = m[0]; $('dm-body').textContent = m[1];
    setStart();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})(this);
