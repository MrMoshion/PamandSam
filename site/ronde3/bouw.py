# Ronde 3 (analyse 90): grove beeldschets van route A (twee inkten) en B (het midden is van jou).
# Elk bord: vier telefoonschermen. 1 de site, 2 de omgeving als gast, 3 gesprek met Pam, 4 gesprek met Sam.
# Het product blijft gelijk; alleen de vormgeving verandert. Lettergroottes per scherm: 15, 18 en 28 px.

KLEUR = {
    'pam': '#6E5A9E',      # gedempt paars (was #7B59C5)
    'sam': '#38705F',      # gedempt groen (was #2BAB85)
    'pamLicht': '#EEEAF5',
    'samLicht': '#E4EFEA',
    'midden': 'linear-gradient(160deg, #ECE7F5 0%, #E8ECF1 50%, #E2EFE8 100%)',  # het midden is het verloop zelf, mat: lavendel boven, mint onder
    'overdruk': '#1B2B40', # paars x groen vermenigvuldigd: diep inktblauw
    'inkt': '#1A1C1C',
    'grafiet': '#4E5457',
}

KOP = '''<!doctype html><html lang="nl"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,500;1,400&family=DM+Sans:wght@400;500&display=swap" rel="stylesheet">
<style>
:root{--k:15px;--t:18px;--g:28px;}
*{box-sizing:border-box}
body{margin:0;background:#fff;color:#111;font:400 var(--t)/1.5 'DM Sans',sans-serif;hyphens:manual}
.bord{padding:56px 64px 64px}
.bord h1{font:400 var(--g)/1.25 'Lora',serif;margin:0 0 8px}
.bord .uitleg{font-size:var(--k);color:#555;margin:0 0 40px;max-width:900px}
.rij{display:flex;gap:40px;align-items:flex-start}
.kol{width:390px}
.kol .cap{font-size:var(--k);color:#555;margin:16px 0 0}
.tel{width:390px;height:780px;border:1px solid #ddd;border-radius:28px;overflow:hidden;position:relative;display:flex;flex-direction:column}
.bar{display:flex;align-items:center;gap:16px;padding:20px 24px;font-size:var(--k)}
.bar .r{margin-left:auto}
.logo{font:400 var(--t)/1 'Lora',serif;white-space:nowrap}
.in{padding:0 24px}
.oog{font:italic 400 var(--t)/1.4 'Lora',serif;margin:40px 0 12px}
.h{font:400 var(--g)/1.25 'Lora',serif;margin:0 0 28px}
.knop{display:block;width:100%;border:0;border-radius:6px;padding:14px 20px;font:500 var(--t)/1.3 'DM Sans',sans-serif;color:#fff;text-align:center}
.klein{font-size:var(--k);margin:14px 0 0}
.wie{display:block;font-size:var(--k);margin:0 0 2px}
.beurt{margin:0 0 18px}
.zin{margin:0}
.invoer{margin-top:auto;padding:16px 24px 24px}
.veld{border-radius:6px;padding:12px 14px;font-size:var(--t);min-height:56px}
</style></head><body>'''


def amp_a(size='var(--t)'):
    # Het & in overdruk: een paars en een groen &, licht verschoven, vermenigvuldigd.
    return (f'<span style="position:relative;display:inline-block;width:0.8em;height:1em;vertical-align:-0.12em">'
            f'<span style="position:absolute;left:0;top:0;color:{KLEUR["pam"]};mix-blend-mode:multiply">&amp;</span>'
            f'<span style="position:absolute;left:0.07em;top:0.03em;color:{KLEUR["sam"]};mix-blend-mode:multiply">&amp;</span></span>')


def logo_a():
    return f'<span class="logo"><span style="color:{KLEUR["pam"]}">Pam</span> {amp_a()} <span style="color:{KLEUR["sam"]}">Sam</span></span>'


