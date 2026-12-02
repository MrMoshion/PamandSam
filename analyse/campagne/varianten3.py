# Variaties op V5 (ondertitel), met en zonder huisstijl, en een beeld met het gesprek centraal (analyse 79, derde ronde).
import os, base64
HERE = os.path.dirname(os.path.abspath(__file__))
FOTO = "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(HERE, "foto-1.jpg"), "rb").read()).decode()
CSS = """
:root{--wall:#F1F1EE;--ink:#222321;--soft:#55574F;--paper:#F7F7F4;--film:#111110;
--pam:linear-gradient(100deg,#C6C8EA 0%,#D5D9F2 50%,#DCEAE7 100%);--pambtn:#C9CBEB;
--serif:"Newsreader",Georgia,serif;--sans:"Hanken Grotesk","Helvetica Neue",Arial,sans-serif;--mono:"Courier Prime","Courier New",monospace;--neutraal:"Arimo",Arial,sans-serif}
*{box-sizing:border-box}html,body{margin:0;background:#d9d9d4}
.beeld{width:1080px;height:1350px;background:var(--wall);position:relative;overflow:hidden;margin:0 0 40px}
.abs{position:absolute;margin:0}
.foto{position:absolute;background-size:cover;background-repeat:no-repeat}
.mono{font-family:var(--mono)}.sans{font-family:var(--sans);font-weight:300}.serif{font-family:var(--serif);font-weight:300}
.logo{font-family:var(--serif);font-weight:400;background:linear-gradient(90deg,#C6C8EA,#D5D9F2 40%,#CFE3DE 65%,#BFE1D3) 0 92%/100% 40% no-repeat;padding:0 2px}
.ink{color:var(--ink)}.licht{color:var(--paper)}
.mid{left:72px;width:936px;text-align:center}
.hide .t{visibility:hidden}
"""
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,300..500;1,6..72,300&family=Courier+Prime&family=Hanken+Grotesk:wght@300;400&family=Arimo:ital@0;1&display=swap">'
def foto(style): return f'<div class="foto" style="background-image:url({FOTO});{style}"></div>'
VOL = "left:0;top:0;width:1080px;height:1350px;background-position:center"

# V5a, met huisstijl. Pams stem als vlak: jouw zin is een gewone ondertitel, haar vraag staat op haar verloop, zoals een ondertitel met een balk. Groottes 40 / 28 / 24.
V5a = f'''<section class="beeld" id="v5a">{foto(VOL)}
<div class="abs t mono ink" style="left:72px;top:72px;font-size:24px">08:10</div>
<div class="abs t logo ink" style="right:152px;top:68px;font-size:28px">Pam &amp; Sam</div>
<p class="abs t sans licht mid" style="top:1080px;font-size:40px;line-height:1.2">Ik zie op tegen&nbsp;vandaag.</p>
<p class="abs t mid" style="top:1152px;font-size:28px;line-height:1.3"><span class="vlak serif ink" style="background:var(--pam);padding:4px 14px">Waar zie je het meest tegen&nbsp;op?</span></p>
<p class="abs t sans licht mid" style="top:1240px;font-size:24px">Pam &amp; Sam is er altijd, en eerder.</p></section>'''

# V5b, met huisstijl. Dialoog: twee regels met een streepje, zoals ondertitels twee sprekers tonen. Pams regel in haar letter, met haar verloop als dunne streep eronder. Groottes 36 / 24 (de foto draagt de rest).
V5b = f'''<section class="beeld" id="v5b">{foto(VOL)}
<div class="abs t mono ink" style="left:72px;top:72px;font-size:24px">08:10</div>
<div class="abs t logo ink" style="right:152px;top:68px;font-size:28px">Pam &amp; Sam</div>
<p class="abs t licht" style="left:240px;top:1060px;font-size:36px;line-height:1.25"><span class="sans">– Ik zie op tegen&nbsp;vandaag.</span></p>
<p class="abs t licht" style="left:240px;top:1116px;font-size:36px;line-height:1.25"><span class="serif" style="padding-bottom:6px;background:linear-gradient(90deg,#C6C8EA,#DCEAE7) 0 100%/100% 5px no-repeat">– Waar zie je het meest tegen&nbsp;op?</span></p>
<p class="abs t sans licht mid" style="top:1240px;font-size:24px">Pam &amp; Sam is er altijd, en eerder.</p></section>'''

