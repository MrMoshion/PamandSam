const { chromium } = require('playwright');
(async () => { const [, , src, out] = process.argv; const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
 await p.goto('file://' + process.cwd() + '/' + src); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
 await p.addStyleTag({ content: `@page{size:1280px 720px;margin:0} html,body{overflow:visible!important;height:auto!important} .deck{position:static!important;display:block!important;overflow:visible!important} .slide{width:1280px!important;height:720px!important;break-after:page;page-break-after:always;overflow:hidden} .stage{transform:none!important} .ui,.toc,.tip,.hint{display:none!important}` });
 await p.waitForTimeout(300);
 await p.pdf({ path: out, width: '1280px', height: '720px', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
 await b.close(); })();
