from base import ic
import ill
def rows(items):  # (nr, icon, titel, tekst, rechts)
    return '<div class="rows">'+"".join(f'<div class="row"><span class="n">{n}</span>{ic(i) if i else "<span></span>"}<div><h3>{t}</h3>{f"<p>{x}</p>" if x else ""}</div><span class="w">{w}</span></div>' for n,i,t,x,w in items)+'</div>'
def table(head, body, cols=None):
    cg="".join(f'<col style="width:{c}">' for c in cols) if cols else ""
    return '<table class="t"><colgroup>'+cg+'</colgroup><thead><tr>'+"".join(f"<th>{h}</th>" for h in head)+'</tr></thead><tbody>'+"".join("<tr>"+"".join(f"<td>{c}</td>" for c in r)+"</tr>" for r in body)+'</tbody></table>'
def ul(items): return "<ul>"+"".join(f"<li>{i}</li>" for i in items)+"</ul>"
H=lambda s:f'<span class="hl">{s}</span>'

P=[]
P.append(dict(cover=True,date="december 2026",kick="Het marktplan, stap 1 tot en met 5",title="Pam &amp; Sam<br>aan de man brengen",
  intro="Van een sterk product naar de eerste klanten: wie we kiezen, wat we beloven, en hoe we beginnen.",vis=ill.cover()))

KETEN_DECK=rows([("1","","Waar we staan","","stap 1"),("2","","Wat de markt vertelt","","stap 2"),("3","","Wat we kiezen","","stap 3"),("4","","Hoe werkgevers ons vinden","","stap 4"),("5","","Wat we de komende 90 dagen doen","","stap 5")])
P.append(dict(id="keten",deck_body=KETEN_DECK,label="leeswijzer",kick="Hoe je dit leest",title="Een keten van keuzes",
  intro="Elke keuze bouwt op de vorige. Wie de keten volgt, ziet waarom we beginnen waar we beginnen.",
  body=rows([("1","","Waar we staan","Een sterk product, nog zonder klanten.","stap 1"),
             ("2","","Wat de markt vertelt","Niemand biedt een gesprek dat afrondt.","stap 2"),
             ("3","",f"Wat we kiezen","Werkgevers, en de stap vóór de hulp.","stap 3"),
             ("4","","Hoe werkgevers ons vinden","Vier routes naar klanten.","stap 4"),
             ("5","","Wat we de komende 90 dagen doen","Zes stappen, met de anonimiteit als deur.","stap 5")])+
       '<p class="small doc-only">Daarna: de pilot, wat we weten en niet weten, en wat nog geregeld moet worden. Niets in dit plan is geschat. Wat onbekend is, staat er zo.</p>'))

P.append(dict(id="samenvatting",deck_body=f'''<p class="big" style="max-width:820px">Pam &amp; Sam wordt {H("de stap vóór de hulp")} voor werkgevers.</p>
<div class="two"><div><h3>Waarom</h3><p>Werkgevers helpen wie hulp vraagt. Voor wie dat nog niet doet, is er niets. Medewerkers praten intussen met ChatGPT, in een gesprek zonder einde.</p></div>
<div><h3>Hoe</h3><p>Eerst het midden- en kleinbedrijf. Drie tot vijf launch partners voor een betaalde pilot van drie maanden. Het bewijs opent de volgende routes.</p></div></div>
<div><h3>De voorwaarde</h3><p>Geen pilot start voordat aantoonbaar is dat de werkgever niets ziet.</p></div>''',label="samenvatting",kick="In het kort",title="Van product naar eerste klant",
  body=f'''<p class="big" style="max-width:600px">Pam &amp; Sam wordt {H("de stap vóór de hulp")} voor werkgevers.</p>
<div class="two"><div><h3>Waarom</h3><p>Werkgevers hebben hulp voor wie hulp vraagt: een bedrijfsarts, een vertrouwenspersoon, een hulplijn. Voor wie dat nog niet doet, is er niets. Ondertussen praten medewerkers met ChatGPT, in een gesprek zonder einde. Pam &amp; Sam laat je zelf op het antwoord komen, en het gesprek rondt af.</p></div>
<div><h3>Hoe</h3><p>We beginnen bij werkgevers in het midden- en kleinbedrijf zonder eigen platform. Pardo werft drie tot vijf launch partners voor een betaalde pilot van drie maanden. Een kleine pilot bij een praktijk loopt ernaast. Het bewijs uit de pilots opent de volgende routes.</p></div></div>
<div><h3>De voorwaarde</h3><p>Geen pilot start voordat aantoonbaar is dat de werkgever niets ziet: geen gesprekken, geen namen, alleen opgetelde cijfers. Daar rust het hele plan op.</p></div>
<div><h3>Wat de eerste 90 dagen opleveren</h3>{ul(["aantoonbare anonimiteit;","een pilotaanbod met prijs;","een pagina voor organisaties waarop HR zelf een gesprek kan proberen;","drie getekende pilots;","een praktijk die de kennismaking test;","het verhaal dat verteld wordt."])}</div>'''))

