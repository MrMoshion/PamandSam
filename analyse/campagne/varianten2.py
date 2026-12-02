# Vijf composities voor beeld 1 (08:10) die echt van elkaar verschillen (analyse 79, tweede ronde).
# V4 boekplaat (uitgeverij), V5 ondertitel (film), V6 affiche (typografie), V7 dienstregeling (spoor), V8 kleurveld (schilderkunst).
import os, base64
HERE = os.path.dirname(os.path.abspath(__file__))
FOTO = "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(HERE, "foto-1.jpg"), "rb").read()).decode()
CSS = """
:root{--wall:#F1F1EE;--ink:#222321;--soft:#55574F;--paper:#F7F7F4;
--pam:linear-gradient(100deg,#C6C8EA 0%,#D5D9F2 50%,#DCEAE7 100%);
--serif:"Newsreader",Georgia,serif;--sans:"Hanken Grotesk","Helvetica Neue",Arial,sans-serif;--mono:"Courier Prime","Courier New",monospace}
*{box-sizing:border-box}html,body{margin:0;background:#d9d9d4}
.beeld{width:1080px;height:1350px;background:var(--wall);position:relative;overflow:hidden;margin:0 0 40px}
.abs{position:absolute;margin:0}
.foto{position:absolute;background-size:cover;background-repeat:no-repeat}
.mono{font-family:var(--mono)}.sans{font-family:var(--sans);font-weight:300}.serif{font-family:var(--serif);font-weight:300}
.q{padding:0 .1em;background:var(--pam) 0 88%/100% 46% no-repeat;color:var(--ink)}
.logo{font-family:var(--serif);font-weight:400;background:linear-gradient(90deg,#C6C8EA,#D5D9F2 40%,#CFE3DE 65%,#BFE1D3) 0 92%/100% 40% no-repeat;padding:0 2px}
.ink{color:var(--ink)}.licht{color:var(--paper)}
.hide .t{visibility:hidden}
"""
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,300..500&family=Courier+Prime&family=Hanken+Grotesk:wght@300;400&display=swap">'
def foto(style): return f'<div class="foto" style="background-image:url({FOTO});{style}"></div>'

# V4 boekplaat: de foto als plaat in een boek, met ruime marge; tekst als op de linkerpagina. Groottes 64 / 30 / 20.
V4 = f'''<section class="beeld" id="v4">{foto("left:432px;top:96px;width:576px;height:720px;background-position:center")}
<div class="abs t mono ink" style="left:72px;top:96px;font-size:20px">08:10</div>
<p class="abs t sans ink" style="left:72px;top:880px;width:860px;font-size:64px;line-height:1.08">Ik zie op tegen&nbsp;vandaag.</p>
<p class="abs t ink" style="left:72px;top:1000px;font-size:30px;line-height:1.3"><span class="mono" style="font-size:20px;display:block;margin-bottom:8px">Pam</span><span class="q serif">Waar zie je het meest tegen&nbsp;op?</span></p>
<div class="abs t sans ink" style="left:72px;bottom:64px;font-size:20px">Pam &amp; Sam is er altijd, en eerder.</div>
<div class="abs t logo ink" style="right:72px;bottom:60px;font-size:26px">Pam &amp; Sam</div></section>'''

# V5 ondertitel: de foto vult alles; de zin staat als ondertitel onderin, zoals in een film. Gecentreerd, omdat ondertitels dat zijn. Groottes 40 / 28 / 24: allemaal grote tekst, omdat lichte letters op een foto ruimte nodig hebben.
V5 = f'''<section class="beeld" id="v5">{foto("left:0;top:0;width:1080px;height:1350px;background-position:center")}
<div class="abs t mono ink" style="left:72px;top:72px;font-size:24px">08:10</div>
<div class="abs t logo ink" style="right:152px;top:68px;font-size:24px">Pam &amp; Sam</div>
<p class="abs t sans licht" style="left:72px;width:936px;top:1112px;text-align:center;font-size:40px;line-height:1.2">Ik zie op tegen&nbsp;vandaag.</p>
<p class="abs t sans licht" style="left:72px;width:936px;top:1180px;text-align:center;font-size:28px">Pam: Waar zie je het meest tegen&nbsp;op?</p>
<p class="abs t sans licht" style="left:72px;width:936px;top:1236px;text-align:center;font-size:24px">Pam &amp; Sam is er altijd, en eerder.</p></section>'''

