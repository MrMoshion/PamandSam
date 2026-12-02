from base import ic
import ill, ill2
from img import IMG
from figs import fig
def rows(items):  # (nr, icoon, titel, tekst, rechts)
    return '<div class="rows">'+"".join(f'<div class="row"><span class="n">{n}</span>{ic(i) if i else "<span></span>"}<div><h3>{t}</h3>{f"<p>{x}</p>" if x else ""}</div><span class="w">{w}</span></div>' for n,i,t,x,w in items)+'</div>'
def table(head, body, cols=None, cls="t"):
    cg="".join(f'<col style="width:{c}">' for c in cols) if cols else ""
    return f'<table class="{cls}"><colgroup>'+cg+'</colgroup><thead><tr>'+"".join(f"<th>{h}</th>" for h in head)+'</tr></thead><tbody>'+"".join("<tr>"+"".join(f"<td>{c}</td>" for c in r)+"</tr>" for r in body)+'</tbody></table>'
def ul(items): return "<ul>"+"".join(f"<li>{i}</li>" for i in items)+"</ul>"
H=lambda s:f'<span class="hl">{s}</span>'
NUM='style="text-align:right;font-variant-numeric:tabular-nums"'
def r(s): return f'<span style="display:block;text-align:right;font-variant-numeric:tabular-nums">{s}</span>'

BELOFTE="Ruimte om zelf op het antwoord te komen, voor iedereen in je bedrijf."
BELOFTE_KOP="Ruimte om zelf<br class=\"d\"> op het antwoord te komen,<br>voor iedereen in je bedrijf."

P=[]
P.append(dict(cover=True,date="december 2026",kick="Het marktplan",title="Pam &amp; Sam<br>aan de man brengen",
  intro="Wie we kiezen, wat we beloven, en hoe we beginnen.",vis=fig(IMG["bloem"],"Een knop aan een gebogen stengel","",cls="photo")))

P.append(dict(id="kort",label="in het kort",kick="In het kort",title="Pam &amp; Sam is er altijd, en eerder",
  body=f'''<p>Werkgevers helpen wie om hulp vraagt. Pam &amp; Sam is er voor iedereen daarvóór.</p>
<div class="two"><div><h3>Voor wie</h3><p>Werkgevers in het midden- en kleinbedrijf, zonder eigen platform voor mentale gezondheid.</p></div>
<div><h3>De belofte</h3><p>{BELOFTE}</p></div>
<div><h3>Hoe we beginnen</h3><p>Een betaalde pilot van drie maanden met drie tot vijf werkgevers uit het netwerk van Pardo. Ernaast een kleine pilot bij een praktijk.</p></div>
<div><h3>Wat het vraagt</h3><p>Zes stappen in 90 dagen. Studio.Edu begroot 80 uur, Pardo 70 uur plus het bouwwerk.</p></div></div>'''))

P.append(dict(id="stap1",label="stap 1 van 5",kick="Waar we staan",title="Een sterk product, nog zonder klanten",
  vis='<div class="two">'+fig(IMG["site"],"De opening van de site van Pam &amp; Sam","De site, zoals ontworpen.",cls="shot")+fig(IMG["gesprek"],"Een voorbeeldgesprek met Pam","Een voorbeeldgesprek met Pam.",cls="shot")+'</div>',
  deck_vis=fig(IMG["site"],"De opening van de site van Pam &amp; Sam","De site, zoals ontworpen.",cls="shot"),
  body=ul(["Pam is warm en empathisch, Sam is direct en nuchter.","Je komt zelf op het antwoord. Dat is de kern, en die verandert niet.","Geïnspireerd door de methode van begeleider Caren Pardovitch.","Positief ontvangen door onder andere psychologen en onze kennissenkring.","Nog geen klanten en geen omzet. De eerste verkoop is ook het bewijs.","Het doel: Pam &amp; Sam betaalt zichzelf terug."]),
  deck_body=ul(["Pam is warm, Sam is direct.","Je komt zelf op het antwoord.","Geïnspireerd door de methode van Caren Pardovitch.","Positief ontvangen door onder andere psychologen en onze kennissenkring.","Nog geen klanten. De eerste verkoop is ook het bewijs."])))

