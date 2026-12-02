from plan import rows, table, ul, H, OV as _OV, AANPAK
OV=[r for r in _OV if r[0] not in ('O16','O17','O15','O19')]
import ill2
from img import IMG
from figs import fig
import base64 as _b64, os as _os
CAMP="data:image/jpeg;base64,"+_b64.b64encode(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),"foto","campagne-0810.jpg"),"rb").read()).decode()

K=[]
K.append(dict(cover=True,date="december 2026",kick="Pam &amp; Sam bij werkgevers",title="Pam &amp; Sam is er<br>altijd, en eerder",
  intro="Werkgevers helpen wie om hulp vraagt.<br>Pam &amp; Sam is er voor iedereen daarvóór.",
  vis=fig(IMG["bloem"],"Een knop aan een gebogen stengel","",cls="photo")))

K.append(dict(id="waarom",label="de keuze",kick="Waarom werkgevers",title="Bij werkgevers staat Pam &amp; Sam het sterkst",
  body=rows([("1","","Vanuit de werkgever is er vóór de hulp niets","Alle hulp begint pas als iemand om hulp vraagt.",""),
             ("2","","Ze hebben een probleem dat ze kunnen tellen","Werkstress kost jaarlijks €3,3 miljard en 11 miljoen verzuimdagen. We beloven geen minder verzuim. We bieden een plek eerder.",""),
             ("3","","Ze zijn verantwoordelijk voor het welzijn van hun mensen","En hebben daar vaak budget voor.",""),
             ("4","","We bereiken ze via ons netwerk","",""),
             ("5","","Particulieren bereik je anders","Met bewijs en advertenties. Die hebben we nog geen van beide.","")])))

K.append(dict(id="betaler",label="de keuze",kick="Wie betaalt, wie gebruikt",title="De werkgever betaalt, de werknemer gebruikt",
  body='<div class="cards"><div class="card plain"><div class="who">de betaler</div><h3>De werkgever</h3><p>Is verantwoordelijk voor het welzijn van zijn mensen, en heeft daar vaak budget voor.</p></div><div class="card plain"><div class="who">de gebruiker</div><h3>De werknemer</h3><p>Worstelt met iets, op het werk of thuis. Vanuit het werk is daar nog geen plek voor.</p></div></div>'+
   '<p>Veel mensen die we als particulier zouden willen bereiken, bereiken we via hun werkgever.</p>'))

K.append(dict(id="werkgever",label="de werkgever",kick="Wat het de werkgever oplevert",title="Probleem, geloof, betalen",
  intro="Iets verkoopt pas als drie dingen tegelijk kloppen.",
  body=rows([("1","","Het probleem","Mensen worstelen met zichzelf en zeggen het niet hardop. Ze nemen het mee naar huis, en de hulp komt pas als het te zwaar is geworden.",""),
             ("2","","Het geloof","Pam &amp; Sam is er eerder, altijd, en zonder drempel. Je mensen komen zelf op het antwoord. Het gesprek rondt af, dus het wordt geen nieuwe afhankelijkheid.",""),
             ("3","","Het betalen","Een vaste prijs, zonder offertetraject. Eerst een pilot van drie maanden. Het past bij preventie, en bij goed werkgeverschap.","")])))

K.append(dict(id="werknemer",label="de werknemer",kick="Wat de werknemer nodig heeft",title="Anoniem, en van jezelf",
  body=rows([("1","p3","Niemand kijkt mee","De grootste voorwaarde. De werkgever ziet geen gesprekken en geen namen, alleen opgetelde cijfers. En dat tonen we aan, voordat de pilot begint.",H("voorwaarde")),
             ("2","p2","Een verlengstuk van jezelf","Pam &amp; Sam helpt je nadenken als je even worstelt met iets. Geen advies: je komt zelf op het antwoord.","")]),
  vis=fig(IMG["gesprek"],"Een voorbeeldgesprek met Pam","Een voorbeeldgesprek met Pam.",cls="shot")))

K.append(dict(id="grote",label="wat het betekent",kick="Wat het voor ons betekent",title="Grote bedrijven: nog niet",
  body=rows([("1","","Philips heeft geen budget","",""),
             ("2","","Grote bedrijven hebben al een platform","Zoals OpenUp, dat zegt meer dan 2.000 organisaties te bedienen, Headspace en Unmind. Daar zit AI vaak al bij.",""),
             ("3","","Daar kunnen we nog niet mee concurreren","We hebben nog geen bewijs.",""),
             ("4","","Kleine bedrijven hebben dat nog niet","Daar spelen wij op in.","")])))