# V6 affiche: de zin is het beeld, over drie regels, als een Zwitsers affiche. De foto als smalle strook onderaan. Groottes 150 / 34 / 22.
V6 = f'''<section class="beeld" id="v6">{foto("left:0;top:1000px;width:1080px;height:350px;background-position:center 80%")}
<div class="abs t mono ink" style="left:72px;top:72px;font-size:22px">08:10</div>
<p class="abs t sans ink" style="left:64px;top:128px;font-size:150px;line-height:.98;letter-spacing:-.02em">Ik zie<br>op tegen<br>vandaag.</p>
<p class="abs t ink" style="left:72px;top:640px;font-size:34px;line-height:1.3"><span class="mono" style="font-size:22px;display:block;margin-bottom:8px">Pam</span><span class="q serif">Waar zie je het meest tegen&nbsp;op?</span></p>
<div class="abs t sans ink" style="left:72px;top:920px;font-size:22px">Pam &amp; Sam is er altijd, en eerder.</div>
<div class="abs t logo ink" style="right:72px;top:916px;font-size:28px">Pam &amp; Sam</div></section>'''

# V7 dienstregeling: geleend van het spoor. De dag als een vertrekbord in Courier; 08:10 is de rij die nu speelt. Groottes 34 / 22 (de foto draagt de rest).
V7 = f'''<section class="beeld" id="v7">{foto("left:0;top:0;width:1080px;height:1350px;background-position:center")}
<div class="abs t mono ink" style="left:72px;top:96px;font-size:22px;line-height:2.2;width:800px">
<div style="display:grid;grid-template-columns:120px 1fr"><span>08:10</span><span style="font-size:34px;line-height:1.5">Ik zie op tegen&nbsp;vandaag.</span></div>
<div style="display:grid;grid-template-columns:120px 1fr"><span></span><span><span class="q serif" style="font-size:34px">Waar zie je het meest tegen&nbsp;op?</span> <span style="color:var(--soft)">Pam</span></span></div>
<div style="display:grid;grid-template-columns:120px 1fr;color:var(--soft)"><span>14:30</span><span>&nbsp;</span></div>
<div style="display:grid;grid-template-columns:120px 1fr;color:var(--soft)"><span>21:40</span><span>&nbsp;</span></div></div>
<div class="abs t sans ink" style="left:72px;top:520px;font-size:22px">Pam &amp; Sam is er altijd, en eerder.</div>
<div class="abs t logo ink" style="right:152px;top:516px;font-size:28px">Pam &amp; Sam</div></section>'''

# V8 kleurveld: alleen de mist uit de foto, als een schilderij van kleurvelden. De zin klein, ver weg, op de horizon. Groottes 34 / 22.
V8 = f'''<section class="beeld" id="v8">{foto("left:0;top:0;width:1080px;height:1350px;background-size:260%;background-position:12% 34%")}
<p class="abs t sans ink" style="left:72px;top:640px;font-size:34px">Ik zie op tegen&nbsp;vandaag.</p>
<p class="abs t ink" style="left:72px;top:700px;font-size:34px"><span class="q serif">Waar zie je het meest tegen&nbsp;op?</span></p>
<div class="abs t mono ink" style="left:72px;top:72px;font-size:22px">08:10</div>
<div class="abs t sans ink" style="left:72px;top:1240px;font-size:22px">Pam &amp; Sam is er altijd, en eerder.</div>
<div class="abs t logo ink" style="right:72px;top:1236px;font-size:28px">Pam &amp; Sam</div></section>'''
html = (f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>Varianten beeld 1, ronde 2</title>{FONTS}<style>{CSS}</style></head><body>' + V4 + V5 + V6 + V7 + V8 + "</body></html>")
open(os.path.join(HERE, "varianten2.html"), "w").write(html)
print("ok")