P.append(dict(id="markt",label="stap 2 van 5",kick="Wat de markt vertelt",title="Wat mensen nu doen, zonder Pam &amp; Sam",vis=ill2.layers(),
  body=table(["Groep","Wat ze nu doen","Wat dat voor ons betekent"],[
   ["Werkenden","Een op de vijf praat al met AI over gedachten en gevoelens. Verder een collega, een boek, of ze houden het voor zich.","We winnen op hoe het gesprek werkt, niet op slimmere AI."],
   ["Werkgevers","Een bedrijfsarts, een vertrouwenspersoon, een hulplijn of een platform. Alles begint pas als iemand om hulp vraagt.","Vóór de hulp is er niets."],
   ["Praktijken","Een gratis kennismaking.","Een kennismaking van vijf vragen verlaagt de drempel."]],["18%","47%","35%"]),
  deck_body=table(["Groep","Wat ze nu doen"],[["Werkenden","AI (een op de vijf), een collega, een boek, of niets"],["Werkgevers","Hulp voor wie erom vraagt. Daarvóór niets"],["Praktijken","Een gratis kennismaking"]],["30%","70%"])))

P.append(dict(id="afronden",label="stap 2 van 5",kick="Wat niemand biedt",title="Een gesprek dat afrondt",vis=ill2.open_closed(),
  body=f'''<div class="two"><div><h3>Iedereen gaat door</h3><p>Bijna de hele markt verdient aan gesprekken die doorgaan: altijd aan, elke dag, steeds meer inhoud. Een gesprek dat afrondt en waarin je zelf nadenkt, biedt niemand. Ook niet in het Nederlands.</p></div>
<div><h3>Precies waar chatbots zwak zijn</h3><p>De Universiteit Leiden en de Autoriteit Persoonsgegevens waarschuwen: chatbots zijn te meegaand, maken afhankelijk en verwijzen slecht door. Pam &amp; Sam doet het omgekeerde.</p></div></div>
<div><h3>Wat moeilijk is</h3>{ul(["Particulieren zijn duur om te bereiken, en de concurrent is gratis.","Grote werkgevers hebben vaak al een platform."])}</div>''',
  deck_body=ul(["Bijna iedereen verdient aan gesprekken die doorgaan.","Een gesprek dat afrondt, biedt niemand. Ook niet in het Nederlands.","Chatbots zijn te meegaand en maken afhankelijk. Pam &amp; Sam doet het omgekeerde.","Particulieren zijn duur om te bereiken; grote werkgevers hebben al een platform."])))

P.append(dict(id="keuze",label="stap 3 van 5",kick="De keuze",title="De plek vóór de hulp",
  intro="Werkgevers hebben hulp voor wie erom vraagt. Pam &amp; Sam is er altijd, en voor iedereen daarvóór. Naast de bedrijfsarts en de vertrouwenspersoon, niet in plaats ervan.",
  body=table(["",""],[
   ["Voor wie","Werkgevers in het midden- en kleinbedrijf, zonder eigen platform. Grote werkgevers hebben vaak al iets."],
   ["Wat het is","Preventie voor medewerkers: de plek vóór de hulp."],
   ["Ons alternatief","Niets doen, en wachten tot iemand zich meldt."],
   ["Wat we aanvullen","De bedrijfsarts, de vertrouwenspersoon, platforms als OpenUp."],
   ["De prijs","Een vaste, openbare prijs per organisatie. De hoogte volgt uit de kosten."],
   ["Particulieren","Blijven welkom via de site. Het plan is niet op hen gebouwd."]],["24%","76%"])+
   '<p class="small">Praktijken en mediators krijgen dezelfde belofte, in hun eigen woorden.</p>'))

P.append(dict(id="belofte",label="stap 3 van 5",kick="De belofte",title=BELOFTE_KOP,h1cls="xl",
  body='<p class="u">Mensen gaan zelf nadenken. Ze maken ruimte in hun hoofd, en als ze ergens mee worstelen, komen ze er met een klein beetje hulp zelf uit.</p>'+
   '<div class="vis m8">'+ill.noise_room([])+'</div>',
  deck_body='<p class="u">Mensen gaan zelf nadenken. Ze maken ruimte in hun hoofd, en als ze ergens mee worstelen, komen ze er met een klein beetje hulp zelf uit.</p>'+
   '<div class="vis" style="max-width:470px">'+ill.noise_room([])+'</div>'))

