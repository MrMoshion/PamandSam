const { chromium } = require('playwright');
(async () => {
  const [, , f, kind, out] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: kind === 'deck' ? { width: 1366, height: 768 } : { width: 900, height: 1200 } });
  await p.goto('file://' + process.cwd() + '/' + f);
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(600);
  const pad = (i) => String(i + 1).padStart(2, '0');
  if (kind === 'doc') {
    const r = await p.$$eval('.page', ps => ps.map((e, i) => {
      const f = e.querySelector('.foot');
      const over = f ? f.getBoundingClientRect().bottom > e.getBoundingClientRect().bottom + 1 : false;
      const b2 = e.querySelector('.body'); let lb = 0; if (b2) b2.querySelectorAll('*').forEach(x => { const r = x.getBoundingClientRect(); if (r.height && r.bottom > lb) lb = r.bottom; }); const ov = e.scrollHeight > e.clientHeight + 1 || (f && lb > f.getBoundingClientRect().top - 4);
      return (over || ov) ? i + 1 : null;
    }).filter(x => x));
    console.log('overflow pages', r.join(',') || 'none');
    const ps = await p.$$('.page');
    for (let i = 0; i < ps.length; i++) await ps[i].screenshot({ path: out + '-' + pad(i) + '.png' });
  } else {
    const n = await p.$$eval('.slide', s => s.length);
    const r = await p.$$eval('.stage', ss => ss.map((s, i) => {
      const sr = s.getBoundingClientRect(); let m = 0;
      s.querySelectorAll('.grid *').forEach(e => { const bb = e.getBoundingClientRect().bottom; if (bb > m) m = bb; });
      const sc = sr.height / 720; const v = (m - sr.top) / sc;
      return v > 690 ? (i + 1) + ':' + Math.round(v) : null;
    }).filter(x => x));
    console.log('deck overflow', r.join(' ') || 'none');
    for (let i = 0; i < n; i++) {
      await p.evaluate(i => { const d = document.querySelector('.deck'); d.style.scrollBehavior = 'auto'; d.scrollLeft = i * d.clientWidth; }, i);
      await p.waitForTimeout(150);
      await p.screenshot({ path: out + '-' + pad(i) + '.png' });
    }
  }
  await b.close();
})();
