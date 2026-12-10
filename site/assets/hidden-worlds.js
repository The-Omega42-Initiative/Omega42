/* Hidden worlds (B-22, CB-329): three cells of the Fibonacci network law over Z[phi]/9, seen only modulo 3.
   531,441 hidden worlds share what you see. Each step, the worlds whose visible history differs from the real
   one are ruled out. Under the ordinary law none ever is (ring laws never carry depth downward); when the
   geometry is chosen by a condition only the hidden depth can read, the real world is singled out.
   Exact integer arithmetic; runs in the browser and under Node (module.exports for the test). */
(function (root) {
  'use strict';
  var N = 3, LIFTS = 531441;                              // 3^12: two digits (a, b) for each cell, now and before
  var SP = [[1, 0], [0, 1], [1, 1]], SC = [[2, 1], [1, 2], [0, 1]];   // the visible world (mod 3), before and now
  var PATH = [[1], [0, 2], [1]], TRI = [[1, 2], [0, 2], [0, 1]];

  function world(index) {                                  // index -> the twelve hidden digits -> full state mod 9
    var d = [], x = index;
    for (var i = 0; i < 12; i++) { d.unshift(x % 3); x = (x - x % 3) / 3; }
    var s = { pa: [], pb: [], ca: [], cb: [], digits: d };
    for (var c = 0; c < N; c++) {
      s.pa.push((SP[c][0] + 3 * d[2 * c]) % 9); s.pb.push((SP[c][1] + 3 * d[2 * c + 1]) % 9);
      s.ca.push((SC[c][0] + 3 * d[6 + 2 * c]) % 9); s.cb.push((SC[c][1] + 3 * d[6 + 2 * c + 1]) % 9);
    }
    return s;
  }
  function makeEnsemble() {
    var e = { n: LIFTS, idx: new Int32Array(LIFTS), pa: new Int8Array(3 * LIFTS), pb: new Int8Array(3 * LIFTS), ca: new Int8Array(3 * LIFTS), cb: new Int8Array(3 * LIFTS) };
    for (var k = 0; k < LIFTS; k++) {
      var s = world(k); e.idx[k] = k;
      for (var c = 0; c < N; c++) { e.pa[3 * k + c] = s.pa[c]; e.pb[3 * k + c] = s.pb[c]; e.ca[3 * k + c] = s.ca[c]; e.cb[3 * k + c] = s.cb[c]; }
    }
    return e;
  }
  // one step of x(t+1) = x(t-1) + x(t)(1 + S) for world k of the arrays; deep = read the hidden depth
  function step(pa, pb, ca, cb, o, deep) {
    var sum = (ca[o] + ca[o + 1] + ca[o + 2]) % 9;
    var adj = deep && sum === 0 ? TRI : PATH;
    var na = [0, 0, 0], nb = [0, 0, 0];
    for (var c = 0; c < N; c++) {
      var Sa = 0, Sb = 0;
      for (var j = 0; j < adj[c].length; j++) { Sa += ca[o + adj[c][j]]; Sb += cb[o + adj[c][j]]; }
      var fa = (1 + Sa) % 9, fb = Sb % 9, a = ca[o + c], b = cb[o + c];
      na[c] = (pa[o + c] + a * fa + b * fb) % 9;
      nb[c] = (pb[o + c] + a * fb + b * fa + b * fb) % 9;
    }
    for (c = 0; c < N; c++) { pa[o + c] = ca[o + c]; pb[o + c] = cb[o + c]; ca[o + c] = na[c]; cb[o + c] = nb[c]; }
  }
  function view(ca, cb, o) { return (ca[o] % 3) + 3 * (cb[o] % 3) + 9 * (ca[o + 1] % 3) + 27 * (cb[o + 1] % 3) + 81 * (ca[o + 2] % 3) + 243 * (cb[o + 2] % 3); }
  // advance every surviving world one step and keep those whose visible state matches the real world's
  function advance(e, real, deep) {
    var m = 0;
    for (var k = 0; k < e.n; k++) step(e.pa, e.pb, e.ca, e.cb, 3 * k, deep);
    var r = real; step(r.pa, r.pb, r.ca, r.cb, 0, deep);
    var target = view(r.ca, r.cb, 0);
    for (k = 0; k < e.n; k++) {
      if (view(e.ca, e.cb, 3 * k) !== target) continue;
      if (m !== k) {
        e.idx[m] = e.idx[k];
        for (var c = 0; c < 3; c++) { e.pa[3 * m + c] = e.pa[3 * k + c]; e.pb[3 * m + c] = e.pb[3 * k + c]; e.ca[3 * m + c] = e.ca[3 * k + c]; e.cb[3 * m + c] = e.cb[3 * k + c]; }
      }
      m++;
    }
    e.n = m;
    return target;
  }
  function realWorld(index) { var s = world(index); return { pa: Int8Array.from(s.pa), pb: Int8Array.from(s.pb), ca: Int8Array.from(s.ca), cb: Int8Array.from(s.cb), digits: s.digits }; }
  var api = { LIFTS: LIFTS, world: world, realWorld: realWorld, makeEnsemble: makeEnsemble, advance: advance, view: view };
  if (typeof module !== 'undefined' && module.exports) { module.exports = api; return; }

  // ---------------------------------------------------------------- the page
  function $(id) { return document.getElementById(id); }
  var state = null, timer = null;
  function fmt(n) { return n.toLocaleString('en-GB'); }
  function digitsText(d) { return d.join(' '); }
  function render() {
    var s = state;
    $('hw-count').textContent = fmt(s.e.n);
    $('hw-bits').textContent = (Math.log2(LIFTS) - Math.log2(s.e.n)).toFixed(2);
    $('hw-step').textContent = String(s.t);
    var cells = $('hw-cells').children;
    for (var c = 0; c < 3; c++) cells[c].setAttribute('data-v', String((s.real.ca[c] % 3) * 3 + (s.real.cb[c] % 3)));
    var bar = $('hw-bar'); bar.style.width = (100 * (Math.log2(LIFTS) - Math.log2(s.e.n)) / Math.log2(LIFTS)).toFixed(1) + '%';
    if (s.e.n === 1) {
      var found = world(s.e.idx[0]).digits;
      $('hw-result').textContent = 'Found in ' + s.t + ' steps: the hidden digits are ' + digitsText(found) + (s.secretChosen ? ' — the ones you chose.' : '.');
      stop();
    } else if (!s.deep && s.t >= 60) {
      $('hw-result').textContent = 'After ' + s.t + ' steps not one of the 531,441 worlds has been ruled out. The ordinary law never lets the hidden depth show. Try the law that reads depth.';
      stop();
    } else $('hw-result').textContent = '';
  }
  function stop() { if (timer) { clearInterval(timer); timer = null; } $('hw-run').disabled = false; $('hw-ordinary').disabled = false; }
  function start(deep) {
    stop();
    var secret = $('hw-secret').value.replace(/[^012]/g, '');
    var chosen = secret.length === 12, index = 0;
    if (chosen) { for (var i = 0; i < 12; i++) index = index * 3 + Number(secret[i]); }
    else { index = Math.floor(Math.random() * LIFTS); }
    $('hw-result').textContent = 'Preparing 531,441 worlds…';
    setTimeout(function () {
      state = { e: makeEnsemble(), real: realWorld(index), deep: deep, t: 0, secretChosen: chosen };
      $('hw-run').disabled = true; $('hw-ordinary').disabled = true;
      render();
      timer = setInterval(function () {
        for (var r = 0; r < (state.e.n > 50000 ? 1 : 4); r++) { advance(state.e, state.real, state.deep); state.t++; if (state.e.n === 1) break; }
        render();
      }, 60);
    }, 20);
  }
  function init() {
    if (!$('hw-run')) return;
    $('hw-run').addEventListener('click', function () { start(true); });
    $('hw-ordinary').addEventListener('click', function () { start(false); });
    $('hw-random').addEventListener('click', function () {
      var s = ''; for (var i = 0; i < 12; i++) s += Math.floor(Math.random() * 3); $('hw-secret').value = s;
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})(this);