P.append(dict(id="pijlers",label="stap 3 van 5",kick="Waarom je het kunt geloven",title="Drie pijlers",
  body=rows([("01","p2","Zelf op het antwoord","Pam en Sam stellen vragen. Ze geven geen advies, en een werkgever hoeft niet in te staan voor wat een AI aanraadt.","werkt nu"),
             ("02","p1","Het gesprek rondt af","Je neemt iets mee, en je raakt niet afhankelijk. ChatGPT en de AI-coaches gaan door.","werkt nu"),
             ("03","w2","Altijd, en eerder","Geen afspraak, geen wachtlijst, geen drempel. Je kunt terecht voordat je ergens om hulp vraagt.","werkt nu")])+
   '<p class="small">Voorwaarde voor werkgevers: zij zien geen gesprekken en geen namen.</p>'+
   '<h3 style="margin-top:8px">Dezelfde belofte, in andere woorden</h3>'+
   table(["",""],[["Een praktijk","<i>Twijfelaars ervaren zelf hoe jouw manier van werken voelt, en komen dan zelf naar je toe.</i>"],["Een mediator","<i>Je cliënten weten zelf wat ze willen zeggen, voordat ze tegenover elkaar zitten.</i>"]],["22%","78%"]),
  deck_body=rows([("01","p2","Zelf op het antwoord","","werkt nu"),("02","p1","Het gesprek rondt af","","werkt nu"),("03","w2","Altijd, en eerder","","werkt nu")])+
   '<p class="small">Voorwaarde voor werkgevers: zij zien geen gesprekken en geen namen.</p>'))

P.append(dict(id="pitch",label="stap 3 van 5",kick="De pitch aan HR",title="HR ontdekt het gat zelf",deck_vis=fig(IMG["gesprek"],"Een voorbeeldgesprek met Pam","Eén gesprek laten zien: een voorbeeld met Pam.",cls="shot"),
  body=rows([("1","","De vraag","<i>Wat doen jullie nu voor iemand die ergens mee zit?</i>",""),
             ("2","","Het gat","<i>En voor wie nog niet om hulp vraagt?</i> Alles wat ze noemen, begint pas daarna.",""),
             ("3","","Wat er nu gebeurt","Mensen hebben nog geen plek waar ze terechtkunnen vóór de hulp. Ze zoeken het zelf uit: bij een collega, in ChatGPT of een andere app, of ze houden het voor zich.",""),
             ("4","","Wat Pam &amp; Sam doet","Mensen gaan zelf nadenken en komen er met een klein beetje hulp uit. Laat één gesprek zien dat afrondt.","")])+
   '<h3>Het voorstel</h3><p>Een pilot van drie maanden, met een vaste prijs.</p>'+
   '<h3>De eerste zin, per plek</h3>'+table(["",""],[["Een post of een eerste kennismaking","<i>Wat je mensen niet hardop zeggen, nemen ze mee naar huis.</i>"],["De sectie op de website","<i>Je mensen zoeken het nu zelf uit: bij een collega, in een app, of ze houden het voor zich.</i>"],["Het gesprek","<i>Wat doen jullie nu voor iemand die ergens mee zit?</i>"]],["34%","66%"])+
   '<p class="small"><b>Wat we niet zeggen:</b> therapie, coach, 24/7, luisterend oor, minder verzuim, AI-agent.</p>',
  deck_body=rows([("1","","De vraag","<i>Wat doen jullie nu voor iemand die ergens mee zit?</i>",""),("2","","Het gat","<i>En voor wie nog niet om hulp vraagt?</i>",""),("3","","Wat er nu gebeurt","Er is geen plek vóór de hulp. Mensen zoeken het zelf uit, of houden het voor zich.",""),("4","","Wat Pam &amp; Sam doet","Zelf nadenken, met een klein beetje hulp. Eén gesprek dat afrondt.","")])+
   '<p class="small"><b>Het voorstel:</b> een pilot van drie maanden, met een vaste prijs.</p>'))

P.append(dict(id="routes",label="stap 4 van 5",kick="Vraag creëren",title="Vier routes naar klanten",
  intro="Een route is een vaste weg waarlangs een werkgever bij ons komt. We beginnen bij wie Pardo kent. Het bewijs uit de pilots opent de andere routes.",
  vis=ill2.routes(), deck_vis=ill2.routes(True),
  body=rows([("01","r1","Netwerk","",H("eerste 90 dagen")),
             ("02","r2","Doorverwijzing","","na de pilot"),
             ("03","r3","Het verhaal","We vertellen naar buiten dat er een plek ontbreekt vóór de hulp, en dat Pam &amp; Sam die plek is.",H("vanaf week 6")),
             ("04","r4","Partners","","maand 9 tot 12")]),
  deck_body=rows([("01","r1","Netwerk","",H("eerste 90 dagen")),("02","r2","Doorverwijzing","","na de pilot"),("03","r3","Het verhaal","",H("vanaf week 6")),("04","r4","Partners","","maand 9 tot 12")])+'<p class="hint">Wijs een halte aan voor uitleg.</p>'))

