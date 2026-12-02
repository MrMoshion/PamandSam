// Schermbeeld van de campagneslide (deck) en pagina 15 (document).
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  let p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  await p.goto('file://' + process.cwd() + '/kort-deck.html#campagne');
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(800);
  await p.screenshot({ path: 'k-deck.png' });
  p = await b.newPage({ viewport: { width: 900, height: 1300 } });
  await p.goto('file://' + process.cwd() + '/kort-doc.html');
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  const pages = await p.$$('section.page');
  await pages[14].screenshot({ path: 'k-doc.png' });
  await b.close();
})();
