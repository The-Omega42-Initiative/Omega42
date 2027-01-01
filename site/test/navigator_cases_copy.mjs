// Presses every copy button of the 42 investigation problems and reads back what was copied (CB-951).
//   node site/test/navigator_cases_copy.mjs BASE_URL records/questions/navigator_cases.md
import { chromium } from 'playwright';
import { readFileSync } from 'node:fs';
const [base, src] = process.argv.slice(2);
const want = {};
for (const m of readFileSync(src, 'utf8').matchAll(/^## (\d\d) · .+\n\n```text\n([\s\S]+?)\n```$/gm)) want[m[1]] = m[2];
if (Object.keys(want).length !== 42) throw new Error('source must hold 42 problems');
const browser = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
let fails = 0, pressed = 0;
for (const mode of ['clipboard', 'clipboard withheld']) {
  for (const [w, h] of [[390, 844], [1280, 900]]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, hasTouch: w < 500, permissions: ['clipboard-read', 'clipboard-write'] });
    if (mode !== 'clipboard') await ctx.addInitScript(() => {
      Object.defineProperty(navigator, 'clipboard', { value: undefined, configurable: true });
      document.addEventListener('copy', () => { window.__copied = document.activeElement.value; });
    });
    for (const [page, prefix, count] of [['navigator-cases.html', 'case', 42], ['questions.html', 'feature', 3]]) {
      const p = await ctx.newPage(); await p.goto(`${base}/${page}`);
      const b = p.locator(`[data-copy^="#${prefix}-text-"]`);
      if (await b.count() !== count) { console.log('FAIL button count', page); fails++; }
      for (let i = 0; i < await b.count(); i++) {
        const btn = b.nth(i), id = (await btn.getAttribute('data-copy')).slice(-2);
        if (w < 500) await btn.tap(); else await btn.click();
        await p.waitForFunction(x => x.textContent === 'Copied', await btn.elementHandle(), { timeout: 4000 }).catch(() => {});
        const got = mode === 'clipboard' ? await p.evaluate(() => navigator.clipboard.readText()) : await p.evaluate(() => window.__copied);
        pressed++;
        if (got !== want[id] || await btn.textContent() !== 'Copied') { console.log('FAIL', mode, w, page, id); fails++; }
      }
      const wide = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
      const dead = await p.evaluate(() => [...document.querySelectorAll('main a[href^="#"], .wide a[href^="#"]')].filter(a => !document.querySelector(a.getAttribute('href'))).length);
      if (wide > 0 || dead) { console.log('FAIL layout', w, page, 'overflow', wide, 'dead anchors', dead); fails++; }
      await p.close();
    }
    await ctx.close();
  }
}
await browser.close();
console.log(`NAVIGATOR CASES COPY: ${fails ? 'FAIL' : 'PASS'} (${pressed} presses, ${fails} failures)`);
process.exit(fails ? 1 : 0);
