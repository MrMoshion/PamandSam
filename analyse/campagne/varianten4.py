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

def beeld(id, vel, invoer, y0=224, slogan=1096, X=144, logoX=None, logoY=96):
    # Eén linkerlijn (X) voor alles: logo, tijd, gesprek en slogan. Afstanden in stappen van 8.
    # Label 20 op regel 24, tekst 34 op regel 44. Label naar tekst 8, tussen beurten 48, na de tijd 48.
    logoX = X if logoX is None else logoX
    h = []
    lab = 'font-size:20px;line-height:24px'
    txt = 'font-size:34px;line-height:44px'
    y = y0
    h.append(f'<div class="abs t mono ink" style="left:{X}px;top:{y}px;{lab}">08:10</div>'); y += 24 + 48
    h.append(f'<div class="abs t mono ink" style="left:{X}px;top:{y}px;{lab}">(01) Jij</div>'); y += 24 + 8
    h.append(f'<p class="abs t sans ink" style="left:{X}px;top:{y}px;{txt}">Ik zie op tegen&nbsp;vandaag.</p>'); y += 44 + 48
    h.append(f'<div class="abs t mono ink" style="left:{X}px;top:{y}px;{lab}"><span style="background:var(--pambtn);box-shadow:-6px 0 0 var(--pambtn),6px 0 0 var(--pambtn)">(02) Pam</span></div>'); y += 24 + 8
    h.append(f'<p class="abs t serif" style="left:{X}px;top:{y}px;width:656px;{txt};color:var(--soft)">Waar zie je het meest tegen&nbsp;op?</p>'); y += 44 + 48
    if invoer:
        h.append(f'<div class="abs t sans" style="left:{X}px;top:{y}px;width:656px;{txt};color:#6E7069;border-bottom:1px solid var(--ink);padding-bottom:16px">Schrijf hier<span style="display:inline-block;width:2px;height:34px;background:#8E92D6;vertical-align:-6px;margin-left:4px;box-shadow:0 0 10px #8E92D6"></span></div>'); y += 44 + 16 + 48
        h.append(f'<div class="abs t mono ink" style="left:{X + 656}px;top:{y}px;transform:translateX(-100%);{lab};background:var(--pambtn);padding:14px 24px">Verstuur</div>'); y += 52 + 48
    # Het vel: 48 rondom het gesprek, de linkerkant van de tekst blijft op X.
    if vel:
        h.insert(0, f'<div class="abs" style="left:{X - 48}px;top:{y0 - 48}px;width:{656 + 96}px;height:{y - 48 - y0 + 96}px;background:rgba(247,247,244,.88);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)"></div>')
    h.append(f'<div class="abs t logo ink" style="left:{logoX}px;top:{logoY}px;font-size:28px;padding:0">Pam &amp; Sam</div>')
    h.append(f'<p class="abs t sans licht" style="left:{X}px;top:{slogan}px;font-size:40px;line-height:48px">Pam &amp; Sam is er altijd, en eerder.</p>')
    return f'<section class="beeld" id="{id}">' + "".join(h) + '</section>'

# V9b, op verzoek van Edu: het gesprek 48 lager, de slogan 48 hoger.
html = (f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>Varianten beeld 1, ronde 4</title>{FONTS}<style>{CSS}</style></head><body>'
        + beeld("v9", True, True) + beeld("v9a", False, True) + beeld("v9b", False, False, y0=272, slogan=1048) + "</body></html>")
open(os.path.join(HERE, "varianten4.html"), "w").write(html)
print("ok")
