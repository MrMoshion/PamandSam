// Controle per variant: botsingen, marges, groottes en contrast van tekst op de foto (WCAG).
const { chromium } = require('playwright');
const fs = require('fs');
function lum(r, g, b) { const f = c => { c /= 255; return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); }
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await p.goto('file://' + process.cwd() + '/varianten3.html');
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(500);
  const ids = ['v5a','v5b','v5c','v5d','v9'];
  for (const id of ids) {
    const el = await p.$('#' + id);
    await el.screenshot({ path: 'variant-' + id + '.png' });
    const info = await p.evaluate((id) => {
      const s = document.getElementById(id); const sr = s.getBoundingClientRect(); const out = [];
      const boxes = [...s.querySelectorAll('.t')].map(e => { const r = e.getBoundingClientRect(); return { cls: e.className.replace('abs t ', ''), licht: e.classList.contains('licht'), vlak: !!e.querySelector('.vlak'), l: r.left - sr.left, t: r.top - sr.top, w: r.width, h: r.height }; });
      boxes.forEach(x => { if (x.l < 60 || x.t < 60 || x.l + x.w > 1020 || x.t + x.h > 1300) out.push('marge: ' + x.cls); });
      for (let a = 0; a < boxes.length; a++) for (let c = a + 1; c < boxes.length; c++) { const x = boxes[a], y = boxes[c]; if (x.l < y.l + y.w && x.l + x.w > y.l && x.t < y.t + y.h && x.t + x.h > y.t) out.push('overlap: ' + x.cls + ' / ' + y.cls); }
      const sizes = new Set(); s.querySelectorAll('.t, .t *').forEach(e => { if (e.closest('.logo')) return; if ([...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) sizes.add(getComputedStyle(e).fontSize); });
      return { boxes, out, sizes: [...sizes] };
    }, id);
    await p.evaluate((id) => document.getElementById(id).classList.add('hide'), id);
    await el.screenshot({ path: 'bg-' + id + '.png' });
    await p.evaluate((id) => document.getElementById(id).classList.remove('hide'), id);
    console.log(id + ' groottes: ' + info.sizes.join(', ') + (info.out.length ? ' | ' + info.out.join('; ') : ' | marges en overlap in orde'));
    fs.writeFileSync('boxes-' + id + '.json', JSON.stringify(info.boxes));
  }
  await b.close();
})();