K.append(dict(id="mkb",label="wat het betekent",kick="Kleine en middelgrote bedrijven",title="Zij hebben zo’n plek nog niet",
  body=table(["Wat ze nu gebruiken",""],[["ChatGPT of een andere app","Een gesprek zonder einde, dat meegaat met wat je denkt"],["Vrienden en collega’s","Waardevol, maar niet altijd beschikbaar, en niet alles zeg je hardop"],["De bedrijfsarts","Pas als iemand al uitvalt"],["Niets","Ze worstelen er alleen mee"]],["34%","66%"])+
   '<h3>Wat we de werkgever voorstellen</h3><p>Je wilt goed zorgen voor je medewerkers. Probeer Pam &amp; Sam zelf uit, samen met je mensen.</p>'))

K.append(dict(id="voordelen",label="wat het betekent",kick="Waarom Pam &amp; Sam",title="Wat de werkgever krijgt",
  body=rows([("1","w2","Op het moment dat het speelt","Geen afspraak, geen wachtlijst. Ook ’s avonds of in het weekend.",""),
             ("2","p2","Zelf op het antwoord","Pam en Sam stellen vragen. Geen advies waar de werkgever voor moet instaan.",""),
             ("3","p1","Het gesprek rondt af","Je neemt iets mee, en je raakt niet afhankelijk.",""),
             ("4","p3","Niemand kijkt mee","Dat tonen we aan, voordat de pilot begint.",""),
             ("5","","Een vaste prijs","Zonder offertetraject. Eerst een pilot.","")])))

SECT=[["Zorg en welzijn","huisartsenpraktijken, apotheken, fysiotherapie, thuiszorg, kinderopvang","hoog"],
 ["Onderwijs","kleine schoolbesturen, opleidingsinstituten","hoog"],
 ["Zakelijke dienstverlening","accountants, advocaten, adviesbureaus, recruitment",""],
 ["ICT en creatief","softwarebedrijven, ontwerp- en reclamebureaus",""],
 ["Financiële dienstverlening","verzekeringskantoren, financieel adviseurs",""],
 ["Bouw en installatie","aannemers, installatiebedrijven",""],
 ["Industrie","maakbedrijven, productie",""],
 ["Handel","groothandel, winkels",""],
 ["Logistiek en transport","vervoerders, distributie",""],
 ["Non-profit en cultuur","stichtingen, verenigingen, culturele instellingen",""],
 ["Horeca en recreatie","restaurants, hotels","hoog"]]
K.append(dict(id="welke",label="wat het betekent",kick="Met wie we beginnen",title="Werkgevers in het midden- en kleinbedrijf",
  body=table(["Sector","Voorbeelden","Stressvol werk","In ons netwerk?"],[[a,b,c,""] for a,b,c in SECT],["24%","46%","14%","16%"])+
   '<p class="note">Stressvol werk: volgens CBS (2025) het vaakst in de zorg, het onderwijs en de horeca. Samen vullen we in waar ons netwerk zit; daar beginnen we.</p>'))

K.append(dict(id="pilot",label="de pilot",kick="Hoe we beginnen",title="Een betaalde pilot",
  body=rows([("1","","Drie tot vijf werkgevers","Uit ons netwerk.",""),
             ("2","","Drie maanden","Voor medewerkers op vrijwillige basis.",""),
             ("3","","Een vaste prijs per organisatie","Niet per gebruiker, zodat niemand gevolgd wordt. Lager voor launch partners, vooraf betaald. De prijs volgt uit de kosten en stellen we samen vast.",""),
             ("4","","Vooraf afgesproken","Wanneer het geslaagd is, en wat het daarna kost.","")])+
   '<p>Ernaast een kleine pilot bij een praktijk: een kennismaking van vijf vragen, dan een afspraak.</p>'))

K.append(dict(id="bewijs",label="de pilot",kick="Wat het Pam &amp; Sam oplevert",title="Bewijs",
  body=rows([("1","","Wordt het gebruikt?","",""),("2","","Vinden mensen het fijn, in hun eigen woorden?","",""),("3","","Komen ze terug als er weer iets is?","",""),("4","","Gaat de werkgever door, en betaalt hij?","","")])+
   '<p>Een betaalde pilot bewijst dat het werkt én dat het verkoopt.</p>'))

K.append(dict(id="geslaagd",label="de pilot",kick="Een voorstel",title="Wanneer is de pilot geslaagd?",
  body=table(["","Voorstel"],[["Gebruik","Minstens de helft van de medewerkers die meedoen, voert een gesprek"],["Terugkomen","Minstens een derde komt terug voor een tweede gesprek"],["Waardering","Op de vrijwillige vraag na afloop zegt de meerderheid dat het hielp om zelf iets helder te krijgen"],["Afronden","De meeste gesprekken ronden af, in plaats van halverwege te stoppen"],["Veilig","Geen enkel signaal dat iemand kon meekijken, en de verwijzing naar hulp werkt"],["De werkgever","Minstens twee van de drie tot vijf werkgevers gaan door, tegen de afgesproken prijs"]],["22%","78%"])+
   '<p class="note">Dit zijn voorstellen voor drempels, geen verwachtingen.</p>'))

