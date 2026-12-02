# Campagneschets "Altijd, en eerder": drie momenten van één dag (spoor A en C, analyse 77).
# Formaat 1080 x 1350 (4:5, LinkedIn). Foto loopt af boven (4:3, 1080 x 810), tekst eronder op het raster.
import os, base64
HERE = os.path.dirname(os.path.abspath(__file__))
M = [
    dict(n=1, tijd="08:10", plek="in de trein, op weg naar het werk", zin="Ik zie op tegen vandaag.", wie="Pam", vraag="Waar zie je het meest tegen op?"),
    dict(n=2, tijd="14:30", plek="na een overleg, op de gang", zin="Ik had iets moeten zeggen.", wie="Sam", vraag="Wat had je willen zeggen?"),
    dict(n=3, tijd="21:40", plek="thuis, aan de keukentafel", zin="Ik weet het even niet.", wie="Pam", vraag="Wat weet je wél?"),
]

def foto(n):
    for ext in ("jpg", "jpeg", "png", "webp"):
        p = os.path.join(HERE, f"foto-{n}.{ext}")
        if os.path.exists(p):
            mt = {"png": "image/png", "webp": "image/webp"}.get(ext, "image/jpeg")
            return f'<img src="data:{mt};base64,{base64.b64encode(open(p, "rb").read()).decode()}" alt="">'
    return ""

CSS = """
:root{--wall:#F1F1EE;--ink:#222321;--soft:#55574F;--placeholder:#E4E3DD;
--pam:linear-gradient(100deg,#C6C8EA 0%,#D5D9F2 50%,#DCEAE7 100%);--sam:linear-gradient(100deg,#DCEAE7 0%,#CFE3DE 50%,#BFE1D3 100%);
--serif:"Newsreader",Georgia,serif;--sans:"Hanken Grotesk","Helvetica Neue",Arial,sans-serif;--mono:"Courier Prime","Courier New",monospace;
/* Drie groottes: groot 76, midden 34, klein 22. Marge 72; afstanden in veelvouden van 8. */
--g:76px;--m:34px;--k:22px}
*{box-sizing:border-box}html,body{margin:0;background:#d9d9d4}
.beeld{width:1080px;height:1350px;background:var(--wall);position:relative;overflow:hidden;display:flex;flex-direction:column;margin:0 0 40px}
.foto{height:810px;background:var(--placeholder);position:relative;flex:none}
.foto img{width:100%;height:100%;object-fit:cover;display:block}
.leeg{position:absolute;left:72px;bottom:40px;right:72px;font-family:var(--mono);font-size:var(--k);color:var(--soft);line-height:1.4}
.tekst{flex:1;padding:48px 72px 56px;display:flex;flex-direction:column}
.tijd{font-family:var(--mono);font-size:var(--k);color:var(--ink)}
.zin{font-family:var(--sans);font-weight:300;font-size:var(--g);line-height:1.08;letter-spacing:-.01em;color:var(--ink);margin:16px 0 0}
.vraag{margin:32px 0 0;font-size:var(--m);line-height:1.3;color:var(--ink)}
.vraag .wie{font-family:var(--mono);font-size:var(--k);display:block;margin-bottom:8px}
.vraag .q{padding:0 .1em;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.vraag.pam .q{font-family:var(--serif);font-weight:300;background:var(--pam) 0 88%/100% 46% no-repeat}
.vraag.sam .q{font-family:var(--sans);font-weight:300;background:var(--sam) 0 88%/100% 46% no-repeat}
.voet{margin-top:auto;display:flex;justify-content:space-between;align-items:baseline;font-family:var(--sans);font-weight:300;font-size:var(--k);color:var(--ink)}
.logo{font-family:var(--serif);font-weight:400;font-size:28px;background:linear-gradient(90deg,#C6C8EA,#D5D9F2 40%,#CFE3DE 65%,#BFE1D3) 0 92%/100% 40% no-repeat;padding:0 2px}
"""
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,300..500&family=Courier+Prime&family=Hanken+Grotesk:wght@300;400&display=swap">'

def bind(s):
    a, b = s.rsplit(" ", 1)
    return a + "&nbsp;" + b

def beeld(m):
    f = foto(m["n"]) or f'<div class="leeg">Foto {m["n"]} volgt: {m["plek"]}, {m["tijd"]}.</div>'
    cls = "pam" if m["wie"] == "Pam" else "sam"
    return (f'<section class="beeld" id="b{m["n"]}"><div class="foto">{f}</div><div class="tekst">'
            f'<div class="tijd">{m["tijd"]}</div><p class="zin">{bind(m["zin"])}</p>'
            f'<p class="vraag {cls}"><span class="wie">{m["wie"]}</span><span class="q">{bind(m["vraag"])}</span></p>'
            f'<div class="voet"><span>Pam &amp; Sam is er altijd, en eerder.</span><span class="logo">Pam &amp; Sam</span></div></div></section>')

html = (f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>Campagne Altijd en eerder</title>{FONTS}<style>{CSS}</style></head><body>'
        + "".join(beeld(m) for m in M) + "</body></html>")
open(os.path.join(HERE, "campagne.html"), "w").write(html)
print("ok")
