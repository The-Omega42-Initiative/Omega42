import {chromium} from 'playwright';
import assert from 'node:assert/strict';
const browser=await chromium.launch();
try {
 const page=await browser.newPage({viewport:{width:390,height:844}});
 const errors=[];page.on('pageerror',e=>errors.push(String(e)));
 await page.goto((process.argv[2]||'http://127.0.0.1:8000')+'/index.html#doorway');
 const root=page.locator('.omega-hero-emblem');
 assert.equal(await page.locator('.doorway-svg').count(),1);
 assert.equal(await root.locator('.dw-nodes .dn').count(),9);
 assert.equal(await page.locator('#navigator-download a[download]').count(),2); // the two documents of the paired package, on the homepage
 await page.waitForFunction(()=>document.querySelector('.dw-phase').textContent==='phase 1');
 const state=await root.locator('.dw-state').textContent();
 assert.equal(state,'state (5, 7)');
 assert.equal(await root.locator('.dn.lit').getAttribute('data-d'),'5');
 await root.locator('.dw-pause').click();
 const before=await root.locator('.dw-phase').textContent();
 await page.waitForTimeout(1300);
 assert.equal(await root.locator('.dw-phase').textContent(),before);
 await root.locator('.dw-pause').click();
 for(let cycle=0;cycle<2;cycle++){
 await page.waitForFunction(()=>document.querySelector('.dw-phase').textContent==='phase 24 = 0',null,{timeout:35000,polling:10});
 assert.equal(await root.locator('.dn.lit').getAttribute('data-d'),'2');
 await page.waitForFunction(()=>document.querySelector('.doorway').dataset.stage==='Genesis',null,{timeout:3000});
 }
 assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
 await root.locator('.dw-enter').click();
 assert.equal(new URL(page.url()).hash,'#begin');
 assert.deepEqual(errors,[]);
 const still=await browser.newPage({reducedMotion:'reduce'});
 await still.goto((process.argv[2]||'http://127.0.0.1:8000')+'/index.html');
 assert.equal(await still.locator('.omega-hero-emblem').getAttribute('data-stage'),'Still');
 assert.equal(await still.locator('.dw-trail line').count(),24);
 // The approved opening comes first (the Originator, 27 December 2026: the opening takes precedence over the earlier
 // full-screen emblem rule). On a desktop the whole emblem is visible beside the heading without scrolling; on a phone the
 // heading is on the first screen and the emblem, sized to the screen height, begins on the first screen below it.
 for(const viewport of [{width:390,height:844},{width:390,height:664},{width:1280,height:800}]){
  const top=await browser.newPage({viewport});
  await top.goto((process.argv[2]||'http://127.0.0.1:8000')+'/index.html');
  const box=await top.locator('.doorway-svg').boundingBox();
  const h1=await top.locator('#research-start h1').boundingBox();
  assert.ok(h1.y>=0&&h1.y+h1.height<=viewport.height,'heading below the first screen: '+JSON.stringify(h1));
  if(viewport.width>800) assert.ok(box.y>=0&&box.y+box.height<=viewport.height,'emblem below the first screen: '+JSON.stringify(box));
  else assert.ok(box.y<viewport.height&&box.height>=100,'emblem not begun on the first screen, or too small: '+JSON.stringify(box));
 }
 console.log('Doorway position, two-cycle, pause, arrival, entry and reduced-motion checks passed');
} finally {await browser.close();}