K.append(dict(id="daarna",label="daarna",kick="Na de pilot",title="Van bewijs naar klanten",
  body=rows([("1","r2","Jaarabonnementen","Werkgevers die doorgaan, tegen een prijs die vooraf vaststaat.","maand 6 tot 7"),
             ("2","r2","Doorverwijzingen","Tevreden werkgevers brengen andere ondernemers mee.","maand 7 tot 9"),
             ("3","r4","Partners","Adviseurs en ondernemersnetwerken bieden Pam &amp; Sam aan hun klanten aan.","maand 9 tot 12")])))

K.append(dict(id="routekaart",label="de routekaart",kick="Vier routes naar klanten",title="De routekaart",vis=ill2.routes(), deck_vis=ill2.routes(True),
  body=rows([("1","r1","Netwerk","",H("eerste 90 dagen")),("2","r2","Doorverwijzing","","na de pilot"),("3","r3","De propositie vertellen","Er ontbreekt een plek vóór de hulp, en Pam &amp; Sam is die plek. Dat vertellen we, onder meer op LinkedIn.",H("vanaf week 6")),("4","r4","Partners","","maand 9 tot 12")]),
  deck_body=rows([("1","r1","Netwerk","",H("eerste 90 dagen")),("2","r2","Doorverwijzing","","na de pilot"),("3","r3","De propositie vertellen","Er ontbreekt een plek vóór de hulp, en Pam &amp; Sam is die plek.",H("vanaf week 6")),("4","r4","Partners","","maand 9 tot 12")])+'<p class="hint">Wijs een halte aan voor uitleg.</p>'))

K.append(dict(id="campagne",label="de propositie",kick="De propositie vertellen",title="Pam &amp; Sam is er voor iedereen, vóór de hulp",
  vis=fig(CAMP,"Een treinraam in de ochtendmist. Erop het gesprek: Ik zie op tegen vandaag. Pam: Waar zie je het meest tegen op?","Het eerste campagnebeeld: 08:10.",cls="poster"),
  body=rows([("1","","Het gat","Vanuit de werkgever is er vóór de hulp niets. Alle hulp begint pas als iemand erom vraagt.",""),
             ("2","","Pam &amp; Sam","Een gesprek op het moment dat het speelt. Je komt zelf op het antwoord, niemand kijkt mee, en het gesprek rondt af.",""),
             ("3","","Hoe we het vertellen","Een schets voor een campagne, waar we nog niet aan vastzitten. Pam &amp; Sam is er altijd, en eerder: één dag, drie momenten, met de zin die je niet hardop zegt en de vraag van Pam of Sam.","")])+
   '<p class="note">De foto is gemaakt met AI; voor de campagne gebruiken we echte foto’s.</p>',
  deck_body=rows([("1","","Het gat","Alle hulp begint pas als iemand erom vraagt.",""),
                  ("2","","Pam &amp; Sam","Je komt zelf op het antwoord, en het gesprek rondt af.",""),
                  ("3","","Hoe we het vertellen","Een schets voor een campagne: één dag, drie momenten. We zitten er nog niet aan vast.","")]),
  deck_vis=fig(CAMP,"Een treinraam in de ochtendmist. Erop het gesprek: Ik zie op tegen vandaag. Pam: Waar zie je het meest tegen op?","Het eerste campagnebeeld: 08:10. De foto is gemaakt met AI.",cls="poster")))

K.append(dict(id="eerst",label="de eerste 90 dagen",kick="Wat we eerst doen",title="Zes stappen in 90 dagen",
  body=table(["","Resultaat","Wie","Wanneer","Edu","Pardo"],AANPAK,["4%","46%","17%","11%","9%","13%"])+'<p class="note">Uren. Een begroting, geen meting. Het bouwwerk begroten we apart; externe kosten staan er niet in.</p>'))

K.append(dict(id="open-1",label="open vragen",kick="Wat we nog niet weten",title="Open vragen",deck_only=True,body=table(["","Vraag","Wie"],OV[:10],["8%","70%","22%"])))
K.append(dict(id="open-2",label="open vragen",kick="Wat we nog niet weten",title="Open vragen, vervolg",deck_only=True,body=table(["","Vraag","Wie"],OV[10:],["8%","70%","22%"])))
K.append(dict(id="open",label="open vragen",kick="Wat we nog niet weten",title="Open vragen",doc_only=True,body=table(["","Vraag","Wie"],OV,["10%","68%","22%"])))