P.append(dict(id="stap1",label="stap 1 van 5",kick="Waar we staan",title="Een sterk product, nog zonder klanten",vis=ill.hier(),
  body=f'''<div class="cards"><div class="card pam"><div class="who">Pam</div><p class="pam-t u" style="font-size:1.25em">Warm en empathisch.</p><p>Ze geeft eerst ruimte aan wat je voelt.</p></div>
<div class="card sam"><div class="who">Sam</div><p class="u" style="font-size:1.15em">Direct en nuchter.</p><p>Hij gaat zonder omweg naar de kern.</p></div></div>
{ul(["<b>De kern:</b> je komt zelf op het antwoord. Geïnspireerd door de methode van Caren Pardovitch.","<b>Positief ontvangen:</b> psychologen die het testten, vinden het een goed product.","<b>Nog niet in de markt:</b> geen gebruikers buiten de eigen kring, geen omzet.","<b>Het doel:</b> het moet zichzelf terugbetalen. In deze fase is de eerste verkoop ook het bewijs."])}''',
  deck_body=ul(["<b>De kern:</b> je komt zelf op het antwoord.","<b>Positief ontvangen</b> door psychologen die het testten.","<b>Nog niet in de markt:</b> geen gebruikers, geen omzet.","<b>De eerste verkoop</b> is ook het bewijs."])))

P.append(dict(id="peiler",label="stap 2 van 5",kick="Wat de markt vertelt",title="Wat ze nu doen, zonder Pam &amp; Sam",
  intro="Bij elke groep eerst deze vraag. Daar vergelijken ze ons mee, niet met niets.",vis=ill.layers(),
  body=table(["Groep","Wat ze nu doen","Wat dat voor ons betekent"],[
   ["Werkenden","20% van de werkende Nederlanders praat al met AI over gedachten en gevoelens. Verder een vriend, een boek, of niets.","We winnen niet op slimmere AI, maar op hoe het gesprek werkt."],
   ["Werkgevers","Een bedrijfsarts, een vertrouwenspersoon, een hulplijn, een platform. Alles begint pas als iemand hulp vraagt.","De plek vóór de hulp is leeg."],
   ["Praktijken","Een gratis kennismaking.","Een kennismaking van vijf vragen kan de drempel verlagen."]],["18%","47%","35%"]),
  deck_body=table(["Groep","Wat ze nu doen"],[["Werkenden","ChatGPT (20%), een vriend, een boek, of niets"],["Werkgevers","Hulp voor wie hulp vraagt. Daarvóór: niets"],["Praktijken","Een gratis kennismaking"]],["30%","70%"])))

