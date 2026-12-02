// Uitlijning: meet waar de letters echt beginnen (niet het vak), per beeld.
// Gebruik: node lijn.js bestand.html id1 id2 ...
const { chromium } = require('playwright');
(async () => {
  const [file, ...ids] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('file://' + process.cwd() + '/' + file);
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(400);
  for (const id of ids) {
    const r = await p.evaluate((id) => {
      const s = document.getElementById(id), sr = s.getBoundingClientRect(), out = [];
      s.querySelectorAll('.t').forEach(e => {
        const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); let n, first = null, last = null;
        while ((n = w.nextNode())) { if (n.textContent.trim()) { if (!first) first = n; last = n; } }
        if (!first) return;
        const g = document.createRange(); g.setStart(first, first.textContent.search(/\S/)); g.setEnd(first, first.textContent.search(/\S/) + 1);
        const a = g.getBoundingClientRect();
        const t = last.textContent.trimEnd(); const g2 = document.createRange(); g2.setStart(last, t.length - 1); g2.setEnd(last, t.length);
        const z = g2.getBoundingClientRect(); const eb = e.getBoundingClientRect();
        out.push({ tekst: e.textContent.trim().slice(0, 18), links: +(a.left - sr.left).toFixed(1), rechts: +(z.right - sr.left).toFixed(1), vakRechts: +(eb.right - sr.left).toFixed(1), boven: +(eb.top - sr.top).toFixed(1), onder: +(eb.bottom - sr.top).toFixed(1) });
      });
      return out;
    }, id);
    const lefts = [...new Set(r.map(x => Math.round(x.links)))];
    console.log(id + ' linkerkanten van de letters: ' + lefts.join(', '));
    r.forEach(x => console.log('   ' + x.links + ' → ' + x.rechts + ' (vak tot ' + x.vakRechts + ')  y ' + x.boven + '–' + x.onder + '  ' + x.tekst));
  }
  await b.close();
})();
