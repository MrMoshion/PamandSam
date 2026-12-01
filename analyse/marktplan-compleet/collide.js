// Vindt tekst die over tekst valt, en lijnen of vormen die door tekst lopen.
const { chromium } = require('playwright');
(async () => {
  const [, , f, kind] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: kind === 'deck' ? { width: 1280, height: 764 } : { width: 900, height: 1200 } });
  await p.goto('file://' + process.cwd() + '/' + f);
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(500);
  const units = kind === 'deck' ? '.slide' : '.page';
  const n = await p.$$eval(units, s => s.length);
  const problems = [];
  for (let k = 0; k < n; k++) {
    if (kind === 'deck') {
      await p.evaluate(i => { const d = document.querySelector('.deck'); d.style.scrollBehavior = 'auto'; d.scrollLeft = i * d.clientWidth; }, k);
      await p.waitForTimeout(60);
    }
    const res = await p.evaluate(([sel, k]) => {
      const unit = document.querySelectorAll(sel)[k];
      const out = [];
      const inflate = (r, d) => ({ l: r.left - d, t: r.top - d, r: r.right + d, b: r.bottom + d });
      const hit = (a, c) => a.l < c.r && a.r > c.l && a.t < c.b && a.b > c.t;
      // 1. SVG: tekst tegen tekst, en lijnen/vormen door tekst
      unit.querySelectorAll('svg.ill').forEach((svg, si) => {
        const texts = [...svg.querySelectorAll('text')].filter(t => t.textContent.trim());
        const boxes = texts.map(t => ({ t: t.textContent.trim(), r: inflate(t.getBoundingClientRect(), 1.5) }));
        for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++)
          if (hit(boxes[i].r, boxes[j].r)) out.push(`svg${si}: tekst "${boxes[i].t}" overlapt "${boxes[j].t}"`);
        const ctm = svg.getScreenCTM();
        const pt = svg.createSVGPoint();
        const shapes = [...svg.querySelectorAll('path, line, circle, rect')].filter(e => !e.closest('defs'));
        shapes.forEach(el => {
          const pts = [];
          const sw = parseFloat(el.getAttribute('stroke-width') || '0');
          const hasStroke = el.getAttribute('stroke') && el.getAttribute('stroke') !== 'none';
          const hasFill = el.getAttribute('fill') && el.getAttribute('fill') !== 'none' && el.tagName !== 'path';
          if (el.tagName === 'path' || el.tagName === 'line' || el.tagName === 'circle' || el.tagName === 'rect') {
            const L = el.getTotalLength ? el.getTotalLength() : 0;
            for (let s = 0; s <= L; s += 1.5) { const q = el.getPointAtLength(s); pts.push([q.x, q.y]); }
          }
          if (hasFill) { const bb = el.getBBox(); for (let x = bb.x; x <= bb.x + bb.width; x += 2) for (let y = bb.y; y <= bb.y + bb.height; y += 2) pts.push([x, y]); }
          if (!hasStroke && !hasFill) return;
          const pad = Math.max(1, sw / 2);
          for (const [x, y] of pts) {
            pt.x = x; pt.y = y; const s = pt.matrixTransform(ctm);
            for (const bx of boxes) {
              if (s.x > bx.r.l - pad && s.x < bx.r.r + pad && s.y > bx.r.t - pad && s.y < bx.r.b + pad) {
                const id = `svg${si}: ${el.tagName} raakt tekst "${bx.t}"`;
                if (!out.includes(id)) out.push(id);
              }
            }
          }
        });
      });
      // 2. HTML: tekstregels die elkaar overlappen
      const rects = [];
      const walker = document.createTreeWalker(unit, NodeFilter.SHOW_TEXT);
      let node;
      while ((node = walker.nextNode())) {
        if (!node.textContent.trim() || node.parentElement.closest('svg')) continue;
        const r = document.createRange(); r.selectNodeContents(node);
        [...r.getClientRects()].forEach(c => { if (c.width > 1 && c.height > 1) rects.push({ t: node.textContent.trim().slice(0, 30), r: inflate(c, -1) }); });
      }
      for (let i = 0; i < rects.length; i++) for (let j = i + 1; j < rects.length; j++)
        if (hit(rects[i].r, rects[j].r)) out.push(`tekst "${rects[i].t}" overlapt "${rects[j].t}"`);
      // 3. HTML-tekst die over een beeld valt
      unit.querySelectorAll('svg.ill, .fig img').forEach((im, ii) => {
        const ir = inflate(im.getBoundingClientRect(), -2);
        rects.forEach(x => { if (!im.contains(document.elementFromPoint((x.r.l + x.r.r) / 2, (x.r.t + x.r.b) / 2)) && hit(x.r, ir)) out.push(`tekst "${x.t}" valt over beeld ${ii}`); });
      });
      return out;
    }, [units, k]);
    res.forEach(r => problems.push(`${kind} ${k + 1}: ${r}`));
  }
  console.log(problems.length ? problems.join('\n') : 'geen botsingen');
  await b.close();
})();
