// Maakt de drie beelden en controleert marges, botsingen en lettergroottes.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await p.goto('file://' + process.cwd() + '/campagne.html');
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(500);
  const report = await p.evaluate(() => {
    const out = [];
    document.querySelectorAll('.beeld').forEach((s, i) => {
      const sr = s.getBoundingClientRect();
      s.querySelectorAll('.tekst *').forEach(e => { const r = e.getBoundingClientRect(); if (r.bottom > sr.bottom - 40 || r.right > sr.right - 60) out.push('beeld ' + (i + 1) + ': ' + e.className + ' over de marge'); });
      const rs = []; const w = document.createTreeWalker(s, NodeFilter.SHOW_TEXT); let t;
      while ((t = w.nextNode())) { if (!t.textContent.trim()) continue; const rg = document.createRange(); rg.selectNodeContents(t); [...rg.getClientRects()].forEach(c => rs.push({ t: t.textContent.trim().slice(0, 20), c })); }
      for (let a = 0; a < rs.length; a++) for (let c = a + 1; c < rs.length; c++) { const x = rs[a].c, y = rs[c].c; if (x.left < y.right - 1 && x.right > y.left + 1 && x.top < y.bottom - 1 && x.bottom > y.top + 1) out.push('beeld ' + (i + 1) + ': "' + rs[a].t + '" overlapt "' + rs[c].t + '"'); }
      const sizes = new Set(); s.querySelectorAll('.tekst *').forEach(e => { if (e.closest('.logo')) return; if ([...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) sizes.add(getComputedStyle(e).fontSize); });
      out.push('beeld ' + (i + 1) + ' groottes: ' + [...sizes].join(', '));
    });
    return out;
  });
  console.log(report.join('\n'));
  const ss = await p.$$('.beeld');
  for (let i = 0; i < ss.length; i++) await ss[i].screenshot({ path: 'campagne-' + (i + 1) + '.png' });
  await b.close();
})();
