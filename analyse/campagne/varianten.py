# Drie composities voor beeld 1 (08:10), met dezelfde foto (analyse 79).
# V1: foto boven, tekst eronder. V2: de foto als geheel, tekst erop. V3: risico: de zin weg, de foto zegt het.
import os, base64
HERE = os.path.dirname(os.path.abspath(__file__))
FOTO = "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(HERE, "foto-1.jpg"), "rb").read()).decode()
CSS = """
:root{--wall:#F1F1EE;--ink:#222321;--soft:#55574F;
--pam:linear-gradient(100deg,#C6C8EA 0%,#D5D9F2 50%,#DCEAE7 100%);
--serif:"Newsreader",Georgia,serif;--sans:"Hanken Grotesk","Helvetica Neue",Arial,sans-serif;--mono:"Courier Prime","Courier New",monospace;
--g:76px;--m:34px;--k:22px}
*{box-sizing:border-box}html,body{margin:0;background:#d9d9d4}
.beeld{width:1080px;height:1350px;background:var(--wall);position:relative;overflow:hidden;margin:0 0 40px}
.tijd,.wie{font-family:var(--mono);font-size:var(--k);color:var(--ink)}
.zin{font-family:var(--sans);font-weight:300;font-size:var(--g);line-height:1.08;letter-spacing:-.01em;color:var(--ink);margin:0}
.vraag{margin:0;font-size:var(--m);line-height:1.3;color:var(--ink)}
.wie{display:block;margin-bottom:8px}
.q{font-family:var(--serif);font-weight:300;padding:0 .1em;background:var(--pam) 0 88%/100% 46% no-repeat}
.regel{font-family:var(--sans);font-weight:300;font-size:var(--k);color:var(--ink)}
.logo{font-family:var(--serif);font-weight:400;font-size:28px;color:var(--ink);background:linear-gradient(90deg,#C6C8EA,#D5D9F2 40%,#CFE3DE 65%,#BFE1D3) 0 92%/100% 40% no-repeat;padding:0 2px}
.foto{position:absolute;left:0;top:0;width:1080px;background-size:cover}
.abs{position:absolute}
.hide .t{visibility:hidden}
/* V1 */
#v1 .foto{height:810px;background-position:center 72%}
/* V2 en V3: de foto vult het hele vlak */
#v2 .foto,#v3 .foto{height:1350px;background-position:center}
"""
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,300..500&family=Courier+Prime&family=Hanken+Grotesk:wght@300;400&display=swap">'
F = f'<div class="foto" style="background-image:url({FOTO})"></div>'
V1 = f'''<section class="beeld" id="v1">{F}
<div class="abs t tijd" style="left:72px;top:858px">08:10</div>
<p class="abs t zin" style="left:72px;top:896px">Ik zie op tegen&nbsp;vandaag.</p>
<p class="abs t vraag" style="left:72px;top:1008px"><span class="wie">Pam</span><span class="q">Waar zie je het meest tegen&nbsp;op?</span></p>
<div class="abs t regel" style="left:72px;bottom:56px">Pam &amp; Sam is er altijd, en eerder.</div>
<div class="abs t logo" style="right:72px;bottom:52px">Pam &amp; Sam</div></section>'''
V2 = f'''<section class="beeld" id="v2">{F}
<div class="abs t tijd" style="left:72px;top:96px">08:10</div>
<p class="abs t zin" style="left:72px;top:136px">Ik zie op tegen&nbsp;vandaag.</p>
<p class="abs t vraag" style="left:72px;top:248px"><span class="wie">Pam</span><span class="q">Waar zie je het meest tegen&nbsp;op?</span></p>
<div class="abs t regel" style="left:72px;top:392px">Pam &amp; Sam is er altijd, en eerder.</div>
<div class="abs t logo" style="right:152px;top:96px">Pam &amp; Sam</div></section>'''
V3 = f'''<section class="beeld" id="v3">{F}
<div class="abs t tijd" style="left:72px;top:96px">08:10</div>
<p class="abs t vraag" style="left:72px;top:536px"><span class="wie">Pam</span><span class="q">Waar zie je het meest tegen&nbsp;op?</span></p>
<div class="abs t regel" style="left:72px;top:632px">Pam &amp; Sam is er altijd, en eerder.</div>
<div class="abs t logo" style="right:152px;top:96px">Pam &amp; Sam</div></section>'''
html = (f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>Varianten beeld 1</title>{FONTS}<style>{CSS}</style></head><body>' + V1 + V2 + V3 + "</body></html>")
open(os.path.join(HERE, "varianten.html"), "w").write(html)
print("ok")
