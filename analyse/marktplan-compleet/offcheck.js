const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport:{width:1280,height:764} });
 let blocked=0; await p.route('**/*', r => { if (r.request().url().startsWith('http')) { blocked++; return r.abort(); } return r.continue(); });
 await p.goto('file://'+process.cwd()+'/offline/Pam & Sam bij werkgevers.html'); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(500);
 const f = await p.evaluate(()=>[...new Set([...document.fonts].filter(x=>x.status==='loaded').map(x=>x.family))]);
 const imgs = await p.$$eval('img', a=>a.map(i=>i.naturalWidth>0).every(Boolean));
 console.log('geblokkeerde verzoeken:', blocked, '| geladen letters:', f.join(', '), '| beelden ok:', imgs);
 await p.screenshot({path:'shots/offline.png'}); await b.close(); })();