def bord_a():
    k = KLEUR
    streep = lambda c: f'border-left:3px solid {c};padding-left:14px'
    site = f'''<div class="tel" style="background:#fff">
      <div class="bar">{logo_a()}<span class="r">EN</span><span>Inloggen</span></div>
      <div class="in">
        <p class="oog" style="color:{k['grafiet']}">Iedereen worstelt weleens met zichzelf.</p>
        <p class="h">Bespreek het met <span style="color:{k['pam']}">Pam</span>&nbsp;of&nbsp;<span style="color:{k['sam']}">Sam</span>.<br>Jij komt op het antwoord.</p>
        <span class="knop" style="background:{k['overdruk']}">Probeer het gratis</span>
        <p class="klein" style="color:{k['grafiet']}">6 vragen gratis, zonder e&#8209;mailadres.</p>
        <p class="klein" style="color:{k['grafiet']};margin-top:48px;border-top:1px solid #e4e4e4;padding-top:20px">Hoe het werkt</p>
        <p class="zin" style="margin-top:6px">Pam of Sam stelt vragen tot de kern op tafel ligt. Jij komt op het antwoord.</p>
      </div></div>'''
    gast = f'''<div class="tel" style="background:#fff">
      <div class="bar">{logo_a()}<span class="r" style="color:{k['grafiet']}">Gast</span></div>
      <div class="in">
        <p class="klein" style="color:{k['grafiet']};margin-top:24px">Je praat met AI, niet met een mens. Gratis gesprekken bewaren we niet.</p>
        <p class="h" style="margin-top:40px">Met wie wil je praten?</p>
        <div class="beurt" style="{streep(k['pam'])}"><span class="wie" style="color:{k['pam']}">Pam · AI</span><p class="zin">Warm en empathisch. Geeft eerst ruimte aan wat je voelt.</p></div>
        <span class="knop" style="background:{k['pam']};margin-bottom:28px">Praat met Pam</span>
        <div class="beurt" style="{streep(k['sam'])}"><span class="wie" style="color:{k['sam']}">Sam · AI</span><p class="zin">Direct en nuchter. Gaat zonder omweg naar de kern.</p></div>
        <span class="knop" style="background:{k['sam']}">Praat met Sam</span>
      </div></div>'''

    def gesprek(stem, naam, open_, antw, vraag):
        c = k[stem]
        return f'''<div class="tel" style="background:#fff">
      <div class="bar">{logo_a()}<span class="r" style="color:{k['grafiet']}">Vraag 2 van 6</span></div>
      <div class="in" style="margin-top:8px">
        <div class="beurt" style="{streep(c)}"><span class="wie" style="color:{c}">{naam} · AI</span><p class="zin">{open_}</p></div>
        <div class="beurt" style="text-align:right"><span class="wie" style="color:{k['grafiet']}">Jij</span><p class="zin">{antw}</p></div>
        <div class="beurt" style="{streep(c)}"><span class="wie" style="color:{c}">{naam} · AI</span><p class="zin">{vraag}</p></div>
      </div>
      <div class="invoer"><div class="veld" style="border:1px solid #d6d6d6;color:{k['grafiet']}">Schrijf je antwoord</div>
        <div style="display:flex;align-items:center;margin-top:12px;font-size:var(--k)"><span style="color:{k['grafiet']}">Wissel naar {'Sam' if stem=='pam' else 'Pam'}</span>
        <span class="knop" style="background:{c};width:auto;margin-left:auto;padding:10px 20px">Verstuur</span></div></div></div>'''
    pam = gesprek('pam', 'Pam', 'Fijn dat je er bent. Vertel me rustig waar je mee zit.', 'Ik slaap slecht sinds de reorganisatie.', 'Dat klinkt als iets wat al een tijd meegaat. Wat voel je, nu je het zo opschrijft?')
    sam = gesprek('sam', 'Sam', 'Ik ben Sam. Waar wil je mee beginnen?', 'Ik slaap slecht sinds de reorganisatie.', 'Helder. Wat is het probleem precies, in één zin?')
    return render('A · Twee inkten',
        'Paars is Pam, groen is Sam. Kleur staat alleen waar iemand praat: een dunne streep, zoals een duimindex. De tekst zelf blijft donker. Het &amp; staat in overdruk van de twee; daaruit komt het diepe inktblauw van de enige knop op de site. Het product blijft gelijk.',
        [(site, 'De site: wit papier, één knop in de overdruk.'), (gast, 'De omgeving als gast: eerst de zin over AI, dan kies je een inkt.'),
         (pam, 'Gesprek met Pam: haar streep, haar knop.'), (sam, 'Gesprek met Sam: zijn streep, zijn knop.')])


