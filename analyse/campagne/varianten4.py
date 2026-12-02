# Variaties op V9 (het gesprek centraal), analyse 79, vierde ronde.
# Bij alle drie staat de tijd in het gesprek, en de slogan staat iets hoger.
# V9: met vel en invoer. V9a: zonder vel, met invoer. V9b: zonder vel, zonder invoer.
import os, base64
HERE = os.path.dirname(os.path.abspath(__file__))
FOTO = "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(HERE, "foto-1.jpg"), "rb").read()).decode()
CSS = """
:root{--ink:#222321;--soft:#55574F;--paper:#F7F7F4;--pambtn:#C9CBEB;
--serif:"Newsreader",Georgia,serif;--sans:"Hanken Grotesk","Helvetica Neue",Arial,sans-serif;--mono:"Courier Prime","Courier New",monospace}
*{box-sizing:border-box}html,body{margin:0;background:#d9d9d4}
.beeld{width:1080px;height:1350px;position:relative;overflow:hidden;margin:0 0 40px;background-image:url(__FOTO__);background-size:cover;background-position:center}
.abs{position:absolute;margin:0}
.mono{font-family:var(--mono)}.sans{font-family:var(--sans);font-weight:300}.serif{font-family:var(--serif);font-weight:300}
.logo{font-family:var(--serif);font-weight:400;background:linear-gradient(90deg,#C6C8EA,#D5D9F2 40%,#CFE3DE 65%,#BFE1D3) 0 92%/100% 40% no-repeat;padding:0 2px}
.ink{color:var(--ink)}.licht{color:var(--paper)}
.mid{left:72px;width:936px;text-align:center}
.hide .t{visibility:hidden}
""".replace("__FOTO__", FOTO)
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,300..500&family=Courier+Prime&family=Hanken+Grotesk:wght@300;400&display=swap">'

def beeld(id, vel, invoer):
    # Het gesprek begint op y0. Met invoer is het blok hoger, dus het begint wat eerder.
    y0 = 300 if invoer else 380
    L = 214
    h = []
    if vel:
        hoogte = 600 if invoer else 410
        h.append(f'<div class="abs" style="left:150px;top:{y0 - 64}px;width:780px;height:{hoogte}px;background:rgba(247,247,244,.88);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)"></div>')
    h.append(f'<div class="abs t mono ink" style="left:{L}px;top:{y0}px;font-size:20px">08:10</div>')
    h.append(f'<div class="abs t mono ink" style="left:{L}px;top:{y0 + 56}px;font-size:20px">(01) Jij</div>')
    h.append(f'<p class="abs t sans ink" style="left:{L}px;top:{y0 + 92}px;font-size:34px;line-height:1.3">Ik zie op tegen&nbsp;vandaag.</p>')
    h.append(f'<div class="abs t mono ink" style="left:{L}px;top:{y0 + 192}px;font-size:20px"><span style="background:var(--pambtn);padding:1px 6px;margin-left:-6px">(02) Pam</span></div>')
    h.append(f'<p class="abs t serif" style="left:{L}px;top:{y0 + 228}px;width:652px;font-size:34px;line-height:1.3;color:var(--soft)">Waar zie je het meest tegen&nbsp;op?</p>')
    if invoer:
        h.append(f'<div class="abs t sans" style="left:{L}px;top:{y0 + 352}px;width:652px;font-size:34px;color:#6E7069;border-bottom:1px solid var(--ink);padding-bottom:14px">Schrijf hier<span style="display:inline-block;width:2px;height:34px;background:#8E92D6;vertical-align:-6px;margin-left:4px;box-shadow:0 0 10px #8E92D6"></span></div>')
        h.append(f'<div class="abs t mono ink" style="right:{L}px;top:{y0 + 452}px;font-size:20px;background:var(--pambtn);padding:14px 24px">Verstuur</div>')
    h.append('<div class="abs t logo ink" style="right:152px;top:66px;font-size:28px">Pam &amp; Sam</div>')
    h.append('<p class="abs t sans licht mid" style="top:1100px;font-size:40px;line-height:1.2">Pam &amp; Sam is er altijd, en eerder.</p>')
    return f'<section class="beeld" id="{id}">' + "".join(h) + '</section>'

html = (f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>Varianten beeld 1, ronde 4</title>{FONTS}<style>{CSS}</style></head><body>'
        + beeld("v9", True, True) + beeld("v9a", False, True) + beeld("v9b", False, False) + "</body></html>")
open(os.path.join(HERE, "varianten4.html"), "w").write(html)
print("ok")
