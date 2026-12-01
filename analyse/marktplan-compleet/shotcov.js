const { chromium } = require('playwright');
(async () => { const b = await chromium.launch();
 for (const [w,h,n] of [[1440,900,'a'],[1280,800,'b']]) { const p = await b.newPage({ viewport:{width:w,height:h} });
  await p.goto('file://'+process.cwd()+'/marktplan-deck.html'); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(400);
  await p.screenshot({path:'shots/cov-'+n+'.png'}); await p.close(); }
 await b.close(); })();
