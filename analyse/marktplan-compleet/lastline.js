// Vindt alinea's waarvan de laatste regel één woord van minder dan 6 letters is.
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
  const out = [];
  for (let k = 0; k < n; k++) {
    if (kind === 'deck') { await p.evaluate(i => { const d = document.querySelector('.deck'); d.style.scrollBehavior = 'auto'; d.scrollLeft = i * d.clientWidth; }, k); await p.waitForTimeout(40); }
    const r = await p.evaluate(([sel, k]) => {
      const unit = document.querySelectorAll(sel)[k]; const res = [];
      unit.querySelectorAll('p, li, td, h1, h3, figcaption').forEach(el => {
        if (el.closest('svg')) return;
        const words = [];
        const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let t;
        while ((t = w.nextNode())) {
          const re = /\S+/g; let m;
          while ((m = re.exec(t.textContent))) { const rg = document.createRange(); rg.setStart(t, m.index); rg.setEnd(t, m.index + m[0].length); const rc = rg.getClientRects(); if (rc.length) words.push({ w: m[0], top: Math.round(rc[rc.length - 1].top) }); }
        }
        if (words.length < 2) return;
        const lastTop = words[words.length - 1].top;
        const lines = new Set(words.map(x => x.top));
        if (lines.size < 2) return;
        const last = words.filter(x => Math.abs(x.top - lastTop) < 3);
        const letters = last.length === 1 ? last[0].w.replace(/[^\p{L}\p{N}%€]/gu, '').length : 99;
        if (last.length === 1 && letters < 6) res.push(`los kort woord op de laatste regel: "${last[0].w}" in "${el.textContent.trim().slice(0, 40)}"`);
      });
      return res;
    }, [units, k]);
    r.forEach(x => out.push(`${kind} ${k + 1}: ${x}`));
  }
  console.log(out.length ? out.join('\n') : 'geen losse korte woorden');
  await b.close();
})();