P.append(dict(id="open-plek",label="stap 2 van 5",kick="De open plek",title="Iedereen gaat door. Niemand rondt af.",vis=ill.open_closed(),
  body=f'''<div class="two"><div><h3>Wat niemand biedt</h3><p>Bijna de hele markt verdient aan gesprekken die doorgaan: altijd bereikbaar, een dagelijkse gewoonte, steeds meer inhoud. {H("Een gesprek dat afrondt")}, en waarin je zelf nadenkt, belooft niemand. Ook niet in het Nederlands.</p></div>
<div><h3>De zwakte van de grootste concurrent</h3><p>De Universiteit Leiden en de Autoriteit Persoonsgegevens waarschuwen dat chatbots te meegaand zijn, afhankelijk kunnen maken en slecht doorverwijzen. Pam &amp; Sam is daar het tegendeel van.</p></div></div>
<div><h3>Wat moeilijk is</h3>{ul(["Particulieren zijn duur om te bereiken, en de concurrent is gratis.","Grote werkgevers hebben vaak al een platform."])}</div>''',
  deck_body=ul(["Bijna iedereen verdient aan gesprekken die doorgaan.",f"{H('Een gesprek dat afrondt')} belooft niemand.","Chatbots zijn te meegaand en maken afhankelijk (Universiteit Leiden, Autoriteit Persoonsgegevens).","Particulieren zijn duur om te bereiken; grote werkgevers hebben al een platform."])))

P.append(dict(id="keuze",label="stap 3 van 5",kick="De keuze",title="De stap vóór de hulp",
  intro="Werkgevers hebben hulp voor wie hulp vraagt. Pam &amp; Sam is er eerder, naast de bedrijfsarts en de vertrouwenspersoon, niet in plaats ervan.",
  body=table(["","Wat we kiezen"],[
   ["Voor wie","Werkgevers, te beginnen bij het midden- en kleinbedrijf zonder eigen platform. Grote werkgevers hebben vaak al iets."],
   ["Wat het is","Preventie voor medewerkers, met een eigen plek: de stap vóór de hulp."],
   ["Waar we mee concurreren","Niets doen, en wachten tot iemand zich meldt. En ChatGPT, dat medewerkers al gebruiken."],
   ["Waar we níet mee concurreren","De bedrijfsarts, de vertrouwenspersoon, platforms als OpenUp. Die vullen we aan."],
   ["Wat we achter ons laten","Wachten tot iemand vastzit."],
   ["Het prijskader","Een vaste, openbare prijs per organisatie. De hoogte volgt uit de kosten."],
   ["Particulieren","Blijven welkom via de site. Het plan is niet op hen gebouwd."]],["26%","74%"])+
   '<p class="small">Andere kandidaten, zoals een kennismaking voor praktijken en voorbereiding voor mediators, zijn vertalingen van dezelfde belofte.</p>'))

P.append(dict(id="belofte",label="stap 3 van 5",kick="De belofte",title="De stille kamer in het drukke gebouw",
  vis=ill.noise_room(["Ruimte om zelf op het antwoord","te komen, voor iedereen","in je bedrijf."]),
  intro="De belofte is rustig, zoals Pam &amp; Sam. De urgentie komt van de spanning ervoor, per moment een andere.",
  body=table(["Moment","De spanning"],[["De eerste kennismaking","<i>Wat je mensen niet hardop zeggen, nemen ze mee naar huis.</i>"],["Als ze verder kijken","<i>Je mensen praten al met ChatGPT over wat hen dwarszit. Een gesprek zonder einde.</i>"],["In het gesprek","<i>Er is hulp voor wie hulp vraagt. Wat doe je voor wie dat nog niet doet?</i>"]],["28%","72%"])+
   '<p class="small">Eén spanning per moment. Daarna steeds dezelfde rust.</p>'))

