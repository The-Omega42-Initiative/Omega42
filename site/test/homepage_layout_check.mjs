// homepage_layout_check.mjs -- the approved opening as rendered (ChatGPT's review of PR #103; CB-912).
//   node site/test/homepage_layout_check.mjs http://127.0.0.1:8000
// At 390x844 (phone) and 1280x800 (desktop): no horizontal overflow; the hero heading starts on the first screen; the hero
// copy and the welcome introduction are rendered (non-zero size, visible, not transparent); the introduction comes before
// the discoveries. At 360x640 (a short phone) the same, except that the heading's position is reported, not required:
// there the emblem, which the doorway check requires to fill the first screen of a phone, comes first (an open design
// decision, CB-912).
import {chromium} from 'playwright';
const base = (process.argv[2] || 'http://127.0.0.1:8000') + '/index.html';
const browser = await chromium.launch();
const fails = [];
try {
  for (const [w, h, strict] of [[390, 844, true], [1280, 800, true], [360, 640, false]]) {
    const page = await browser.newPage({viewport: {width: w, height: h}});
    await page.goto(base, {waitUntil: 'domcontentloaded'});
    await page.waitForTimeout(500);
    const r = await page.evaluate(() => {
      const box = s => { const e = document.querySelector(s); if (!e) return null; const b = e.getBoundingClientRect(); const cs = getComputedStyle(e);
        return {top: Math.round(b.top + scrollY), h: Math.round(b.height), vis: cs.visibility, op: +cs.opacity, disp: cs.display}; };
      return {sw: document.documentElement.scrollWidth, iw: innerWidth, h1: box('#research-start h1'), copy: box('.omega-hero-copy'), intro: box('#welcome-intro'), disc: box('#discoveries')};
    });
    const tag = w + 'x' + h;
    if (r.sw > r.iw + 1) fails.push(tag + ': horizontal overflow ' + r.sw + ' > ' + r.iw);
    for (const k of ['copy', 'intro']) {
      const b = r[k];
      if (!b || b.h === 0 || b.vis !== 'visible' || b.op === 0 || b.disp === 'none') fails.push(tag + ': ' + k + ' not rendered ' + JSON.stringify(b));
    }
    if (r.intro && r.disc && !(r.intro.top < r.disc.top)) fails.push(tag + ': the introduction is not above the discoveries');
    const onFirst = r.h1 && r.h1.top < h;
    if (strict && !onFirst) fails.push(tag + ': the hero heading starts at ' + (r.h1 && r.h1.top) + ', below the first screen');
    console.log((strict || onFirst ? '  ' : '  INFO ') + tag + ': heading at ' + (r.h1 && r.h1.top) + ', introduction at ' + (r.intro && r.intro.top) + ', discoveries at ' + (r.disc && r.disc.top));
    await page.close();
  }
} finally { await browser.close(); }
for (const f of fails) console.log('  FAIL ' + f);
console.log('HOMEPAGE LAYOUT: ' + (fails.length ? 'FAIL' : 'PASS'));
process.exit(fails.length ? 1 : 0);
