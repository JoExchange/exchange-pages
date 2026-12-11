// Renders the hanger rental guide PDF and the Shop My Style tiles.
// Run from the repo root or anywhere: node print/hanger-rental-guide/render.js
const path = require('path');
const { chromium } = require('playwright');
const dir = __dirname;
const out = path.join(dir, 'output');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1080 } });

  await page.goto('file://' + path.join(dir, 'guide.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: path.join(out, 'Selling-With-Us-hanger-rental-guide.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });

  await page.goto('file://' + path.join(dir, 'tile.html'));
  await page.evaluate(() => document.fonts.ready);
  await (await page.$('#square')).screenshot({ path: path.join(out, 'shop-my-style-tile-square.png') });
  await (await page.$('#story')).screenshot({ path: path.join(out, 'shop-my-style-tile-story.png') });

  await browser.close();
  console.log('Rendered to', out);
})();