P.append(dict(id="pijlers",label="stap 3 van 5",kick="Waarom je het kunt geloven",title="Vier pijlers",
  body=rows([("01","p1","Het gesprek rondt af","Je neemt iets mee, en je raakt niet afhankelijk. ChatGPT en de AI-coaches gaan door.","werkt nu"),
             ("02","p2","Zelf op het antwoord, geen advies","Pam en Sam stellen vragen. Een werkgever hoeft niet in te staan voor wat een AI aanraadt.","werkt nu"),
             ("03","p3","Aantoonbaar kijkt niemand mee","De werkgever ziet geen gesprekken en geen namen, alleen opgetelde cijfers.",H("nog te bouwen")),
             ("04","p4","Een methode van een echte begeleider","De manier van werken van Caren, in overleg met haar.",H("nog af te spreken"))])+
   '<h3 style="margin-top:6px">Dezelfde belofte, in andere woorden</h3>'+
   table(["Voor","In hun woorden"],[["De werkgever","<i>Ruimte om zelf op het antwoord te komen, voor iedereen in je bedrijf.</i>"],["Een praktijk","<i>Twijfelaars ervaren zelf hoe jouw manier van werken voelt, en komen dan zelf naar je toe.</i>"],["Een mediator","<i>Je cliënten weten zelf wat ze willen zeggen, voordat ze tegenover elkaar zitten.</i>"]],["24%","76%"]),
  deck_body=rows([("01","p1","Het gesprek rondt af","","werkt nu"),("02","p2","Zelf op het antwoord, geen advies","","werkt nu"),("03","p3","Aantoonbaar kijkt niemand mee","",H("nog te bouwen")),("04","p4","Een methode van een echte begeleider","",H("nog af te spreken"))])+
   '<p class="small">Voor praktijken en mediators geldt dezelfde belofte, in hun eigen woorden.</p>'))

P.append(dict(id="pitch",label="stap 3 van 5",kick="De pitch aan HR",title="Urgentie die HR zelf ontdekt",
  intro="Het verhaal begint bij hun situatie, niet bij het product.",
  body=rows([("1","","De vraag","<i>Wat doen jullie nu voor iemand die ergens mee zit?</i>",""),
             ("2","","Het gat","<i>En voor wie dat nog niet doet?</i> Alles wat ze noemen, begint pas als iemand om hulp vraagt.",""),
             ("3","","Het feit","<i>Ondertussen praten je mensen al met ChatGPT. Een gesprek zonder einde.</i>",""),
             ("4","","De rust","De belofte, en één gesprek laten zien dat afrondt.",""),
             ("5","","Een kleine eerste stap","Een pilot van drie maanden, met een vaste prijs.","")])+
   '<div class="two"><div><h3>Wat we niet zeggen</h3>'+ul(["therapie, coach, 24/7, luisterend oor;","minder verzuim of besparingen, zolang we dat niet bewijzen;","AI-agent als etiket."])+'</div><div><h3>Waarom het werkt tegen "geen budget"</h3><p>We verkopen iets wat ontbrak, geen vervanging van wat ze al betalen. Het woord AI komt pas bij het laten zien: eerlijk, maar niet als etiket.</p></div></div>',
  deck_body=rows([("1","","De vraag","<i>Wat doen jullie nu voor iemand die ergens mee zit?</i>",""),("2","","Het gat","<i>En voor wie dat nog niet doet?</i>",""),("3","","Het feit","<i>Je mensen praten al met ChatGPT.</i>",""),("4","","De rust","De belofte, en één gesprek dat afrondt.",""),("5","","Een kleine eerste stap","Een pilot van drie maanden.","")])))

P.append(dict(id="routes",label="stap 4 van 5",kick="Vraag creëren",title="Vier routes naar klanten",
  intro=f'Een route is een vaste weg waarlangs een werkgever bij ons komt. Eerst het netwerk, dan het bewijs. {H("Persoonlijk vóór schaal.")}',
  vis=ill.routes(), deck_vis=ill.routes(True),
  body=rows([("01","r1","Netwerk en launch partners","",H("eerste 90 dagen")),("02","r2","Bewijs en doorverwijzing","","na de pilot"),("03","r3","De stem","",H("rustig vanaf week 6")),("04","r4","Partners","","maand 9 tot 12")]),
  deck_body=rows([("01","r1","Netwerk en launch partners","",H("eerste 90 dagen")),("02","r2","Bewijs en doorverwijzing","","na de pilot"),("03","r3","De stem","",H("vanaf week 6")),("04","r4","Partners","","maand 9 tot 12")])+'<p class="hint">Wijs een halte aan voor uitleg.</p>'))