# V5c, zonder huisstijl. Breedbeeld: zwarte balken zoals in de bioscoop, de ondertitel in de balk. Alles wit, geen markering, geen eigen letters. Groottes 36 / 26 / 22.
V5c = f'''<section class="beeld" id="v5c" style="background:var(--film)">{foto("left:0;top:190px;width:1080px;height:760px;background-position:center 40%")}
<div class="abs t licht" style="left:72px;top:96px;font-family:var(--neutraal);font-size:22px;letter-spacing:.08em">08:10</div>
<div class="abs t licht" style="right:72px;top:96px;font-family:var(--neutraal);font-size:22px;letter-spacing:.08em">PAM &amp; SAM</div>
<p class="abs t licht mid" style="top:1010px;font-family:var(--neutraal);font-size:36px;line-height:1.3"><i>Ik zie op tegen&nbsp;vandaag.</i></p>
<p class="abs t licht mid" style="top:1072px;font-family:var(--neutraal);font-size:36px;line-height:1.3">Waar zie je het meest tegen&nbsp;op?</p>
<p class="abs t licht mid" style="top:1210px;font-family:var(--neutraal);font-size:26px">Pam &amp; Sam is er altijd, en eerder.</p></section>'''

# V5d, zonder huisstijl. Twee shots: het eerste beeld is de gedachte, het tweede (dichterbij) de vraag. Cursief voor de gedachte: in ondertiteling betekent cursief een stem die niet hardop klinkt. Groottes 34 / 22.
V5d = f'''<section class="beeld" id="v5d" style="background:var(--film)">{foto("left:0;top:0;width:1080px;height:540px;background-size:1080px auto;background-position:center 30%")}
{foto("left:0;top:624px;width:1080px;height:540px;background-size:180%;background-position:70% 60%")}
<p class="abs t licht mid" style="top:556px;font-family:var(--neutraal);font-size:34px"><i>Ik zie op tegen&nbsp;vandaag.</i></p>
<p class="abs t licht mid" style="top:1180px;font-family:var(--neutraal);font-size:34px">Waar zie je het meest tegen&nbsp;op?</p>
<div class="abs t licht" style="left:72px;top:1256px;font-family:var(--neutraal);font-size:22px">Pam &amp; Sam is er altijd, en eerder.</div>
<div class="abs t licht" style="right:72px;top:1256px;font-family:var(--neutraal);font-size:22px;letter-spacing:.08em">PAM &amp; SAM</div></section>'''

# V9, met huisstijl. Het gesprek centraal: het register van de site op een licht vel over de foto. De slogan groot onderaan. Groottes 34 / 20, en 40 voor de slogan.
V9 = f'''<section class="beeld" id="v9">{foto(VOL)}
<div class="abs t mono ink" style="left:72px;top:72px;font-size:20px">08:10</div>
<div class="abs t logo ink" style="right:152px;top:66px;font-size:28px">Pam &amp; Sam</div>
<div class="abs" style="left:150px;top:300px;width:780px;height:640px;background:rgba(247,247,244,.88);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)"></div>
<div class="abs t mono ink" style="left:214px;top:364px;font-size:20px">(01) Jij</div>
<p class="abs t sans ink" style="left:214px;top:400px;font-size:34px;line-height:1.3">Ik zie op tegen&nbsp;vandaag.</p>
<div class="abs t mono ink" style="left:214px;top:500px;font-size:20px"><span style="background:var(--pambtn);padding:1px 6px;margin-left:-6px">(02) Pam</span></div>
<p class="abs t serif" style="left:214px;top:536px;width:652px;font-size:34px;line-height:1.3;color:var(--soft)">Waar zie je het meest tegen&nbsp;op?</p>
<div class="abs t sans" style="left:214px;top:680px;width:652px;font-size:34px;color:#6E7069;border-bottom:1px solid var(--ink);padding-bottom:14px">Schrijf hier<span style="display:inline-block;width:2px;height:34px;background:#8E92D6;vertical-align:-6px;margin-left:4px;box-shadow:0 0 10px #8E92D6"></span></div>
<div class="abs t mono ink" style="right:214px;top:810px;font-size:20px;background:var(--pambtn);padding:14px 24px">Verstuur</div>
<p class="abs t sans licht mid" style="top:1188px;font-size:40px;line-height:1.2">Pam &amp; Sam is er altijd, en eerder.</p></section>'''

html = (f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>Varianten beeld 1, ronde 3</title>{FONTS}<style>{CSS}</style></head><body>' + V5a + V5b + V5c + V5d + V9 + "</body></html>")
open(os.path.join(HERE, "varianten3.html"), "w").write(html)
print("ok")