P.append(dict(id="kanalen",label="stap 4 van 5",kick="Waar de routes lopen",title="Kanalen",
  body=table(["Kanaal","Route","Wanneer"],[["Persoonlijk contact: bellen, mailen, langsgaan","netwerk","eerste 90 dagen"],["Koffie met een paar ondernemers tegelijk","netwerk","eerste 90 dagen"],["Een sectie op de website voor werkgevers, met een proefgesprek","alle","eerste 90 dagen"],["LinkedIn, één bericht per week","het verhaal","vanaf week 6"],["Referenties van launch partners","doorverwijzing","het kwartaal daarna"],["Adviseurs en ondernemersnetwerken","partners","met bewijs"]],["58%","20%","22%"])+
  '<h3>Bewust niet, nu</h3>'+table(["",""],[["Gevonden worden in Google","HR zoekt niet naar iets wat nog geen naam heeft."],["Adverteren","Pas als een boodschap bewezen werkt."],["Beurzen","Duur, en het past niet bij persoonlijk benaderen."],["Een eigen community","Een groep die we zelf opzetten en onderhouden, bijvoorbeeld voor HR-mensen. Vraagt te veel onderhoud voor nu."]],["30%","70%"])))

P.append(dict(id="werkgevers",deck_body=rows([("1","","Kleine zorgpraktijken","Apotheken, huisartsenpraktijken, kleine zorg- en welzijnsorganisaties.","eerst"),("2","","Zakelijke dienstverlening","Accountants, advocaten, bureaus.","eerst"),("3","","Kleine onderwijsorganisaties","Kleine schoolbesturen zonder eigen arbodienst.","daarna")])+'<p class="small">Van de kleine bedrijven heeft 24% een vertrouwenspersoon of vergelijkbaar aanspreekpunt, tegen 87% van de grote. Bronnen: CBS 2025 en 2026, TNO 2023.</p>',label="stap 4 van 5",kick="Welke werkgevers",title="De richting: drie soorten werkgevers",
  intro="Klein genoeg om geen eigen voorziening te hebben, en met werk dat mentaal zwaar is.",
  body=rows([("1","","Kleine zorgpraktijken","Apotheken, huisartsenpraktijken, kleine zorg- en welzijnsorganisaties. Apothekersassistenten hebben het vaakst stressvol werk (51%), doktersassistenten 39% [CBS 2025].","eerst"),
             ("2","","Zakelijke dienstverlening","Accountants, advocaten, bureaus. Werk dat veel aandacht vraagt, met budget en een directeur die zelf beslist [CBS 2026].","eerst"),
             ("3","","Kleine onderwijsorganisaties","Basisschoolleerkrachten hebben vaak stressvol werk (39%) [CBS 2025]. Grotere schoolbesturen hebben vaak al een arbodienst; kleine besturen niet altijd.","daarna")])+
  '<p class="small"><b>Waarom klein:</b> van de kleine bedrijven heeft 24% een aanspreekpunt zoals een vertrouwenspersoon, tegen 87% van de grote [TNO 2023]. <b>Bewust niet:</b> de horeca. Veel stress, maar weinig budget en veel verloop.</p>'+
  '<p class="note">Bronnen: CBS, Bijna 1 op de 6 werknemers heeft stressvol werk (november 2025); CBS, Werk van docenten, juristen en managers vergt het vaakst veel aandacht (2026); TNO, memo M23004 (2023), op basis van de Werkgevers Enquête Arbeid 2021. Welke van deze werkgevers Pardo kent, bepaalt waar we echt beginnen.</p>'))

AANPAK=[["A","Werkgevers zien geen gesprekken en geen namen, en we meten zonder mee te kijken","Pardo, met Edu","week 1–10",r("12"),r("eigen begroting")],
 ["B","Een pilotaanbod met prijs, succesmaatstaf en overeenkomsten","Pardo, met Edu","week 1–6",r("10"),r("6")],
 ["C","Een sectie op de website voor werkgevers, met een proefgesprek","Edu, bouw Pardo","week 3–8",r("24"),r("eigen begroting")],
 ["D","Drie getekende pilots","Pardo","week 1–12",r("12"),r("53")],
 ["E","Een praktijk test de kennismaking","Pardo, met Edu","week 4–12",r("10"),r("4 + bouw")],
 ["F","Het verhaal wordt verteld","nog open","vanaf week 6",r("12"),r("7")],
 ["","<b>Totaal</b>","","",r("<b>80</b>"),r("<b>70</b> + bouw")]]
