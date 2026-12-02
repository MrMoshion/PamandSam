// Maakt een presentatie offline: de lettertypes van Google Fonts worden in het bestand gezet.
const { chromium, request } = require('playwright');
const fs = require('fs');
(async () => {
  const [, , src, out] = process.argv;
  let html = fs.readFileSync(src, 'utf8');
  const m = html.match(/<link rel="stylesheet" href="(https:\/\/fonts\.googleapis\.com[^"]+)">/);
  const ctx = await request.newContext({ extraHTTPHeaders: { 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36' } });
  let css = await (await ctx.get(m[1].replace(/&amp;/g, '&'))).text();
  const urls = [...new Set(css.match(/https:\/\/fonts\.gstatic\.com[^)]+/g))];
  for (const u of urls) { const buf = await (await ctx.get(u)).body(); css = css.split(u).join('data:font/woff2;base64,' + buf.toString('base64')); }
  html = html.replace(m[0], '<style>' + css + '</style>').replace('<link rel="preconnect" href="https://fonts.googleapis.com">', '');
  fs.writeFileSync(out, '<!doctype html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">' + html.replace(/^/, '') + '</html>');
  console.log('lettertypes ingesloten:', urls.length, 'bestanden');
  await ctx.dispose();
})();
