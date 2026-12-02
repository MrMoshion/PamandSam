// Laat zien hoe koppen en omslagteksten breken: de tekst per gerenderde regel.
const { chromium } = require('playwright');
(async () => {
  const [, , f, kind] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: kind === 'deck' ? { width: 1280, height: 764 } : { width: 900, height: 1200 } });
  await p.goto('file://' + process.cwd() + '/' + f);
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(400);
  const units = kind === 'deck' ? '.slide' : '.page';
  const n = await p.$$eval(units, s => s.length);
  for (let k = 0; k < n; k++) {
    if (kind === 'deck') { await p.evaluate(i => { const d = document.querySelector('.deck'); d.style.scrollBehavior = 'auto'; d.scrollLeft = i * d.clientWidth; }, k); await p.waitForTimeout(40); }
    const r = await p.evaluate(([sel, k]) => {
      const unit = document.querySelectorAll(sel)[k]; const out = [];
      unit.querySelectorAll('h1, .cover .intro').forEach(el => {
        const words = []; const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let t;
        while ((t = w.nextNode())) { const re = /\S+/g; let m; while ((m = re.exec(t.textContent))) { const rg = document.createRange(); rg.setStart(t, m.index); rg.setEnd(t, m.index + m[0].length); const rc = rg.getClientRects(); if (rc.length) words.push({ w: m[0], top: Math.round(rc[0].top) }); } }
        const lines = []; words.forEach(x => { const l = lines.find(y => Math.abs(y.top - x.top) < 4); l ? l.w.push(x.w) : lines.push({ top: x.top, w: [x.w] }); });
        if (lines.length > 1) out.push(lines.map(l => l.w.join(' ')).join(' / '));
      });
      return out;
    }, [units, k]);
    r.forEach(x => console.log(`${kind} ${k + 1}: ${x}`));
  }
  await b.close();
})();