P.append(dict(id="aanpak",label="stap 5 van 5",kick="Het plan van aanpak",title="Zes stappen in 90 dagen",
  body=table(["","Resultaat","Wie","Wanneer","Edu","Pardo"],AANPAK,["4%","44%","17%","12%","9%","14%"])+
  '<h3>Waar de uren voor zijn</h3>'+table(["",""],[
   ["A","Edu kijkt mee en schrijft de uitleg voor medewerkers. Het bouwen begroot Pardo zelf: het hangt af van zijn techniek."],
   ["B","Edu: het aanbod op één pagina. Pardo: de AI-kosten uitzoeken, de prijs vaststellen, afstemmen met een jurist."],
   ["C","Edu: ontwerp en teksten van de sectie en het proefgesprek. Pardo bouwt."],
   ["D","Edu: de pitch als korte presentatie, en de lijst met werkgevers. Pardo: 20 gesprekken van 2 uur, 3 keer koffie van 3 uur, 4 uur voor de lijst."],
   ["E","Edu: ontwerp en teksten van de kennismaking. Pardo: afstemmen met de praktijk, en bouwen."],
   ["F","Edu: de opzet en de eerste berichten. Daarna 1 uur per week voor wie het verhaal vertelt."]],["4%","96%"])+
  '<p class="note">Uren. Dit is een begroting, geen meting. Edu en Pardo stellen haar vast. Externe kosten, zoals een jurist en de AI, staan er niet in.</p>',
  deck_body=table(["","Resultaat","Wie","Wanneer","Edu","Pardo"],AANPAK,["4%","46%","17%","11%","9%","13%"])+'<p class="note" style="margin-top:6px">Een begroting, geen meting. Bouwwerk begroot Pardo zelf. Externe kosten staan er niet in.</p>'))

P.append(dict(id="tijdlijn",label="stap 5 van 5",kick="90 dagen, en het jaar",title="Eerst de basis, dan het bewijs",vis=ill2.timeline90(),
  body=table(["Periode","Wat"],[["Maand 4 tot 6","De pilots lopen. Halverwege en aan het eind halen we de uitkomst op."],["Maand 6 tot 7","Een jaarafspraak, of stoppen met een reden die we kennen."],["Maand 7 tot 9","Doorverwijzing: referenties en introducties."],["Maand 9 tot 12","Partners: één of twee adviseurs of netwerken."],["Maand 12","Terugkijken: welke route werkt, en heeft adverteren nu zin?"]],["24%","76%"])+
   '<p class="small"><b>Geparkeerd:</b> adverteren, Google, beurzen, verzekeraars en arbodiensten, mediators, de stichting, particulieren werven, een nieuwe categorie.</p>',
  deck_body='<p class="small">Daarna lopen de pilots drie maanden. Dan volgen jaarafspraken, referenties en de eerste partners. Na een jaar kijken we terug.</p>'))

