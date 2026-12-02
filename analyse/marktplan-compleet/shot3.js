const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport:{width:1280,height:764} });
 await p.goto('file://'+process.cwd()+'/kort-deck.html'); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(400);
 for (const i of [0,2]) { await p.evaluate(i=>{const d=document.querySelector('.deck');d.style.scrollBehavior='auto';d.scrollLeft=i*d.clientWidth},i); await p.waitForTimeout(150); await p.screenshot({path:'shots/kk-'+i+'.png'}); }
 await b.close(); })();