P.append(dict(id="kanalen",label="stap 4 van 5",kick="Waar de routes lopen",title="Kanalen, en wat eerst af moet",
  body=table(["Kanaal","Route","Wanneer"],[["Persoonlijk contact: telefoon, mail, afspraak","1","eerste 90 dagen"],["Kleine bijeenkomsten, een tafel of een ontbijt","1","eerste 90 dagen"],["Een pagina voor organisaties, met een proefgesprek","alle","eerste 90 dagen"],["LinkedIn","3","rustig vanaf week 6"],["Referenties van launch partners","2","het kwartaal daarna"],["Partners: adviseurs en ondernemersnetwerken","4","daarna, met bewijs"]],["62%","12%","26%"])+
  '<div class="two"><div><h3>Eerst af, vóór de eerste pilot</h3>'+ul(["aantoonbare anonimiteit;","de AI-kosten per gebruiker;","de pilotprijs;","de overeenkomsten;","de pagina voor organisaties."])+'</div><div><h3>Bewust niet</h3>'+ul(["gevonden worden in Google: HR zoekt niet naar iets zonder naam;","adverteren: nog geen bewezen boodschap;","beurzen: budget onbekend;","een eigen gemeenschap: te zwaar voor één persoon."])+'</div></div>'))

P.append(dict(id="aanpak",label="stap 5 van 5",kick="Het plan van aanpak",title="Zes stappen, één deur",vis=ill.door(),
  intro="De anonimiteit is de deur. Pilots kunnen getekend worden, maar starten pas als die open is.",
  body=table(["","Resultaat","Eigenaar"],[["A","Aantoonbaar dat de werkgever niets ziet, en meten zonder mee te kijken","Pardo, met een privacydeskundige"],["B","Een pilotaanbod met prijs, succesmaatstaf en overeenkomsten","Pardo, met Studio.Edu"],["C","Een pagina voor organisaties met een proefgesprek","Studio.Edu en Pardo"],["D","Drie getekende pilots bij werkgevers","Pardo"],["E","Een praktijk die de kennismaking test","Pardo, praktijk nog open"],["F","Het verhaal wordt verteld en levert een eerste gesprek met HR op","nog open"]],["5%","63%","32%"])))

P.append(dict(id="tijdlijn",label="stap 5 van 5",kick="90 dagen, en het jaar",title="Eerst de voorwaarden, dan het bewijs",vis=ill.timeline90(),
  intro="De weken zijn een volgorde, geen schatting van hoe lang iets duurt. Hoe lang de anonimiteit kost, moet van Pardo komen.",
  body=table(["Periode","Wat"],[["Maand 4 tot 6","De pilots lopen. Halverwege en aan het eind de uitkomst ophalen."],["Maand 6 tot 7","Een jaarafspraak, of stoppen met een reden die we kennen."],["Maand 7 tot 9","Route 2: referenties en introducties."],["Maand 9 tot 12","Route 4: één of twee partners."],["Maand 12","Terugkijken: welke route werkt, en heeft adverteren zin?"]],["24%","76%"])+
   '<p class="small"><b>Geparkeerd:</b> adverteren, Google, beurzen, verzekeraars en arbodiensten, mediators, de stichting, particulieren werven, een nieuwe categorie.</p>',
  deck_body='<p class="small"><b>Daarna:</b> de pilots lopen drie maanden, dan jaarafspraken, referenties en de eerste partners. Na een jaar terugkijken.</p>'))