P.append(dict(id="pilots",label="de pilots",kick="De eerste verkoop",title="De pilots",vis=fig(IMG["twijg"],"Twee blaadjes aan één stengel","",cls="photo small"),deck_vis=fig(IMG["twijg"],"Twee blaadjes aan één stengel","",cls="photo"),vis_first=True,
  body='<div class="cards"><div class="card plain"><div class="who">werkgevers</div><h3>Bewijs dat het werkt, en dat het verkoopt</h3><p>Drie tot vijf launch partners uit het netwerk van Pardo. Drie maanden, 20 tot 50 medewerkers per organisatie, op vrijwillige basis.</p></div><div class="card plain"><div class="who">een praktijk</div><h3>Snel leren van vreemden</h3><p>Carens praktijk of een andere uit onze kennissenkring. Een kennismaking van vijf vragen, waarna een twijfelaar een afspraak maakt.</p></div></div>'+
   '<h3>Hoe het betalen werkt</h3>'+rows([("1","","Een vast bedrag per organisatie","Niet per gebruiker. Zo wordt niemand geteld of gevolgd.",""),("2","","Een prijs voor launch partners","Lager, vooraf betaald of de helft vooraf.",""),("3","","Vooraf vastgelegd","Wanneer het geslaagd is, en wat het daarna kost.",""),("4","","Wat eronder klopt","Het bedrag dekt de AI-kosten. Een pilotovereenkomst en een verwerkersovereenkomst.","")])+
   '<p class="small">Een gratis pilot bewijst dat het werkt. Een betaalde pilot bewijst ook dat het verkoopt.</p>',
  deck_body='<div class="cards"><div class="card plain"><div class="who">werkgevers</div><h3>Bewijs dat het werkt, en verkoopt</h3><p>Drie tot vijf launch partners, drie maanden, 20 tot 50 medewerkers.</p></div><div class="card plain"><div class="who">een praktijk</div><h3>Snel leren van vreemden</h3><p>Een kennismaking van vijf vragen, dan een afspraak.</p></div></div>'+
   '<h3>Hoe het betalen werkt</h3>'+ul(["Een vast bedrag per organisatie, niet per gebruiker.","Een lagere prijs voor launch partners, vooraf betaald.","Vooraf vastgelegd: wanneer het geslaagd is, en wat het daarna kost."])))

OV=[["O12","AI-kosten per gebruiker per maand","Pardo"],["O21","Wanneer is de pilot geslaagd?","Pardo"],["O27","Welke werkgevers kent Pardo?","Pardo"],["O29","Hoe lang duurt het bouwen van de anonimiteit?","Pardo"],
    ["O10","Wanneer is Pam &amp; Sam geslaagd: kostendekkend, winstgevend, verkocht?","Pardo"],["O11","Budget en terugverdientijd","Pardo"],["O8","Welke systemen zijn er, zoals een klantbestand?","Pardo"],["O32","Mag het eigen verhaal van Pardo in het merk?","Pardo"],
    ["O9","De rol van Caren","Pardo, Caren"],["O24","Welke praktijk doet de kleine pilot?","Pardo, Caren"],["O5","Wie beslist bij een werkgever?","eerste gesprekken"],["O28","Welke eerste zin landt bij HR?","eerste gesprekken"],
    ["O31","Wie vertelt het verhaal?","Pardo, Edu"],["O3","Hoe ervaren vreemden Pam &amp; Sam?","de pilots"],["O16","Willen mediators een voorbereiding?","gesprekken"],["O17","Waar ligt de grens met medische hulpmiddelen?","een jurist"],
    ["O15","Hoe werkt Fenna van Aon/Fello?","opzoeken"],["O19","De letterlijke teksten van Mindsera, OpenUp en Rosebud","opzoeken"],["O22","Schenking aan de stichting: privé of via de BV?","Pardo, fiscalist"],["O23","Wil de stichting een proef, los van de schenking?","bestuur"]]
P.append(dict(id="open-vragen",label="open vragen",kick="Wat we nog niet weten",title="Open vragen",doc_only=True,
  body=table(["","Vraag","Wie"],OV,["10%","68%","22%"])))
P.append(dict(id="open-vragen-1",label="open vragen",kick="Wat we nog niet weten",title="Open vragen",deck_only=True,
  body=table(["","Vraag","Wie"],OV[:10],["8%","70%","22%"])))
P.append(dict(id="open-vragen-2",label="open vragen",kick="Wat we nog niet weten",title="Open vragen, vervolg",deck_only=True,
  body=table(["","Vraag","Wie"],OV[10:],["8%","70%","22%"])))

P.append(dict(id="bronnen",label="bronnen",kick="Waar het plan op staat",title="Bronnen en besluiten",
  body=table(["",""],[["Edu, Studio.Edu","Richting, keuzes en toon"],["Pardo","Het product, de prijs, de missie, zijn netwerk"],["Caren","Geen AI als huiswerk tussen sessies: dat kost de coach geloofwaardigheid. Wel geloof in AI"],["Openbare bronnen","De marktkaart (24 november 2026) en de richting voor werkgevers (december 2026). Zie het onderzoek"]],["26%","74%"])+
  '<h3>Beslist</h3>'+table(["",""],[["Welke groep eerst","Werkgevers in het midden- en kleinbedrijf"],["De missie","Iedereen worstelt weleens met zichzelf"],["OpenUp en vergelijkbare platforms","Aanvullen, niet vervangen"],["Huiswerk tussen sessies","Vervallen"],["De proef met een vaste groep","Vervangen door de pilots"]],["36%","64%"])))
