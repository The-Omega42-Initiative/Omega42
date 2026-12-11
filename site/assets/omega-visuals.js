/* omega-visuals.js — the living Visual Commons of Omega42 (Originator, ratified 11 December 2026; CB-361, CB-362).
   Every effect is drawn from an intrinsic structure of the canonical world: the law T(a, b) = (b, a + b mod 9),
   its five orbits (24, 24, 24, 8, 1), the antipodes A^12 = -I, the 3-adic tower (periods 8, 24, 72, 216, 648),
   the 27-point lattice F3^3, the golden angle, complementary observation and recursive discovery.
   Colours, motion and glow are artistic choices; the structures are exact.
   Usage: <div class="ov" data-ov="five-worlds"></div>, or data-ov="auto" to choose by page.
   Respects prefers-reduced-motion (one still frame), pauses off screen and in hidden tabs. No network, no storage. */
(function () {
  'use strict';
  var TAU = Math.PI * 2, GA = Math.PI * (3 - Math.sqrt(5));
  var PAL = { gold: [232, 197, 110], cyan: [143, 233, 255], violet: [183, 156, 255], rose: [255, 143, 177], teal: [95, 224, 192], white: [246, 242, 232] };
  var ORBIT_COL = [PAL.gold, PAL.cyan, PAL.violet, PAL.rose, PAL.white];
  function rgba(c, a) { return 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + a.toFixed(3) + ')'; }
  function T(s) { return [s[1], (s[0] + s[1]) % 9]; }
  function key(s) { return s[0] * 9 + s[1]; }

  /* The exact structures, computed once. */
  var ORBITS = (function () {
    var seen = {}, out = [], starts = [[2, 5], [0, 1], [1, 3], [0, 3], [0, 0]];
    function walk(s) { var o = [], x = s; do { o.push(x); seen[key(x)] = 1; x = T(x); } while (key(x) !== key(s)); return o; }
    starts.forEach(function (s) { if (!seen[key(s)]) out.push(walk(s)); });
    for (var a = 0; a < 9; a++) for (var b = 0; b < 9; b++) if (!seen[key([a, b])]) out.push(walk([a, b]));
    out.sort(function (p, q) { return q.length - p.length; });
    return out;   /* lengths 24, 24, 24, 8, 1; the first contains the canonical seed (2, 5) */
  })();
  var CANON = (function () { var o = [], x = [2, 5]; for (var i = 0; i < 24; i++) { o.push(x); x = T(x); } return o; })();
  var ORBIT_OF = {}; ORBITS.forEach(function (o, i) { o.forEach(function (s, j) { ORBIT_OF[key(s)] = [i, j]; }); });

  function glow(ctx, x, y, r, c, a) {
    var g = ctx.createRadialGradient(x, y, 0, x, y, r);
    g.addColorStop(0, rgba(c, a)); g.addColorStop(.35, rgba(c, a * .35)); g.addColorStop(1, rgba(c, 0));
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  }
  function dot(ctx, x, y, r, c, a) { ctx.fillStyle = rgba(c, a); ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill(); }
  function line(ctx, x1, y1, x2, y2, c, a, w) { ctx.strokeStyle = rgba(c, a); ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke(); }
  function wash(ctx, w, h, a) { ctx.globalCompositeOperation = 'source-over'; ctx.fillStyle = 'rgba(6,9,22,' + a + ')'; ctx.fillRect(0, 0, w, h); }
  function sky(ctx, w, h, seed) {   /* a quiet starfield for atmosphere: positions from the golden angle */
    for (var i = 0; i < 70; i++) { var x = ((i * 0.618034 + seed) % 1) * w, y = ((i * 0.381966 * 1.7 + seed * 0.3) % 1) * h; dot(ctx, x, y, .7, PAL.white, .12 + .1 * ((i * 7) % 5) / 5); }
  }

  var FX = {};

  /* 1. Genesis — the canonical 24-phase recurrence from (2, 5): a nonagon star in square frames, a melody line in wide ones. */
  FX.genesis = { title: 'Genesis', origin: 'The canonical recurrence T(a, b) = (b, a + b mod 9) from the seeds (2, 5): 24 phases, then return.',
    draw: function (ctx, w, h, t) {
      wash(ctx, w, h, .22); ctx.globalCompositeOperation = 'lighter';
      var k = (t / 650) % 24, ph = Math.floor(k), f = k - ph, wide = w / h > 2;
      function pos(d, i) {
        if (wide) return [w * (.04 + .92 * i / 23), h * (.86 - .72 * d / 8)];
        var R = Math.min(w, h) * .38, ang = -Math.PI / 2 + d * TAU / 9; return [w / 2 + R * Math.cos(ang), h / 2 + R * Math.sin(ang)];
      }
      for (var i = 0; i < 24; i++) {
        var p = pos(CANON[i][0], i), q = pos(CANON[(i + 1) % 24][0], i + 1 > 23 ? 23 : i + 1);
        var age = (ph - i + 24) % 24, a = age === 0 ? f : Math.max(0, 1 - age / 9);
        var c = i < 12 ? PAL.gold : PAL.cyan;
        if (!wide || i < 23) { line(ctx, p[0], p[1], q[0], q[1], c, .06 + .5 * a, .8 + 1.1 * a); if (wide) { dot(ctx, p[0], p[1], 1.4 + 1.4 * a, c, .3 + .6 * a); if (a > .2) glow(ctx, p[0], p[1], 10 * a, c, .3 * a); } }
      }
      for (var d = 0; d < 9; d++) { var p2 = pos(d, d * 23 / 8); if (!wide) dot(ctx, p2[0], p2[1], 2.4, PAL.white, .5); }
      var a0 = pos(CANON[ph][0], ph), b0 = pos(CANON[(ph + 1) % 24][0], ph + 1 > 23 ? 0 : ph + 1);
      var x = a0[0] + (b0[0] - a0[0]) * f, y = a0[1] + (b0[1] - a0[1]) * f;
      if (wide && ph === 23) { x = a0[0]; y = a0[1]; }
      glow(ctx, x, y, Math.min(w, h) * .16, ph < 12 ? PAL.gold : PAL.cyan, .55); dot(ctx, x, y, 3, PAL.white, .95);
    } };

  /* 2. Five Worlds — every one of the 81 states moves one step of the law per beat, along its own orbit. */
  FX['five-worlds'] = { title: 'Five Worlds', origin: 'The 81 states fall into five orbits of the law, of lengths 24, 24, 24, 8 and 1. Each light is a state; each beat applies T once.',
    draw: function (ctx, w, h, t) {
      wash(ctx, w, h, .3); ctx.globalCompositeOperation = 'lighter';
      var cx = w / 2, cy = h / 2, beat = t / 900, breathe = 1 + .03 * Math.sin(t / 1400);
      var radii = [.92, .72, .52, .3, 0];
      ORBITS.forEach(function (o, i) {
        var rx = w * .46 * radii[i] * breathe, ry = h * .42 * radii[i] * breathe, c = ORBIT_COL[i];
        if (o.length > 1) { ctx.strokeStyle = rgba(c, .1); ctx.lineWidth = 1; ctx.beginPath(); ctx.ellipse(cx, cy, rx, ry, 0, 0, TAU); ctx.stroke(); }
        for (var j = 0; j < o.length; j++) {
          var pos = (j + beat) / o.length * TAU + i * .7, x = cx + rx * Math.cos(pos), y = cy + ry * Math.sin(pos);
          var lit = .35 + .65 * Math.pow(.5 + .5 * Math.cos(pos * 1 - t / 700), 6);
          if (o.length === 1) { glow(ctx, cx, cy, Math.min(w, h) * .18, c, .35 + .2 * Math.sin(t / 900)); dot(ctx, cx, cy, 3.2, c, .95); }
          else { glow(ctx, x, y, 9 + 9 * lit, c, .25 * lit); dot(ctx, x, y, 1.6 + 1.2 * lit, c, .5 + .5 * lit); }
        }
      });
    } };

  /* 3. Antipodes — twelve steps of the law send every state to its negative (A^12 = -I mod 9). */
  FX.antipodes = { title: 'Antipodes', origin: 'Twelve steps of the law send every state to its negative: A^12 = −I (mod 9). Drawn in centred coordinates, the canonical path is its own mirror through the centre, and its twin lights always face each other.',
    draw: function (ctx, w, h, t) {
      wash(ctx, w, h, .2); ctx.globalCompositeOperation = 'lighter';
      var cx = w / 2, cy = h / 2, wide = w / h > 2, sx = (wide ? w * .4 : Math.min(w, h) * .4) / 4, sy = (wide ? h * .4 : Math.min(w, h) * .4) / 4;
      var rot = t / 30000, cr = Math.cos(rot), sr = Math.sin(rot);
      function C(v) { return v > 4 ? v - 9 : v; }
      function P(s) { var x = C(s[0]), y = C(s[1]), u = x * cr - y * sr, v = x * sr + y * cr; return [cx + u * sx, cy + v * sy]; }
      var k = (t / 700) % 24, ph = Math.floor(k), f = k - ph;
      var pts = CANON.map(P);
      function mid(i) { var p = pts[(i + 24) % 24], q = pts[(i + 25) % 24]; return [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2]; }
      for (var i = 0; i < 24; i++) {   /* a smooth closed curve through the 24 states: each segment bends at its state */
        var m0 = mid(i - 1), m1 = mid(i), age = (ph - i + 24) % 24, a = Math.max(0, 1 - age / 10);
        var c = i < 12 ? PAL.gold : PAL.cyan;
        ctx.strokeStyle = rgba(c, .1 + .5 * a); ctx.lineWidth = .8 + 1.3 * a;
        ctx.beginPath(); ctx.moveTo(m0[0], m0[1]); ctx.quadraticCurveTo(pts[i][0], pts[i][1], m1[0], m1[1]); ctx.stroke();
        dot(ctx, pts[i][0], pts[i][1], 1.5, PAL.white, .3);
      }
      var A = P(CANON[ph]), B = P(CANON[(ph + 1) % 24]), A2 = P(CANON[(ph + 12) % 24]), B2 = P(CANON[(ph + 13) % 24]);
      var x1 = A[0] + (B[0] - A[0]) * f, y1 = A[1] + (B[1] - A[1]) * f, x2 = A2[0] + (B2[0] - A2[0]) * f, y2 = A2[1] + (B2[1] - A2[1]) * f;
      var g = ctx.createLinearGradient(x1, y1, x2, y2); g.addColorStop(0, rgba(PAL.gold, .55)); g.addColorStop(.5, rgba(PAL.white, .08)); g.addColorStop(1, rgba(PAL.cyan, .55));
      ctx.strokeStyle = g; ctx.lineWidth = 1.2; ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
      glow(ctx, x1, y1, Math.min(w, h) * .12, PAL.gold, .6); glow(ctx, x2, y2, Math.min(w, h) * .12, PAL.cyan, .6);
      dot(ctx, x1, y1, 2.6, PAL.white, .95); dot(ctx, x2, y2, 2.6, PAL.white, .95);
      glow(ctx, cx, cy, Math.min(w, h) * .05, PAL.white, .25 + .15 * Math.sin(t / 600));
    } };

  /* 4. Infinite Depth — the 3-adic tower: periods 8, 24, 72, 216 and 648, a journey inward. */
  FX.depth = { title: 'Infinite Depth', origin: 'At depth k the law has period 8·3^(k−1): 8, 24, 72, 216, 648, … Rings turn at a speed set by their period; the view drifts ever inward.',
    draw: function (ctx, w, h, t) {
      wash(ctx, w, h, .35); ctx.globalCompositeOperation = 'lighter';
      var cx = w / 2, cy = h / 2, periods = [8, 24, 72, 216, 648], zoom = (t / 9000) % 1;
      for (var r = 0; r < 6; r++) {
        var lvl = r - zoom, s = Math.pow(1.85, lvl);   /* each level sits 1.85× outside the last */
        var n = periods[((r % 5) + 5) % 5], rx = w * .07 * s, ry = h * .1 * s;
        var fade = Math.max(0, Math.min(1, lvl + .6)) * Math.max(0, Math.min(1, 5.4 - lvl));
        if (fade <= 0) continue;
        var c = [PAL.rose, PAL.gold, PAL.cyan, PAL.violet, PAL.teal][r % 5], spin = t / (n * 40) * (r % 2 ? -1 : 1);
        ctx.strokeStyle = rgba(c, .08 * fade); ctx.lineWidth = 1; ctx.beginPath(); ctx.ellipse(cx, cy, rx, ry, 0, 0, TAU); ctx.stroke();
        var step = n > 216 ? 2 : 1;
        for (var j = 0; j < n; j += step) {
          var a = j / n * TAU + spin, x = cx + rx * Math.cos(a), y = cy + ry * Math.sin(a);
          var tw = .55 + .45 * Math.sin(j * 1.7 + t / 600);
          dot(ctx, x, y, Math.max(.7, 1.9 - n / 500), c, fade * (.35 + .5 * tw));
        }
      }
      glow(ctx, cx, cy, Math.min(w, h) * .2, PAL.white, .25 + .1 * Math.sin(t / 1300));
    } };

  /* 5. The Golden Field — the golden angle places each seed; the Fibonacci law mod 9 colours it. */
  FX['golden-field'] = { title: 'The Golden Field', origin: 'Seed i sits at angle i·137.5° (the golden angle) and radius √i; its colour follows the Fibonacci sequence mod 9. A slow wave of light passes outward.',
    draw: function (ctx, w, h, t) {
      wash(ctx, w, h, .4); ctx.globalCompositeOperation = 'lighter';
      var cx = w / 2, cy = h / 2, N = 520, sx = w * .48 / Math.sqrt(N), sy = h * .46 / Math.sqrt(N), rot = t / 40000;
      var fa = 0, fb = 1, wave = (t / 60) % (N + 160);
      for (var i = 1; i <= N; i++) {
        var fn = (fa + fb) % 9; fa = fb; fb = fn;
        var r = Math.sqrt(i), a = i * GA + rot, x = cx + sx * r * Math.cos(a), y = cy + sy * r * Math.sin(a);
        var c = fn === 0 ? PAL.white : (fn % 3 === 0 ? PAL.rose : (fn % 2 ? PAL.gold : PAL.cyan));
        var lit = Math.max(0, 1 - Math.abs(i - wave) / 70);
        dot(ctx, x, y, 1.1 + 1.4 * lit + (fn === 0 ? .8 : 0), c, .3 + .65 * lit);
        if (lit > .6) glow(ctx, x, y, 10 * lit, c, .25 * lit);
      }
    } };

  /* 6. Hidden Light — one observer sees 9 classes; a complementary observer sees all 81 (CB-358). */
  FX['hidden-light'] = { title: 'Hidden Light', origin: 'One reading of a single coordinate separates the 81 states into 9 classes, however often it is repeated. A complementary reading of the other coordinate resolves every state.',
    draw: function (ctx, w, h, t) {
      wash(ctx, w, h, .3); ctx.globalCompositeOperation = 'lighter';
      var cyc = (t / 14000) % 1, rowA = Math.min(1, cyc / .4), colA = Math.max(0, Math.min(1, (cyc - .35) / .4)), fadeOut = cyc > .88 ? 1 - (cyc - .88) / .12 : 1;
      var mx = w * .08, my = h * .12, gx = (w - 2 * mx) / 8, gy = (h - 2 * my) / 8;
      var rs = Math.floor(rowA * 9.99), cs = Math.floor(colA * 9.99);
      for (var a = 0; a < 9; a++) for (var b = 0; b < 9; b++) {
        var x = mx + b * gx, y = my + a * gy, row = a < rs, col = b < cs, both = row && col;
        var c = both ? ORBIT_COL[ORBIT_OF[a * 9 + b][0]] : (row ? PAL.gold : (col ? PAL.cyan : PAL.white));
        var al = both ? .95 : (row || col ? .38 : .08);
        al *= fadeOut;
        if (both) glow(ctx, x, y, Math.min(gx, gy) * .7, c, .45 * fadeOut);
        dot(ctx, x, y, both ? 2.6 : 1.7, c, al);
      }
      if (rs > 0 && rs < 9) line(ctx, mx - gx * .4, my + (rs - .5) * gy, w - mx + gx * .4, my + (rs - .5) * gy, PAL.gold, .25 * fadeOut, 1);
      if (cs > 0 && cs < 9) line(ctx, mx + (cs - .5) * gx, my - gy * .4, mx + (cs - .5) * gx, h - my + gy * .4, PAL.cyan, .25 * fadeOut, 1);
    } };

  /* 7. The Living Network — all 81 states joined by the law; light travels each edge s → T(s). */
  FX.network = { title: 'The Living Network', origin: 'The 81 states in centred coordinates, each joined by a gentle arc to its successor T(a, b). Pulses travel every edge at the pace of the law, like signals through a mind.',
    draw: function (ctx, w, h, t) {
      wash(ctx, w, h, .26); ctx.globalCompositeOperation = 'lighter';
      var cx = w / 2, cy = h / 2, sx = w * .45 / 4, sy = h * .42 / 4;
      function C(v) { return v > 4 ? v - 9 : v; }
      function P(s) { var dr = .1 * Math.sin(t / 4000 + s[0] * .9 + s[1] * 1.4); return [cx + (C(s[1]) + dr) * sx, cy + (C(s[0]) - dr) * sy]; }
      var f = (t / 1400) % 1;
      for (var a = 0; a < 9; a++) for (var b = 0; b < 9; b++) {
        var s = [a, b], o = ORBIT_OF[a * 9 + b][0], c = ORBIT_COL[o], p = P(s), q = P(T(s));
        var mx = (p[0] + q[0]) / 2 - (q[1] - p[1]) * .25, my = (p[1] + q[1]) / 2 + (q[0] - p[0]) * .25;
        ctx.strokeStyle = rgba(c, .035); ctx.lineWidth = .8; ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.quadraticCurveTo(mx, my, q[0], q[1]); ctx.stroke();
        var ff = (f + (a * 9 + b) * .013) % 1, u = 1 - ff, x = u * u * p[0] + 2 * u * ff * mx + ff * ff * q[0], y = u * u * p[1] + 2 * u * ff * my + ff * ff * q[1];
        glow(ctx, x, y, 6, c, .18); dot(ctx, x, y, 1.1, c, .8);
        dot(ctx, p[0], p[1], 1.4, PAL.white, .28 + .2 * Math.sin(t / 900 + a + b));
      }
    } };

  /* 8. Resonance — the 24 values of the canonical cycle as harmonics of one closed wave. */
  FX.resonance = { title: 'Resonance', origin: 'The canonical cycle read as a rhythm: the 24 first coordinates of the recurrence set the amplitudes of a closed wave, layered and slowly turning.',
    draw: function (ctx, w, h, t) {
      wash(ctx, w, h, .28); ctx.globalCompositeOperation = 'lighter';
      var cx = w / 2, cy = h / 2, wide = w / h > 2, layers = [PAL.gold, PAL.cyan, PAL.violet];
      layers.forEach(function (c, L) {
        ctx.strokeStyle = rgba(c, .5 - L * .1); ctx.lineWidth = 1.6 - L * .3; ctx.beginPath();
        for (var s = 0; s <= 240; s++) {
          var u = s / 240, k = u * 24, i = Math.floor(k) % 24, fr = k - Math.floor(k);
          var v0 = CANON[i][0] / 8, v1 = CANON[(i + 1) % 24][0] / 8, v = v0 + (v1 - v0) * (.5 - .5 * Math.cos(Math.PI * fr));
          var swell = .5 + .5 * Math.sin(t / 1200 + u * TAU * 3 + L * 2.1), amp = (.18 + .55 * v) * (.75 + .25 * swell);
          var x, y;
          if (wide) { x = w * (.02 + .96 * u); y = cy + (h * .42) * (amp - .45) * Math.sin(u * TAU * 2 + t / 2400 + L); }
          else { var ang = u * TAU + t / (9000 + L * 3000), R = Math.min(w, h) * (.18 + .26 * amp); x = cx + R * Math.cos(ang); y = cy + R * Math.sin(ang); }
          if (s === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
        }
        ctx.stroke();
      });
      if (!wide) glow(ctx, cx, cy, Math.min(w, h) * .14, PAL.gold, .3 + .15 * Math.sin(t / 900));
    } };

  /* 9. The Domain Lattice — the 27 points of F3^3, joined along each coordinate, turning in space. */
  FX.lattice = { title: 'The Domain Lattice', origin: 'The 27 points of the affine space F3³, each joined to its neighbours along the three coordinates (mod 3), projected from a slowly turning view.',
    draw: function (ctx, w, h, t) {
      wash(ctx, w, h, .34); ctx.globalCompositeOperation = 'lighter';
      var ay = t / 7000, ax = .5 + .25 * Math.sin(t / 11000), S = Math.min(w * .3, h * .8) * .45, cx = w / 2, cy = h / 2, P = {};
      for (var i = 0; i < 3; i++) for (var j = 0; j < 3; j++) for (var k = 0; k < 3; k++) {
        var x = i - 1, y = j - 1, z = k - 1;
        var x1 = x * Math.cos(ay) + z * Math.sin(ay), z1 = -x * Math.sin(ay) + z * Math.cos(ay);
        var y1 = y * Math.cos(ax) - z1 * Math.sin(ax), z2 = y * Math.sin(ax) + z1 * Math.cos(ax), d = 3.2 / (3.2 + z2);
        P[i + ',' + j + ',' + k] = [cx + x1 * S * d * (w / h > 2 ? 1.6 : 1), cy + y1 * S * d, d];
      }
      var cols = [PAL.gold, PAL.cyan, PAL.violet];
      for (var i2 = 0; i2 < 3; i2++) for (var j2 = 0; j2 < 3; j2++) for (var k2 = 0; k2 < 3; k2++) {
        var p = P[i2 + ',' + j2 + ',' + k2];
        [[1, 0, 0], [0, 1, 0], [0, 0, 1]].forEach(function (e, ax2) {
          if ([i2, j2, k2][ax2] === 2) return;
          var q = P[(i2 + e[0]) + ',' + (j2 + e[1]) + ',' + (k2 + e[2])];
          line(ctx, p[0], p[1], q[0], q[1], cols[ax2], .12 + .1 * p[2], 1);
        });
        var pul = .5 + .5 * Math.sin(t / 700 + i2 + j2 * 3 + k2 * 9);
        glow(ctx, p[0], p[1], 8 + 8 * pul * p[2], PAL.white, .18 * p[2]); dot(ctx, p[0], p[1], 1.6 + 1.2 * p[2], PAL.white, .5 + .4 * pul);
      }
    } };

  /* 10. Recursive Discovery — each instrument enables two successors: 1, 2, 4, … (CB-359's illustrative model). */
  FX.growth = { title: 'Recursive Discovery', origin: 'An illustrative branching model from CB-359: each generation of instruments enables two successors, so generation g holds 2^g. Light flows from the first instrument outward.',
    draw: function (ctx, w, h, t) {
      wash(ctx, w, h, .3); ctx.globalCompositeOperation = 'lighter';
      var G = (w / h > 3 ? 5 : 8), cyc = (t / 12000) % 1, shown = Math.min(G, cyc * (G + 2)), wide = w / h > 1.2;
      function P(g, i) { var n = Math.pow(2, g), u = (i + .5) / n; return wide ? [w * (.04 + .92 * g / G), h * (.06 + .88 * u)] : [w * (.06 + .88 * u), h * (.94 - .88 * g / G)]; }
      for (var g = 0; g < G; g++) {
        if (g + 1 > shown) break;
        var n = Math.pow(2, g), a = Math.min(1, shown - g - 0), c = [PAL.gold, PAL.cyan, PAL.violet, PAL.teal][g % 4];
        for (var i = 0; i < n; i++) {
          var p = P(g, i);
          for (var ch = 0; ch < 2; ch++) {
            var q = P(g + 1, 2 * i + ch), grow = Math.min(1, shown - g - 1 + 1);
            line(ctx, p[0], p[1], p[0] + (q[0] - p[0]) * grow, p[1] + (q[1] - p[1]) * grow, c, .18 * a * (cyc > .9 ? (1 - cyc) * 10 : 1), 1);
          }
          dot(ctx, p[0], p[1], Math.max(1, 3 - g * .3), c, .8 * (cyc > .9 ? (1 - cyc) * 10 : 1));
        }
      }
      var pulse = (t / 1600) % 1, g2 = Math.floor(pulse * Math.min(G, shown)), p0 = P(0, 0);
      glow(ctx, p0[0], p0[1], 22, PAL.gold, .5);
      if (shown >= 1) for (var j = 0; j < Math.pow(2, g2); j++) { var pp = P(g2, j); glow(ctx, pp[0], pp[1], 6, PAL.white, .35); }
    } };

  var ORDER = ['genesis', 'five-worlds', 'antipodes', 'depth', 'golden-field', 'hidden-light', 'network', 'resonance', 'lattice', 'growth'];

  /* Territories (CB-361): each part of the site gets its own character. */
  function autoEffect() {
    var p = (location.pathname.split('/').pop() || 'index.html').replace('.html', '');
    var rules = [
      [/^(personal-navigator)/, 'golden-field'],
      [/^(echo)/, 'genesis'],
      [/^(mirror-match)/, 'antipodes'],
      [/^(philosophy|aperture|being-human|vision|ambition|meaning|existence)/, 'golden-field'],
      [/^(consciousness|hidden|beyond-knowledge|mind|self)/, 'hidden-light'],
      [/^(tome|intelligence|protocol|for-ai|navigator|discovery-studio|evaluate|daily-navigator|beyond-prompt)/, 'network'],
      [/^(learn|academy|curriculum|lesson|explore|start)/, 'five-worlds'],
      [/^(arcana|strike|sky|elements|oracle|seven-veils)/, 'antipodes'],
      [/^(innovation|solve|research-suite|instrument|prior-art|apps|invent)/, 'growth'],
      [/^(scientific-appendix|research|hypothes|companion|core|paper|register|evidence|record)/, 'depth'],
      [/^(mathematics|fibonacci|geometria|observatory|tower|atlas|math)/, 'genesis'],
      [/^(creative|atelier|harmonia|visual-commons|imagination)/, 'resonance'],
      [/^(discover|discovery|frontier)/, 'lattice']
    ];
    for (var i = 0; i < rules.length; i++) if (rules[i][0].test(p)) return rules[i][1];
    var hsh = 0; for (var j = 0; j < p.length; j++) hsh = (hsh * 31 + p.charCodeAt(j)) >>> 0;
    return ORDER[hsh % ORDER.length];
  }

  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var live = [];

  function mount(el) {
    if (el.__ov) return;
    var name = el.getAttribute('data-ov'); if (name === 'auto') name = autoEffect();
    var fx = FX[name]; if (!fx) return;
    var cv = document.createElement('canvas'); cv.className = 'ov-canvas'; cv.setAttribute('role', 'img');
    cv.setAttribute('aria-label', fx.title + ': ' + fx.origin);
    el.insertBefore(cv, el.firstChild);
    if (el.hasAttribute('data-ov-caption')) {
      var cap = document.createElement('a'); cap.className = 'ov-cap'; cap.href = (window.O42 && O42.base || '') + 'visual-commons.html#fx-' + name;
      cap.textContent = fx.title + ' · Visual Commons'; cap.title = fx.origin; el.appendChild(cap);
    }
    var st = { el: el, cv: cv, ctx: cv.getContext('2d'), fx: fx, on: false, t0: performance.now() - (name.length * 997 % 7000), last: 0, w: 0, h: 0 };
    el.__ov = st; live.push(st); size(st);
    if (reduce) { frame(st, st.t0 + 5200, true); return; }
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) { es.forEach(function (e) { st.on = e.isIntersecting; if (st.on) kick(); }); }, { rootMargin: '80px' }).observe(el);
    } else st.on = true;
    kick();
  }
  function size(st) {
    var r = st.el.getBoundingClientRect(), d = Math.min(window.devicePixelRatio || 1, st.el.classList.contains('ov-banner') ? 1.5 : 2);
    var w = Math.max(40, Math.round(r.width)), h = Math.max(40, Math.round(r.height));
    if (w === st.w && h === st.h) return;
    st.w = w; st.h = h; st.cv.width = Math.round(w * d); st.cv.height = Math.round(h * d);
    st.ctx.setTransform(d, 0, 0, d, 0, 0); st.ctx.fillStyle = '#060916'; st.ctx.fillRect(0, 0, w, h);
  }
  function frame(st, now, still) {
    if (still) { for (var k = 0; k < 30; k++) st.fx.draw(st.ctx, st.w, st.h, now - st.t0 - (30 - k) * 33); return; }
    st.fx.draw(st.ctx, st.w, st.h, now - st.t0);
  }
  var raf = 0;
  function kick() { if (!raf && !reduce) raf = requestAnimationFrame(loop); }
  function loop(now) {
    raf = 0; var any = false;
    if (document.hidden) return;
    live.forEach(function (st) {
      if (!st.on || st.paused) return; any = true;
      if (now - st.last < 32) return;   /* about 30 frames a second: calm, light on the battery */
      st.last = now; frame(st, now);
    });
    if (any) kick();
  }
  document.addEventListener('visibilitychange', function () { if (!document.hidden) kick(); });
  var rt; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { live.forEach(function (st) { size(st); if (reduce) frame(st, st.t0 + 5200, true); }); kick(); }, 150); });

  /* Full screen, with an in-page fallback, for gallery pieces. */
  function fullscreen(el) {
    var btn = el.querySelector('.ov-fs');
    function after() { setTimeout(function () { size(el.__ov); kick(); }, 60); }
    if (document.fullscreenElement === el) { document.exitFullscreen(); return; }
    if (el.classList.contains('ov-expanded')) { el.classList.remove('ov-expanded'); document.body.style.overflow = ''; if (btn) btn.textContent = '⛶ Full screen'; after(); return; }
    if (el.requestFullscreen) { el.requestFullscreen().then(after, function () { el.classList.add('ov-expanded'); after(); }); }
    else { el.classList.add('ov-expanded'); document.body.style.overflow = 'hidden'; if (btn) btn.textContent = 'Exit full screen'; after(); }
  }
  document.addEventListener('fullscreenchange', function () {
    live.forEach(function (st) { var b = st.el.querySelector('.ov-fs'); if (b) b.textContent = document.fullscreenElement === st.el ? 'Exit full screen' : '⛶ Full screen'; size(st); });
    kick();
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    var x = document.querySelector('.ov-expanded'); if (x) { x.classList.remove('ov-expanded'); document.body.style.overflow = ''; var b = x.querySelector('.ov-fs'); if (b) { b.textContent = '⛶ Full screen'; b.focus(); } size(x.__ov); }
  });

  /* The gallery: every effect with its mathematical origin (visual-commons.html#living). */
  function gallery(host) {
    ORDER.forEach(function (name) {
      var fx = FX[name], card = document.createElement('figure'); card.className = 'ov-card'; card.id = 'fx-' + name;
      var stage = document.createElement('div'); stage.className = 'ov ov-stage'; stage.setAttribute('data-ov', name);
      var fs = document.createElement('button'); fs.type = 'button'; fs.className = 'ov-fs'; fs.textContent = '⛶ Full screen';
      fs.addEventListener('click', function () { fullscreen(stage); }); stage.appendChild(fs);
      var pz = document.createElement('button'); pz.type = 'button'; pz.className = 'ov-pause'; pz.textContent = '❚❚';
      pz.setAttribute('aria-label', 'Pause ' + fx.title);
      pz.addEventListener('click', function () { var s = stage.__ov; s.paused = !s.paused; pz.textContent = s.paused ? '▶' : '❚❚'; pz.setAttribute('aria-label', (s.paused ? 'Play ' : 'Pause ') + fx.title); kick(); });
      stage.appendChild(pz);
      var fc = document.createElement('figcaption'); fc.innerHTML = '<strong></strong><span></span>';
      fc.firstChild.textContent = fx.title; fc.lastChild.textContent = fx.origin;
      card.appendChild(stage); card.appendChild(fc); host.appendChild(card);
    });
  }

  function init() {
    var g = document.getElementById('ov-gallery'); if (g) gallery(g);
    var b = document.querySelector('.ov-banner');
    if (b && (document.querySelector('.doorway, [data-ov-hero]') || document.body.hasAttribute('data-ov-none'))) b.parentNode.removeChild(b);
    Array.prototype.forEach.call(document.querySelectorAll('[data-ov]'), mount);
  }
  window.OmegaVisuals = { effects: FX, order: ORDER, mount: mount, auto: autoEffect, orbits: ORBITS };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