P.append(dict(id="pilot",deck_body='<div class="cards"><div class="card plain"><div class="who">hoofdpilot</div><h3>Werkgevers</h3><p>Drie tot vijf launch partners. Drie maanden, 20 tot 50 medewerkers, vrijwillig.</p></div><div class="card sam"><div class="who">kleine pilot</div><h3>Een praktijk</h3><p>Een kennismaking van vijf vragen, dan een afspraak.</p></div></div>'+
   '<h3>Hoe het betalen werkt</h3>'+ul(["Een vast bedrag per organisatie, niet per gebruiker.","Een lagere prijs voor launch partners, vooraf betaald.","Vooraf vastgelegd: wanneer het geslaagd is, en wat het daarna kost.","Het bedrag dekt de AI-kosten."])+f'<p class="small">{H("Waarom betaald:")} dan bewijst de pilot ook dat het verkoopt.</p>',label="de pilot",kick="De eerste verkoop",title="Twee pilots, niet gelijk",
  body='<div class="cards"><div class="card plain"><div class="who">hoofdpilot</div><h3>Werkgevers</h3><p>Drie tot vijf launch partners uit Pardo\'s netwerk. Drie maanden, 20 tot 50 medewerkers per organisatie, vrijwillig. Bewijst dat het helpt én dat een werkgever betaalt.</p></div><div class="card sam"><div class="who">kleine pilot</div><h3>Een praktijk</h3><p>Carens praktijk of een andere uit de kennissenkring. Een kennismaking van vijf vragen, dan een afspraak. Snel leren van vreemden.</p></div></div>'+
   '<h3>Hoe het betalen werkt</h3>'+rows([("1","","Een vast bedrag per organisatie","Niet per gebruiker. Zo wordt niemand geteld of gevolgd.",""),("2","","Een prijs voor launch partners","Lager, vooraf betaald of de helft vooraf.",""),("3","","Vooraf vastgelegd","Wanneer het geslaagd is, en wat het daarna kost.",""),("4","","Wat eronder klopt","Het bedrag dekt de AI-kosten. Een pilotovereenkomst en een verwerkersovereenkomst.","")])+
   f'<p class="small">{H("Waarom betaald:")} een gratis pilot bewijst dat het werkt. Een betaalde pilot bewijst ook dat het verkoopt.</p>'))

P.append(dict(id="open-vragen",label="wat we weten",kick="Wat we nog niet weten",title="Open vragen",
  intro="Gemarkeerd: de vragen die het plan blokkeren of de keuze voor de groep raken.",
  body=table(["","Vraag","Waarom het telt","Wie"],[
   ["O12",H("AI-kosten per gebruiker per maand"),"Bepaalt de pilotprijs","Pardo"],
   ["O21",H("Wanneer is de pilot geslaagd?"),"Bepaalt het aanbod","Pardo"],
   ["O27",H("Welke werkgevers kent Pardo?"),"Route 1 hangt ervan af","Pardo"],
   ["O29",H("Hoe lang duurt het bouwen van de anonimiteit?"),"Bepaalt de start van de pilots","Pardo"],
   ["O5","Wie beslist bij een werkgever?","Wie je benadert","eerste gesprekken"],
   ["O28","Welke spanning landt bij HR?","De boodschap","eerste gesprekken"],
   ["O31","Wie vertelt het verhaal?","Route 3","later"],
   ["O33","Mogen we prijzen van vergelijkbaar aanbod opzoeken?","De pilotprijs","ontwerper"],
   ["O10, O11","Wanneer is het geslaagd, en wat is het budget?","Tempo en kanalen","Pardo"],
   ["O8","Welke systemen zijn er, zoals een klantbestand?","Meten","Pardo"],
   ["O9, O24","Rol van Caren; ziet een praktijk de kennismaking zitten?","Kleine pilot","Pardo, Caren"],
   ["O3","Hoe ervaren vreemden Pam &amp; Sam?","Alles","de pilots"],
   ["O16","Willen mediators een voorbereiding?","Een latere vertaling","gesprekken"],
   ["O17","Waar ligt de grens met medische hulpmiddelen?","Wat we mogen beloven","een jurist"],
   ["O32","Mag Pardo's eigen verhaal in het merk?","Het verhaal","Pardo"],
   ["O15, O19","Fenna; de letterlijke teksten van concurrenten","Marktbeeld","met toestemming opzoeken"]],["11%","43%","28%","18%"]),
  deck_body=table(["","Blokkeert het plan","Wie"],[["O12","AI-kosten per gebruiker per maand","Pardo"],["O21","Wanneer is de pilot geslaagd?","Pardo"],["O27","Welke werkgevers kent Pardo?","Pardo"],["O29","Hoe lang duurt het bouwen van de anonimiteit?","Pardo"],["O31","Wie vertelt het verhaal?","later"],["O33","Mogen we vergelijkbare prijzen opzoeken?","ontwerper"]],["10%","65%","25%"])+'<p class="small">De volledige lijst staat in de PDF.</p>'))

