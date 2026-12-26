/* The Discovery Gallery (CB-906, from ChatGPT's proposal bd939748). The exhibits come from assets/gallery.json; an exhibit
   that names a headline discovery takes its title, statement, status and check from assets/discoveries.json, so the
   gallery never states a status of its own. The observation experiment uses exact integer arithmetic; no network beyond
   the two JSON files, no storage. Runs in the browser, and under Node (module.exports) for the repository test. */
(function (root) {
  'use strict';
  var mod = function (a, m) { return ((a % m) + m) % m; };
  var T = function (s) { return [s[1], mod(s[0] + s[1], 9)]; };
  var ODD = [1, 3, 5, 7];                       // the yes-or-no question: is the first number odd? (in 1, 3, 5, 7)
  function answers(s, n) { var out = [], x = s; for (var i = 0; i < n; i++) { out.push(ODD.indexOf(x[0]) >= 0 ? 1 : 0); x = T(x); } return out; }
  function consistent(seen) {                  // the starting states whose first answers equal those seen so far
    var c = [];
    for (var a = 0; a < 9; a++) for (var b = 0; b < 9; b++) {
      var w = answers([a, b], seen.length), ok = true;
      for (var i = 0; i < seen.length; i++) if (w[i] !== seen[i]) { ok = false; break; }
      if (ok) c.push([a, b]);
    }
    return c;
  }
  var api = { answers: answers, consistent: consistent };
  if (typeof module !== 'undefined' && module.exports) { module.exports = api; return; }
  var esc = function (t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  function render(g, d) {
    var byId = {}; (d.discoveries || []).forEach(function (x) { byId[x.id] = x; });
    var box = document.getElementById('gallery-exhibits'); if (!box) return;
    var html = '';
    g.exhibits.forEach(function (e, i) {
      var h = byId[e.ref];
      var title = h ? h.title : e.title, st = h ? h.statement : e.statement;
      var status = h ? h.status : e.status;
      var check = h ? ('py/verify_discoveries.py, check ' + (h.check || '-') + (h.expected ? ' (expects ' + h.expected + ')' : '')) : ('py/fibonacci_lineage.py, check ' + e.ref);
      html += '<div class="card stack"><div class="eyebrow">Exhibit ' + (i + 1) + ' · ' + esc(e.kind) + '</div><h3>' + esc(title) + '</h3><p>' + esc(st) + '</p>'
        + '<p><b>Why it matters.</b> ' + esc(e.value) + '</p><p class="note"><b>Status:</b> ' + esc(status) + ' · <b>Reproduce:</b> <span class="mono">' + esc(check) + '</span>'
        + (h && h.source ? ' · <b>Source:</b> ' + esc(h.source) : '') + ' · <a href="' + esc(e.see) + '">read more</a></p></div>';
    });
    box.innerHTML = html;
    var cnt = document.getElementById('gallery-count'); if (cnt) cnt.textContent = String(g.exhibits.length);
  }
  function experiment() {
    var sel = document.getElementById('obs-state'), btn = document.getElementById('obs-next'), rst = document.getElementById('obs-reset');
    var out = document.getElementById('obs-answers'), left = document.getElementById('obs-left'), list = document.getElementById('obs-list');
    if (!sel || !btn) return;
    for (var a = 0; a < 9; a++) for (var b = 0; b < 9; b++) { var o = document.createElement('option'); o.value = a + ',' + b; o.textContent = '(' + a + ', ' + b + ')'; if (a === 2 && b === 5) o.selected = true; sel.appendChild(o); }
    var seen = [];
    function hidden() { var p = sel.value.split(','); return [+p[0], +p[1]]; }
    function show() {
      var c = consistent(seen);
      out.textContent = seen.length ? seen.map(function (x, i) { return 'step ' + i + ': ' + (x ? 'yes' : 'no'); }).join(' · ') : 'No answers yet.';
      left.textContent = String(c.length);
      list.textContent = c.length <= 12 ? c.map(function (s) { return '(' + s[0] + ', ' + s[1] + ')'; }).join(' ') : '';
      btn.disabled = seen.length >= 9;
    }
    btn.addEventListener('click', function () { seen = answers(hidden(), seen.length + 1); show(); });
    rst.addEventListener('click', function () { seen = []; show(); });
    sel.addEventListener('change', function () { seen = []; show(); });
    show();
  }
  document.addEventListener('DOMContentLoaded', function () {
    experiment();
    Promise.all([fetch('assets/gallery.json').then(function (r) { return r.json(); }), fetch('assets/discoveries.json').then(function (r) { return r.json(); })])
      .then(function (x) { render(x[0], x[1]); })
      .catch(function () { var box = document.getElementById('gallery-exhibits'); if (box) box.innerHTML = '<p>The exhibits could not be loaded; they are also at <a href="assets/gallery.json">assets/gallery.json</a>.</p>'; });
  });
})(this);
