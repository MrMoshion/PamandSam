const { chromium } = require('playwright');
(async () => {
  const site = 'file:///home/user/PamandSam/site/register/pam-en-sam.html';
  const out = process.argv[2];
  const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 });
  const p = await c.newPage();
  await p.goto(site);
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(4500);
  await p.screenshot({ path: out + '/site-kop.png' });
  // gesprek met Pam
  await p.evaluate(() => { const b = document.querySelector('[data-open="pam"]'); b && b.click(); });
  await p.waitForTimeout(3500);
  const msgs = ['Ik lig wakker van mijn werk. Er ligt te veel en ik weet niet waar ik moet beginnen.',
                'Dat ik het niet goed doe. Terwijl ik juist zo mijn best doe.',
                'Dat ik niet alles hoef te doen. Ik mag kiezen.'];
  for (const m of msgs) {
    await p.fill('#input', m);
    await p.click('#sendBtn');
    await p.waitForTimeout(2600);
  }
  await p.waitForTimeout(800);
  await p.screenshot({ path: out + '/site-gesprek.png' });
  await b.close();
})();