P.append(dict(id="bewijs",deck_body=table(["Bron","Wat het leverde"],[["De ontwerper","Doelen, keuzes, afspraken over toon en woorden"],["Pardo, via de ontwerper","Product, prijs, missie, zijn netwerk"],["Caren, via de ontwerper","Geen AI als huiswerk tussen sessies; wel geloof in AI"],["Openbare bronnen, 24 november 2026","De marktkaart, met bron"],["Oordeel van Claude","Categorie, routes, volgorde; gemarkeerd als oordeel"],["Gekoppelde systemen","Geen"]],["34%","66%"])+'<p class="small"><b>Beslist:</b> werkgevers eerst; OpenUp aanvullen, niet vervangen; Tussen de sessies vervallen.</p>',label="wat we weten",kick="Waar het plan op staat",title="Bronnen en besluiten",
  body=table(["Bron","Wat het leverde"],[["De ontwerper","Doelen, keuzes, de afspraken over toon en woorden"],["Pardo, via de ontwerper","Het product, de prijs, de missie, zijn netwerk als ingang"],["Caren, via de ontwerper","Geen AI als huiswerk tussen sessies: dat kost de coach geloofwaardigheid. Wel geloof in AI"],["Openbare bronnen, 24 november 2026","De marktkaart: wat mensen doen, concurrenten, regels. Met bron, zie het onderzoek"],["Oordeel van Claude","Categorie, routes, volgorde. Steeds gemarkeerd als oordeel"],["Gekoppelde systemen","Geen. HubSpot, Ahrefs en Similarweb zijn niet gebruikt"]],["32%","68%"])+
  '<h3>Beslist of vervallen</h3>'+table(["",""],[["Welke groep eerst","Werkgevers, midden- en kleinbedrijf"],["Werk eerst of iedereen worstelt","Organisaties, met \"iedereen worstelt\" als missie"],["OpenUp","Aanvullen, niet vervangen"],["Tussen de sessies","Vervallen: Caren gelooft er niet in"],["Proef met de kerngroep","Vervangen door de pilot bij werkgevers"]],["36%","64%"])))

P.append(dict(id="nog-te-regelen",label="tot slot",kick="Wat dit plan niet doet",title="Wat nog geregeld moet worden",
  intro="Dit plan kiest de positie en de routes. Het bouwt niet de manier van werken die ze laat draaien. Drie dingen blijven over.",
  body=rows([("1","w1","Van gesprek naar handtekening","Wanneer is een werkgever een goede kandidaat, wie doet wat na een ja, en hoe een pilot wordt begeleid. Zonder dit lekt de vraag weg tussen gesprek en contract.",""),
             ("2","w2","Het ritme van uitvoeren","Wanneer de gesprekken plaatsvinden, wanneer het verhaal verteld wordt, wie de pagina bijhoudt. Zonder ritme blijft het plan een document, en stopt het in de eerste drukke maand.",""),
             ("3","w3","Meten","Wat we tellen, waar het vandaan komt, wie ernaar kijkt en welk besluit het opent. Zonder meting weet na drie maanden niemand welke route werkt.","")])+
   '<p class="small">Het plan gaat uit van: persoonlijk verkopen, schrijven voor het verhaal, het bouwen van de anonimiteit en de pagina, juridisch werk voor de overeenkomsten, en een eenvoudige plek om contacten en gesprekken bij te houden.</p>'))