def bord_b():
    k = KLEUR
    def logo(c1=k['grafiet'], c2=k['grafiet'], amp=k['grafiet']):
        return f'<span class="logo"><span style="color:{c1}">Pam</span> <span style="color:{amp}">&amp;</span> <span style="color:{c2}">Sam</span></span>'
    site = f'''<div class="tel" style="background:{k['midden']}">
      <div class="bar">{logo()}<span class="r">EN</span><span>Inloggen</span></div>
      <div class="in">
        <p class="oog" style="color:{k['grafiet']}">Iedereen worstelt weleens met zichzelf.</p>
        <p class="h">Bespreek het met Pam&nbsp;of&nbsp;Sam.<br>Jij komt op het antwoord.</p>
        <span class="knop" style="background:{k['inkt']}">Probeer het gratis</span>
        <p class="klein" style="color:{k['grafiet']}">6 vragen gratis, zonder e&#8209;mailadres.</p>
        <div style="display:flex;gap:12px;margin-top:48px">
          <div style="flex:1;background:{k['pamLicht']};padding:16px;border-radius:6px"><span class="wie" style="color:{k['pam']}">Pam</span><p class="zin" style="font-size:var(--k)">Warm en empathisch</p></div>
          <div style="flex:1;background:{k['samLicht']};padding:16px;border-radius:6px"><span class="wie" style="color:{k['sam']}">Sam</span><p class="zin" style="font-size:var(--k)">Direct en nuchter</p></div>
        </div>
      </div></div>'''
    gast = f'''<div class="tel" style="background:{k['midden']}">
      <div class="bar">{logo()}<span class="r" style="color:{k['grafiet']}">Gast</span></div>
      <div class="in">
        <p class="klein" style="color:{k['grafiet']};margin-top:24px">Je praat met AI, niet met een mens. Gratis gesprekken bewaren we niet.</p>
        <p class="h" style="margin-top:40px">Met wie wil je praten?</p>
        <span class="knop" style="background:{k['pam']};margin-bottom:12px">Praat met Pam</span>
        <span class="knop" style="background:{k['sam']}">Praat met Sam</span>
        <p class="klein" style="color:{k['grafiet']}">Pam is warm en empathisch, Sam direct en nuchter. Je kunt altijd wisselen.</p>
      </div></div>'''

    def gesprek(stem, naam, open_, antw, vraag):
        c, licht = k[stem], k[stem + 'Licht']
        lg = logo(c, c, c)
        return f'''<div class="tel" style="background:{licht}">
      <div class="bar">{lg}<span class="r" style="color:{k['grafiet']}">Vraag 2 van 6</span></div>
      <div class="in" style="margin-top:8px">
        <div class="beurt"><span class="wie" style="color:{c}">{naam} · AI</span><p class="zin">{open_}</p></div>
        <div class="beurt" style="background:#fff;border-radius:6px;padding:12px 14px;margin-left:40px"><span class="wie" style="color:{k['grafiet']}">Jij</span><p class="zin">{antw}</p></div>
        <div class="beurt"><span class="wie" style="color:{c}">{naam} · AI</span><p class="zin">{vraag}</p></div>
      </div>
      <div class="invoer"><div class="veld" style="background:#fff;color:{k['grafiet']}">Schrijf je antwoord</div>
        <div style="display:flex;align-items:center;margin-top:12px;font-size:var(--k)"><span style="color:{k['grafiet']}">Wissel naar {'Sam' if stem=='pam' else 'Pam'}</span>
        <span class="knop" style="background:{c};width:auto;margin-left:auto;padding:10px 20px">Verstuur</span></div></div></div>'''
    pam = gesprek('pam', 'Pam', 'Fijn dat je er bent. Vertel me rustig waar je mee zit.', 'Ik slaap slecht sinds de reorganisatie.', 'Dat klinkt als iets wat al een tijd meegaat. Wat voel je, nu je het zo opschrijft?')
    sam = gesprek('sam', 'Sam', 'Ik ben Sam. Waar wil je mee beginnen?', 'Ik slaap slecht sinds de reorganisatie.', 'Helder. Wat is het probleem precies, in één zin?')
    return render('B · Het midden is van jou',
        'De site en het begin van de omgeving staan in het midden: een mat, zacht verloop van lavendel naar mint, met beide kleuren zichtbaar (één gemengde tint werd grijs). Daar sta jij. Kies je Pam, dan schuift de kamer één keer langzaam naar haar lavendel; kies je Sam, naar zijn mint. Het logo is neutraal tot je kiest en kleurt dan mee. Het product blijft gelijk.',
        [(site, 'De site: het verloop, één knop.'), (gast, 'De omgeving als gast: nog in het midden, je kiest een&nbsp;kant.'),
         (pam, 'Gesprek met Pam: de kamer is naar lavendel geschoven.'), (sam, 'Gesprek met Sam: de kamer is naar mint geschoven.')])


def render(titel, uitleg, schermen):
    kol = ''.join(f'<div class="kol">{s}<p class="cap">{c}</p></div>' for s, c in schermen)
    return f'{KOP}<div class="bord"><h1>{titel}</h1><p class="uitleg">{uitleg}</p><div class="rij">{kol}</div></div></body></html>'


if __name__ == '__main__':
    import os
    d = os.path.dirname(os.path.abspath(__file__))
    open(os.path.join(d, 'a-twee-inkten.html'), 'w').write(bord_a())
    open(os.path.join(d, 'b-het-midden.html'), 'w').write(bord_b())
    print('klaar')
