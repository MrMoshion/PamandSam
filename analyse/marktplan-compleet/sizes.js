const { chromium } = require('playwright');
(async () => {
  const [, , f, kind] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: kind === 'deck' ? { width: 1280, height: 764 } : { width: 900, height: 1200 } });
  await p.goto('file://' + process.cwd() + '/' + f);
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(400);
  const res = await p.evaluate(() => {
    const m = {};
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    let n;
    while ((n = walker.nextNode())) {
      if (!n.textContent.trim()) continue;
      const el = n.parentElement;
      if (el.closest('.toc, .ui, .logo, script, style')) continue;
      let fs;
      if (el.closest('svg')) {
        const r = el.getBoundingClientRect();
        const svg = el.closest('svg');
        const vb = svg.viewBox.baseVal; const sc = svg.getBoundingClientRect().width / (vb && vb.width ? vb.width : 1);
        const stage = el.closest('.stage'); const st = stage ? stage.getBoundingClientRect().width / 1280 : 1;
        fs = parseFloat(getComputedStyle(el).fontSize) * sc / st;
        fs = 'svg ' + fs.toFixed(1);
      } else {
        fs = getComputedStyle(el).fontSize;
      }
      m[fs] = (m[fs] || 0) + 1;
    }
    return m;
  });
  console.log(JSON.stringify(res));
  await b.close();
})();
